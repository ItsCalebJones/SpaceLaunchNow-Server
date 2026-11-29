"""Tests for the notifications_baseline rollback command (Terminus plan N7).

Window cases mirror the Terminus baseline tests: each window at its edge (opened 1 s
before and 1 s after --handled-until), events, last_net_stamp seeding, and idempotence.
"""

import datetime as dtime
from io import StringIO

from api.models import Agency, Events, Launch, Location, Pad
from api.models.launcher_config import LauncherConfig
from api.models.rocket import Rocket
from configurations.models import LaunchStatus
from django.core.management import CommandError, call_command
from django.test import SimpleTestCase, TestCase
from django.utils import timezone

from bot.management.commands.notifications_baseline import event_flags, launch_flags
from bot.models import LaunchNotificationRecord

SECOND = dtime.timedelta(seconds=1)
UNTIL = dtime.datetime(2026, 12, 1, 12, 0, tzinfo=dtime.timezone.utc)

WINDOWS = [
    ("wasNotifiedTwentyFourHour", dtime.timedelta(hours=24)),
    ("wasNotifiedOneHour", dtime.timedelta(hours=1)),
    ("wasNotifiedTenMinutes", dtime.timedelta(minutes=10)),
    ("wasNotifiedOneMinute", dtime.timedelta(minutes=1)),
]


class LaunchFlagRuleTests(SimpleTestCase):
    def test_each_window_at_its_edge(self):
        for flag, window in WINDOWS:
            with self.subTest(flag=flag):
                opened_before = UNTIL + window - SECOND  # window opened 1 s before UNTIL
                opened_after = UNTIL + window + SECOND  # window opens 1 s after UNTIL
                self.assertIn(flag, launch_flags(opened_before, 1, False, UNTIL))
                self.assertNotIn(flag, launch_flags(opened_after, 1, False, UNTIL))

    def test_window_opening_exactly_at_handled_until_counts_as_handled(self):
        net = UNTIL + dtime.timedelta(hours=1)
        self.assertIn("wasNotifiedOneHour", launch_flags(net, 1, False, UNTIL))

    def test_webcast_live_needs_the_webcast_and_the_one_hour_window(self):
        inside = UNTIL + dtime.timedelta(minutes=30)
        self.assertIn("wasNotifiedWebcastLive", launch_flags(inside, 1, True, UNTIL))
        self.assertNotIn("wasNotifiedWebcastLive", launch_flags(inside, 1, False, UNTIL))
        outside = UNTIL + dtime.timedelta(hours=1, seconds=1)
        self.assertNotIn("wasNotifiedWebcastLive", launch_flags(outside, 1, True, UNTIL))

    def test_in_flight_status_sets_in_flight_whatever_the_time(self):
        far = UNTIL + dtime.timedelta(days=3)
        self.assertIn("wasNotifiedInFlight", launch_flags(far, 6, False, UNTIL))
        self.assertNotIn("wasNotifiedInFlight", launch_flags(far, 1, False, UNTIL))

    def test_result_statuses_set_success_whatever_the_time(self):
        far = UNTIL + dtime.timedelta(days=3)
        for status in (3, 4, 7):
            with self.subTest(status=status):
                self.assertIn("wasNotifiedSuccess", launch_flags(far, status, False, UNTIL))
        self.assertNotIn("wasNotifiedSuccess", launch_flags(far, 2, False, UNTIL))


class EventFlagRuleTests(SimpleTestCase):
    def test_ten_minute_window_edge(self):
        window = dtime.timedelta(minutes=10)
        self.assertIn("was_notified_ten_minutes", event_flags(UNTIL + window - SECOND, False, UNTIL))
        self.assertNotIn("was_notified_ten_minutes", event_flags(UNTIL + window + SECOND, False, UNTIL))

    def test_webcast_window_edge(self):
        window = dtime.timedelta(hours=1)
        self.assertIn("was_notified_webcast_live", event_flags(UNTIL + window - SECOND, True, UNTIL))
        self.assertNotIn("was_notified_webcast_live", event_flags(UNTIL + window + SECOND, True, UNTIL))
        self.assertNotIn("was_notified_webcast_live", event_flags(UNTIL + window - SECOND, False, UNTIL))


class NotificationsBaselineCommandTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        for status_id, name in [(1, "Go"), (3, "Success"), (6, "In Flight")]:
            LaunchStatus.objects.create(id=status_id, full_name=name, abbrev=name)
        cls.agency = Agency.objects.create(name="Agency", info_url="https://example.com")
        cls.config = LauncherConfig.objects.create(name="Rocket", manufacturer=cls.agency)
        cls.pad = Pad.objects.create(name="Pad", location=Location.objects.create(name="Loc"))

    def setUp(self):
        self.now = timezone.now()
        self.until = self.now - dtime.timedelta(minutes=5)

    def make_launch(self, net, status_id=1, webcast_live=False):
        rocket = Rocket.objects.create(configuration=self.config)
        return Launch.objects.create(
            name="Launch",
            net=net,
            status_id=status_id,
            webcast_live=webcast_live,
            launch_service_provider=self.agency,
            rocket=rocket,
            pad=self.pad,
        )

    def run_command(self, *extra):
        out = StringIO()
        call_command("notifications_baseline", "--handled-until", self.until.isoformat(), *extra, stdout=out)
        return out.getvalue()

    def record(self, launch):
        return LaunchNotificationRecord.objects.get(launch_id=launch.id)

    def test_writes_flags_and_seeds_net_stamp(self):
        launch = self.make_launch(self.now + dtime.timedelta(hours=22))
        self.run_command()
        record = self.record(launch)
        self.assertTrue(record.wasNotifiedTwentyFourHour)
        self.assertFalse(record.wasNotifiedOneHour)
        self.assertFalse(record.wasNotifiedTenMinutes)
        self.assertFalse(record.wasNotifiedOneMinute)
        self.assertEqual(record.last_net_stamp, launch.net)
        self.assertIsNotNone(record.last_net_stamp_timestamp)

    def test_launch_outside_the_range_is_ignored(self):
        too_old = self.make_launch(self.now - dtime.timedelta(days=3))
        too_far = self.make_launch(self.now + dtime.timedelta(days=8))
        self.run_command()
        self.assertFalse(LaunchNotificationRecord.objects.filter(launch_id__in=[too_old.id, too_far.id]).exists())

    def test_in_flight_and_result_flags(self):
        flying = self.make_launch(self.now - dtime.timedelta(hours=1), status_id=6)
        done = self.make_launch(self.now - dtime.timedelta(days=1), status_id=3)
        self.run_command()
        self.assertTrue(self.record(flying).wasNotifiedInFlight)
        self.assertTrue(self.record(done).wasNotifiedSuccess)

    def test_existing_flags_and_other_columns_are_kept(self):
        launch = self.make_launch(self.now + dtime.timedelta(hours=22))
        sent_at = self.now - dtime.timedelta(hours=2)
        LaunchNotificationRecord.objects.create(
            launch_id=launch.id,
            wasNotifiedInFlight=True,
            wasNotifiedDailyDigest=True,
            last_notification_sent=sent_at,
        )
        self.run_command()
        record = self.record(launch)
        self.assertTrue(record.wasNotifiedInFlight)
        self.assertTrue(record.wasNotifiedDailyDigest)
        self.assertEqual(record.last_notification_sent, sent_at)
        self.assertTrue(record.wasNotifiedTwentyFourHour)

    def test_second_run_changes_nothing(self):
        self.make_launch(self.now + dtime.timedelta(hours=22))
        self.make_launch(self.now - dtime.timedelta(hours=1), status_id=6)
        event = Events.objects.create(name="Event", date=self.now + dtime.timedelta(minutes=5), description="d")
        self.run_command()
        before = list(LaunchNotificationRecord.objects.order_by("id").values())
        event_before = Events.objects.filter(pk=event.pk).values("was_notified_ten_minutes").get()
        output = self.run_command()
        self.assertEqual(before, list(LaunchNotificationRecord.objects.order_by("id").values()))
        self.assertEqual(event_before, Events.objects.filter(pk=event.pk).values("was_notified_ten_minutes").get())
        self.assertIn("0 launch records and 0 events changed", output)

    def test_events_get_the_two_flags(self):
        soon = Events.objects.create(
            name="Soon", date=self.now + dtime.timedelta(minutes=5), webcast_live=True, description="d"
        )
        later = Events.objects.create(name="Later", date=self.now + dtime.timedelta(days=2), description="d")
        self.run_command()
        soon.refresh_from_db()
        later.refresh_from_db()
        self.assertTrue(soon.was_notified_ten_minutes)
        self.assertTrue(soon.was_notified_webcast_live)
        self.assertFalse(later.was_notified_ten_minutes)
        self.assertFalse(later.was_notified_webcast_live)

    def test_dry_run_writes_nothing(self):
        launch = self.make_launch(self.now + dtime.timedelta(hours=22))
        output = self.run_command("--dry-run")
        self.assertFalse(LaunchNotificationRecord.objects.filter(launch_id=launch.id).exists())
        self.assertIn("[dry run]", output)
        self.assertIn("1 launch records", output)

    def test_future_handled_until_is_refused(self):
        self.until = self.now + dtime.timedelta(hours=1)
        with self.assertRaises(CommandError):
            self.run_command()

    def test_bad_handled_until_is_refused(self):
        with self.assertRaises(CommandError):
            call_command("notifications_baseline", "--handled-until", "yesterday")
