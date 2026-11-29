"""Mark the notification windows Terminus already handled as sent (rollback tool).

Terminus plan 3.10, option B, unit N7. After a rollback this service's
``bot_launchnotificationrecord`` table is out of date: Terminus sent pushes that this
database does not know about. Run this command with the time Terminus left live and
the old loop will not repeat them::

    manage.py notifications_baseline --handled-until 2026-12-01T18:00:00Z

For every launch with a NET from 2 days ago to 7 days ahead it sets a flag to true
when its window opened at or before ``--handled-until`` and seeds ``last_net_stamp``
with the current NET. For every event in the same range it sets the two event flags
the same way. It only writes this service's own rows, only ever sets a flag to true,
and a second run with the same time changes nothing.
"""

import datetime as dtime

from api.models import Events, Launch
from django.core.management import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from bot.models import LaunchNotificationRecord

PAST = dtime.timedelta(days=2)
FUTURE = dtime.timedelta(days=7)

# Flag -> how long before NET its window opens. Copied from LaunchEventTracker.check_events
# (bot/app/notifications/launch_event_tracker.py), the source of truth; the plan freezes that code.
LAUNCH_WINDOWS = {
    "wasNotifiedTwentyFourHour": dtime.timedelta(hours=24),
    "wasNotifiedOneHour": dtime.timedelta(hours=1),
    "wasNotifiedTenMinutes": dtime.timedelta(minutes=10),
    "wasNotifiedOneMinute": dtime.timedelta(minutes=1),
}
WEBCAST_WINDOW = dtime.timedelta(hours=1)
EVENT_TEN_MINUTE_WINDOW = dtime.timedelta(minutes=10)

# Launch status ids as LaunchEventTracker.check_in_flight and check_success use them.
IN_FLIGHT_STATUS = 6  # In Flight
RESULT_STATUSES = (3, 4, 7)  # Launch Successful, Launch Failure, Launch was a Partial Failure


def launch_flags(net, status_id, webcast_live, handled_until):
    """Return the record flags that must be true for one launch."""
    flags = {flag for flag, window in LAUNCH_WINDOWS.items() if net - window <= handled_until}
    if webcast_live and net - WEBCAST_WINDOW <= handled_until:
        flags.add("wasNotifiedWebcastLive")
    if status_id == IN_FLIGHT_STATUS:
        flags.add("wasNotifiedInFlight")
    if status_id in RESULT_STATUSES:
        flags.add("wasNotifiedSuccess")
    return flags


def event_flags(date, webcast_live, handled_until):
    """Return the event flags that must be true for one event."""
    flags = set()
    if date - EVENT_TEN_MINUTE_WINDOW <= handled_until:
        flags.add("was_notified_ten_minutes")
    if webcast_live and date - WEBCAST_WINDOW <= handled_until:
        flags.add("was_notified_webcast_live")
    return flags


def parse_handled_until(value):
    parsed = parse_datetime(value)
    if parsed is None:
        raise CommandError(f"--handled-until is not an ISO 8601 time: {value!r}")
    if timezone.is_naive(parsed):
        parsed = parsed.replace(tzinfo=dtime.UTC)
    if parsed > timezone.now():
        raise CommandError("--handled-until is in the future: Terminus cannot have handled it yet")
    return parsed


class Command(BaseCommand):
    help = "Mark the notification windows Terminus handled before --handled-until as sent (rollback)."

    def add_arguments(self, parser):
        parser.add_argument("--handled-until", required=True, help="UTC time Terminus left live (ISO 8601)")
        parser.add_argument("--dry-run", action="store_true", help="Count the rows that would change; write nothing")

    def handle(self, *args, **options):
        handled_until = parse_handled_until(options["handled_until"])
        now = timezone.now()
        dry_run = options["dry_run"]
        lower, upper = now - PAST, now + FUTURE

        with transaction.atomic():
            records = self._baseline_launches(lower, upper, handled_until, now)
            events = self._baseline_events(lower, upper, handled_until)
            if dry_run:
                transaction.set_rollback(True)

        prefix = "[dry run] " if dry_run else ""
        self.stdout.write(
            f"{prefix}notifications_baseline --handled-until {handled_until.isoformat()}: "
            f"{records} launch records and {events} events changed."
        )

    def _baseline_launches(self, lower, upper, handled_until, now):
        changed = 0
        launches = Launch.objects.filter(net__gte=lower, net__lte=upper).select_related("status")
        for launch in launches:
            wanted = launch_flags(launch.net, launch.status_id, launch.webcast_live, handled_until)
            rows = list(LaunchNotificationRecord.objects.filter(launch_id=launch.id))
            if not rows:
                rows = [LaunchNotificationRecord(launch_id=launch.id)]
            for row in rows:
                if self._update_record(row, launch.net, wanted, now):
                    changed += 1
        return changed

    @staticmethod
    def _set_missing(obj, flags):
        """Set every flag in ``flags`` that is still false on ``obj``; return True when one changed."""
        missing = [flag for flag in flags if not getattr(obj, flag)]
        for flag in missing:
            setattr(obj, flag, True)
        return bool(missing)

    def _update_record(self, row, net, wanted, now):
        """Apply the wanted flags and the NET seed to a row; return True when it changed."""
        changed = self._set_missing(row, wanted) or row.pk is None
        if row.last_net_stamp != net:
            row.last_net_stamp = net
            row.last_net_stamp_timestamp = now
            changed = True
        if changed:
            row.save()
        return changed

    def _baseline_events(self, lower, upper, handled_until):
        changed = 0
        for event in Events.objects.filter(date__gte=lower, date__lte=upper):
            if self._set_missing(event, event_flags(event.date, event.webcast_live, handled_until)):
                event.save()
                changed += 1
        return changed
