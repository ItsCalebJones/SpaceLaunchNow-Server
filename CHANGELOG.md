# CHANGELOG

## v4.53.0 (2026-11-29)

### Feature

* feat(bot): add notifications_baseline rollback command ([`ddba1b5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ddba1b50ebf452cbcaa5c0e60ad5a0d0ade39292))

### Refactor

* refactor(bot): share flag helper and name status ids in baseline command ([`b1b9962`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b1b996270517c20143d7480205e9fb8c7a86c79f))

### Style

* style(bot): use datetime.UTC in baseline command ([`85f687a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/85f687a22dd8cb67d10a14963e348169ff1b47c1))

### Unknown

* Merge pull request #359 from ItsCalebJones/task-1427-feat-notifications-baseline-rollback

feat(bot): notifications_baseline rollback command ([`491536f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/491536f6efcc495a03bc51b5bfade7e9bc79e0dc))

## v4.52.0 (2026-11-23)

### Feature

* feat(scripts): add FCM delivery snapshot for the V5 retirement gate ([`254f3df`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/254f3df009385f476eb937029a1bac0f09953791))

### Fix

* fix(scripts): move snapshot logic into bot.utils so CI can import it ([`dea8c95`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dea8c9583229aed73c4e42b5ea99b7f0293eccf8))

* fix(scripts): pair V5 and V6 broadcast labels by collapse id ([`441fdcc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/441fdcccc3707dce38753f78027308c2521964c9))

### Unknown

* Merge pull request #358 from ItsCalebJones/task-55-feat-fcm-delivery-snapshot

feat(scripts): FCM delivery snapshot for the V5 retirement gate ([`82c19a0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/82c19a04164b35b535aee1b9f0fc1a8e5a39b495))

* 🔄 Update Python dependencies (#350)

Automated dependency update via scheduled workflow.

Co-authored-by: ItsCalebJones &lt;ItsCalebJones@users.noreply.github.com&gt; ([`956c24c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/956c24cd350fc494920723cb63261be815099800))

* Revert &#34;fix(autoscaler): keep main pool at 2+ nodes and never lower its count…&#34; (#356)

This reverts commit a1f74ef9f2f748211b56211bfeb5179cca258029. ([`9cce4ff`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9cce4ff2044729aef3231886242af0a84b6f6515))

## v4.51.1 (2026-11-13)

### Fix

* fix(autoscaler): keep main pool at 2+ nodes and never lower its count (#355) ([`a1f74ef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a1f74ef9f2f748211b56211bfeb5179cca258029))

## v4.51.0 (2026-11-09)

### Feature

* feat(web): redirect root favicon and apple-touch icon paths to static files ([`e4e6668`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e4e66685d0d6191469e2d23c084dde73bfc4c37a))

### Unknown

* Merge pull request #353 from ItsCalebJones/task-65-feat-origin-cache-headers

feat(web): redirect root favicon and apple-touch icon paths (Tasks#65) ([`d8bb381`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d8bb381e872436c53f4f3eb14464fc8e145c39eb))

## v4.50.0 (2026-11-02)

### Feature

* feat(web): add home JSON-LD and a 1200x630 share image ([`d6097ae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d6097ae502025bbd8d32289d27266a82923fdd37))

### Test

* test(web): keep CRLF line endings in web tests ([`1b18034`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1b1803455faefaca22c8da185b6bf868d9c7a64a))

* test(web): fix share image count ([`1099a6f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1099a6f66b9aefd302f390ef21ccc2237fddd7cc))

### Unknown

* Merge pull request #352 from ItsCalebJones/task-721-feat-home-jsonld

feat(web): home JSON-LD and a small share image ([`0c5ec3a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0c5ec3a5d7001b9f69c2957861d107f0505c0216))

## v4.49.1 (2026-11-02)

### Fix

* fix: update django-launch-library dependency to version 21.80.2 and remove redis dependency ([`4e37b31`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4e37b314309ced96bb1be9869bd4056dc68f1749))

### Unknown

* Merge pull request #347 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`f62cf91`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f62cf9178317ed7a2ef44e01c05d340d3e1703fe))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`76fa3b1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/76fa3b1aca17b6da24aec6539fdc769ebd994573))

## v4.49.0 (2026-11-02)

### Build

* build: add OpenTelemetry sdk, OTLP exporter and Django/psycopg instrumentation ([`8eeeabf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8eeeabf1b13495e980f1a0cad1ad1d347cc43f10))

### Feature

* feat: export OpenTelemetry traces when OTEL_EXPORTER_OTLP_ENDPOINT is set ([`84ad255`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/84ad255215f27753700e7a0885aa764824bd45d1))

### Unknown

* Merge pull request #349 from ItsCalebJones/task-743-feat-server-otel-traces

feat: export OpenTelemetry traces to Tempo ([`47b81fb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/47b81fb6d879b15bf06fe9ba473b905a9dafa1a6))

## v4.48.5 (2026-11-01)

### Fix

* fix: return 404 for unknown booster, spacecraft and space station ids ([`894fc83`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/894fc832786b0bf87a4f8cb67f82fac8a983f729))

### Unknown

* Merge pull request #348 from ItsCalebJones/task-732-fix-unknown-id-404

fix: 404 for unknown booster, spacecraft and space station ids ([`5b128be`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5b128bed8a56b7eb067d00b418ba5483af172c70))

## v4.48.4 (2026-10-23)

### Documentation

* docs: list push state attributes in the remote diagnostics runbook ([`fb0c0d4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fb0c0d4fbe743b852fc124c50bfffecfc1bcb352))

### Fix

* fix: seed last_net_stamp so rescheduled launches reset countdown notifications ([`58b6ff2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/58b6ff2655ce27e3135e84abf87a9a7632a31541))

### Unknown

* Merge pull request #346 from ItsCalebJones/task-438-fix-reschedule-notification-reset

fix: seed last_net_stamp so rescheduled launches reset countdown notifications ([`a9b1fd7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a9b1fd76455f64c968261335bd209ca470a4e96d))

* Merge pull request #345 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`58d6045`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/58d60452869401c728796699ad57568daca7d8a7))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`03b69d7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/03b69d720ebf3a64490937efe88860de5f5afe36))

* Merge pull request #344 from ItsCalebJones/task-54-docs-remote-diagnostics-runbook

docs: list push state attributes in the remote diagnostics runbook ([`a0ded09`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a0ded09116159350e0a09196bb13612fb71b0486))

## v4.48.3 (2026-10-13)

### Fix

* fix(web): escape calendar-level text in launch ICS feed ([`6c9e855`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6c9e855a11b39e5fe0e1006b4d582cbd9076d2bd))

### Style

* style(web): sort imports and wrap line in launch feed fix ([`5ad9319`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5ad93196305cf1b89783459017a64449322698b2))

### Unknown

* Merge pull request #343 from ItsCalebJones/web-and-api/tasks-113

fix(web): escape calendar-level text in launch ICS feed ([`e32f7c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e32f7c2c6b211cca60a57aadf9022cf9c304925a))

## v4.48.2 (2026-10-13)

### Chore

* chore(ci): remove Safety Platform scan and safety dev dependency ([`1122538`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1122538d9e34280abcffa6c757f622f32414b085))

### Documentation

* docs(notifications): note Starship exemption in muteGroups ([`144c3bc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/144c3bc3562f7e111a3d491a354ca39a2a2ef801))

### Fix

* fix(ci): stop Discord notify running commit text as code; expand short SHA and image tag ([`e985927`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e9859276468f49fcc481c09ae73b5035bb452429))

### Unknown

* Merge pull request #342 from ItsCalebJones:fix/ci-discord-notify

fix(ci): stop Discord notify running commit text as code ([`f529059`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f529059e8b12a4f3caec3b86efc2acaa24bf2aed))

* Merge pull request #341 from ItsCalebJones/web-and-api/tasks-24

chore(ci): remove Safety Platform scan ([`28a5e24`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/28a5e243fbc869297991a8ec909360b3c734834a))

* Merge pull request #339 from ItsCalebJones/web-and-api/tasks-4

docs(notifications): note Starship exemption in muteGroups ([`a0aef3a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a0aef3a95665aab1aeb0e10368ea9d92a926ba35))

## v4.48.1 (2026-10-12)

### Fix

* fix(v6): exempt Starship from the Starlink mute ([`ef15bee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ef15beeda27512c5838383b6fc62eb1fb88e5428))

### Unknown

* Merge pull request #338 from ItsCalebJones/fix/v6-starship-starlink-mute-exempt

fix(v6): exempt Starship from the Starlink mute ([`f4f3e4c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f4f3e4c7863c1746372ed0b7c7c923f63bfd2df2))

## v4.48.0 (2026-10-12)

### Feature

* feat(db): read CONN_MAX_AGE and CONN_HEALTH_CHECKS from the environment

Default stays 0 (one connection per request). Production will set 60 so a
request no longer resolves DATABASE_HOST and reconnects every time; on
2026-10-11 one lossy node made that lookup fail for ~17 % of requests. ([`2e5b326`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2e5b326afbe64c1a43f2e8661c829b662d28add0))

### Unknown

* Merge pull request #337 from ItsCalebJones/feat/db-conn-max-age

feat(db): read CONN_MAX_AGE and CONN_HEALTH_CHECKS from the environment ([`18d51d3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/18d51d376b30e80ec910d70ecf1d73b78339b747))

## v4.47.2 (2026-10-10)

### Fix

* fix(deps): bump oauthlib to 4.0.0 for Safety CVEs ([`13fe2f3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/13fe2f301cfad3a8d644d668aefc78a9e8e0d22e))

* fix(deps): bump django to 5.2.18 and multidict to 6.9.1 for Safety CVEs ([`28d314e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/28d314e8279a8475d13682fd35651b8be49d1e87))

### Unknown

* Merge pull request #333 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`7031189`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/703118926b8c55142498e80f9433a6fc81dcf1fd))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`f194172`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f1941722650bb5bb00a981ad4d908b430d875b1b))

* Merge pull request #336 from ItsCalebJones/fix/safety-django-multidict

fix(deps): bump django, multidict and oauthlib for Safety CVEs ([`a29ba53`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a29ba53885ff6a3220e0d58aab7ed9a29eca8f06))

## v4.47.1 (2026-10-10)

### Fix

* fix(notifications): retry V6 sends after transient FCM token-fetch failures ([`6d3b683`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6d3b6830d3cd57918e7d9fc6bb34078d93b2bb09))

### Unknown

* Merge pull request #335 from ItsCalebJones/fix/v6-token-fetch-retry

fix(notifications): retry V6 sends after transient FCM token-fetch failures ([`36cc188`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/36cc188b5d0e9e4934f8b1f74bc4b661de4f1cdf))

## v4.47.0 (2026-10-09)

### Chore

* chore(break-glass): keep LF endings for the break-glass shell scripts ([`b21cc11`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b21cc11bc96bdef9f9194b1165710be519c1cb42))

### Feature

* feat(break-glass): store new LL builds from CI, add the restore test and the dump alert to the runbook ([`4a347c5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a347c5dc51de1dfbd4b33addc2847bc8723fd5c))

* feat(break-glass): store the LL package, build without the TSD index and add the day-1 runbook ([`83ef7fa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/83ef7fa7506b9b5e7d578912d66ec021bc8ab06d))

### Unknown

* Merge pull request #334 from ItsCalebJones/feat/break-glass-build

feat(break-glass): build SLN-Server without the TSD package index ([`afdfe7c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/afdfe7c218f9bf2833183501963f67452531dabc))

## v4.46.3 (2026-10-01)

### Fix

* fix(web): add missing trailing slashes to internal links, canonicals and sitemaps ([`3277d7e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3277d7ecc79ff24ea295dd4eccb73476ea3e3f02))

### Unknown

* Merge pull request #332 from ItsCalebJones/fix/web-trailing-slash-links

fix(web): add missing trailing slashes to internal links, canonicals and sitemaps ([`de3bf91`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/de3bf9163883e601de1a98150918e176a0e221b4))

## v4.46.2 (2026-10-01)

### Performance

* perf(api): round datetime range filters so launch-day queries hit cachalot ([`5975752`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/597575288e8787584ac69c710578e85b701a5b12))

### Unknown

* Merge pull request #331 from ItsCalebJones/fix/round-api-time-filters

perf(api): round datetime range filters so launch-day queries hit cachalot ([`54c1e5c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/54c1e5c6b476150e8f8770ed39f9d7c8e62e0296))

* Merge pull request #330 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`965231f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/965231fe29a0df23e86a8af2ad37e963f972b108))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`886d8ed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/886d8edf4c5d18fadd3c05346f99789300127cad))

## v4.46.1 (2026-08-29)

### Fix

* fix: update canonical and Open Graph URLs for upcoming launches ([`9bda279`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9bda2794272166ab1707ccdff88a016b9ebe15ce))

## v4.46.0 (2026-08-21)

### Feature

* feat(v6): exclude starlinkMuted subscribers from Starlink launch sends except failures

Opt-out by subscription: devices that mute Starlink subscribe to the
v6_&lt;env&gt;_starlinkMuted attribute topic, and build_v6_condition appends
&#39;&amp;&amp; !(&lt;topic&gt; in topics)&#39; on every audience class — follow-all included,
since it receives all launches — except failure/partial_failure, which
deliver to everyone (the client copy promises this). Starlink detection
reads the program_id payload field the V5 builder already computes
(LL2 program 25), so no new ORM work on the tracker loop. Condition
budget grows from at most 3 topics to at most 4 against FCM&#39;s cap of 5.
Topic contract bumped to v2 with the muteGroups section; the KMP repo
carries the verbatim copy. ([`8ab1c84`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ab1c846e76f37eb0fec34e010b2a1f1064f1d3f))

### Style

* style(v6): apply ruff formatting to the mute tests ([`6c54fa5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6c54fa58f3fec083d943ac85e0f1dfd946844788))

### Unknown

* Merge pull request #329 from ItsCalebJones/feat/starlink-mute-optout

feat(v6): Starlink mute via starlinkMuted opt-out topic (except failures) ([`6cf3062`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6cf306204e02092308b610f045e59333b363034d))

## v4.45.0 (2026-08-18)

### Chore

* chore: ignore subagent-driven-development scratch directory ([`a6987a6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a6987a6349ad73b682c90e2634b3b027149d27c9))

### Documentation

* docs(notifications): record the review outcomes, catch-all asymmetry, and india rename in the V6 spec and delivery matrix ([`b6beae5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b6beae5873dce9aef2474a7e0b3617ebbc073c96))

* docs(notifications): correct the V6 revision note and dispatch table in the delivery matrix ([`11f3bcc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/11f3bccb59e800fbfd46035eb217465cd5e348c8))

* docs(notifications): record V6 dual-send in the delivery matrix ([`cef3ba2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cef3ba2e573f2ad0bc5e49fac6e8cea512b1616f))

* docs(notifications): require ruff format before committing task work ([`e186e78`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e186e7892764e363d8f667f1176385ef8def2a7a))

* docs(notifications): add image rebuild to every targeted test command ([`6ee4ab2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6ee4ab2eaaf50cfd656a6eed9dd3e540ba6de6c9))

* docs(notifications): require docker image rebuild before targeted test runs ([`e808fad`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e808fad5f9014af749b6e59959203d611d62021d))

* docs(notifications): add V6 topic-targeted delivery spec and server plan ([`05d95de`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/05d95de6517da4fa259739938eeed2ad73a4d329))

### Feature

* feat(notifications): fan V6 launch sends out on a bounded thread pool ([`33921d4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/33921d4074038bdf57d36865e0d167767c6d3ac9))

* feat(notifications): add the shared V6 topic contract with server conformance tests ([`f5bc7bb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f5bc7bb38495dbae5a722b4ae311c1f4f412eba0))

* feat(notifications): dual-send V6 broadcasts for events news and custom ([`ef8bce1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ef8bce15c42d62f26a917a3e56c9c5784d45f395))

* feat(notifications): dual-send V6 launch notifications alongside V5 ([`b3123f9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b3123f9a30989cd327b3ce27152105ddd36b40dc))

* feat(notifications): add V6 per-audience-class launch dispatch ([`7cd2769`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7cd276967d231476a7a9d82b1ab79584291df7bc))

* feat(notifications): label sends by audience class and count skips ([`9b3b9ef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9b3b9efb0a789c3716bf6e909c8526fa23468aa1))

* feat(notifications): add V6 topic names and condition builder ([`6ba5814`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6ba58147ebcf0bcdf1ec79e49853389e7c456ae5))

* feat(notifications): add V6 agency and location group tables ([`b47e80b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b47e80bb2bd965abe4e483300e4ef6b20fa90531))

### Fix

* fix(notifications): split V6 onto its own send counter, dedupe broadcast dispatch, return skip reasons, and separate the location catch-all from the user-facing groups ([`1754940`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/175494094a7671930598f88d58379d80efd6378f))

* fix(notifications): cap V6 analytics labels, target announce per platform, bound the send timeout, skip unknown types ([`8c0eb5c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8c0eb5cfe60f3d7df58e06788d374c31b3ae5c94))

* fix(notifications): contain V6 dispatch failures so they cannot reach V5 control flow ([`b313d37`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b313d37bb9b87ed1f6b1f575b176892465364c80))

* fix(notifications): pin V6 conditions, cover skip reasons, ruff format ([`5892184`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/58921842ec17677f00106a0fd1102fdcc79aa5ba))

### Test

* test(notifications): pin the ID-to-group tables, counter separation, and V6 failure containment ([`f60d498`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f60d4988d3688447d09b50d1f21054dcb55649c8))

* test(notifications): make the location group-name assertion symmetric with the agency one ([`b61dfca`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b61dfca93df5064206b7678aef8725871ace938c))

### Unknown

* Merge pull request #327 from ItsCalebJones/feat/v6-topic-targeted-notifications

feat(notifications): V6 topic-targeted delivery — server dual-send ([`4789629`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/47896290e5d41957a19ee82f9b9c81ee9ffc7d35))

* Merge pull request #328 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`e3d7755`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e3d7755b3485551999a3be477e6bb5b837569b67))

* Sync ruff version to 0.16.3 in CI/CD and pre-commit config

Co-authored-by: ItsCalebJones &lt;4519230+ItsCalebJones@users.noreply.github.com&gt; ([`90ea3a5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/90ea3a5eaf72b93e65bed4ccb00c0ed82d7b48b2))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`11c60df`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/11c60df751127a1732ee475b2c9b1d2dafc0fb5a))

## v4.44.0 (2026-08-13)

### Chore

* chore(web): drop unused tz load and duplicate static load from base template ([`2dc660e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2dc660eb0f8a2a59220d7d121f75da381c8b6ced))

* chore(web): drop unused user_agents template load and import ([`00e4059`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/00e4059c1519263f239a7f35a45542ea4b8a662f))

### Documentation

* docs(plan): implementation plan for responsive templates and app funnel ([`84ba6a3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/84ba6a3fe6513a5c63158c2e6e0d2f111d8d573b))

* docs(spec): design for responsive template merge and iOS app funnel ([`5456775`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5456775cc0c6b8037ebbd3662b3ab58d47781e67))

### Feature

* feat(web): add click-to-play video facade partial ([`62ddbed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/62ddbed0b9504cd19da6f46968a281a7e2a156a3))

* feat(web): add iOS smart app banner ([`aef5114`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aef511469bf94705458c282e4011a155323f1c48))

* feat(web): serve apple-app-site-association for iOS universal links ([`18dc87c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/18dc87c49f749fc092cefd1e33146cb1cdcc8f7b))

### Fix

* fix(web): url-encode maps query and set referrer policy on pad embeds ([`ea82000`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ea82000b84922f4dea671ee4fb1c1e620b439ca9))

### Refactor

* refactor(web): merge mobile launch detail into one responsive template ([`ba7ca8e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ba7ca8eedabc9c25b01a1d67cb03dfedc4ecf484))

* refactor(web): merge mobile homepage into one responsive template ([`0c703bc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0c703bc5489862567f9541a5be24294d16d16854))

* refactor(web): use video facade in starship, event and app pages ([`4a28a5f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a28a5f178762a4334734cee815b3619f4a8ee3e))

### Style

* style(web): apply ruff format to web tests ([`ac2ea1d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ac2ea1dece62cdb29f98fbe802830aba1027bb02))

### Unknown

* Merge pull request #326 from ItsCalebJones/feat/responsive-templates-app-funnel

refactor(web): serve one responsive template per URL and add iOS app funnel ([`7711653`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7711653e16d1158a9ed27436eb12a0a18a94198a))

## v4.43.4 (2026-08-12)

### Fix

* fix(web): point canonicals at spacelaunchnow.app and de-duplicate page metadata ([`e3f30c1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e3f30c123b3f30d1712a9bc0e00987c83eb81149))

### Unknown

* Merge pull request #325 from ItsCalebJones/fix/seo-canonical-domain

fix(web): point canonicals at spacelaunchnow.app and de-duplicate page metadata ([`96abf29`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/96abf2922c000c9f8f12faeebe805fb64ab72d34))

## v4.43.3 (2026-08-12)

### Chore

* chore(lint): pin ruff 0.16.2 across CI, pre-commit and poetry ([`2bc8a69`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2bc8a691e6e1715d96da39a1a50bbeafd29406d5))

### Fix

* fix(settings): configure STORAGES so collectstatic uploads to Spaces ([`4fa9e18`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4fa9e1863379c3ef43e4cb42fbf9421197e89da7))

### Unknown

* Merge pull request #324 from ItsCalebJones/fix/storages-django5

fix(settings): configure STORAGES so collectstatic uploads to Spaces ([`978ea79`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/978ea79da45172e54923c05f404ceea696839795))

* Merge pull request #321 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`cc3b77e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cc3b77e5a8946bb388b3881ca8652b36fd2fb245))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`63001a7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/63001a7e8d3f60009f2b8d3ddad138f6985495d1))

* Merge pull request #323 from ItsCalebJones/chore/ruff-0-16-2

chore(lint): pin ruff 0.16.2 across CI, pre-commit and poetry ([`329d007`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/329d007ac6349098e3f178057b2451c4ba804ae6))

## v4.43.2 (2026-08-12)

### Documentation

* docs(web): move launch-time precision mapping server-side ([`5469d07`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5469d07f0cb02a038d2dcc05c75c6a3de988bb41))

* docs(web): spec consistent, labeled launch times ([`99e2548`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/99e254816f14a65b10b4d150b6aa2ef77d9a57e1))

### Fix

* fix(web): show launch times in local and UTC with explicit labels ([`4d57157`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4d57157a3dbfb68e69cfa405a9c6dfc9942ed5c2))

### Style

* style(web): apply ruff format to launch time tests ([`ea34df1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ea34df141e41b18e755c6a74548e70180f72cf59))

### Test

* test(web): use trailing-slash launch URL in mobile date test ([`3d700c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3d700c2a87d2c59acfcd8cf955c3f4f1afc65b8d))

### Unknown

* Merge pull request #322 from ItsCalebJones/feat/launch-time-display

fix(web): show launch times in local and UTC with explicit labels ([`ebc7602`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ebc7602d2ebd692f814578f9830d13f726765b47))

* Merge pull request #319 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`3589e2e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3589e2e7ef5a237dea5829db07061905a42848aa))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`d5c37f4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d5c37f48b344713a4c6f84c36a277fbeb8648097))

## v4.43.1 (2026-08-04)

### Documentation

* docs(observability): add remote diagnostics control runbook ([`05d7889`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/05d7889b1fbef27c4993ed9a1338afd0cad60967))

### Fix

* fix(autoscaler): adjust in-flight launch handling and time thresholds

- Updated time thresholds for in-flight launch queries to improve demand calculations.
- Added tests to ensure in-flight launches are correctly counted and stale launches do not affect scaling decisions.
- Adjusted minimum pod counts for multi-node scenarios based on recent traffic analysis. ([`3a2576d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3a2576d638b4272cf642f14d57d64023b21144f0))

### Test

* test(autoscaler): fix in-flight test boundary and no-op scaling mock

Both in-flight tests added in 3a2576d6 failed in CI, blocking the release
and image build on master. Production behaviour is unchanged.

test_recent_in_flight_launch_counts created its launch at exactly -1h while
check_autoscaler() computes its own `now` milliseconds later, so net__gte
excluded the launch by a hair and it failed on every run. Moved to -30min,
clearly inside the 1-hour in-flight bound.

test_stale_in_flight_launch_ignored mocked get_node_pool_min at 2, which
check_autoscaler copies into current_workers. With a baseline target of 1
that is a real 2-&gt;1 scale-down, so update_node_pools was correctly called
and assert_not_called failed. Mock now returns 1, matching the no-op the
test describes. ([`9bcfaab`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9bcfaaba263294307d23743fabffd8561cc86aa3))

### Unknown

* Merge pull request #320 from ItsCalebJones/fix/autoscaler-test-boundaries

fix(autoscaler): adjust in-flight launch handling and time thresholds ([`7799e23`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7799e2324446eccfd82467ace3177958807ebb8b))

* Merge pull request #318 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`4d6bb30`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4d6bb30ff4f3c0dfb29335bb8c773c537722f179))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`43e9b99`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/43e9b998934b911f235bc12af5805e28ac7305a7))

## v4.43.0 (2026-07-06)

### Feature

* feat(notifications): add Prometheus send/recipient counters and metrics endpoint ([`41ff9c8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/41ff9c81c75153c657a8b048a2d6866ef00249b3))

### Unknown

* Merge pull request #317 from ItsCalebJones/feat/notification-metrics

feat(notifications): add Prometheus send/recipient counters and metrics endpoint ([`a2abde5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a2abde5f79dbc7831cdc655edd2ca6ad17a7c11b))

* Merge pull request #316 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`35160c6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/35160c602ce66b717b6216469c631d69a2f44327))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`9ca539c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9ca539cd8d2d1a0606f936708181f0bdf5e2c313))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`2deb935`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2deb935a0b0b9149fb499b11e49241a50c4598c4))

## v4.42.0 (2026-07-03)

### Chore

* chore: remove deprecated Terraform configuration and scripts ([`f4eafa8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f4eafa8f59c54f4967c34b76d25b54a5177b9546))

* chore: update .gitignore to track the Terraform provider lock file ([`517299f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/517299f61c63c6d5e43148af5cf8d52b6acfaefd))

* chore: add Terraform configuration files for DigitalOcean and Cloudflare integration ([`642257f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/642257f7a9c67bb19d92fa751a4a7c825fcb798e))

### Feature

* feat(notifications): implement apns-collapse-id for V5 iOS notifications to enable notification collapse ([`95ed9f9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/95ed9f9fbc84dc61e45752322c492afa8e873f06))

### Unknown

* Merge pull request #315 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`8c23756`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8c237568377aa7c9b4a66ed186e37d59fcab296e))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`10b311c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/10b311c887d310329659128a4aa5ee17028b2ce9))

## v4.41.0 (2026-05-30)

### Feature

* feat: enhance ArticleNotificationAdmin with detailed fields and methods for article retrieval ([`65b83d7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/65b83d7436055fdc5150c1838d66ad9c2a290adb))

## v4.40.0 (2026-05-27)

### Chore

* chore: disable package upload and adjust build command in CI configuration ([`5fc4006`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5fc40064e1e31e46b562bb0aeb6bc42f2fafa74b))

### Feature

* feat: update Python version and dependencies in pyproject.toml

- Bump Python version requirement to &gt;=3.14.0,&lt;3.15.0
- Replace specific dependencies with django-launch-library as the source of truth
- Remove redundant dependencies and update server-only dependencies ([`aa38293`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aa3829307fba6a454ec016730608b2d8880b3f5f))

### Fix

* fix: update README to include API in project description ([`1850fc9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1850fc9309f4f7bfa0283137a9bb5a5f1d477137))

### Refactor

* refactor: simplify mock patching in CheckNewsItemTests and CheckCustomTests ([`3a2daa3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3a2daa31392e9946149a8e6eedb12492241fee41))

### Unknown

* Implement V5 Custom Notifications and Update Notification Delivery Matrix

- Added a new specification for V5 custom admin notifications, detailing the architecture, payload structure, and dispatch methods for both iOS and Android platforms.
- Updated the notification delivery matrix to reflect the current state of V5-only notifications, including server dispatch, KMP receipt, and display logic.
- Modified the `EventTracker` to send V5 notifications for news articles, while retaining the structure for potential future V3 re-enablement.
- Enhanced the `CustomNotificationMixin` to build and send V5 custom notifications, ensuring compatibility with the KMP app&#39;s deep-linking requirements.
- Updated the `LaunchEventTracker` to implement V5 dispatch for custom notifications, marking records as complete only after successful sends.
- Refactored the `NewsNotificationHandler` to support V5 notifications, including building the appropriate payload and sending to both Android and iOS topics.
- Added unit tests for V5 news and custom notification payload builders and dispatch methods, ensuring correct functionality and adherence to specifications.
- Updated health check configurations to align with the new django-health-check 4.x standards. ([`3c5378d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3c5378dcf6ca143279a3615ed0a1db55d2446f97))

* Merge pull request #314 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`a3674e5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a3674e55f63e62b0c7f63540895d25b515287ba0))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`20a7177`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/20a71770f6bd5447396bfd77a6798acdb470186e))

## v4.39.8 (2026-05-25)

### Fix

* fix(digitalocean_helper): adjust minimum pod count for single node scenario ([`06cb3eb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/06cb3ebc46c9f2236c540bfdecae84c305ea595f))

### Unknown

* Merge pull request #313 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`b50c975`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b50c9757b70e13cdc67e34553fbd7094bdf09f10))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`0e75203`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0e752030ab5ec98f579963850662e1758c9a39c3))

## v4.39.7 (2026-05-25)

### Documentation

* docs: add V5 news notifications design spec ([`2846095`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/284609546129a306ce0d66546cdca89c95fc8de2))

### Fix

* fix(digitalocean_helper): standardize spacing in max_pods_per_node function ([`5ef82c5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5ef82c58b72de86667ca119d6c909f8289afc635))

* fix(notification): disable V3 and V4 notification dispatch, retain methods for future re-enablement ([`c3db45b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c3db45b7637b5847af24c7a568c55c7b66395f50))

* fix(autoscaler): refine pod scaling logic and update tests for max pods calculation ([`1cdf231`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1cdf2315544cc4f6de202dc5c0be9eabbbc44b44))

* fix(netstamp_handler): reset notification flags for significant reschedules ([`c4f61a7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c4f61a7f95f7a2c988beb4e09371a3ae7eab64e8))

## v4.39.6 (2026-05-04)

### Chore

* chore(settings): format middleware insertion for better readability ([`0e7bbe4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0e7bbe404e7aa3e65c1e5877f69764ad8dc360c8))

### Fix

* fix(autoscaler): update minimum worker calculations and related test assertions ([`a75a4bc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a75a4bc9a6266e7d013fc2cd6754411b7f988108))

* fix(autoscaler): adjust expected worker count and scaling strategy for idle conditions ([`e2158ab`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e2158ab48638addb60ca4f188d08933416760f36))

### Unknown

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`f21d8a8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f21d8a8b5cbd9d1d27539bf3254c3f51d17dc00c))

* Merge pull request #312 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`fe38614`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fe38614c28a95e1426ef028717a618bad5046dc8))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`54a4b29`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/54a4b294ba6b45c01ac94447de4d029d5d4d2c06))

* Remove sln_api app and related models, admin, and router configurations ([`6205eb6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6205eb671372c39f0a752cc1d30fcf740fbc1c6f))

## v4.39.5 (2026-05-01)

### Fix

* fix(autoscaler): adjust minimum pod count for multi-node to improve scaling efficiency ([`4f432ea`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4f432ea082d0f9c2daae8ed6ab18dc5ee1f5fcdf))

## v4.39.4 (2026-04-29)

### Fix

* fix(settings): update CACHALOT_TIMEOUT to reduce cache staleness window ([`5a03528`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a035289bd6e6ca2e542b7333d51291833d34b24))

## v4.39.3 (2026-04-29)

### Fix

* fix(autoscaler): adjust minimum pod count for multi-node and set max pod count ceiling for KEDA ([`a708d8a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a708d8a190c1bca23940c57ca98d1b26203af5fe))

## v4.39.2 (2026-04-28)

### Fix

* fix(settings): update CACHALOT_TIMEOUT to improve cache efficiency and adjust MAX_POD_COUNT for KEDA maxReplicaCount

Co-authored-by: Copilot &lt;copilot@github.com&gt; ([`b69e4fa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b69e4fa77a49af278be7c3d429971c33ce8cabe0))

## v4.39.1 (2026-04-27)

### Fix

* fix(autoscaler): update minimum and maximum pod counts for DigitalOcean autoscaling ([`3a06749`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3a06749d4d79f42a02f80a565a6aa98c3ae74adf))

## v4.39.0 (2026-04-23)

### Feature

* feat(admin): add date range filters for launches and events ([`8d189c7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8d189c74c11cfa42d34a39514a2c631a0c38833f))

## v4.38.1 (2026-04-23)

### Fix

* fix(admin): add a blank line for improved readability in LaunchNetYearFilter ([`ba8e1e7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ba8e1e788550982a8e503eeb66fef460e2f3c2c4))

* fix(admin): replace date_hierarchy bar with year dropdown filter on launches ([`b7c0344`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b7c0344f448168e6bfa2f3c0dfeda40046f40dc7))

## v4.38.0 (2026-04-23)

### Feature

* feat(admin): add rich display methods to SLN LaunchAdmin

Port display improvements from LL admin to the SLN API admin:
- status_formatted: colored status badge keyed by status_id
- net_formatted: human-readable NET with net_precision_name tooltip
- has_vid/has_info/has_img: boolean indicators for JSONB URL lists and image_url
- has_patch: shows mission patch thumbnail from first JSONB entry
- program_formatted: program count with names tooltip from JSONB
- orbit_formatted: orbit abbrev with full name tooltip, red when missing
- orbit_abbrev filter added to list_filter
- list_per_page = 50 ([`82d9eda`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/82d9eda1620221e796aee41a98aa006863f46b8f))

### Fix

* fix: improve formatting in LaunchAdmin for status and orbit display ([`4a0d3b6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a0d3b6764bf1233c7e4fb319d61f7bff0e9c526))

## v4.37.1 (2026-04-23)

### Fix

* fix: add timezone detection endpoint to default URLs ([`a7e58be`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a7e58bec7635189bbae8ce858cdd0a0c861d0a27))

## v4.37.0 (2026-04-23)

### Feature

* feat: add health check endpoint to URL configuration ([`11f357e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/11f357e815297fb7ee6be6429b488e26619e1ecb))

### Fix

* fix: format and lint ([`65b942e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/65b942e72d697bafc7dd1a65a0f23210e89440fe))

## v4.36.1 (2026-04-22)

### Fix

* fix: bump to rebuild image ([`e2838e5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e2838e5bebf229dde6985bf1ecac4d31f257912e))

## v4.36.0 (2026-04-22)

### Feature

* feat(admin): add IS_ADMIN_ONLY mode with dynamic sln_api DB routing ([`e55142a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e55142a92c692a8441f0a8d6ad9a723bf475eda2))

## v4.35.1 (2026-04-20)

### Fix

* fix: update API schema view for version 2.4.0 ([`41503fa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/41503fa9a90c9e4bbe20fecbfc381367d913d655))

* fix: update MAX_PODS_PER_NODE value for accurate resource allocation ([`632e9f3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/632e9f315bbff5f9fe328508fd899d6c6944d82b))

## v4.35.0 (2026-04-15)

### Feature

* feat: add PinnedContent model and Firebase sync functionality ([`e0ef02f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e0ef02f697aa6a92676946959e2b0a2995f4c365))

### Fix

* fix: update model imports and improve migration structure for PinnedContent and EventNotificationProxy ([`a65d3ad`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a65d3ad642b435435957324b3ca3f2e37bb335cd))

## v4.34.5 (2026-04-15)

### Fix

* fix: add access log configuration to gunicorn command in docker-compose ([`defc4e0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/defc4e09e96fa6fcf3de2be711033760b8417f76))

## v4.34.4 (2026-04-15)

### Fix

* fix: change DEBUG_LOGGING to boolean and add logging configuration for boto3 and botocore ([`5b7b824`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5b7b824307eb8ba5ec5e92e34e7d019fbde9915c))

## v4.34.3 (2026-04-15)

### Fix

* fix: adjust MAX_PODS_PER_NODE to reflect actual memory usage and update import formatting ([`074e3a1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/074e3a104f6aee502b49ffd649327ef898cbc2a1))

* fix: update max pod count logic for DigitalOcean autoscaling ([`0d07a8b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0d07a8b2af699879efe2a205eabc15b04d136cbf))

## v4.34.2 (2026-04-14)

### Fix

* fix: update minimum and maximum pod counts for DigitalOcean autoscaling ([`2633980`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2633980ea0d5023a2ca8da66de1185c31617ed6c))

## v4.34.1 (2026-04-14)

### Fix

* fix: remove unused AWS S3 settings from configuration ([`20065a5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/20065a5d0c85379c9c0f163b24fe4df20a275793))

## v4.34.0 (2026-04-13)

### Feature

* feat: update dependencies ([`1f2797f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1f2797f6105d2241dd85450a709ab97256feb8a3))

### Unknown

* Merge pull request #310 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`f22a23d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f22a23d0b9bce19c8b6af41ee8ef76fa47161693))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`4110b6c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4110b6c303f093b6ac5910a3ae4c62806a076f3c))

## v4.33.0 (2026-04-10)

### Feature

* feat: Implement V5 event notification handling for Android and iOS ([`9433e44`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9433e440fa0bb0b0b406e3d4f7b55bb83fc024da))

## v4.32.2 (2026-04-03)

### Fix

* fix: Add DISABLE_SERVER_SIDE_CURSORS for PgBouncer compatibility

PgBouncer in transaction pooling mode requires this setting to prevent
&#39;cursor does not exist&#39; errors when connections are returned to pool.

Refs: psycopg.errors.InvalidCursorName with transaction pooling ([`29a7997`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/29a79970225e9eb5857aafe5d4af0d9d64ea7a28))

### Unknown

* Merge pull request #309 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`ed1dfe5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ed1dfe532c1ffcc6cd3b8e747ff32babfdd5f5c5))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`6e61d3a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6e61d3ac21c7470704bae59bb04c99903e328404))

* Merge pull request #308 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`2755207`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2755207b724339d8df0f85cbdbb51e8075fd0b1b))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`2109662`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/21096627c5e5672db4b51ffef6eb5add468aa6f6))

## v4.32.1 (2026-03-12)

### Fix

* fix: update Privacy Policy and Terms of Service for Space Launch Now ([`d2cc15a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d2cc15adb60d47242de14fca77137a97ecdb596e))

## v4.32.0 (2026-03-03)

### Feature

* feat(ads): update AdsView to return multiple ad lines ([`1df7d68`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1df7d68f496e09358269b3009227f8974c9b3e99))

### Fix

* fix: update dependencies in pyproject.toml ([`ceb63e3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ceb63e30a3ff871db48863fd26adaf73967e62e7))

* fix: update Ruff version to 0.12.12 in CI workflows ([`cbdd135`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cbdd135e5b68094b2aff066eb9ff7be984b09773))

### Unknown

* Merge pull request #307 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`f43fde0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f43fde09d904d3d822bc2199845b7161aa859b2d))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`480f371`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/480f371e26768495a5149852f0f4982f6cbb1ec3))

* Merge pull request #306 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`e2b2f56`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e2b2f56aefba949b468dd4b2623eaa398b13f590))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`ee29d35`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ee29d353069cb04e1083c2a65cde4ae8144cd8a6))

## v4.31.0 (2026-01-26)

### Feature

* feat(notifs): add notification mixins and handlers for v3, v4, and v5 FCM notifications ([`8359413`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8359413f159a3319b9a2224e3e82e9eaf6c7d924))

### Unknown

* Merge pull request #305 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`e81c28e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e81c28e6337f9c50a8a33e27724a17ea293081dc))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`e07f033`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e07f033aeb13b5aa170ddf32541949cbe9889906))

* Merge pull request #303 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`a212bbc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a212bbc64884cd9e62033ed49d70ee71e4f72c05))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`0d480c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0d480c2125a8a721b39d6971a68b83e955834249))

* Merge pull request #302 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`ccf4391`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ccf4391629691351e3e5adc826892cc6424d2c63))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`0ed29e1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0ed29e1968fb8216da9b0ed8ad44081991ef0025))

## v4.30.2 (2025-12-22)

### Fix

* fix: add apns for background iOS notifications ([`e62eb47`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e62eb470957ca683c8fcd8812c6572f75d166865))

* fix: update django-launch-library version to 21.57.0 in dependencies ([`ccd3cf7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ccd3cf7ac06349047ec06926a74e632880d6e5d3))

### Unknown

* Merge pull request #301 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`cd718ca`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cd718cadc0a1fee0b2201e0c2904e3233d16ba7b))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`bba1043`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bba1043080848c89427cf0f95199216e4e4af878))

## v4.30.1 (2025-12-10)

### Fix

* fix: update Python base image to 3.12.12-alpine in Dockerfile ([`ac78c09`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ac78c0978035eaadc1b3278d14f271bdc45bb326))

## v4.30.0 (2025-12-10)

### Feature

* feat: enhance launch processing in autoscaler with additional provider tracking ([`7183e5c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7183e5cf4d9d32118c10e95f0f600cb69a0898f8))

### Fix

* fix: tests for autoscaler ([`74a1da5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/74a1da502baa134e63f4ba2af3a022ae493967c8))

### Unknown

* Merge pull request #298 from ItsCalebJones/update_autoscaler

feat: enhance launch processing in autoscaler with additional provider tracking ([`1ae30db`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1ae30db2648b96ee5e40f53347e5e7aa4506d261))

* Merge pull request #296 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`ef0cd45`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ef0cd45f5fe2c259cd67e33c18ea95e0e6eb4e99))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`3b3936f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3b3936f4b398c9b3d7c5b47029e1752d510bdf40))

## v4.29.0 (2025-12-09)

### Feature

* feat: improve notification handling structure and organization ([`90cab0a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/90cab0a3d05a05575bfe3bd6df3ac6abf613f0f1))

## v4.28.1 (2025-12-04)

### Fix

* fix: update dependencies in pyproject.toml and poetry.lock ([`9f22d6f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9f22d6f59571db66eaa5953e60c0af4698bc6815))

## v4.28.0 (2025-12-03)

### Feature

* feat: just a commit to bump and create a new release with new LL ([`00fd919`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/00fd919f5d5229dcd4821fdc71c107bcf884098b))

## v4.27.0 (2025-12-03)

### Feature

* feat: update tsd dependencies in pyproject.toml ([`20eecfe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/20eecfe32d636eaf239f6fbb4878d5e027c12ca2))

### Unknown

* Merge pull request #295 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`2b06951`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2b069513184feba3c3e8cc665a21f2ce0309fea2))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`6dea6ae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6dea6ae02b8018d5e4e4c87d895554a9e479e01b))

* Merge pull request #294 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`8e64097`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8e64097aefb68638bfb98c2064dc4ec305507485))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`03431de`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/03431de764e421d84f4df17d899826b3479dd33c))

## v4.26.0 (2025-11-14)

### Unknown

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`0c898f0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0c898f0cab20527236068633972c7f5036bc5f5a))

## v4.25.0 (2025-11-05)

### Feature

* feat: improve notification handling structure ([`783f39d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/783f39d3c41a047467bf0e5f186b85333f6a5dc1))

* feat: send data message only ([`6e16792`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6e167928caf097f27ebbbb94b10f9b3e5826439b))

* feat: dns for .me domain ([`46ee808`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/46ee8085d7ae3aba518576d6da13178ec679394e))

## v4.24.0 (2025-10-29)

### Feature

* feat: update SLN URL and enhance LaunchFeed description with additional details ([`8e225f1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8e225f16fc7b7ca56ef9c5921974b3021abebec0))

## v4.23.0 (2025-10-24)

### Feature

* feat: add contact information section to About Us page ([`4943a8d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4943a8d9e514672c133929c56d94a84f8bf438dc))

### Unknown

* Merge pull request #293 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`bad1c1a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bad1c1a87ad2b4356b5fc6ec7cc6118fbc1b18fc))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`0a18831`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a188311c3de085808bcd160c9f4fa1b720f80d0))

## v4.22.0 (2025-10-17)

### Feature

* feat: update notification handling and throttle logic for improved user experience ([`f891dac`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f891dac419865b77d7b6f7e63f5454b31c7b181a))

## v4.21.0 (2025-10-13)

### Feature

* feat: enhance notification handling with v4 support for kmp ([`c80692b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c80692b133388a8d63c37a8bc1252cec07936ea0))

## v4.20.5 (2025-09-26)

### Fix

* fix: notification handling with message title and body for v3.5 ([`ba04312`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ba0431267004e55b2990b5bfe51cbabf9e1e1949))

### Unknown

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`0727172`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/072717250c9d9748c8494c73bd62b226f6b6ed44))

* Merge pull request #292 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`73c4637`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/73c463728e2a9a50f8f8c7a8b94e6898d1c639a8))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`a512152`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a512152ab1769777f65f224b915599b2cfb1e314))

* Merge pull request #291 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`68ab29f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/68ab29fbff12f33f14524a6b9108d22e65286ab9))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`1de6517`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1de651759e4a181704e1c7a7831a18d4db56d054))

* Merge pull request #290 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`3b13c79`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3b13c795008e61e3c133ec49add3e5a0db993424))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`a6e236c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a6e236c911d285ab5a4857503a544d05ef8c65d0))

* Merge pull request #289 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`72c765c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/72c765c3e38a8ee15aa6cd357a819edf303a9ac0))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`7287251`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7287251699453b1480905dedaa0a35e4b2851c68))

* Merge pull request #288 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`c7c6fa4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c7c6fa42cfbf03fcc3c4cf1e1d5f4fe7c514662a))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`b94135f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b94135f3fafae47ded7463b2f9259b449bdafcae))

* Merge pull request #287 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`916f8c0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/916f8c07e2bd505d2e377e946f15da99f6a6a23f))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`a3bce6b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a3bce6b3a8848a661cac73a6a668995ea00734dc))

* Merge pull request #285 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`32b2666`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/32b26668fa3fcc16668019f49efcc6218bfae2f5))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`7d465cd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7d465cd14d4643784b7559475da5b61f2a8abcf4))

* Merge pull request #283 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`a1ad574`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a1ad574b46ae56ab82a29faa487e3752320b2faf))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`4e8a4c1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4e8a4c1b70fdad98494632e5a7e132f8a72e7d88))

* Merge pull request #282 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`e1ef368`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e1ef368af5faa047010f6462dbfe68d5379ff074))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`b4d5fff`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b4d5fff2bd4a8293908a5033afc3f6f48af8e468))

* Merge pull request #281 from ItsCalebJones/automated/dependency-updates

🔄 Weekly Dependency Updates ([`d490196`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d490196e78f09ad3c85801a31e3251c6639ece80))

* 🔄 Update Python dependencies

Automated dependency update via scheduled workflow. ([`6fca568`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6fca568c719b4d69bde92a3a2e1c2340b1f259fe))

## v4.20.4 (2025-08-19)

### Ci

* ci: update dependency update script ([`4a884e7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a884e759097563037db7b0c385e8b961af3f542))

* ci: add script to parse package updates and manage dependencies ([`6b30213`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6b30213e849f6236175c6d5461892d14b94505b3))

### Fix

* fix: document pods per node and adjust minimum pod count ([`ba11363`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ba11363c22aa993d56428bfa73c59ba4733c5ce2))

### Test

* test: add unit tests for DigitalOceanHelper functionality ([`76100d9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/76100d947a21d570a6e46d25cd52d35d4f027403))

## v4.20.3 (2025-08-18)

### Fix

* fix: adjust autoscaler ([`a2e68e5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a2e68e56671a531fccf56a5bd4598a8b49e408fd))

### Test

* test: fix unit tests for autoscaler functionality ([`eac7280`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/eac7280b53d95637ec2ca39cce34ba9b4b8af17e))

## v4.20.2 (2025-08-18)

### Chore

* chore: update dependencies workflow for improved efficiency ([`e1eeeef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e1eeeef4b849417cd8623e3ee25e4d5092aecb50))

### Fix

* fix: try notification fix ([`79d4760`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/79d4760afaeb30dd983960015366cada83bb2544))

## v4.20.1 (2025-08-14)

### Fix

* fix: update notification v3 to not send data ([`ce86ab8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ce86ab8adf8c390bab867b6033152ed269ccf91a))

### Unknown

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`3226de9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3226de93a197ed49e28cfcbf5aadc5cbed6969c6))

## v4.20.0 (2025-08-12)

### Chore

* chore: enhance package summary generation in dependency update workflow ([`dc8bed2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dc8bed2f695f227a6dcea5cab665188463fbb521))

* chore: improve depedency update summary ([`770e3f8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/770e3f81a09003b41692c4f1ce7984dc56b43e9e))

* chore: update GitHub Actions workflow for dependency management ([`f5a74a6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f5a74a6b0266bb9ea108454f2960ef2d69f5872f))

* chore: update GitHub Actions workflow for dependency management ([`394c753`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/394c753bbd08828755d7d61a11d2198b59e78a48))

### Feature

* feat: enhance dependency update workflow with detailed package summary and cleanup ([`385da54`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/385da54cb47d4ebcc36c4f0af71b62991bd4c0bb))

## v4.19.1 (2025-08-11)

### Fix

* fix: n+1 query with events ([`2375baa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2375baa9499d8957347777e05be94c708039e599))

## v4.19.0 (2025-08-11)

### Feature

* feat: handles families for launch vehicle ([`7b98c26`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7b98c2603ff631c69c578c6913babf5d8362063b))

### Fix

* fix: enhance launch vehicle detail view with error handling and optimized queries ([`a0f745e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a0f745ec7c533f5295aee1ec35269c1a51da931d))

* fix: clean up views.py for improved organization and readability ([`de8e1a2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/de8e1a246ef28038ee69b523a0689000006851ab))

### Unknown

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`4c4dbc0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4c4dbc011d2ad1f2e4ba6e33385ff457879e773e))

## v4.18.0 (2025-08-10)

### Chore

* chore: update CI/CD pipeline for improved organization and clarity ([`a20d87c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a20d87cee67f8411ca4f826c86ae2e0ea4df7047))

* chore: clean up workflow files for better organization and readability ([`590b6c4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/590b6c4fa32fe4ee7409020fee917a8fadf633aa))

* chore: update PR checks workflow for improved efficiency and clarity ([`6e66241`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6e66241aa2fbafdba78edaecd5228b2de5a0e01c))

* chore: update workflows and Dockerfile for improved dependency management ([`914a17e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/914a17eac00f50e39512b24275fad6b59c0cc4e4))

### Feature

* feat: move to using docker secrets and cleanup actions ([`504639b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/504639b959585aa7716e05cd353d9e7dfafb5d96))

* feat(ci): add safety package for dependency vulnerability scanning ([`b26ceff`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b26ceff3696d127fe7fdbf4d841de58bf758ee5c))

### Fix

* fix(docker): fix docker build secrets issue ([`1c3c891`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1c3c891de73ba7f097855f878870a9403ce2dd17))

### Unknown

* Merge pull request #276 from ItsCalebJones/bump_ll_version

feat(ci): add safety package for dependency vulnerability scanning ([`1b6fc77`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1b6fc77812fd34b909e0a9ed19aa053784b5147e))

## v4.17.0 (2025-08-09)

### Feature

* feat: add copilot instructions ([`126370f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/126370ff58918d933328af1fd9addd699cdb9963))

* feat(ll): Update dependencies in pyproject.toml

- Bump boto3 and botocore to version 1.39.12
- Upgrade Django to version 4.2.23
- Update pilkit to version 3.0 and Pillow to version 11.3.0
- Upgrade sorl-thumbnail to version 12.11.0
- Update python-semantic-release to version 10.2.0
- Bump django-launch-library to version 21.39.0
- Upgrade ruff to version 0.12.8
- Ensure compatibility with Python 3.12.x ([`3d61eb3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3d61eb3ea4e9f36564ecb515b6ad7d1f79e98991))

### Fix

* fix: update API endpoints to version 2.4.0 with authentication ([`9e955c4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9e955c47e7ffd82abe503c1df6b9e6d6209f54d8))

### Unknown

* Merge pull request #275 from ItsCalebJones/bump_ll_version

Bump ll version ([`85aed8e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/85aed8ebf20f4934dd8e0cc3a9343d647086a621))

## v4.16.0 (2025-08-05)

### Feature

* feat: enhance logging for KEDA ScaledObject updates with detailed configuration information ([`efacd9e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/efacd9e89f32817bce834a230afc48cd1bc469e4))

## v4.15.0 (2025-08-05)

### Feature

* feat: enhance logging and error handling in DigitalOceanHelper and autoscaler ([`fa4c5da`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fa4c5da361149285f582f05b9261c192e06d0a38))

### Fix

* fix: update autoscaler to use current_workers for scaling logic and improve logging ([`5a0676f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a0676fc4049d92c99ef427a18dde3ee834d3242))

## v4.14.0 (2025-08-05)

### Feature

* feat: add method to update KEDA ScaledObject min/max replicas based on expected worker count ([`ad569d7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ad569d790d52747a1ef79f88aabf079205aacf0d))

## v4.13.0 (2025-08-04)

### Chore

* chore: update URL configuration for improved organization ([`496c5fc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/496c5fcb4f569d961116cb976c86e454b011119e))

### Feature

* feat: update SPECTACULAR_SETTINGS for Space Launch Now ([`532b63c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/532b63c7add89ff4e36d46df3598c547554b0072))

## v4.12.0 (2025-07-24)

### Feature

* feat: add v2.3.1 API endpoint and adjust node pool configuration for production ([`8e0fcdc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8e0fcdccb19aa9530a60d511013da73f4e5a9815))

## v4.11.4 (2025-07-24)

### Fix

* fix: handle additional response status code for node pool update ([`2b8756c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2b8756c9725b08fcced417f55d38e10e2dae34d3))

## v4.11.3 (2025-07-22)

### Unknown

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`1d25999`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1d25999ebcca8a91efde81ae151051ab71ab7254))

## v4.11.2 (2025-07-22)

### Fix

* fix: remove debug print statement from launch_by_slug function ([`a5e152f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a5e152f548d2dd577a2906c00b0ac6c29320be6b))

* fix: add json logging ([`8aa1f47`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8aa1f47c0a276090fb45b75504cf4c6e1fee9fc9))

## v4.11.1 (2025-07-22)

### Fix

* fix: update project settings for improved configuration management ([`aa32a14`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aa32a140f9f9474546cc69c338a77845c5a876eb))

## v4.11.0 (2025-07-22)

### Feature

* feat: update Redis cache configuration for improved performance ([`a510340`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a51034086d11ae600e2e3e3686fe763138ef247b))

### Unknown

* Add safety package for dependency vulnerability checks ([`5660cce`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5660cce2caed3d9edbf60bedbda0266f9a141b9b))

## v4.10.0 (2025-07-22)

### Feature

* feat: add redis as supported cache ([`b206030`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b206030f6787ad604522e9d218896be04d34f357))

### Unknown

* Merge pull request #274 from ItsCalebJones/add_redis

feat: add redis as supported cache ([`a344421`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a34442123f43fae555a03cc4f5e89f3521f2184c))

## v4.9.0 (2025-07-22)

### Feature

* feat: add chatbot page and update URL routing ([`f21f6e2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f21f6e2adec354c2acc618fe2c54dd8dc4748de7))

### Unknown

* Merge pull request #273 from ItsCalebJones/add_bot

feat: add chatbot page and update URL routing ([`a652fee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a652feee337ba6f7af09847cfc52de6445763c59))

## v4.8.0 (2025-07-21)

### Chore

* chore: update promote workflow for improved deployment process ([`24b1aa8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/24b1aa8d0b5466c24e9e18d45d5858f33ddc4875))

* chore: update promote workflow for improved deployment process ([`4fa4ebd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4fa4ebda2078d9a60714a3357c7adad1906ae540))

### Feature

* feat: add node pools to cluster and remove helm chart ([`503c430`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/503c4305a82230ded5f61dfa1d8f94950ad209fe))

### Unknown

* Merge pull request #272 from ItsCalebJones/update_terraform

feat: add node pools to cluster and remove helm chart ([`0432d32`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0432d325f6cb7b4c780eca407d4588c8b35e4ba1))

* Remove redundant action ([`e613cd7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e613cd7c85f1563f2bcf13a17aeef41b10e7d862))

* 🚀 Promote master-1f9ee75 to production as v2025.07.14 ([`87975d8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/87975d88218925276a0ed7684227afc0279c33d4))

* Merge branches &#39;master&#39; and &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`1f9ee75`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1f9ee7550c48bf849a3fd8129230ae800e966371))

## v4.7.0 (2025-07-12)

### Feature

* feat: add production deployment workflow with input validation and notifications ([`efdb60e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/efdb60eb0bcdabca9fe5cb48b4db5e13bc312c9b))

### Refactor

* refactor: update .dockerignore for improved file exclusions and remove unused dependencies from pyproject.toml ([`2f52076`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2f5207658e48bde4f76760cffa69f0d6b6562279))

## v4.6.9 (2025-07-11)

### Fix

* fix: update CI/CD pipeline configuration for improved deployment process ([`05e4b1f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/05e4b1f95c47bfb2ce8fca76a9e5c960ad9eded6))

## v4.6.8 (2025-07-11)

### Fix

* fix: update CI/CD pipeline configuration for improved deployment process ([`19fced2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/19fced2054a80cd27d5f3bd53c210b3fb69254a0))

## v4.6.7 (2025-07-09)

### Fix

* fix: update GitOps repository checkout and deployment steps for staging and production ([`2b59b62`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2b59b6200459a2c662adecb469f79ca5751e9849))

### Unknown

* 📦 Update app version to v4.6.6.9 [skip ci] ([`c64d5dc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c64d5dc0d5badd998aa816001cab0a9e1a4150d7))

## v4.6.6 (2025-07-04)

### Fix

* fix: update CI workflow configuration ([`c6f859b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c6f859b19ebdd9303ccbcad2bdbd42b2e2186a6f))

## v4.6.5 (2025-07-04)

### Chore

* chore: update CI workflow configuration ([`a70c893`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a70c893895ecdac05151993a2d55915ff308f4da))

### Fix

* fix: update CI workflow configuration ([`4f2d7c1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4f2d7c102fb32e363b3b284e5b5a071e7fbcd37e))

### Unknown

* 📦 Update app version to v4.6.4.7 [skip ci] ([`0436dac`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0436daca8da512f473a5ddc45d39ce443436042d))

## v4.6.4 (2025-07-04)

### Fix

* fix: update CI workflow configuration ([`6ed91cb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6ed91cbe70e09c701080f0128e60b682ca81af35))

### Unknown

* 📦 Update app version to v4.6.3.5 [skip ci] ([`e42908a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e42908a4fab423bab8d8ed77d0dc3897b281e010))

## v4.6.3 (2025-07-04)

### Unknown

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`b6e0a9f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b6e0a9f62742c825ff42d042fe48058dc5bf996a))

## v4.6.2 (2025-07-04)

### Fix

* fix: ci process ([`dd752f3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dd752f3d8f2b7f2ddd9a8226939f6d17f3f2db42))

* fix: replace secrets.GITHUB_TOKEN with github.token in CI workflow ([`0c8e681`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0c8e68115b8a912a74d7530eb22c99a2ad77bd3d))

## v4.6.1 (2025-07-04)

### Fix

* fix: update version extraction to use [tool.poetry] section in pyproject.toml ([`7d2adf4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7d2adf4188cea388c4bd48f8da3686adf29bb573))

## v4.6.0 (2025-07-03)

### Feature

* feat: implement fast linting and Docker image build in CI workflows ([`c2e1d41`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c2e1d4175af78b22fba34b17d8663fb6d9e25ab4))

* feat: enhance Dockerfile with detailed debugging for TSD repository access ([`8a40057`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8a40057eae1a68c509697fb2c32cbc495cd5d4d7))

* feat: troubleshoot CI issues ([`9fa58e2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9fa58e2823ca84e61be14fc1ab1b284adca64f28))

* feat: Add configuration for Poetry private repository access in CI workflows and documentation ([`af1d96a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/af1d96addaacd915e2f11210c297cd81ac0fb828))

* feat: Add pr tests ([`1221d3d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1221d3d0bcd114684c21903c56e9982d7a5357dc))

* feat: Implement Grafana secret management and configuration updates ([`c3ec2ca`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c3ec2ca68931bec96ddaf23c2cf61be3a3837b73))

* feat: Complete GitOps infrastructure implementation

- Add comprehensive ArgoCD setup with Helm deployment
- Implement Terraform IaC for DigitalOcean infrastructure
- Add Ansible playbooks for K8s cluster management
- Create GitOps manifests for staging/production environments
- Add Helm charts for SpaceLaunchNow application
- Implement secrets management with Vault/External Secrets
- Add monitoring stack integration

This replaces manual Helm deployments with automated GitOps workflow. ([`613a0c4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/613a0c40099845661cc523d16d542b5ddbd86151))

### Fix

* fix: support both main and master ([`d081258`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d081258897d0827c34d91aa23dc2dbc5896ae6f7))

* fix: test TSD repository connectivity ([`6d52d54`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6d52d54e5b1bb6c2a0538ba46e49f39a419c147b))

* fix: issue with poetry lock file ([`78ecee6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/78ecee6d82ca7b022803634995e621829b0ed448))

### Refactor

* refactor: change test execution ([`bbc9a16`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bbc9a16945a4fc0f79dce727d281d243925e471d))

* refactor: fix docker compose ([`31d76ab`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/31d76ab16d7092916fd1d39f6990f149d270a050))

* refactor: simplify Dockerfile back ([`168b8c4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/168b8c409c73d764c4023d2fb6e66b748ec30870))

### Unknown

* Merge pull request #271 from ItsCalebJones/feature/gitops-infrastructure

fix: support both main and master ([`c45ca01`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c45ca01cbe94d68640d781912c6c6b324c840b39))

* Merge pull request #270 from ItsCalebJones/feature/gitops-infrastructure

feat: Complete GitOps infrastructure implementation ([`9a77c4a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9a77c4a9f995b1b75e7ca9d0bd455e0d4137106f))

## v4.5.5 (2025-05-25)

### Fix

* fix: change notification handling, update ruff ([`b27c1c8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b27c1c89df04d05674fac4df31e29806bc1efd71))

### Refactor

* refactor: use f-strings for string formatting in multiple files ([`2907634`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2907634b3ec514d16091abfc721dadf0a633a1c0))

### Unknown

* Merge pull request #269 from ItsCalebJones/revert_to_old_method

fix: change notification handling, update ruff ([`eba4bbf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/eba4bbf56ef0d3bf08cc32857317c8296a42b9ca))

## v4.5.4 (2025-05-15)

### Ci

* ci: upgrade to actions/upload-artifact@v4.6.2

actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02 ([`d52922f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d52922f5076ba8a1ed5eef04f87cd38402230eac))

### Fix

* fix: add meridiem indicator to the 12-hour time format

Or we need to replace &#34;h&#34; with &#34;H&#34; to use 24-hour time format. ([`6a2d11d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6a2d11d45a1a23f4fa95a0f49f512536e7b85c6c))

### Unknown

* Merge pull request #267 from pzhlkj6612/master

fix: add meridiem indicator to the 12-hour time format ([`985b935`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/985b93553094b1b97854849605076068a7be78c5))

## v4.5.3 (2025-05-01)

### Fix

* fix(ci): fixed issue with upload artifcat ([`1a57476`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1a57476b4079c39ebe6327b7fdb29803e5fe6e81))

* fix: Update Python version constraint and dependencies in pyproject.toml

- Changed Python version constraint from &#34;&gt;=3.12.0,&lt;4.0&#34; to &#34;&gt;=3.12.0,&lt;3.13.0&#34;
- Updated goose3 dependency from &#34;==3.1.11&#34; to &#34;^3.1.19&#34;
- Upgraded python-semantic-release from &#34;7.34.6&#34; to &#34;9.15.2&#34;
- Updated django-launch-library from &#34;^21.0.0&#34; to &#34;^21.31.0&#34; ([`88182bc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/88182bcfe26911b54eda5916b862aac64ba03c61))

### Unknown

* Merge pull request #268 from ItsCalebJones/update_deps

fix: Update Python version constraint and dependencies in pyproject.toml ([`17f56c1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/17f56c1955e44fda7fb5a2071c5ecd179586acf5))

## v4.5.2 (2024-11-12)

### Fix

* fix(notification): fix notification handling ([`49a936b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/49a936bdcbe8c0ecc79bb80363dfa08993f66724))

## v4.5.1 (2024-09-28)

### Chore

* chore(vscode): add vscode configs to git ([`91bbdae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/91bbdaec822587a4cdcaf84b3b31c5419c4e5756))

### Fix

* fix(notifs): pass webcast as string ([`ff547b2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ff547b2e4b573f5da422560c96d68623fa8dfb2a))

### Refactor

* refactor(notification): optimize webcast check in send_v3_notification ([`d3ea5a9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d3ea5a9baede43797893b2f0902f42bdc498b638))

## v4.5.0 (2024-09-22)

### Chore

* chore: update django-launch-library version to 21.2.1 ([`36bd70f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/36bd70fa20757feb5efccb3c7e7db32e0956319a))

### Unknown

* Merge pull request #266 from ItsCalebJones/notification_testing

feat(bot): update notification service ([`987461f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/987461f4020c52bda434aa6e61ffe1589ac04701))

* Merge branch &#39;master&#39; into notification_testing ([`8d1b7ab`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8d1b7abf02fb296fb493288bce10061330cfbba1))

## v4.4.10 (2024-09-19)

### Feature

* feat(bot): update notification service

- add google oauth for notification debugging
- add new command for debugging
- refactor notification handler to post to discord ([`33f24ef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/33f24eff6d74f60335e9ce46b15a82705a652204))

### Fix

* fix: update django-launch-library version to 21.0.0 launch cost ([`b517464`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b5174642bf83cbb9d6fa87f0d0a18bdb45a14546))

### Unknown

* Merge pull request #265 from ItsCalebJones/bump_ll_21

fix: update django-launch-library version to 21.0.0 launch cost ([`0bd4883`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0bd488361c528fea5f0cbce09f82331d4ce0b52c))

## v4.4.9 (2024-09-19)

### Chore

* chore(ll): bump lib version ([`329927c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/329927cc5503a1937fc82569f38031118b0393e0))

* chore: update python-semantic-release to v9.8.6 ([`432a1c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/432a1c2e5ad1590bc8e00104922d8e98db318e7e))

### Fix

* fix: update django-launch-library version to 20.10.0 to change launch_cost ([`d3b2d64`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d3b2d6495b57271f5739148f699bbe2867e7aeef))

### Refactor

* refactor(fcm): refactor FCM settings and notification handlers ([`a0505a5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a0505a5222d37b3741aea96434ab743180ae37a5))

### Unknown

* Merge pull request #264 from ItsCalebJones/fix_notifications

refactor(fcm): refactor FCM settings and notification handlers ([`68ca62f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/68ca62f0d3114eed072e85fafa1dcdb898bec818))

* Merge pull request #263 from ItsCalebJones/bump_ll

chore(ll): bump lib version ([`fc6646e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fc6646ee0987cf72743cfcaa6bbeda2348a6b541))

* Merge pull request #262 from ItsCalebJones:fix_semantic_versioning

chore: update python-semantic-release to v9.8.6 ([`0a628c3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a628c3d08568c841a8b288353358ab36edd09cb))

## v4.4.8 (2024-08-12)

### Chore

* chore: refactor next_launch view to improve performance and remove unnecessary code ([`dda7e2b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dda7e2b8a3049ad9b5552ea80d4a51b91799aebd))

* chore: update dependencies in pyproject.toml ([`181f30e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/181f30ee8b1e3f411e3d6abe80a56461e4754858))

* chore: disable silky for staging environment ([`8eefc4f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8eefc4ffd714f0014eee4a25b4ada58da93ac628))

* chore: Update storage bucket name in values-staging.yaml and reliably get package info ([`ff8b10a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ff8b10adaeed95f74a272dc40d808c0ece076e11))

* chore: remove sorl.thumbnail from installed apps and templates ([`d0e0a93`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d0e0a9359032d69d95938e1b3d619d933043edb1))

### Fix

* fix: performance improvments main page ([`c3e337b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c3e337b1085467e4d9df9696f36c9fbb13b27578))

### Unknown

* Merge pull request #261 from ItsCalebJones/fix_master_improvements

chore: refactor next_launch view to improve performance and remove un… ([`100d0b5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/100d0b59a45a31d700895ef6a71894315981927f))

* Merge pull request #260 from ItsCalebJones/remove_sorl_thumbnail

chore: remove sorl.thumbnail from installed apps and templates ([`02dd6d1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/02dd6d13db6ab9c56ae48c02b8e59e5765e34166))

* Merge branch &#39;master&#39; into remove_sorl_thumbnail ([`d2f5ce4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d2f5ce41c2f9ca6e76c1d68b1cebef8cc8ea6b3c))

* Merge pull request #259 from ItsCalebJones/fix_package_name_and_version

chore: disable silky for staging environment ([`1691e57`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1691e570e11e57607d4337bed9d2b2174275e5d2))

* Merge pull request #257 from ItsCalebJones/fix_package_name_and_version

chore: Update storage bucket name in values-staging.yaml and reliably… ([`8457e60`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8457e6080078b3a38b24d0f12832f253cb90f6c7))

* Merge pull request #255 from lucas-stauder/patch-1

chore: update s3 bucket ([`839925f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/839925fcbf053b8988c3f2bd24e01f4f86698a58))

* Update values-staging.yaml ([`e9af3b5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e9af3b5babfbf41f141b61c65248926595665575))

* update prod s3 ([`da872a0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/da872a0a0d722ef053a2b338d247820444df56b3))

## v4.4.7 (2024-08-11)

### Chore

* chore: fix dockerfile base image ([`a00b2c4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a00b2c48f1db24abcb244988070acd85c8ef54c6))

* chore: update env name ([`a021459`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a0214592a3f5922f7a5cce498457eba77390543c))

* chore: update astronauts image, update poetry and gitignore

* update pyproject.toml with poetry and commitizen configurations
* update astronaut detail, list, and search templates to use correct image field name
* update .gitignore to include .history/ directory ([`48fe4ed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/48fe4ed3d00f33eb2cdec30c9fca1bd8fbc4b9f4))

### Fix

* fix(build): use setup python to setup env ([`f232f44`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f232f44591ecd62eec330cbd359a45a172ddb990))

* fix(build): update build systems python and docker compose changes ([`c468afb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c468afbbb30b919040806a2a5ce33fb7b6a05e67))

* fix(python): update python version 3.12.4 ([`8d45513`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8d455138b87e19fc8bb0150d380735632f60cdb7))

* fix(library): bump ll library ([`280bc55`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/280bc552b3c2538a92959d858e247dcbd96532d8))

### Unknown

* Merge pull request #256 from ItsCalebJones/bump_ll

fix(library): bump ll library ([`348c78f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/348c78fcc0020a2859b8e4fa5bea78c089f44353))

* Merge pull request #254 from ItsCalebJones/bump_ll

chore: bump LL, move to python 3.12, Debian 12 ([`a1e062e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a1e062e5e427e9011e74211007cb8c57cf97dfcb))

* Merge branch &#39;master&#39; into bump_ll ([`e34d637`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e34d637b60c9a5a2d3ab2133de23f68be490554e))

* Merge pull request #253 from ItsCalebJones/fix_astronauts_images

chore: update astronauts image, update poetry and gitignore ([`8715a91`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8715a911851000a6e0dbb1c6dddeb67b7cb917b0))

* Merge pull request #252 from ItsCalebJones/bump_ll

chore: bump LL version ([`6114298`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6114298970f2df2100c0ff28a223e44b778b9069))

## v4.4.6 (2024-07-29)

### Build

* build: try to fix build ([`d9a8ddd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d9a8dddf6440a3729cded6a0201f854062a0b2d0))

### Chore

* chore: bump LL, debian and python ([`cfadd7e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cfadd7eb105ca4b32eb7d1d5147889cae393e498))

* chore: bump LL, move to python 3.12, Debian 12, etc ([`fde0cba`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fde0cbab58ac669b1431c5e7cc7905973b4558a5))

* chore: bump LL version ([`e042164`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e042164d702182ec4174cebd3fc3a2c78562ad98))

* chore: fix import issues - bring prefetches back ([`bd1ebc1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bd1ebc18d3125314d517710be27838737659a216))

* chore: fix lint issue ([`b0eccb2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b0eccb26752d884659db5cbb8059d0957bf0e40b))

* chore: bump LL version ([`002ba91`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/002ba911c6bfa6c4c63a9e1e601ca87f1fbea8c9))

* chore: bump LL version ([`7c7f3b0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7c7f3b0d0d0758166e157ec039cc4fee70674baf))

### Ci

* ci: fix build issues ([`717bbe3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/717bbe30b29ecc476a3d8e0756281b402f5381b3))

### Fix

* fix: issue with removed instagram and twitter links ([`9f8cf9f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9f8cf9f23518564042f603b9f896df51d52ade73))

### Unknown

* Merge pull request #251 from ItsCalebJones/bump_ll

chore: bump LL version ([`2d70020`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2d700205ddcb54a0ac663ec9f11deb58fbbf70e0))

* Revert &#34;chore: bump LL, move to python 3.12, Debian 12, etc&#34;

This reverts commit fde0cbab58ac669b1431c5e7cc7905973b4558a5. ([`5276395`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/52763954d7e6e630de5fad13e3b0a08f1ab04745))

## v4.4.5 (2024-05-26)

### Fix

* fix: spacecraft not rendering ([`bfd9f63`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bfd9f63a2f2db11e3a1c5262a847c979434189a5))

## v4.4.4 (2024-05-19)

### Fix

* fix: silly ([`ba76ac9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ba76ac929f94bfecd4f1f7f96dfe590b41f7cd22))

* fix: update to latest LL ([`b25c51d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b25c51d0bb83aac3dbcf8b790fdb86cb5e8a43b4))

## v4.4.3 (2024-05-04)

### Chore

* chore: bump ll version ([`8a40ef8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8a40ef8dd715b074c6ae4a924a571c8df2612c1c))

* chore: bump LL version ([`8ceac6e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ceac6eefe28b9c2367a0d69b0bab009706b3b32))

* chore: update to latest LL version ([`942485f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/942485f17cdf85ebb439ebe834e93ec135fe04ca))

### Fix

* fix: images in event list ([`1e1e94a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e1e94a7add327205c50eeeff769513f1abbecb9))

### Unknown

* Merge pull request #250 from ItsCalebJones/fix_event_list

fix: images in event list ([`1e6a3d0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e6a3d096592a5393e32415898e32735ac59c1a4))

* Merge pull request #249 from ItsCalebJones/bump_ll_17.2.1

chore: bump ll version ([`8b0ec01`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8b0ec014f8ce6d0d358523904e4114f1c9e07214))

* Merge pull request #248 from ItsCalebJones/bump_ll_17.2.0

chore: bump LL version ([`d13d040`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d13d0401347e2a916cbd1d5a0a857c5016bf95c0))

* Merge pull request #247 from ItsCalebJones/bump_ll_version

chore: update to latest LL version ([`b4bd397`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b4bd397a567557e9082e7b22daec52c385914507))

## v4.4.2 (2024-04-18)

### Fix

* fix: events page load times and remove twitter widget ([`669e297`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/669e2975cf7cb70e3cf90a0bf7d455ad574fd34d))

### Unknown

* Merge pull request #246 from ItsCalebJones/fix_events_images

fix: events page load times and remove twitter widget ([`12d0566`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/12d0566c6939a5a5299c79ff6ebbeb500aa22e16))

## v4.4.1 (2024-04-17)

### Fix

* fix: misuse of a bunch of images for events ([`34b70a3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/34b70a38d9b2fe4a488679d62e5e293865e8989f))

### Unknown

* Merge pull request #245 from ItsCalebJones/fix_events_images

fix: misuse of a bunch of images for events ([`d62c8fd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d62c8fd96a3c67286999e4610710070fd06fe110))

## v4.4.0 (2024-04-17)

### Feature

* feat: update for country code changes, add prefetches ([`05051b8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/05051b8d8a14127434a0f31d01d9ecbca86e6375))

### Unknown

* Merge pull request #244 from ItsCalebJones/update_country_code

feat: update for country code changes, add prefetches ([`4bbd46d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4bbd46dd0d2a99fb704638d74ebbfdf2f35b7f2a))

## v4.3.1 (2024-04-16)

### Chore

* chore: remove full stack args ([`eea34e9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/eea34e9950ebdc2fac1daf8fc5aeea64844d3e01))

* chore: some updates to get silk working ([`cca6070`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cca60705098da449af4519f68611532e695f4c0f))

### Fix

* fix: issue with silk not loading ([`0784941`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0784941367fb9c1102ac8b413c9b79191a1f3974))

### Unknown

* Merge pull request #243 from ItsCalebJones/django-silk-debug

fix: issue with silk not loading ([`8320992`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8320992e50022de84832a36f4aeb11542fc959e7))

* Merge pull request #242 from ItsCalebJones/django-silk-debug

chore: some updates to get silk working ([`2381896`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/238189683e9b99b3bd78a306029de0db30894643))

## v4.3.0 (2024-04-15)

### Feature

* feat: add django-silky ([`ec06795`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec067957d5b5b2560f367def6779aa77b4072375))

### Unknown

* Merge pull request #241 from ItsCalebJones/migrate_ruff

feat: add django-silky ([`1ec65c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1ec65c2bcd5ead1962f79a8ab59a3074e7fff466))

## v4.2.0 (2024-04-15)

### Chore

* chore: update helm backend name ([`41bdfef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/41bdfefe6848b6a20b86b6416bbfe863f92dd2f5))

* chore: update to latest ll ([`b1265f0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b1265f0af5fb1be8ace9d64a5c52699d2db27a9e))

* chore: update LL ([`47c3025`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/47c30253e6d7b6b1b55ade76c8b8a2b2103088a1))

* chore: update to latest LL lib ([`63209ef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/63209efc518d19f5de0bd19dcab62d0373b02738))

### Feature

* feat: migrate to ruff ([`be1b808`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/be1b80887cda42f488e29da9f01eeb77a485f853))

### Fix

* fix: include the rest of the commit ([`cb79bcf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cb79bcf9b37d2acdf9f33c6a50ecfafa14211bd7))

### Unknown

* Merge pull request #240 from ItsCalebJones:migrate_ruff

Migrate to Ruff ([`8bedd77`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8bedd77edb3be3e175defee8df33d4d8423608a0))

* Merge pull request #239 from ItsCalebJones/update_latest_lib

chore: update helm backend name ([`0ed1fdd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0ed1fdd44da489a1d2b5015e39b1bc9eb4b606c7))

* Merge pull request #238 from ItsCalebJones/update_latest_lib

chore: update LL ([`c0fde85`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c0fde8580a1eb5ba857ad08f70c4fe5651d55973))

* Merge pull request #237 from ItsCalebJones/update_latest_lib

chore: update to latest LL lib ([`836d99e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/836d99e87d6d7aa6270fa26dec3c63e4538c2bab))

## v4.1.0 (2024-03-20)

### Chore

* chore: add env to testing ([`16ac8bc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/16ac8bc3d89f7db09d2e073c4b863d66fb1bb258))

* chore: remove old twitter and discord stuff ([`8f2086a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8f2086ac5af11b0cbc5223932b9fe1fdc4a03e17))

* chore: update poetry ([`1c11774`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1c11774ab0892f6b1c575d2ebcbb78d9f7095a2c))

### Feature

* feat: add sentry sdk and configure ([`70bcd10`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/70bcd103ebaab5ee51ff3c4d2e5ff4e493928f92))

### Unknown

* Merge pull request #236 from ItsCalebJones/add_sentry_sdk

Add sentry sdk ([`6fb43af`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6fb43af99f5105926135623edc65a0b8734f2c97))

* Merge pull request #235 from ItsCalebJones/remove_twitter

chore: remove old twitter and discord stuff ([`8404b45`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8404b4502b04f553fd9923d05f32d47407ac8945))

* Merge pull request #234 from ItsCalebJones/upgrade_poetry

chore: update poetry ([`ba783c7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ba783c79617c2ebd9c6bfea0a6cfb593197af67d))

## v4.0.1 (2024-03-05)

### Fix

* fix: update bucket name ([`bba9bb3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bba9bb31424b28bb14cffe5caab71e967f8bf76f))

* fix: bug with new staging environment ([`b725dd4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b725dd45369219a5defe0bbc4cd73176416d9631))

### Unknown

* Merge pull request #233 from ItsCalebJones/add_staging

fix: staging files ([`cb99ea1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cb99ea1ce74b664c37a1ef1b6c6e751d885d563f))

## v4.0.0 (2024-03-05)

### Breaking

* feat!: rework images with LL breaking changes

- refactor notification code
- add notification tests
- cleanup dead code
- fix breaking changes from LL lib ([`cd5f46e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cd5f46e01e6b3af6495440e7bb2edd3cdd82d779))

### Feature

* feat: add staging build environment and fix up models storage ([`922ea70`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/922ea70de10ffd4bf25dd6191955f7dc11168941))

### Fix

* fix: issue with static files with USE_LOCAL_STORAGE ([`b00badf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b00badf12d4884786aa31f3ad982762dae816dc6))

### Unknown

* Merge pull request #232 from ItsCalebJones/add_staging

feat: add staging build environment and fix up models storage ([`b7b3a40`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b7b3a4044e1cc49d4c72cf1b56e6cdb081c8bdfe))

* Merge pull request #231 from ItsCalebJones/image_rework

feat!: rework images with LL breaking changes ([`5ec88f4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5ec88f40255db6157c14f28d17377bc72b7e2427))

## v3.16.0 (2024-02-21)

### Feature

* feat: add dependabot config ([`126a5bd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/126a5bd97d924890c6473ead2b749ba219c0d7d7))

### Fix

* fix: broken buttons and stuff ([`e02f6ee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e02f6eec9c5b6e84f9971c59ded935b66b2f050b))

### Unknown

* Merge pull request #230 from ItsCalebJones/fix_buttons

fix: broken buttons and stuff ([`58578a9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/58578a9167fdebeb5319953a847a62762406eb0a))

## v3.15.4 (2024-02-14)

### Fix

* fix: stupid syntax fuckup ([`175d661`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/175d661e34263677431e9e51c7c5b6c2fb375c00))

* fix: broken shit from LL removal of SLN stuff ([`3d2dcb4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3d2dcb495e56a84487bf51f793310ce679d82c3e))

* fix: update LL lib and other services ([`2cfab15`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2cfab1588b2378f0f0131f2ff69208e33dd6b640))

### Unknown

* Merge pull request #229 from ItsCalebJones/use_latest_LL

fix: update LL lib and other services ([`29857bf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/29857bfd4e99db2898ea1e4767e18cc5bd37eb3d))

## v3.15.3 (2023-11-13)

### Fix

* fix: use latest image in prod ([`d9b90d9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d9b90d9d9af80ce725dc75b66373fa6cf47af73d))

## v3.15.2 (2023-10-27)

### Fix

* fix: deployment issue ([`fc3c0d1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fc3c0d123a4165e5aa8bb320fe8d614334890384))

## v3.15.1 (2023-10-27)

### Fix

* fix: issues with old memcache ([`a6743ff`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a6743fff735fe48cf85b59999bd1b9e3a8e4fcf4))

### Unknown

* Merge pull request #228 from ItsCalebJones/django_4

fix: issues with old memcache ([`7db4c4f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7db4c4f1b9bc8c1cc3271392828bc0e75f7fbfa8))

## v3.15.0 (2023-10-27)

### Fix

* fix: linting and remove launch.json ([`4eea76b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4eea76b388d08dddd3ca6ea5d209759f2fe333b0))

* fix: linting issues ([`11c0fa1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/11c0fa1c053d574c05b56dbf6e33cefc76cb841c))

### Test

* test: fix tests ([`65248fb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/65248fbaee07864a8ffeb4226c02059588f6829c))

### Unknown

* Merge pull request #227 from ItsCalebJones/django_4

Django 4 ([`fe9c512`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fe9c512a49b34b017f866f0bd1065fb6764a4320))

* Merge branch &#39;master&#39; into django_4 ([`3d66403`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3d664036be1033305593f65618a97f5de2873c4c))

## v3.14.0 (2023-10-16)

### Feature

* feat: upgrade to django 4 LTS ([`701cbb3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/701cbb3023757213416428f207a216ca2a7ed573))

* feat: migrate to snapi v4 ([`20506ed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/20506ed5320b2f22fa5dd8710b7b2286118e37a4))

## v3.13.3 (2023-09-15)

### Fix

* fix: update libs and helm ([`688f4a9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/688f4a9b5975b3ed514d18d93e563bef6e88d9fc))

## v3.13.2 (2023-08-30)

### Fix

* fix: bump LL version ([`d8c56f9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d8c56f9d34a293c5d36f57b845efb69a6a2aca2e))

## v3.13.1 (2023-08-21)

### Fix

* fix(sitemaps): locally own sitemaps ([`a542870`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a5428705ab83cc9542960d58a760729ab9d0743f))

* fix: use latest ll lib ([`4d939e9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4d939e906fd0e4b10dced09850b9855c04fc23f5))

## v3.13.0 (2023-08-12)

### Feature

* feat: remove road closure ([`637c484`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/637c484f5758d8a12cb12f9a8b12f75053b519d2))

### Unknown

* Merge pull request #226 from ItsCalebJones/remove-road-closure

feat: remove road closure ([`ce6d884`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ce6d884b4dc486770b053a12cae68415f35ff292))

## v3.12.0 (2023-06-20)

### Chore

* chore: bump semantic release ([`71b36db`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/71b36db3afe9ab24377b0ec265d8fe7a846720f3))

### Feature

* feat: add logging and handle news sync better ([`1e4bd55`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e4bd55e6763c1ed4e2cd2d6b72fea5453e309ba))

## v3.11.0 (2023-05-26)

### Feature

* feat: update to ll 4.12.0 ([`5a3d5f8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a3d5f8cfa58780a942aee5256c281926d8f06fd))

## v3.10.0 (2023-05-26)

### Build

* build: Update poetry installation to version 1.4.1 ([`fa64a47`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fa64a471c3d07e1457773d972187d0b60b64302c))

### Chore

* chore: Add registry name to build and update image tags ([`9bc2d2d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9bc2d2de2d05c20eb8a6514b1afb7d7d7e8fa0b6))

### Ci

* ci: make it so that you can trigger a build ([`e2cd382`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e2cd3825f3becd38908f1003cc6d5da4d38157dd))

### Feature

* feat: use precision field in launches and events ([`6437a8c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6437a8cd4705db233ee81610622bc26c79e47116))

## v3.9.0 (2023-05-07)

### Chore

* chore(notifs): add additional notif logging ([`a91a705`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a91a7053094e451b849b665a8c898d2e54a7ffbc))

* chore(ll): bump LL API version ([`26aa9c3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/26aa9c3a6fa62eb2ad086c82efbc3c2758652e39))

### Ci

* ci: fix a silly ([`3978f12`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3978f12d02ba5f75d9196bcbd7b133056b43554a))

* ci: fix dependency and pull image ([`63a7b8c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/63a7b8c715c3e228deed8ef2f365d1d010d6f659))

* ci: skip test check ([`f18b181`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f18b1810bc4e249a6a31e225be985c5aefb24afe))

* ci: try to retag image ([`25dabd6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/25dabd63373656b0873dbe85282ec91e2a155296))

### Feature

* feat: bump LL update poetry.lock ([`ad99769`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ad99769f589742f31db3a502cb52bf6f40234d60))

### Unknown

* Merge pull request #223 from ItsCalebJones/bump_ll_api_version

feat: bump LL update poetry.lock ([`95034a6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/95034a6b70cab67bcb28e6a4bb4e0b3b1f73861e))

* Merge pull request #222 from ItsCalebJones/bump_ll_api_version

chore(ll): bump LL API version ([`1a61c55`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1a61c55578109944ca8f2e82e48320fed8d295f9))

* Merge branch &#39;master&#39; into bump_ll_api_version ([`cb2d866`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cb2d866bbbb6f17e66f4b47a150f76d077850614))

* Merge pull request #221 from ItsCalebJones/add_additional_notif_logging

chore(notifs): add additional notif logging ([`d2eba75`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d2eba753724e36d6a7601747bfb54a6ccc061307))

## v3.8.2 (2023-04-19)

### Unknown

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`3e09404`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3e0940408a34f592bfe4cd22c53cbb92ba7a42f0))

## v3.8.1 (2023-04-19)

### Fix

* fix: layout of starship dashboard ([`a42cea6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a42cea6c9f5006450ec7d0fe1ceb1faee025b0f9))

* fix(web): fix overhang on starship page ([`854c655`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/854c655de48e12ea13bffa3593690b243c253f8c))

### Unknown

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`6e4fbbf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6e4fbbfb247169c78792cf8ca27baf28f9d085f7))

## v3.8.0 (2023-04-16)

### Chore

* chore: remove cache from index ([`b2dd3cc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b2dd3cce3a87e2f802e6a5a1729eda9057c4320e))

### Ci

* ci: fix deploy syntax ([`468924c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/468924c08d839526e0b55dfc862aadafb028fc5c))

* ci: for deploy - only run deployment ([`53c2b92`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/53c2b9241fd871c22f710b676574acb205942e29))

### Feature

* feat: bump min replicas for starship ([`ccfa176`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ccfa176ec3339a75bc18cfa714a5cc5791148c1c))

### Unknown

* Merge pull request #220 from ItsCalebJones/bump_LL_4.6.0

feature(ll): bump API version for migration and add poetry pre-commit ([`b8472f3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b8472f33e9a35a722b8ce76db186d2df65736239))

* feature(ll): bump API version for migration and add poetry pre-commit ([`13b4bd2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/13b4bd249ac10c776245ddb472c46eb573fae312))

## v3.7.0 (2023-04-12)

### Chore

* chore: update django-launch-library to version 4.4.1 in pyproject.toml
chore: remove security-semgrep.yml workflow file ([`9e7ffe4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9e7ffe49263ce41e1f2ffe887c874636ce7e49d7))

### Ci

* ci: remove flightclub job ([`8731b51`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8731b51a1bac05729ec89cf6c6648d95aa984313))

### Feature

* feat: import latest LL with timezone feature ([`595a4e0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/595a4e01fb866e3e530c077b3708f38532c2761e))

### Unknown

* Merge pull request #219 from ItsCalebJones/remove_flightclub_job

ci: remove flightclub job ([`bd07010`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bd0701022bebdd945104c95e1d050e2030225abf))

## v3.6.0 (2023-03-17)

### Ci

* ci: update job name ([`f71a6df`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f71a6dfd56dc7acef86eda89f0edafe990fe105e))

### Feature

* feat: bump LL version ([`44eb9c1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/44eb9c1778e7d90058aade19992d9e39957d12c3))

### Fix

* fix: run poetry lock ([`c12d1bd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c12d1bd9ba4fa03675554b40b617d9314520bf03))

## v3.5.0 (2023-03-07)

### Ci

* ci: swap to latest python-semantic-release ([`fef0bba`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fef0bbaccaf1311c0c408a2855bc3035ac21dded))

* ci: fix build ([`a811340`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a811340464cdfcd7fbb20c559b8201dd3538e0f3))

* ci: adding staging and deploy workflows ([`5b02df8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5b02df8a5b2e7e3491709503fee25d0115944b80))

* ci: update some templates ([`8544cff`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8544cffc31922c4bdeba0c4445d868347645f424))

### Feature

* feat: update deps ([`072da71`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/072da71895acea3679aede6730586921eb51d5d7))

### Unknown

* Merge pull request #218 from ItsCalebJones/feat/update_deps

feat: update deps ([`0331169`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0331169d4ef308e1ecf01e58e1c650e7750bdc32))

## v3.4.0 (2023-01-17)

### Chore

* chore: update to latest llapi ([`9255dc8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9255dc844a1798372f05902109b93b574d717d83))

### Ci

* ci: hide config ([`79ec136`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/79ec136cfa00be77877a000b1fc55c9bdad824bd))

* ci: update workflow ([`2d916eb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2d916eb911908cbe0c6fb56b4334ee45caedf33d))

### Feature

* feat: remove spacex api sync ([`7ff5e8c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7ff5e8c1ede101c77c3a8fcbea2d3cfdfc1416e3))

### Fix

* fix: properly pass needed envs ([`6797318`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/679731839c4a04b667d5f268f4fea006d32d7d6c))

* fix: aws endpoint url ([`c3bc175`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c3bc175c290f77622d25c06bf47843033b04b5be))

### Refactor

* refactor: remove setup.cfg ([`a70c602`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a70c6024cc9fed0d596404144f478cd5c6d358e3))

### Unknown

* Merge pull request #217 from ItsCalebJones/dev/small_fixes

Dev/small fixes ([`9918e11`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9918e114e99107ce67abc29391958487854d1dc5))

## v3.3.5 (2023-01-09)

### Fix

* fix: aws endpoint url (#216)

* refactor: remove setup.cfg

* ci: update workflow

* fix: aws endpoint url ([`873ab1d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/873ab1d5dd689d6a8e610285bdb472c3414e57be))

## v3.3.4 (2023-01-03)

### Fix

* fix: issue with boolean environment variables not being correct type (#215) ([`23f92a4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/23f92a4bbc738b371cbecf0bfd5bad49289e19fb))

## v3.3.3 (2022-12-24)

### Fix

* fix: delay using self-hosted ([`2e614b8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2e614b80578bba4ae8a1ebb66d8b08beb04a9d6c))

### Unknown

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`b33cf9e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b33cf9ed4a9d4fb01539c3273ea22306a94a1b40))

## v3.3.2 (2022-12-24)

### Fix

* fix: pass namespace ([`32e6832`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/32e6832c2b4034151a35b066bf2737fb320cddc3))

* fix: update ci tag and smooth rollout ([`f2f7ca4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f2f7ca4e051ca1c2e43a20d188a660910180f263))

## v3.3.1 (2022-12-23)

### Build

* build: bump pipfile ([`6da7235`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6da723550ef4ab8550ce3bf82d6801b5b98b7cd5))

* build: fix bug with not being able to send notifs ([`fb0acc2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fb0acc2b874100cc6c1e31421353c3c21e74dbf2))

### Chore

* chore: bump LL lib version (#206)

* chore: bump ll lib version

* feature: add drf-spectacular

* fix: add drf-spectacular to apps and fix prefix

* tests: add tests for urls

* Update to Python 3.10.4 move to Pipfile

* dont try to save test output

* run docker image old way

* Deploy pipenv to system ([`76d9b93`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/76d9b93ba9edb3d574cc7c9b0c31d6ac91fa2a9a))

* chore(build): hide static files from git stats ([`53f12c6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/53f12c6afe6adeb52c65d9452e8f7492a972d210))

### Ci

* ci: bump the thing ([`1d4d3bd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1d4d3bd918cf0161a45f7224042422ec0bf2d99f))

* ci: set version ([`cedbd7e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cedbd7eb33979f2373d17d5636f51d9359c0c971))

* ci: add semantic release ([`fc1791a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fc1791a13f1712fb058cc1dae0405ee83266133c))

### Feature

* feat: use github actions (#214)

* feat: move to GitHub actions

* ci: add precommit

* ci: move docker-compose dir

* ci: actually move dir this time

* feat: first step at adding deployment to k8s

* ci: fix release workflow

* ci: fix build issues

* verbose some logs

* ci: printenv

* ci: fix the silly

* ci: pass username/password properly

* ci: pass username/password properly part2

* ci: bump helm version and print installed releases

* ci: swap helm/kube install

* ci: fix syntax

* ci: syntax again

* ci: fix waning and print helm releases

* ci: remove some errant commands

* ci: move unittest package to optional group

* ci: install ci deps

* ci: update for master

* ci: update sec rules

* ci: check environment variables

* ci: pass secrets as inputs to actions

* ci: lets try that again

* test: fix missing import and ci

* ci: think this is the last

* ci: i dont even understand life anymore

* ci: set config for poetry

* ci: use correct config set

* fix: formatting and lint project

* fix: remove security vuln

* ci: update pre-commits

* ci: address semgrep

* ci: update helm config ([`f961a6e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f961a6e610ad31eda4cc2db0e5e32c9113f56a7f))

* feat: enable notification server (#208) ([`0928906`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/09289068465c462557649172792ab0f41f833028))

### Fix

* fix: properly deploy ([`3959eae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3959eae82b84e595b4ae2a916c14902cc59af8f0))

* fix: rollback packages to improve memory usage ([`1561c35`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1561c35e2dc394b1278c2b410e6fa3c8727254ad))

* fix: adjust cron time, log settings and adjust db connection ([`d4ea1fc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d4ea1fcb69a1c96e0d6a7c828c82866c5c492825))

### Unknown

* Fix scraper again (#213) ([`15cf19f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/15cf19fffcba339b6cc1d7d9ee8d750e1cc48127))

* maintenance: update requirements (#212) ([`4aa46a9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4aa46a9c3b271fc788af0302b0394dd7f92c4890))

* Only update &#39;scalable&#39; pools. ([`ec2719e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec2719e5a30f1c1e88bff09b8e646e6f44f9cb58))

* update ll lib ([`df67594`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/df675941c6f9f9d3c41393c0a636d4862d9bf97b))

* adjust hpa values ([`8523d8b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8523d8b93401c2da984f6e9826395306582bf6c3))

* adjust hpa values ([`581aa27`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/581aa27d9f578c46503387c2e701b982ea3fb044))

* update hpa values ([`881c7fc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/881c7fc0e2ac3021de7963dc9572b611f404df64))

* adjust hpa ([`4d5df90`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4d5df9075a36066d27256d76fb84339f8ff2affb))

* adjust worker values ([`0ab93a2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0ab93a249c5da5eac9c0a2dab08ed383c8f4bd97))

* update ingress cache ([`228a999`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/228a9998e099ba428455a41950e34e9ef6583f9c))

* Fix a bug in scrub notifications ([`16f9fc8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/16f9fc8f3c91bcb2c2124d8748057cdc869417d4))

* bump ll lib ([`6672326`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/66723261dc07b84f89f13d242c71c88ba7563ea3))

* Use latest LL lib ([`d387e39`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d387e39b5e0e1cd42a92cf8f38c8d73662670e71))

* unset custom domain ([`cee47f1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cee47f1b509b86409a9c0944037741cb87ad6531))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`e4f9314`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e4f9314430cd1ce2d81087411edd866756c42a69))

* import model filter LL lib (#211)

* update: ll api version

* fix pipfile ([`6b30cc4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6b30cc45ec89385a0adf50d6aa1dea542f47962d))

* fix s3 config issue ([`573cf78`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/573cf788e20fc44ad6e2bc4359f78e6bd8f6d247))

* Attempt new k8s values ([`cacfb51`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cacfb51a741bf85f07abae90698446302a0e5c4f))

* remove unused reference to ParserError ([`2ce9823`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2ce9823581cef65fe6bb4f0cb203e673dc3aea04))

* Road closures scraping fix (#209) ([`5f67a44`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5f67a4430bef337f6148eb76122707a659183e73))

* Remove a build step (#207) ([`98f301e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/98f301eaf149eef1548aea92bc097798b53a2bd6))

* Revert &#34;Save more iterations of launch tracker&#34;

This reverts commit f562214ef99bf95e51917451b321eb1068c0c7bc. ([`9d9fd65`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9d9fd65067732406ffe89aa4510081e631a60fe8))

* Save more iterations of launch tracker ([`f562214`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f562214ef99bf95e51917451b321eb1068c0c7bc))

* Update Readme and such ([`82f4a53`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/82f4a53fa1bc5340637e86fd20b1aa186b9940a8))

* Update ingress and redo URL ([`c4ff0b3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c4ff0b323e24ff4e76fec2099e1ae4d403a27524))

* Update logger settings ([`df5b230`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/df5b230dea1e34f84c410a3a60ec8fd801a80595))

* use latest Django version (#205) ([`6306a8d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6306a8d2656ddbdc21214a9d063435823ac4cae3))

* Remove filebeat stuff ([`764c6be`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/764c6be03f6333c08b800ac07de3878de2e47d82))

* Bump library versions (#204)

* Bump library versions

* properly refer to image

* update settings to be used

* Fix import path issue.

* Properly reference the correct path for real this time.

* Bump django-cachalot version

* Update prod.txt

* Move template files and redo path ([`e0002f9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e0002f9e972ceedeca1b26a3790dac5f85e1be41))

* Reenable launch database! ([`718734c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/718734c7c6e8d2ff29b1b7fef9275a3ded2541e3))

* Fix misused datetime. ([`9985bfd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9985bfd19d29c8c3a63158dce909de5a390f9f7e))

* Fix another datetime issue. ([`0cfa585`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0cfa585c79e6695a6dc4bdf88fa35117f6c468ad))

* Fix sleep statement. ([`4a72a41`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a72a414b5b8fe73c88063033a7699988637ce4f))

* Fix datetime timezone issues. ([`7104ba2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7104ba21745f3c6f4f86de37c9ae091e46240171))

* Update logging for k8s ([`08f0710`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/08f07101a73c49f36e55e6e508ad8767bf3a0e97))

* Fix image repo for container ([`bb60340`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bb603403396466c9b3fc0464ec98c7d14f9ce4c0))

* Add service to check launch events in a loop ([`8195e8a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8195e8a858c0da829c79cb178c89150b3852c8bf))

* Add a DEBUG env environment handler. ([`d9cd77e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d9cd77ea9f3f1c28d54ef6aefeac711849cd2f91))

* Try to fix the registry level ([`f1a8411`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f1a8411794ed10058dba1a7eb33f57d4a219a90e))

* Remove local docker registry. ([`b5f9575`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b5f9575cbe5ff681db0f0f3e25b7d3685011dd4c))

* Update some k8s settings. ([`25a52fa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/25a52fab7e7e9de2e8952b7649f68c6933fae396))

* Bump lib version ([`c8843f0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c8843f08026a9479f0d50fd69e257d0c3dbc64a4))

* set cpu target slightly lower ([`b53a790`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b53a790f682989b58d1e2bf91244867012121b4f))

* dont docker image deploy locally ([`d8b0b11`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d8b0b11c300e5c0622f791eacefadece62f1b94c))

* add NET to launch date TBDs ([`50faa04`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/50faa0447974b6467a47b6e2a6eaf1402bc011af))

* Bump lib version ([`60862f9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/60862f9a5bb92d60e0b5bf0b9f07442e31baaba1))

* Set resource limits on cronjobs. ([`ebca4c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ebca4c286477b493b213dd2d23261bd2144cfaa5))

* Handle TBD and TBC date formats ([`d00d865`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d00d865a997910077439b73db4210ca4de179764))

* Update scaling values ([`b03b577`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b03b57757a12df416a408f69a27e3b78f42faca5))

* Add caption ([`b2969ad`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b2969ad17dae771c469790891102f18a23f683b7))

* Disable launch table for now. ([`1508d59`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1508d599e4c7f901d14887b7b9490595df271963))

* Turn throttle back on! ([`087bc9d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/087bc9d5b5ce5f2115e3eb80beb020b8845b6d3a))

* Disable throttle ([`5dcb686`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5dcb6863171db61015fe78750d2a4bf6d468eecf))

* adjust cronjob timers ([`1b78157`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1b78157f00ad2f4fef2622488b3c396ae429193a))

* drop min workers ([`52d0c4a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/52d0c4a6d8338a58f8e8c17acae574e0c34433f1))

* remove while loop in management command ([`246e4b1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/246e4b159433de48c515f253ffe6a445ed300321))

* Update autoscaler to use cronjob and scale DO nodes ([`6273580`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/627358067886b80cb1521695db6ba1d4a6b52391))

* Adjust cron times ([`f700db9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f700db96148462c91024dd6dba05cbcc10171eb1))

* Fix duplicate cronjob ([`99ce0f5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/99ce0f57ba44f93c0e180f3022b65ed188871b25))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`da5fba0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/da5fba071a0672550f4c7c9bc7b5d4b43c890130))

* use cronjobs instead of complicated redis setup (#202) ([`a269c14`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a269c14b57fcdbe08c31466dc497f402dcf403cd))

* Force helm upgrade to --recreate-pods ([`8c57279`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8c57279f09db2e7309f5bdfc3dd7b4e3b85d2084))

* Feature/k8s (#201)

* Change build flow to be multi-staged.

* Update Jenkinsfile

* Fix syntax

* Adjust CMD

* Add healthcheck endpoint

* Adjust env detection of bools.

* WIP k8s work

* WIP update git URL

* Revert ENV changes.

* Revert back to python 3.6

* Revert Jenkinsfile changes.

* Update Jenkinsfile

* Update Jenkinsfile

* Update Dockerfile

* Update dockerignore to include static dir.

* Move code into src directory

* Attempt to deploy helm via Jenkins

* Fix /src related issue

* Fix another /src reference

* move helm chart into repo

* Fix formatting issue in Jenksfile

* Fix src syntax

* Update Jenkinsfile

* Change file path syntax

* use unique helm release name

* This is the one.

* Implement sorting, flake8, and black hooks.

* use imperative instead of declarative hpa

* Remove hpa and pdb

* Revert &#34;use imperative instead of declarative hpa&#34;

This reverts commit f28c1d22cda4b17276b074acbbc7a21535c35ef1.

* Revert &#34;Remove hpa and pdb&#34;

This reverts commit a699a718b4c91d02a2d34271056ada8b9bf5df87.

* Revert stupid issues, try again.

* Revert &#34;Implement sorting, flake8, and black hooks.&#34;

This reverts commit 9e478efdb401a5afa731a0c322e853bf5281a739.

* revert silliness

* lets yeet this

* Update ingress and set allowed_host wildcard ([`d588bd6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d588bd601f6078a3705b45d1766093c0ed2a1ac0))

* Feature/k8s - lets do it (#200)

* Change build flow to be multi-staged.

* Update Jenkinsfile

* Fix syntax

* Adjust CMD

* Add healthcheck endpoint

* Adjust env detection of bools.

* WIP k8s work

* WIP update git URL

* Revert ENV changes.

* Revert back to python 3.6

* Revert Jenkinsfile changes.

* Update Jenkinsfile

* Update Jenkinsfile

* Update Dockerfile

* Update dockerignore to include static dir.

* Move code into src directory

* Attempt to deploy helm via Jenkins

* Fix /src related issue

* Fix another /src reference

* move helm chart into repo

* Fix formatting issue in Jenksfile

* Fix src syntax

* Update Jenkinsfile

* Change file path syntax

* use unique helm release name

* This is the one.

* Implement sorting, flake8, and black hooks.

* use imperative instead of declarative hpa

* Remove hpa and pdb

* Revert &#34;use imperative instead of declarative hpa&#34;

This reverts commit f28c1d22cda4b17276b074acbbc7a21535c35ef1.

* Revert &#34;Remove hpa and pdb&#34;

This reverts commit a699a718b4c91d02a2d34271056ada8b9bf5df87.

* Revert stupid issues, try again.

* Revert &#34;Implement sorting, flake8, and black hooks.&#34;

This reverts commit 9e478efdb401a5afa731a0c322e853bf5281a739.

* revert silliness

* lets yeet this ([`9a6ee29`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9a6ee29f77ddd55735b74da0d4b71ccd71929a4d))

* Update prod.txt ([`cacee91`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cacee91c9551d7c8c973d175465079994d07094f))

* Sync news_site and description on every sync. ([`ba9d468`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ba9d46895fa2f0997fb7419f94bbd3356e4e4d3a))

* Update prod.txt ([`cf20509`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cf205092ccfadabba6c35db51652f541e70a8a84))

* send notifications to flutter v3 ([`3e66755`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3e667554e073677ab02d660125f950094f020683))

* Update LL version ([`06473e0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/06473e0cd6d00ae4e6a3bfc8051279ec938085b6))

* Update prod.txt (#199) ([`84045f0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/84045f07e8c7da50e701619f6816aa553c7e70ce))

* Feature/news sync v3 (#198)

* Reenable news notifications on items created more then one hour ago.

* Prevent news notifications from spamming. ([`8a2a153`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8a2a15318dd2d12ad54653a53982c1a19b5b0a60))

* Fix autoscaler edge case. ([`3858e84`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3858e84534f57523c4e9dea02005e37b4f679fd7))

* Update starship_detail.html ([`45fe041`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/45fe0412be226ecd2f25bbdebac311fa136a41d3))

* Fix layout issue in Starship. ([`576889e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/576889e021a0a5b2037c9deb90c545e54da7f969))

* Some small fixes. ([`ab403f2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ab403f2676bfd59ae6566dd23e0ca39bd86f9059))

* Update prod.txt ([`caccf22`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/caccf22b32669af9f9b0deea9ab335bed7f9c209))

* Feature/snapi v3 (#197)

* support sync of snapi v3

* Update prod.txt ([`248505f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/248505f666a3a1a1ad9eb5ca7e38941f70ee85dc))

* Add hook for discord webhook. ([`9e59841`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9e5984136c7f719e6509a7051a7f9b50d8ab3136))

* Bump lib version. ([`a7e3ce6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a7e3ce6c8698103f3c27aa4cb564366facf15f5c))

* Bump lib version ([`92f30fb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/92f30fb9ae6286a325becc31f62387202074390a))

* Add mission patch to details page. ([`815db3c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/815db3c4a9da9e8bd54f0632b1b239f1c5f54ea9))

* Bump lib version ([`6330d67`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6330d6746cc1feb9a233d4960d5a363ec3e786f2))

* Show live video on front page. ([`d533a93`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d533a9351150ac619b50e400cbd7b99d49fac9b6))

* Customize button color - adjust text. ([`5bf5443`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5bf544309e2cb9d8f03ca4ee8afb5cd6079b7ad9))

* Add flightclub links and view more button. ([`c6e0cdd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c6e0cddc75805ef30985d322fc6835f38262189a))

* Add TBC launches to home page, fix &#39;load more&#39; bug, fix Starship margins. ([`bc2fb15`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bc2fb1531faad2bfbf17f5be3f28936c258bf012))

* Bump lib version. ([`0f74fde`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0f74fde612569ffead9c596078a79398e5ee9bfa))

* Update prod.txt ([`5fde8b5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5fde8b5f32e160c35f4742ae648a9838fc9f4187))

* Fix &#39;Load More&#39; button. ([`d9769d7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d9769d70fc5185078e3f2ab59051d671b441af33))

* Automate deleting channels - POC for management commands - DISABLED. ([`24c8eb8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/24c8eb89b124abce33df9db5e3a893f257502e7e))

* Update prod.txt ([`b253d62`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b253d6293ddfb31fa848bc997812cb95a610bd32))

* Bump LL lib version. ([`a303308`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a3033084029738e319cd54690c9c8eae0f31f957))

* Logging and import more tasks. ([`2af650c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2af650c170db32c65e7b25a2f5c2152b38e85bff))

* Adjust autoscaler settings and support 24 hours notifs. ([`80a6bd2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/80a6bd21aebd9011aed2bf9eba388248ff47cdcb))

* Update autoscaler.py ([`0b3faf8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0b3faf8eb910bfa9e95c000675cf0a104dc06a96))

* Make autoscaler run every 5 minutes. ([`3c90d8a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3c90d8a317e3d5b001a9aa141cc86826bdefb3fa))

* Doesnt matter if notifs are enabled or not - scale em up! ([`17e9aa8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/17e9aa84ef8c55837ebc438ff3f27fc9f41be6ae))

* Add debug log for expected count. ([`507c74c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/507c74c0c68198c94c6d0d779590e661272607a6))

* Update autoscaler.py ([`d2ab3d6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d2ab3d6423c76558b4d0d7ff7e0b0f01f3e8c497))

* Make weights configurable. ([`9ea2650`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9ea2650e635076ebda66438e1c5bdef0a2c92862))

* Try to fix task import. ([`22a5c2c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/22a5c2c78cbd5acdd153cb26b68a9d8067a4a501))

* Add an Autoscaler. (#196)

* Initial AutoScaler work

* Add AutoScaler Settings

* Use existing base singelton ([`f71e271`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f71e2718f8c1cc0896c33c95e2974e32061db7bd))

* De-entangle SLN and LL ([`0a89542`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a89542f642717e4eab31df9b1eec531b540bb56))

* Handle broken tables. ([`54867cc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/54867cce806d6ac3d4a0a999fe956811c36d497d))

* Fix 500 on /astronaut ([`2088b18`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2088b185fd9cce2360eb12a9bf4200128b86df19))

* Fix wrapping issues on small screens. ([`5b5868f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5b5868ffc4585f47d8dabb61304bfe46ca8a6555))

* Update starship_detail.html ([`648545d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/648545dd3065b2108f38f2ff5d104efc988e22df))

* Update prod.txt ([`0bd34d4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0bd34d450d9d8784381b47b0a348c06be021010e))

* Add page anchors for linking. ([`8f39bef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8f39bef7d620233e8d06a43adddcacdd197b2253))

* Fix llv2 API uri&#39;s ([`5e4042d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5e4042d8948d3b0a2620127407c2bd753f9e220a))

* Adjust Starship details. ([`87234b9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/87234b9bc53ca1d6d7241951717f881ff8e9852a))

* Compact view and limit to last three updates. ([`99f6105`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/99f6105b633201314efb1ab35c22f129c345a698))

* Paginate updates. ([`5e2449c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5e2449cf6f06630652d92f6e87fab335cc70ee7f))

* Adjust some size margins for small launch cards. ([`fb62ba8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fb62ba8cb1f31b0a2aea703a5cc19e634b48bab7))

* Allow line breaks in Updates ([`ef041a1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ef041a1710ad6a0def664e05effd7533f8f34cb1))

* Make Event updates show. ([`2e0e568`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2e0e568a143456fc20ca549394dc83b050832dd5))

* Adjust layout of status updates. ([`eabce9d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/eabce9d5c537c9c60f77a54ca7a9d55ea4d5d066))

* Update starship_detail.html ([`8636c56`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8636c56bc4a365095c3c89bac2fad19a275ffb8d))

* Update prod.txt ([`69f65ca`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/69f65ca34bc56c41a1236268ad8f10fddcc1515c))

* Feature/updates (#195)

* Add updates to launches, starship and events.

* Move back to prod requirements

* Update prod.txt

* Remove Avatar

* Update prod.txt

* Update prod.txt

* Use latest lib. ([`d13727f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d13727fffb63dcdc0580e3736902e6af233dd095))

* Fix null article name in Android notifs. ([`15ecbbc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/15ecbbc0b1035aec6cb475f78bb37abbf2cfed2d))

* Use new header image. ([`98e29e4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/98e29e42ddd936c8e72125f94af750c4c2851fc3))

* Sync to both LL and SLN ([`92f5fd4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/92f5fd46a03d5fb90232fd29a11bf2307fb515e1))

* Fix app/tos and app/privacy ([`f3131a7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f3131a7f3c726317701e0948c1a33c8adf825199))

* Handle mispelled dates? ([`324bc1d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/324bc1d45b30a5c873bdd43987af314dc9c150d9))

* Fix front page! ([`052bfb8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/052bfb829bb9e739128fea08ee87e27a56714093))

* Finalize some for SNAPI and fix Closure sync. (#194)

* Move SNAPIArticle into SLN - migrate to v2

* Finalize some things for SNAPI and fix closures. ([`3877ac2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3877ac2e6f948682bc36b98c1082cb4bbf4c2920))

* Move SNAPIArticle into SLN - migrate to v2 (#193) ([`ec8a398`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec8a3988f0dbec6385fa662bebfcdf7aaf653fb5))

* Add unicode characters to better identify states. ([`9664a54`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9664a54eb7d940baa1b0d89eda25c874479328b1))

* Fix bot bug. ([`a5b0fc2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a5b0fc2c0eb35e9f39bb8bdd19b63e13cba7fb73))

* Ads.txt and S3/Spaces settings. ([`986721d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/986721dabfe2ed90d60e7f9ea2eaf33015eb3228))

* Django 3.0 (#192)

* Update to Django 3.0

* Fix issue with events 404 and lazy reference for LaunchNotificationRecord

* Bump bootstrap version, fix some things.

* Delete __init__.py

* Add DISCORD_WEBHOOK and DISABLE_THROTTLE

* ok - unsafe to do async with ORM but whatever

* Small fixes

* Reset migrations - start working on test cases.

* Fix SLN unittests

* Fix up some more tests.

* Update prod.txt

* Bot migration.

* Bump lib

* Bump lib version.

* Bump lib version.

* Update settings.py

* remove dead migrations ([`f649e5f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f649e5fbd727400060860c18ee8e39b06d970999))

* Make it safe if no events! ([`c3ef7b8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c3ef7b89711b9c6b4ce504c9ab94a087df25948f))

* Slight cleanup of launch page. ([`eadd57e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/eadd57e1fd8ac51385497b10eb1d71926186dd79))

* Update launch_detail_page_mobile.html ([`2ff5e34`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2ff5e34c84ae2f651ea773a67c41cf89bbd09754))

* Fix date format for Road Closure ([`3c6fb0d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3c6fb0d455e160278934da13df25786207790cd3))

* Fix issue with events 404 and lazy reference for LaunchNotificationRecord ([`a704457`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a704457d8d3b615798e9f608ac0d3ae87964381f))

* Fix duplicate news notifications on iOS ([`a2a5354`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a2a53546bd22f88e743981693564d3e58fe117f1))

* Use RBA from LLAPI ([`799a02f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/799a02fd3447bf391256a8903a318fb60b0e8965))

* Fix for updated Cameron date format. ([`4368b74`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4368b741e215f76ac4708d442ae909b01673a330))

* When its asnyc - use async. ([`1a6c747`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1a6c74770b82060ef1cb83d3c28722a13a388438))

* Adjust throttle. ([`bb4b818`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bb4b818f3cdd622f4506b4c0f5e9e847140df83e))

* Fix events/news notifications. ([`a3fe23f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a3fe23f48babd994701dc369ffd6e0c554c2a9aa))

* Update discord.py ([`3251907`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3251907f7b81de4e652bd4df41a7d0a9d08c4df8))

* Cleanup async notifier code. ([`90ddac5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/90ddac57e86924ba3cd207a745156a240307d9e8))

* Adjust launch status discord message. ([`c45d9fb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c45d9fbdc179abcafee31dcfc477d77c43d04885))

* Use new status field. ([`19eb371`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/19eb371a21b2cf0b536d3f41ae48eeaa16fd55d7))

* Update other usages of full_name. ([`de13acb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/de13acb880930becdf0b24f6a5f733c679527ea0))

* Update for Launch Status changes. ([`d214c17`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d214c174fbd617391b772cc49f475355cab9e3d3))

* Bump to latest lib version. ([`461e153`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/461e153c13349974eb6202bd132a59503ebeee6b))

* Fix test. ([`b37a325`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b37a3255543fc8d6bf378096a76ba7694a6c2918))

* Bump to new LL version. ([`ec87b73`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec87b73acea43a3a3200f4ba025c852f7403b92f))

* Remove sync, move digest to query local. (#191) ([`40d8de3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/40d8de3c45c6ff91ef367228f16a7dc7d8086fe8))

* Fix some issuse handling Twitter subscriptions. ([`715c60d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/715c60d5b9ee7b1f9043eac9ee15b2926f9a6db3))

* Add Corn Ranch Texas to the Texas notifications. ([`0cde281`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0cde28174e892f184aaa1142f3a38f683fc0ee2c))

* Update launch_detail_page.html ([`500e179`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/500e179590f639225fc32378cec4bce9f433f464))

* Update launch_detail_page.html ([`8292f7a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8292f7ae6ab0b959a967f55cc64efb5e69a90ea7))

* Adjust Related News location - error handling. ([`cabebda`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cabebda67fbfce5787cea59a8ea1ba9e46672b5d))

* Update tasks.py ([`1d6e7eb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1d6e7eb6c9f1e22f42b644bffa3de7a1ec130411))

* Test new periodic task method. ([`9dfb649`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9dfb649e3825041ad05bbe02967796dfb7ccbe5f))

* Only run Road Closures every two hours. ([`221326a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/221326a6f1d6b6d14b8f3e43bcc0a6933072666c))

* Update launch_detail_page.html ([`014bd1c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/014bd1c21af7d49d746277019f746592745a5642))

* Handle bad error codes. ([`4c81f93`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4c81f9375529604999c35e36c4586856f9c4d458))

* Add better logging  - get closures every hour. ([`3e4dfa2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3e4dfa212ac57a77654ac2ed11320495ceaf0bb0))

* SEO Improvements ([`9140c7d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9140c7d2bc5eff8eff82c6a054351431a4dd02f8))

* Lock in req version - add logging ([`95d2c6d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/95d2c6d88c295125d21a553dcea4bffedf4f395e))

* Make roadclosure check every 6 hours. ([`6882c33`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6882c33e554f1be3cfd0d84a96803d7d9ca072c7))

* Update starship_detail.html ([`614fe2d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/614fe2d6059a4707306771606dbcdaeaca3345bb))

* Add app-adds.txt to URL ([`cb36274`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cb36274e8a0c3ea0b4a2f6b5e8e8011f2af4e334))

* Auto sync road-closures ([`0a2368d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a2368d7d540ff112c63118f75cf26f4533e25e3))

* Add Starship page to web. ([`141fbc7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/141fbc7d8dc6a8b241724bb5cd4434b1b05c0985))

* Pin Vine dependency. ([`0316b10`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0316b10296729976b17e68c22da864622ee61d13))

* Deploy FCM v3 notifications. ([`b5a8be5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b5a8be56f827463459a634992b99352f9f7d74e1))

* Fix typo issue. ([`6b426ba`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6b426ba83af17c9f60c910d119d6fae388357239))

* Update prod.txt ([`73994bc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/73994bc87da1ac45fd108333d821aeefac6758de))

* Fix a derp. ([`307481d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/307481d2c7777fa072a6b0aaa3d9be991c0f5bd7))

* Bump LL lib. ([`44cd691`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/44cd6915ffa9723ad8302478e218ae953a4b1f40))

* Update prod.txt ([`484ab49`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/484ab49ed0df6ac5649f29f260844a2631838b57))

* Use latest LL lib. ([`163aed4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/163aed4eadd534749c2edbe616e79b5eee93369c))

* Update to latest LL lib. ([`726e50f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/726e50f327d81eb7acf118a91ebdb3e84f9c4f47))

* Update urls.py ([`1147f59`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1147f5937a9eb55940c5fec172aceb42db76daa4))

* Fix issues with subscribing to news. ([`ab1af83`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ab1af835590cae8253418dc7f6944ba0012d4729))

* Fix issues with bot. ([`7d03cc5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7d03cc502e23f3f15413c7ee4daa500c0a873258))

* Adjust notification text. ([`b3b5559`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b3b5559521e954b7af1193935afc3c41d346be83))

* Small fix to news sync. ([`8841d69`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8841d692600b074b80272a48f471377357a4e1fd))

* Fix related news. ([`3fe5838`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3fe583891b63130c3f705a6d3db9a51a152fa169))

* Update horizontal_news.html ([`162d0f9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/162d0f9b25b5401059e39cc53a554010a0705516))

* Create migrations and move objects (#190)

* Create migrations and move objects

* Update horizontal_news.html

* Remove NewsItem

* Update records as needed.

* Remove articles first. ([`cb24c9b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cb24c9b26aa280fb1e765bb401de2aa538958147))

* Import News to Article. ([`13704ff`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/13704ff61166e6c8a2a90d12d216ebbc4bfeb516))

* Update Discord.py ([`d6268f8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d6268f866ca0defc6a0584b05a3e5d72d6058b2e))

* Update Jenkinsfile ([`3d3a99b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3d3a99b5f08cc320c4a7567fd9b6b8481438dac8))

* Update Jenkinsfile ([`5d7e761`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5d7e7610a28dc2e61c30cbbd15d58ae63bd503df))

* Update Jenkinsfile ([`9b02f5b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9b02f5b400324938f7afe37a17a20c4529037233))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`486b888`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/486b888a8feb70dc13622b47c714a93c8da6b058))

* Add production images to DO (#189)

* Update Jenkinsfile

* Update Jenkinsfile ([`0144398`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/01443989e0153346cf83d1941294b02425820acd))

* Update Jenkinsfile ([`348542e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/348542e6be080c952fc663d5091d93709446734e))

* Adjust Stale Checker. ([`6188960`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6188960c9554cef6c53aa630b4d88e74df3651e8))

* Feature/update discord (#188)

* Update Discord.py and migrate code.

* Update notifier.py

* Cleanup.

* Wrap up Discord update.

* Update common.txt

* Wrap up discord upgrade. ([`3bc5a3e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3bc5a3e601709ff31b12c8eb888c3a29274c965e))

* Fix backend cache ENV. ([`7afcce9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7afcce9657b2aa5062b123c37e3ceb0e4a9bd639))

* Revert &#34;Add debug toolbar.&#34;

This reverts commit 1295f9dbb0404c7dd4fd9c54b6c342004262c02f. ([`04fd980`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/04fd9803a2cd6e2a913fbeeca94826f8453c3320))

* Add debug toolbar. ([`1295f9d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1295f9dbb0404c7dd4fd9c54b6c342004262c02f))

* Add BETA APIs. ([`3d00c8a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3d00c8a12fd3ffc7b6303d8a36d63e6b5ae0f001))

* Update prod.txt ([`16cc54f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/16cc54f85d61a69f802b414a329e9f95187b3e03))

* Bump LL Release (#187) ([`1e8b8b7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e8b8b713d51961fe12ddcff6fcd046bf06a8b1b))

* Bump release version. ([`1cf868f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1cf868faa5bf9ba73dd10dab82f8fef2a96570d5))

* Serve asset verification. ([`05a6132`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/05a6132a4eec35cee1000ed57cf2fc659e9ed941))

* Update prod.txt (#185) ([`4fada29`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4fada2935527039606a0fdd80b1a4d2d11fd8db8))

* This will prevent repeat posts of stickied reddit threads. ([`fe80fd0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fe80fd074e0ea0164531b3510c6b8aa5a3948b0d))

* Make default priority 10, fix bug in expired old tasks. ([`c4117b1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c4117b18719adf599d3dbf62484bb37dec7050e1))

* Check for in test mode. ([`82f1643`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/82f16438d454395db7759be29360c952f9f32e2f))

* Update notification_handler.py ([`5698744`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5698744f9d02419898167710f3d396c00e9bc03e))

* Manually import tasks. ([`86e33e5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/86e33e5a8c740a296ef3e923482aaf6fbb708c0a))

* Apply Throttle Changes (#184)

* Split requirements for dev, use new endpoints.

* use b1

* Try to fix build requirement.

* COPY requirements folder.

* Update Jenkinsfile

* Update Jenkinsfile

* Update to prod release. ([`3cac6e8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3cac6e8131498f911cb3700c5fc352007d9840da))

* Add caching to web pages. ([`f2e7fda`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f2e7fda295db55b78f56e697db2d901ce7386a19))

* Add ENV for Cache. ([`9984b1c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9984b1c88983cc52d523b746d31121e36db0f161))

* Update settings.py ([`5a5d809`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a5d80959de7fb2f6ff7e2891576facaa8578f95))

* bump version ([`9deb29c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9deb29ca870976c4e113f28517104d5bf47350aa))

* Bump LL version. ([`2a380f2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2a380f2d80cf300897a104be3e1486a282f523d6))

* Update default throttle and discord invite. ([`5234a54`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5234a5429349b1466c481622f7169b7dc5ec7b46))

* Adjust detail page layout, include new ll version ([`e4142a4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e4142a4f810d9199ae78f274eec00f4e12d31f18))

* Prevent multiple notifications at a time, smarter update notifs. ([`81597e6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/81597e6eaea2087aa5369e2847a17b9c62eabe4e))

* Update launch_detail_page_mobile.html ([`e2a45e4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e2a45e4c9055c0df81221ef8e3329b90c3715fc3))

* Add some extra URLs. ([`fe28f7d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fe28f7d48f43496b48912e67f9458e5dd181a7d6))

* Mobile friendly views. (#180) ([`7e2ddba`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7e2ddbad1d29ad61683973d9c151b57460c2d320))

* Dont delete channels on error. ([`e217d12`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e217d129fd11154e448f71e44a9e3e66bb2f127f))

* Add Google tracking code. ([`85cf2e9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/85cf2e9b12989bb161f4e72cfb48b8d5b90bafd7))

* Run sync more frequently.

Every minute get the next five in GO
Every minute get the next five in TBD
Every minute get the next twenty five.
Every other hour get the next 100.
Every night do a full sync. ([`dc90983`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dc90983c655bfebf42f1dacecc53ee6defb4505a))

* Use hosted pypi instead of SSH. (#179)

* Remove SSH key, use pypi.

* Update requirements.txt

* Update Jenkinsfile

* Add index URL.

* Update Jenkinsfile

* Update Jenkinsfile ([`24c5d8d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/24c5d8ddc1c24a0446cc3f30f46dd7d879885db6))

* Avoid using Docker cache. (#178)

* Run Docker Build without cache.

* Update Jenkinsfile

* Update Dockerfile ([`935b8e1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/935b8e1844a5aba1612291e876b183ddd0a1bc26))

* Update buffer.py ([`9053aa1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9053aa18d0c86bb2ac3110c502c256f1a14374c1))

* Handle connection errors gracefully. ([`13a7814`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/13a7814ae28424e5946127e8c437d2f9593eb3e6))

* Finish sending News ([`9f35a92`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9f35a9246f54a041576902c7b3ef8c3dde5820cb))

* Update news_notification_handler.py ([`7382f2d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7382f2d4f96fa253061e5d928eb8505ea192e3ae))

* Post featured News Articles to FB and Twitter ([`ea52687`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ea52687b6d28a6ba362e1f218df04b02cb04a6bf))

* Add Rich Media (#177) ([`256181b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/256181baf00bbfb860c4bcef1c633981569108aa))

* Allow older items to be notified. ([`d7c4358`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d7c435883337bba29d83e23f7922d3c3d372b68d))

* SLN-S-123 Split LL API (#176)

* Move unit tests to /bot

* Decouple API module.

* Update Jenkinsfile

* Update Jenkinsfile

* Fix missing setting.

* Fix test silliness.

* Update Jenkinsfile

* Pass SSH key into build.

* Update Jenkinsfile

* Update Jenkinsfile

* Comment out Discord notif - skip tests, copy key.

* Comments don&#39;t work apparently.

* Update Jenkinsfile

* Update Jenkinsfile

* Update Dockerfile

* Update Dockerfile

* Update Jenkinsfile

* Update Jenkinsfile

* Properly use build arg.

* Update Dockerfile

* Update Dockerfile

* Update Dockerfile

* Update Dockerfile

* Update Dockerfile

* Running it back!

* Update Jenkinsfile

* Update

* Update Jenkinsfile

* Try building image now.

* Patch it up!

Co-authored-by: Caleb Jones &lt;ca.jones9119@gmail.com&gt; ([`aaf78fd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aaf78fd2c5ebeeca562bd4375928edf67e2d7c8b))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`c798181`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c79818169ee9d98a448a11e071d8fe7f012c02d1))

* Fix Issue with Infographic. ([`67d7749`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/67d77496b126b1225178487c0b6f2599d3a02d58))

* Update run_astro_flight_checker.py ([`2077ce4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2077ce4f84f4a45fcf23ed84cd176ce246d73ab3))

* Add Geoff&#39;s Patreon to launch page. ([`dba64c7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dba64c7450ba117dab50698aeb5f7e044fa054b7))

* Fix font issue on Firefox/Safari ([`0efe8fa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0efe8fac7dc4ad853aec4edd4227c81a4d8cf1c7))

* Update Jenkinsfile ([`3783ad8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3783ad8d8443f9b8ede75d9c06b775ae769656d0))

* Update Jenkinsfile ([`6a15d20`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6a15d20cdc98e713a0214c9c123e8d13f653b2b9))

* Update Jenkinsfile ([`0490ef7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0490ef7e38f3719f8173154e0e52d8d24392dc81))

* Try to get this working. ([`c14c657`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c14c657b86c5e7ea062127bd8beb84fc347a758d))

* Update Jenkinsfile ([`d167e89`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d167e89248bd45048723f81ba3fe30bd78159c90))

* SLN-S v3.5.0  (#173)

* Create baseline 3.5.0

* Fix base.

* Cleanup duplicates.

* Fix tests so build runs.

* Sanitize URL

* Fix docs.

* Fix build bug.

* Limit offset to 10

* Add a few details to Launch page.

* URL Improvements (#171)

* Add a few details to Launch page.

* Rich previews info for InfoURLs and VideoURLs

* Allow some settings to be overruled via environment variable.

* Update settings.py

* Small tasks update.

* wip

* Fix issue with common serializer.

* Add a mechanism to disable notifications for Launches. (#174)

* Add default image to Events. (#175)

* Small changes to LaunchList serializer.

* Adjustments to serializer structure.

* Performance fixes for DockingEvent

* Test commit.

* Update README.md

* Performance increase for expeditions.

* Astronaut performance.

* Config performance.

* Spacestation performance.

* Spacecraft Performance.

* Spacecraft performance.

* Launcher performance.

* Docking Events, Events, and Launch performance.

* Add in Docker stuff.

* Small change. ([`1608233`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/160823362ac0ab65cf2330df89e67edbd0f98502))

* Added a script to remove any re-used astronaut flights (#172) ([`be42d84`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/be42d84304dbf6d53daa552a51515d5de8537a8d))

* Update Twitter URLs ([`c44d8dd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c44d8dd2004235fdc9be70cc191fbe09c1058f5b))

* Fix a small layout issue. ([`1e2c88d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e2c88ddb824a7fe251b69c6845707344d1745c8))

* SLNS-118 Improve Launch Details (#170)

* Update launch_detail_page.html

* Update launch_detail_page.html ([`6ab9803`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6ab9803e2bd9a627cfda08d1ed3fd16f0999b896))

* Update launch_detail_page.html ([`48b73f8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/48b73f893cc83c6f10a81180b9788b39c855f70c))

* Update models.py ([`d8cb746`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d8cb746a128e88a087e2a46be8f1218fe76afe7a))

* Add ID to related-news for linking. ([`8ae5e8e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ae5e8ee6c5dc8c7fc15a6e1cfad737fb2bdb3d2))

* Fix character length issue with mission.description ([`d0ae743`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d0ae7433053329ed2d8bd978eebce186976846d3))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`6b85a87`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6b85a876382825a24edd9a70d193be8abddd1db5))

* Fix issue with static tags not loading. ([`9097029`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/90970295c08eb8b469219adf42e83e1605c1751b))

* Fix failing tests. ([`4f0e882`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4f0e882fce4cc924bf456d11381b45730d5d8f74))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`feec728`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/feec72833908b0008daf4a0122f54fdacb3bcd3c))

* Clean up some dependencies - fix up some issues. ([`8094f64`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8094f64843eb9ce45828f27d3c7f7daada2233eb))

* Update Jenkinsfile ([`3cc8ffe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3cc8ffece2fd7cf9cc5db7bafe74763df0dfc21a))

* SLNS-113: Add first flight to astronaut and launchers (#169) ([`a628119`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a6281195fa690db7eed2764b81076fe52435b7cc))

* SLNS-86: Add image url to spacestation expedition serializer (#168) ([`fb612e5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fb612e5afe13359841080460e9b99edd85e0e5dc))

* SLNS-112: Add last_flight and last_launch_date to more place (#167) ([`2acfa18`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2acfa187c1b3c589e16a5ee1d9f8befcb75e8367))

* SLNS-111: Add last flight to astronaut and launcher core (#166)

* SLNS-111: Add last flight to astronaut and launcher core

* Caching

* Add regex that actually exists ([`58723df`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/58723dfba41640c69c101f7a2fd3628b46cb96b6))

* Update nginx conf to allow larger file uploads. ([`6ecb17d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6ecb17d710ad1bfcd96ce9673aacd9da597fb0b5))

* Fix Jenkinsfile syntax. ([`cf6dd0d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cf6dd0d88a92014e0c0efdc74446e2b06cfe16f3))

* Update Jenkinsfile ([`73ebb40`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/73ebb40ba0e8d7aa11901c186dc9280d72920ece))

* Add related news. (#165) ([`dd86b89`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dd86b896bccc9c30f0e19e76b14c66e06edefbe5))

* Feature/sln s caching (#164)

* Add cachalot and memcache

* Update requirements.txt

* Sanitize branch name

* Update Jenkinsfile

* If debug allow any hosts.

* Add 60 second cache. ([`eee2514`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/eee2514a72b80f3ae23ddb211a5d2fe39e1d455a))

* Add MakeFile ([`49cdbb3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/49cdbb39a6e813f54d7da9a4a5e48a64741b9dc5))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`283be8d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/283be8d4929d810664d6635209fa7215776d2527))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`87a2ca2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/87a2ca254d9b298d470588601c2624d4a9c0f1da))

* Fix Periodic Tasks ([`a25e416`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a25e416759130ff5662fdf3de5a8988bfbe798c4))

* Docker deployment for webserver. ([`23ec3fd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/23ec3fd369801b82bdc2c826357fd3d16ab5404b))

* Change Broker URL ([`d70e617`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d70e617a93d6ce7540827e8638cfd5e9385ccf36))

* Add corsheader app back. ([`6d0efb2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6d0efb284dce4a68815804db6eedc7401442deff))

* Use test config to run Django Tests then drop in proper config. ([`76aca9f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/76aca9f12b5422e7a9ec71015f5369d63129cac8))

* Update Jenkinsfile ([`293519d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/293519db27ff147bdc35b0c5d5224b6183a65258))

* Update Jenkinsfile ([`5a1cffe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a1cffe37b3831ba82b530e29645994e99fbb572))

* Add Patreon stuff to places and reorganize About Us (#163) ([`4cb0358`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4cb035879ea4f1e139a307cc4bfa3383dc278705))

* Dev (#162)

* SLNS-69: Years orbital launch attempt count

* Address PR comments

* SLNS-70: Agency consecutive and total launches (#127)

* SLNS-70: Agency consecutive and total launches

* Add related

* Consecutive launch fix

* SLNS-71: Vehicle stats (#128)

* SLNS-71: Vehicle stats

* Consecutive launch fix

* Address PR comments

* SLNS-74: Last flown core stats (#131)

* SLNS-74: Last flown core stats

* Cleanup

* Use first()

* Return mini launch serializer instead

* Fix for long names.

* SLNS-72 Agency Landing stats. (#138)

* Add landing stats to 3.4.0

* Address PR comments.

* Make cache timeout one hour
* Use Django Queries where possible
* Add consecutive_successful_landings.

* Remove some unused imports, add more stats, add location to landing_location. (#142)

* Fix logging issue.

* SLNS-73 Vehicle Stats (#144)

* Rename Previous Flights, add total counts, add launcher landings.

* Fix issues found via tests, update tests.

* Use v1.3 of SNAPI - automatically mark featured items to be read. (#145)

* Add Consecuctive Successful Launches and reformat/fix pep8 (#146)

* Make the thing work

* Update Jenkinsfile

* Update Jenkinsfile

* Update Jenkinsfile

* Update Jenkinsfile

* Update Jenkinsfile

* Update Jenkinsfile

* Update Jenkinsfile

* Update Jenkinsfile

* Last time and im going to bed.

* Back at it again.

* Ughhhhhhhhhhhhhhh

* Is this it?

* Dont try to remove docker containers with what would&#39;ve been a unique name anyways.

* Final change. ([`b91cc9c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b91cc9c9319d437f52a9e87142b8ca1e67c7e6a1))

* Jenkinsfile work for Docker Builds (#160)

* Jenkinsfile work for Docker Builds

* update ([`43848f6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/43848f67472b6a5ba99dbf2ff8498f473821a2e2))

* Update README.md ([`9445430`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9445430a6425d81d32aa2b6aa3bfae35a29ebf6c))

* SLN-S Dockerize (#158)

* Initial work to support Docker containers.

* Update docker-compose.celery.yml

* Update requirements.txt

* Downgrade psycopg2 to 2.7.5

* Add Installed apps back to requirements.

* Finalize initial Dockerfile. ([`0c86df6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0c86df64360045e5719ab55d6b564e2a36ae5cbb))

* SLNS-98 Add CORS Support (#156)

* Add CORS django library.

* Small changes to News to sync last 50 articles in case of changes or added relationships. ([`0e6b87a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0e6b87a55175edbdb6c6611bd58d57806ea66847))

* Add related news to Events. ([`f382fb7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f382fb7ae8f9367784f919cd6db16a669bcff5f8))

* SLNS-90 Launch Overhaul (#155)

* Add Launch Database, rework some custom schedule pages.

* Nearly complete.

* Woohoo! ([`77e2a3f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/77e2a3f5f077144a5e578a4db4bf4c20da6266ce))

* Add SpacecraftFlight object to DockingEvent. (#153)

* Add SpacecraftFlight object to DockingEvent.

* Return DockingLocation object.

* Return objects in a few more places. ([`2822a81`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2822a817025e64008487c31295fd62228a0c05d9))

* SLNS-93 Usability (#154)

* Initial start - move to smaller Ads and start implementing breadcrumbs

* Update index.html

* A few more &#39;niceties&#39;. ([`213a003`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/213a003a04e7067e849a6f65110d63024194b92a))

* SLNS-91 Sitemap Improvements (#152)

* Improvements to Sitemap file.

* Fix migration issue. ([`b575509`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b575509afc52a1cbf15ec874c4a00ead703d6cdb))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`14ac676`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/14ac67683a03914eaa6816b25a7c9aec0201ccb3))

* Dev - commit history (#151)

* SLNS-69: Years orbital launch attempt count

* Address PR comments

* SLNS-70: Agency consecutive and total launches (#127)

* SLNS-70: Agency consecutive and total launches

* Add related

* Consecutive launch fix

* SLNS-71: Vehicle stats (#128)

* SLNS-71: Vehicle stats

* Consecutive launch fix

* Address PR comments

* SLNS-74: Last flown core stats (#131)

* SLNS-74: Last flown core stats

* Cleanup

* Use first()

* Return mini launch serializer instead

* Fix for long names.

* SLNS-72 Agency Landing stats. (#138)

* Add landing stats to 3.4.0

* Address PR comments.

* Make cache timeout one hour
* Use Django Queries where possible
* Add consecutive_successful_landings.

* Remove some unused imports, add more stats, add location to landing_location. (#142)

* Fix logging issue.

* SLNS-73 Vehicle Stats (#144)

* Rename Previous Flights, add total counts, add launcher landings.

* Fix issues found via tests, update tests.

* Use v1.3 of SNAPI - automatically mark featured items to be read. (#145)

* Add Consecuctive Successful Launches and reformat/fix pep8 (#146)

* Make the thing work ([`23ab39d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/23ab39d2482a315541789052bfb72cbe36bcaa7b))

* Redirect insteap of 404 ([`db71f26`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/db71f260cefba3e2db3e930291d535ffc7a3eb4a))

* Update slug creation - fix vehicle thing. ([`13c6de2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/13c6de25ac8bf09641e38c92445b330420269edf))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`878038d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/878038d95d626ff7e4191c109cd6f32914c5c637))

* Update admin.py ([`989d8b2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/989d8b28b2110b99836b372778739bb7d988ae79))

* Update admin.py ([`fe0d7f0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fe0d7f0596cf9e3064be6e9f279d982524691700))

* Add status message. (#150) ([`9928a19`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9928a19af4edeb3fedb65397e8a6cc47050d7f4b))

* Dev (#149)

* SLNS-69: Years orbital launch attempt count

* Address PR comments

* SLNS-70: Agency consecutive and total launches (#127)

* SLNS-70: Agency consecutive and total launches

* Add related

* Consecutive launch fix

* SLNS-71: Vehicle stats (#128)

* SLNS-71: Vehicle stats

* Consecutive launch fix

* Address PR comments

* SLNS-74: Last flown core stats (#131)

* SLNS-74: Last flown core stats

* Cleanup

* Use first()

* Return mini launch serializer instead

* Fix for long names.

* SLNS-72 Agency Landing stats. (#138)

* Add landing stats to 3.4.0

* Address PR comments.

* Make cache timeout one hour
* Use Django Queries where possible
* Add consecutive_successful_landings.

* Remove some unused imports, add more stats, add location to landing_location. (#142)

* Fix logging issue.

* SLNS-73 Vehicle Stats (#144)

* Rename Previous Flights, add total counts, add launcher landings.

* Fix issues found via tests, update tests.

* Use v1.3 of SNAPI - automatically mark featured items to be read. (#145)

* Add Consecuctive Successful Launches and reformat/fix pep8 (#146) ([`76fb80e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/76fb80ea84b59ef628ec6c87a119449cc66369f6))

* Fix THEN issues - COME ON! (#148) ([`2899594`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2899594f2e578b33f63088c2d7570c8225ab3789))

* Dont say &#39;launch launching&#39; in the same sentence. ([`d6adee0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d6adee0e6c92d108b2234169e79c1b6502dc5efa))

* Fix THEN issues - COME ON! ([`db1ab3c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/db1ab3c1fda1c9bb1a97d212be95af87cc5122bc))

* Dev  (#147)

* SLNS-69: Years orbital launch attempt count

* Address PR comments

* SLNS-70: Agency consecutive and total launches (#127)

* SLNS-70: Agency consecutive and total launches

* Add related

* Consecutive launch fix

* SLNS-71: Vehicle stats (#128)

* SLNS-71: Vehicle stats

* Consecutive launch fix

* Address PR comments

* SLNS-74: Last flown core stats (#131)

* SLNS-74: Last flown core stats

* Cleanup

* Use first()

* Return mini launch serializer instead

* Fix for long names.

* SLNS-72 Agency Landing stats. (#138)

* Add landing stats to 3.4.0

* Address PR comments.

* Make cache timeout one hour
* Use Django Queries where possible
* Add consecutive_successful_landings.

* Remove some unused imports, add more stats, add location to landing_location. (#142)

* Fix logging issue.

* SLNS-73 Vehicle Stats (#144)

* Rename Previous Flights, add total counts, add launcher landings.

* Fix issues found via tests, update tests.

* Use v1.3 of SNAPI - automatically mark featured items to be read. (#145)

* Add Consecuctive Successful Launches and reformat/fix pep8 (#146) ([`838d113`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/838d11381dd47326252d794b355dc1066f3b03b9))

* Remove duplicates from SF objects. ([`1e406b0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e406b0f2f419ec8ce19a263ddffd4eefc0642c0))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`61f9415`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/61f9415739000a41cddc17e10c1aacd1697b2adc))

* Adjust Event notifications. ([`73c0692`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/73c069234bdfa669be302837065a7e6b2d3b708e))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`d5c95d1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d5c95d182be2f90b0a0f1d0518744df19fc36a5c))

* Update reddit.py ([`78dc815`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/78dc815d6bdb2d01f85a963e0820f8ce17e2ddee))

* Add a management command for importing unused launcher configurations. ([`a9b2c7d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a9b2c7d1c88c158e6c1af736eaf6d11173c35372))

* More filters! ([`47c19c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/47c19c2ce477777760625169e95ba9880e2d3683))

* Set theme jekyll-theme-slate ([`7965819`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/796581918ddd6e949850a3f33efb0ab984b0744d))

* Add logging level via config. ([`4dc67ee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4dc67ee8956e347cd4e78ac87541c798f4bb418c))

* Fix description ([`7983af9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7983af9e3230388d3fd430e39f310988e16c5351))

* Update Bot notification channel. ([`5d38187`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5d38187c14b2c3a61375da56aef853116eae1895))

* Fix linebreaks in events. ([`e0d354f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e0d354f6b99987d0c2fcb47ba4452226bcb5e337))

* AWS Endpoint ([`e8c988b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e8c988bfe5c31f0c3cf16a75914d7f10a651cf90))

* Dev (#143)

* SLNS-69: Years orbital launch attempt count

* Address PR comments

* SLNS-70: Agency consecutive and total launches (#127)

* SLNS-70: Agency consecutive and total launches

* Add related

* Consecutive launch fix

* SLNS-71: Vehicle stats (#128)

* SLNS-71: Vehicle stats

* Consecutive launch fix

* Address PR comments

* SLNS-74: Last flown core stats (#131)

* SLNS-74: Last flown core stats

* Cleanup

* Use first()

* Return mini launch serializer instead

* Fix for long names.

* SLNS-72 Agency Landing stats. (#138)

* Add landing stats to 3.4.0

* Address PR comments.

* Make cache timeout one hour
* Use Django Queries where possible
* Add consecutive_successful_landings.

* Remove some unused imports, add more stats, add location to landing_location. (#142)

* Fix logging issue. ([`61ec57a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/61ec57a3c44f31292cac92c17dfa31eaf1c1a91d))

* SLNS-81: Jenkins integration (#141)

* SLNS-81: Jenkins integration

* Pylint

* Don&#39;t fail on pylint

* Parallel? ([`e67fb74`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e67fb74cbad0175c4a986026577afa596456c2ec))

* Fix some potential issues. ([`82e5998`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/82e59985916464a651596ef84ccdfc2ceb9e8c3d))

* Update example config. ([`e2b3330`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e2b3330404e792db44de9d79c936466a32eda94a))

* Add memchached to requirements. ([`b390fea`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b390fea1a497f7cf9f168eed50d47788319ecea5))

* Add example config.py ([`5aba715`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5aba7156d6f83aaec5b62c9cc8200f75c5a57d0e))

* Don&#39;t update manufacturer with LSP ([`58bff38`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/58bff38f802c267fa14b1da8fabc2ed84eb4a0be))

* Merge 3.4.0 changes back into master. (#139)

* SLNS-69: Years orbital launch attempt count

* Address PR comments

* SLNS-70: Agency consecutive and total launches (#127)

* SLNS-70: Agency consecutive and total launches

* Add related

* Consecutive launch fix

* SLNS-71: Vehicle stats (#128)

* SLNS-71: Vehicle stats

* Consecutive launch fix

* Address PR comments

* SLNS-74: Last flown core stats (#131)

* SLNS-74: Last flown core stats

* Cleanup

* Use first()

* Return mini launch serializer instead

* Fix for long names.

* SLNS-72 Agency Landing stats. (#138)

* Add landing stats to 3.4.0

* Address PR comments.

* Make cache timeout one hour
* Use Django Queries where possible
* Add consecutive_successful_landings. ([`7ff8312`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7ff8312b313a8a4d57625627d1ce51354862a216))

* SLNS-79: Expose more primary keys for easier syncing (#137) ([`293a9e1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/293a9e17ed571f7c5f8f72106e4a2274ddbcf18c))

* Bump django from 1.11.22 to 1.11.23 (#136)

Bumps [django](https://github.com/django/django) from 1.11.22 to 1.11.23.
- [Release notes](https://github.com/django/django/releases)
- [Commits](https://github.com/django/django/compare/1.11.22...1.11.23)

Signed-off-by: dependabot[bot] &lt;support@github.com&gt; ([`23ff116`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/23ff116ef95de9de42ea7678f0ae31ac7e995474))

* Fix issues with launch_agency rename. ([`f415af6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f415af6e0ce5aad22d01e897ed114957c549b7d5))

* Avoid redirect. ([`d1ed275`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d1ed2756cffb7c6b2feb2bc57b49e7662ed81cc4))

* Fix image_url. ([`f889407`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f8894070ae1f420a6691f4affcd9f934ca7f0783))

* Fix silly things not tested properly. ([`2a693b5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2a693b5ccc6d2564a255e25df38df10f4e277f9e))

* Fix issue with old related fields. ([`1a0b028`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1a0b02873a77691f3933b87538d1f0a73842a4ac))

* Fix another small silly thing. ([`1e92291`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e92291dac714aa2d33fa5c3cdcee51ccf876c86))

* Fix this silly thing. ([`fb1dd7f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fb1dd7fbed95ba2ccbd4ff7b21f31cf17ff66cc5))

* Fix merge issue. ([`6489d75`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6489d7560e8e3ba62640028612be2ddd2fb4f107))

* Update unused requirements. ([`9687d3f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9687d3f7177a2c4d24e9245ca3a478be10bdf805))

* Dev - Fix for long names. (#135)

* SLNS-69: Years orbital launch attempt count

* Address PR comments

* SLNS-70: Agency consecutive and total launches (#127)

* SLNS-70: Agency consecutive and total launches

* Add related

* Consecutive launch fix

* SLNS-71: Vehicle stats (#128)

* SLNS-71: Vehicle stats

* Consecutive launch fix

* Address PR comments

* SLNS-74: Last flown core stats (#131)

* SLNS-74: Last flown core stats

* Cleanup

* Use first()

* Return mini launch serializer instead

* Fix for long names. ([`4873408`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/48734084ee9444502f52b2164159eb9242c97da7))

* Merge 3.4.0 in progress work to master. (#133)

* SLNS-69: Years orbital launch attempt count

* Address PR comments

* SLNS-70: Agency consecutive and total launches (#127)

* SLNS-70: Agency consecutive and total launches

* Add related

* Consecutive launch fix

* SLNS-71: Vehicle stats (#128)

* SLNS-71: Vehicle stats

* Consecutive launch fix

* Address PR comments

* SLNS-74: Last flown core stats (#131)

* SLNS-74: Last flown core stats

* Cleanup

* Use first()

* Return mini launch serializer instead ([`fdfe5d4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fdfe5d4e671490f26cb03194333f734008639a40))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`fe66d86`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fe66d864cf0c3e132239cdbc93f1c85d68bee380))

* Add map images to serializers (#132) ([`8f9a9f5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8f9a9f55c9d0d6265b653290eb091e6fc1a82357))

* Update launch_event_tracker.py ([`14fce2b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/14fce2b51495dba9b87c7e726201f80f40c0a50c))

* Fix some filter issues. ([`f8691a1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f8691a1fc35443a2fd28f80711815681c45b0b64))

* SLNS-78: Add LSP to launch and move lsp on rocket to configurations. (#130)

* Rename &#39;launch_agency&#39; to manufacturer.

* Add new launch_service_provider and deserialize from LL

* Add serialization for new field.

* Seriailizer work for Launch Service Provider

* Fix 3.4.0 and serializers. ([`686fd4f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/686fd4fd57efdf52cc61d2cd7f9cfbf930cbec10))

* Fix link upload. ([`01fe4fe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/01fe4fe1ed25139675a030616d9d1db3a8482bf2))

* Fix issue with float conversion. ([`0e7d91e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0e7d91e8ed6ab9b60e4cb2031f0b125053575dd7))

* Social changes. ([`12fb9ab`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/12fb9abebea20c16b8f7389ab9627f1513b245a5))

* Social changes. ([`8cbbfdc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8cbbfdcc8b3e111f8b3c9c9d405cec43ea5f50df))

* Social changes. ([`7aab9fe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7aab9fea99f2426fba12d63173bcd50a4d55d47a))

* Rename 3.3.1 to 3.4.0 ([`60411c1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/60411c1a9b3fd04426ddbbc3a9fe2560ca5919ff))

* Adjust pathing. ([`71e1850`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/71e1850f40946f21810c6b2d2ed1860344e13c8e))

* SLNS14/SLNS15 Add StaticMap to API (#125)

* Add map_image for location and pad - get if None.

* Update models.py ([`cb773f4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cb773f4a8094b4b639a30cb8f9427dcfe6d18c59))

* Add link to FB ([`a085573`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a085573261c0ed69b6bcabc40c4914a1623dc757))

* Save notification record between sending notif... like I do literally everywhere else. ([`3315575`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/33155756a4354049fa4cd406a3f48a22cc9a3f77))

* Use truncatewords and better fitlers. ([`9928529`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/99285291dbb479e5fc30f03f4a5fb4bd043dcce4))

* Update Meta data. ([`bcb4009`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bcb4009caab9b3bc609ff3368cb856f624e3f15c))

* Small bug fixes. ([`86fefb8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/86fefb88732024dc073f9e0c2e563cb020f184a6))

* Fix a bug ([`1dbaab1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1dbaab18112d8f026f18fd6362e2c3b3d8df3467))

* Some small fixes. ([`a64465c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a64465c842113f24b80e731187503a82d4946d5b))

* Implement Buffer API calls - replace Twitter. (#124)

* Add requirement to local buffpy

* Implement BufferAPI ([`0a23913`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a23913e382dc3268d8f1f0c3ca721126dc63186))

* Update event notification ([`9d2cd07`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9d2cd0734f5ecce93f67f805f250841c82241f10))

* Last six hours of events on main page. ([`ab8c49a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ab8c49a24ddf85a28e95c673fe2c5b396d4446a5))

* EZ way to translate timezones to local? Hello? ([`7feaf3d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7feaf3d7ba52b59515190aedfbd697b32bdb7148))

* Delete Hyperbola-1_User_Manual.pdf ([`617224c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/617224c7ea41c5b4262107badb5cea7fcc27aee0))

* Implement GDB infographics and custom images. ([`826fc38`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/826fc3868b95148d0b71e42fd5ab37b50bc3ab31))

* Bump pyyaml from 3.12 to 5.1 (#119)

Bumps [pyyaml](https://github.com/yaml/pyyaml) from 3.12 to 5.1.
- [Release notes](https://github.com/yaml/pyyaml/releases)
- [Changelog](https://github.com/yaml/pyyaml/blob/master/CHANGES)
- [Commits](https://github.com/yaml/pyyaml/compare/3.12...5.1)

Signed-off-by: dependabot[bot] &lt;support@github.com&gt; ([`84a3b66`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/84a3b663e570f99e4306d909112e5ec0f6e2db82))

* Bump urllib3 from 1.22 to 1.24.2 (#120)

Bumps [urllib3](https://github.com/urllib3/urllib3) from 1.22 to 1.24.2.
- [Release notes](https://github.com/urllib3/urllib3/releases)
- [Changelog](https://github.com/urllib3/urllib3/blob/master/CHANGES.rst)
- [Commits](https://github.com/urllib3/urllib3/compare/1.22...1.24.2)

Signed-off-by: dependabot[bot] &lt;support@github.com&gt; ([`3d0d689`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3d0d6891cd40277ecde8f100bcf775b66bcd9b32))

* Bump requests from 2.14.2 to 2.20.0 (#123)

Bumps [requests](https://github.com/requests/requests) from 2.14.2 to 2.20.0.
- [Release notes](https://github.com/requests/requests/releases)
- [Changelog](https://github.com/psf/requests/blob/master/HISTORY.md)
- [Commits](https://github.com/requests/requests/compare/v2.14.2...v2.20.0)

Signed-off-by: dependabot[bot] &lt;support@github.com&gt; ([`be7939a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/be7939a75a1b61b5ffffef5a827f325c1edfe77c))

* Bump django from 1.11.17 to 1.11.22 (#122)

Bumps [django](https://github.com/django/django) from 1.11.17 to 1.11.22.
- [Release notes](https://github.com/django/django/releases)
- [Commits](https://github.com/django/django/compare/1.11.17...1.11.22)

Signed-off-by: dependabot[bot] &lt;support@github.com&gt; ([`0eec9b1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0eec9b1d758f6830d43e8fceb43a12c81d56cec2))

* Bump djangorestframework from 3.8.2 to 3.9.1 (#121)

Bumps [djangorestframework](https://github.com/encode/django-rest-framework) from 3.8.2 to 3.9.1.
- [Release notes](https://github.com/encode/django-rest-framework/releases)
- [Commits](https://github.com/encode/django-rest-framework/compare/3.8.2...3.9.1)

Signed-off-by: dependabot[bot] &lt;support@github.com&gt; ([`0b6bbce`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0b6bbce9fe359dc2097939a69743319356589cb0))

* SLNS-55 - Custom FCM notifications. (#118)

* Rename Notification to LaunchNotificationRecord, add Notification for custom notifications,  implement handler.

* Custom notifications complete. ([`4edf43e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4edf43ed4c8c256013c8ac95f5d5ad69e932bf57))

* Fix sillyness with webcast live notifications not triggering and events embed. ([`ff88b45`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ff88b4551e60ec47cced643760e9293693332ea8))

* Add image and infographics. ([`c0074a9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c0074a9bfabf956166c16cd6ca584954e2a150b2))

* Patch the cache fix for other versions. ([`37c8dec`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/37c8dec53af65da063c635a4574e87168d522c6e))

* Dont try to cache image URLs ([`3093898`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3093898b0118dc19a068a5bbc3f811eb6d5adfea))

* Marke some more cards work better. ([`1e01e29`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e01e29390ce685885de44cc5c875cb9ea0444ef))

* Final Meta fixes. ([`7467ae8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7467ae83b5724713c7fbee54a1a1dca02d0c4b6a))

* Update launches.html ([`7ddb5af`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7ddb5afdf2e9a67244e44ac6e0390dd40de47ad6))

* Use Twitter card images. ([`cd08d26`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cd08d265ad07a6b5f8409db3c847dc15a8227a93))

* Fix isue with property tag. ([`4a7d400`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a7d4005a4e970c74fbae226f08f6339ab51654e))

* Adjust twitter image. ([`2cda6f7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2cda6f781bceea05a94736d33944917a40d0310e))

* Update Meta ([`6e448da`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6e448da4fcd28f5c0d71c7e2533f75fea90e25f8))

* Adjust description. ([`7d26b7b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7d26b7bc365f057b23dfff0e185ec883a4f4bac6))

* Try some things. ([`4fb9134`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4fb9134d5e23827b10651fc8c5bb2f54a3d7d8aa))

* its a png... ([`a0e14bd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a0e14bda443e7b685ec5bc78e9acb67b772a2f7e))

* SLNS-65 - Support GDB images and custom images for a launch. (#117)

* Support GDB images and custom images for a launch.

* Update test - fix some issues with slug and serializer. ([`2a514ee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2a514ee8f2e6f96785ec7fd082bcb6ffc80f1dc3))

* Adjust social image. ([`74046da`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/74046da71d3c97d264ff6e9609725145c490bb90))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`3bf999e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3bf999e54692e66539f0f7c2c72683d417a3abef))

* Add include_suborbital and mission__orbit__name filters to v3.3.1 ([`589660b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/589660baf073caa144f51e749adbf83eccb7e3a7))

* Add new default social image. ([`935ef90`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/935ef9006f7ae04b8a0a39cb159882a95489a740))

* Fix event button ([`fcabcfa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fcabcfa35c1a33a4bfd079aa76946880579a98b9))

* Adjust some margins. ([`1b0335e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1b0335eba8f2481570fe8a4782a7754cb154f9d2))

* Adjust images and spacing. ([`b5c4911`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b5c491157d7e81af3d3e74491f0460418357b42a))

* STOP DOING THIS INTELLIJ ([`9f5dda6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9f5dda67db4332b73fc0e7312fd2f456a0b2fe39))

* Update some coloring and fix broken links. ([`42c9931`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/42c99311855956b8428f3d7748ba09f79d30e52a))

* Add Events list and details. ([`e353937`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e3539374f820d5aa3f9ea037dc19754cbbf93eb2))

* Make actual next event show up. ([`eb042a5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/eb042a5ff878ad3767ebd287fab720851c85fa42))

* Update date on News item. ([`438960e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/438960ec135693449d44e113c4660ee32276d797))

* Derp ([`ad4ea13`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ad4ea13849e3d9d2a2344ec9b330ddac570eef6b))

* Add get_news management command and handled updated articles. ([`a430639`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a430639fd8cad2417f23451c93425a6743f2dc02))

* Add Launch/Events events ICS endpoint. ([`013d537`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/013d537328ac3ecdafb4d354f3cf5575ad4d9861))

* Make small cards modular. ([`70b33f4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/70b33f4ee9b6dcb3743b388e29196246f606b9c6))

* Fix ordering. ([`18f13d9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/18f13d9f59ace4f061beecd3df8361cd2e78aaa7))

* Double paginator ([`289c9fd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/289c9fd6935cd40155c0adde49e155dc51d5852e))

* Add upcoming/previous to launchers. ([`3f5d843`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3f5d8432e7b2f3fa27122456cf23028527e9018a))

* improve launches filters. ([`c158cd1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c158cd11ed90f3646184f107f648e0883be09a05))

* Edits to Twitter bot. ([`33112b9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/33112b93d19055f8486e6af8ce65aea2dce9832b))

* Update index.html ([`f2024e0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f2024e0124fc44119961fbe171a94ed1f2d5f135))

* Update index.html ([`1ed5dc2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1ed5dc2d984cd97f6176e02527c1095a50fa0576))

* Fix news Query to show the latest news. ([`fdb4c19`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fdb4c19d20415e6d19e83926d8549f02cc61ccc2))

* Fix to Google Play button. ([`46803b7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/46803b7d04a573ea4dcf7afca60a5616da6a49bd))

* Add event Discord notifications. ([`701a453`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/701a453b04daff445fdc4ed7e1c4b4b91724d686))

* Fix index and ad format. ([`7bed17f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7bed17fb6e1c77f67afb71a2d6662065bf95f854))

* Fix ad formating. ([`7cb616c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7cb616cc6cb5fb62fa91d6b048379a0ff6109968))

* Update index.html ([`20de05b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/20de05b23558824212de5f84d6e94f6b3bf52657))

* Update index.html ([`bd4218f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bd4218f429732f27b8757219a643e4df6340b48f))

* Update index.html ([`6a54e65`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6a54e657e31bd530e72482283fad292575b5ae12))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`2f6c885`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2f6c8853d9d488582a215461f73f7243980a07ef))

* Adjust some logging. ([`4045d35`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4045d35c66fb452fa1452bd8f5e4f0d8356aec63))

* Update API Key ([`52a49f0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/52a49f017898ed6caf80fa393cb34913cabf61f1))

* Accept slugs and UUIDs ([`38dbd91`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/38dbd9119cd30b340889da52bf0eb251b6255ab8))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`09c7d8b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/09c7d8b8a7670c669f6c50329225b8c938c7fb27))

* Slight navigation improvements. ([`8feeae9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8feeae91d1e5263629e3c2334d979ccc24ae4fb5))

* Allow custom slugs. ([`62d377d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/62d377d6c72e56f833df50ceb408a50b7fba9f79))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`27a2533`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/27a25333bf44bfedb90a1aae8601b9514f92c1e6))

* Merge ([`911bfc3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/911bfc38bf8f5c7e7668b1e3e7a0c64cd6dc97f1))

* Update Requirements ([`ab040be`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ab040be1c00301e249049c8fd305ae3ce3ab4b84))

* Handle blank images. ([`56e4cd8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/56e4cd8c37a098592ad5ff978a7a40f3c4673994))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`5c59b91`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5c59b911bc1383e9db81db3a430d179e7a9c5ccd))

* Catch JS errors. ([`5fd0ebe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5fd0ebe4750912b0cd0a0b5848f286df1cf0e8bc))

* Fix some letterboxing. ([`72aad9e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/72aad9e6f51dd646b9946be4ae9a056c5254de28))

* Fix two more small issues. ([`d733352`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d73335253220efaa4e15671831d3d3f5275069c2))

* Fix small layout issues. ([`05964d0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/05964d083b8818f4cc39dfa7891e749c985c286f))

* Web update (#116)

* Continue web-update, import new material kit pro, etc.

* Lots of work on new pages.

* Finish spacestations - start spacecraft.

* Nearly Finished with all!

* Nearly done!

* Index page WIP

* Index nearly finished.

* Finished!

* Add events popup! ([`8429436`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/84294364b06f2ef45db6acd16b7c38b09a371d59))

* Better support custom videos URLs and info URLs. ([`48a7ce7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/48a7ce7d8ba7156ee4da622654477ebe6e24ca68))

* Fix routing issue. ([`59af73c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/59af73c4125536f7a22fdaee85c5bcb29ff85c62))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`354d5c5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/354d5c5c91912780a97978f057cf1c5ad77621ac))

* Improve logging. ([`aef99c4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aef99c467719625928b891ff5b548696d2bc0989))

* Reduce time on upcoming to two hours past launch. ([`13684b8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/13684b8f36c0d58c9d7ad989d8698f2c0581c9a7))

* Add title. ([`ec7c5e5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec7c5e52b532fedcfe341b843e04ca10b05bdfba))

* Fix booster info. ([`1bd40c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1bd40c2cb40b2462625985f04f1a75eb3fe24b43))

* Fix a thing. ([`514fd19`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/514fd193774df0e583bf400adbe26712b6f22801))

* Fix Astronauts page. ([`ca0ebd9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ca0ebd9d873347dbf1920f7dae8050490fb3cd58))

* Remove a thing. ([`60f2e05`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/60f2e05aabae97a94fb1b2e746b0e3394e32b4bd))

* Stop using auto ads. ([`6563d7d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6563d7dfb7458abd6fc630a5a73909358b97ec6f))

* Flutter v2 notifications (#115)

* Start work on notifications

* Finish Flutter notifications. ([`899a55d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/899a55d21ad3c0ac2a79242a0274c10dbef5051a))

* Add lib to requirements. ([`0aa8e22`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0aa8e22cbe3192ad4fb0e748a3b948b8ff8a6b55))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`c60465e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c60465e375e858ab0756470760c61d81b98de2da))

* Fix issue with saving empty long/lat as int ([`687d4bf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/687d4bfea517b28d772083d4ff287c11135ece8f))

* SLNS-57: Add Astronaut Type Serializer to Launches (#114) ([`188fa75`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/188fa7537331c6d88f4a5fe662936c9c7bded7bb))

* Merge pull request #113 from JRascagneres/SLNS-56

SLNS-56: Add id and url to launch docking ([`e458632`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e458632e666ed96d2425a8e1bf8a7802f4cdd446))

* SLNS-56: Add id and url to launch docking ([`7336098`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/733609869929363394440e0a46b47fb2ee8e9d1a))

* Add ads.txt ([`8912362`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/891236241668cd58ebbb9d322eef647b5b517a99))

* Add id to spacecraft/flight in detailed mode. ([`1c23568`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1c23568f5de1dd97446d94e9a58ab9ef04adac8c))

* Remove stale Discord channels. ([`75756ab`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/75756ab97eb1ac6f1c6468906db418c6f1ee2dc2))

* Adjust twitter window ([`1206bf6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1206bf64a47144882b3fea31b34173c3b8a066c1))

* Asyncio is hard. ([`6fd46d9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6fd46d984b382b6bc90b0eaf1bd47472b2bf2d2f))

* Update twitter.py ([`c46f6cd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c46f6cde75a5237920a3394b3b0c7e556a2866bd))

* Fix a thing ([`78ebff1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/78ebff17ff0cf91bd372a929f6301f9d523258ef))

* Add index navigation. ([`a5a62aa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a5a62aad79acd4b3e1a9428c524b1f54cb6fc275))

* Update recent launches for astronauts. ([`1de824d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1de824d374447c6b3bbc6be22b02344232e654d8))

* Fix up navigation - add Astronaut. ([`9989aca`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9989aca463b6508c7c8341dcfb441c2c7ecf4305))

* Finish Astronaut details. ([`53b1113`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/53b11138aae027115d61c12873a6591f16b5f098))

* Overhaul Launch list page. ([`6cbec34`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6cbec3429789125c7162383c98428813e9d14c74))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`635f8fd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/635f8fde383ef7b5f0f0d19b40a03496edcfb952))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`0b8bb5c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0b8bb5c5948f6f6bcb8678fd42168865fcdf4f62))

* Fix issue where notifications were being fired for past launches and add some other checks to cleanup. ([`12972f9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/12972f93e6cfc9a7f6ac1f0f1d606af6625b45a1))

* Meta Stuff for models. ([`9e9b71d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9e9b71db21670473f5e8efda27bec155e064e75b))

* Shorten window for webcast notifications. ([`58deed6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/58deed6f247397954be3bdc6dc7c9d9245467d50))

* Imrpove Webcast Live notification. ([`1a44e95`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1a44e954587d7ffa0a93a360f1f9265903a23dea))

* Potentially fix a crash? ([`9dd5a3b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9dd5a3bbc6c729405b792b8ecfafa492755c9995))

* Add some more bot logging ([`7c9738e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7c9738e69497f76638cca95145c0dda47c0289a3))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`04c3496`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/04c3496696b1a66a35eb280e12a2647965285ca8))

* Display ID&#39;s of various statuses. ([`0a9d6bb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a9d6bb906abf74de2bd9f43f0585f601889938a))

* Intro message. ([`622d8e4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/622d8e43f51998b33144fd20510c88ffe936f46e))

* return something when no stale launches found. ([`764ce0c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/764ce0cbc147e2c1a45fba5d8e7b57cfbc490f50))

* Bot changes for stale launches and cleanup. ([`0cb8460`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0cb84607a8fb1be771f8f393d37383ac38ac4d7c))

* Dont send notifications to legacy devices for custom launches. ([`d4987f2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d4987f254432f8d31a0259961ad0e2b03653c2f1))

* Delete channels on permission error. ([`6d5995a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6d5995a1f14c252e8aa0639a2a743c47c8a5e519))

* Fix issue with blank text. ([`eb351a0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/eb351a0748dca8cc3d22852c1611e3bf832fdabd))

* Fix issue with duplicating text. ([`69b1818`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/69b18188b396efd962de746652eb5323581ac6f6))

* Add a bit of logging. ([`13aeb72`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/13aeb723031f581b259c1bbc0d974cdd1760bf93))

* Add mechanism for notifying popular News articles. ([`e34ae24`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e34ae247fbbe513c2e7a9ff55bc6c984edb9c465))

* Send Webcast live notifications. ([`a9137cb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a9137cb9d0907b1a2d82285242ad5b7d997b97c9))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`fdee293`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fdee2936cf94038f60707e1840c8ba3b0cd3876a))

* Create a 3.3.1 - adding docking_locations to SpaceStation endpoint. Remove docked_vehicles field. ([`f6f600f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f6f600f046b3399cc9a2920b43e9a4d48b00d620))

* Use detailed serializer for launch/&lt;id&gt; by default. ([`62d5b95`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/62d5b955ccbabf7e99e0e6326a442d75164c0d78))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`28d3929`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/28d392992fee3c0bd2611412c50ed793e415e37f))

* Log notification results. ([`9b16ae5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9b16ae573b0f724ac2d3daddcd290727d9c208f8))

* Migrate astronuats to new status. ([`6bb5ca2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6bb5ca253d132180566724e3a5ff5837a79fbece))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`b2eb42a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b2eb42aa71cb5fd303e76013c4599c32ff19c2b0))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`04770aa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/04770aae6436f2dbe929d1b4ba0380f82fb9b25b))

* Merge pull request #112 from JRascagneres/master ([`9ecc710`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9ecc710dee48dbbfd19a77e52b750759db2cf796))

* SLNS-50: Add ability to supply multiple spacecraft configs ([`ac48f7f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ac48f7f48ce6dec16e3289c40e844e6c11907194))

* SLNS-49: Show spacecraft config IDs ([`c4041ad`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c4041ad0074cce4cbff7643f475524c132903f2e))

* SLNS-31 &amp; SLNS-32: Admin panel Event options ([`aa1e514`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aa1e514ea38af8570d38206c1b2862176139e992))

* Fix 500 error on lsp_filters and location_filters variable being made into a list. ([`c982968`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c982968c543f2d9c2875e2fde313c04074200d6b))

* Update throttle add new IP ([`5b714cf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5b714cf17070269004aa6769e03067f63b6fa704))

* Implement rate limit for unathenticated requests. ([`3092107`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3092107f8c3cb339ec2a06c98e927963828a326d))

* Optimize launch queries. ([`b7c6886`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b7c6886629726ebdd64f42c665526972193f6365))

* Merge pull request #111 from JRascagneres/master

SLNS-43: Allow launch filters to be chained and SLNS-46: Spacecraft ID filters ([`1821800`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/182180024565be839ec071935e2e4f3fdc85a76f))

* SLNS-47: IDs shown in location admin ([`6e50f27`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6e50f27dbec621fd0184460ebbd431a3139592ea))

* Prefetch added and fixed upcoming / previous ([`84178a0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/84178a01ae0d8d964efdee51670689964d2eef4f))

* Quick fix &amp;&amp; SLNS-46:Spacecraft ID filter ([`ad15c83`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ad15c838dbefd45570314d7c8444c80e06cc7584))

* Added to upcoming and previous ([`01b3eb4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/01b3eb4aa1f041f9acb1ef3f1aca05cb6cf8c7d7))

* Finished... ([`bfd9378`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bfd937859dcfa46d04890d3853f5c01e3d383705))

* SLNS-43: Made a good start ([`9f56c36`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9f56c36cf647ae53d2fd7d097dbf1e3eaae40d37))

* Remove duplicates. ([`e07e110`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e07e1104b79ef6c9afdb2b607c60a7bd0ac03f74))

* Merge pull request #110 from JRascagneres/master

SLNS-45: Agency ID filters on astronauts ([`d400d84`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d400d845b2cf559a482e718530b9c9a9c3857a9e))

* SLNS-45: Agency ID filters on astronauts ([`aa2268a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aa2268a1538e167e4fa0fcc0edd490cad61fbcf7))

* SLNS-39 fixes. ([`def6490`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/def6490d6751018606fe333a8faf155523a9a013))

* Merge pull request #109 from JRascagneres/master

Number of new filtering an searching capabilities ([`91efbc7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/91efbc777105bc36e4e76e68eeb447ed1cc66805))

* SLNS-44: Allow mission field to be empty ([`9ae4656`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9ae4656e2495d43da0602909df8d6f53f63a9df3))

* SLNS-42: Has flown filter added to astronauts ([`97e097c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/97e097c0cc9eb11127f23fb29d62b51723c56ff9))

* SLNS-40: More launch filtering ([`dc6a694`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dc6a69437be1a44dca4bc7526646b14f5c02a2d9))

* SLNS-41: SpaceStation filtering ([`fa3d4f9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fa3d4f94f125184475ea395c04c36619649ebc5a))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`c2f0d74`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c2f0d74f966fafd7c7696014e119b0ab7e07925c))

* Merge pull request #108 from JRascagneres/master

SLNS-36, 37 &amp; 38 ([`d640377`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d6403777aad003587d723b87a0ea27045d5c532c))

* Doc fix ([`731c115`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/731c1156d8ef8e8d4779067b8d6ad97e13d4cd5b))

* SLNS-38: SpaceStation sorting &amp; docs ([`d18b3ff`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d18b3ff0dd02297612d6f225159a183c41abcb07))

* SLNS-37: Added ability to order on astronaut DOB ([`4e8cf70`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4e8cf70a37a5d442abb54bd979ce4a1ed62c968a))

* SLNS-36: Added event searching on title ([`c814914`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c814914b4971800c1056ebf64064190fbac15936))

* Fix silly issue. ([`ac6ced9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ac6ced9766b8b8edd51a1f4d85733f56ef10a572))

* Fix issue with migrations being duplicated. ([`1f38e8a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1f38e8a09659ace8562b8307df81a483cb17e0ed))

* Fix logging. ([`901dcdd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/901dcdd139b3d11b96a0d5ba9918bb3360131c6f))

* Search by flight vehicle ([`225ba36`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/225ba360e0da9db2433324296651f13eb809aca1))

* Add a bit more logging. ([`738af93`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/738af930eda8adc83b6a92ba588176215117ecd3))

* Add some better logging. ([`6e92c0d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6e92c0dbab28e540eea0138a8cbfa06d3f9f2c68))

* Fix query issue and rename task. ([`983caca`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/983caca80c91a61683206af8867f15bbc24461bc))

* Merge pull request #107 from ItsCalebJones/dev_notification_v2

SLNS-3 / SLNS-5 and others. ([`d9325b0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d9325b087056514e7ea7313db8fc3f9b7115c62e))

* Merge branch &#39;dev_notification_v2&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev_notification_v2 ([`1cab343`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1cab3431625f0e889e4cba1cbab45c033b899188))

* Send event notifications. ([`8ef88b5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ef88b5dc22de23ecfb2e84da97f882e5f2cf3f3))

* SLNS-34 and SLNS-22 ([`a516107`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a516107b57473df85a43cfd7bc72409b7a5eac6e))

* Add periodic task to check for launches. ([`8e82086`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8e8208601ba091c2f04e28b0c2502a752959159f))

* Add webcast field to notifications ([`c550f98`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c550f98c44586fc0ac8b2b81e7543bfef2b58d4c))

* Wrap up Event notifications. ([`29dd297`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/29dd2978385e8b438a416aaa56c70feed54e2fa4))

* Merge branch &#39;master&#39; into dev_notification_v2 ([`3df2e32`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3df2e3295569dbdda33a0de3c285569a38c256b1))

* Remove errord coding information. ([`d893f63`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d893f639889943211d8b8bbd231d35e03bfdd51d))

* Fix migrations ([`2c00b14`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2c00b1410f9c33c502b30484c5bfda3907a82a5a))

* Add additional data to Events. ([`4fdf8ed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4fdf8ed4d7d3715971397a0e328e003c84b11158))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`191b017`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/191b017f776bca8d6f13cf3e2bbb8f6c8a0806d8))

* Merge pull request #106 from JRascagneres/master

SLNS-17: Separated launches and landings from astronaut serializers ([`fd8701d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fd8701d3c75aa667fd6482e91b14cd07f43a0076))

* SLNS-17: Separated launches and landings from astronaut serializers ([`3e90618`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3e906180be7cd8f6b14d9d9e8117fd23706d29c8))

* DB Migrations for image storage ([`6af76c8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6af76c84f20f309defe5a5c978ec4e1e5de7620c))

* Merge pull request #105 from JRascagneres/master

SLNS-18: Added launch ID to docking event ([`82b2a8b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/82b2a8bdc55dadb93b88cdced925071c62316c5f))

* SLNS-18: Added launch ID to docking event ([`561e3a7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/561e3a7f780f43476c6597a48990b24cb2bdf25a))

* Fix 500 on SpacecraftFlight ([`41c1e88`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/41c1e88616e95bbd468ed2e06d17c85060771e07))

* Build data and topics. ([`2095eec`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2095eec3f6e792ebfad7f9a58205bd0e301a2061))

* Start work on notification system. ([`3a82016`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3a82016a043d373c9642667aa0228d1483bb99fb))

* Break current notifications into v1 and v2 ([`80de616`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/80de6164c4b6d05832f6b5ff152381ab9438529c))

* Expose Image URL for Launcher ([`7415f0f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7415f0f7d7f4a08ac3a677d79592834ea500b04f))

* Fix 500 on &#39;launcher_config&#39; prefetch. ([`934d4eb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/934d4eb0fb839a0101651c6cde2d938ada8a2d40))

* Performance changes for FirstStage ([`a332f9e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a332f9e80537a7da5567ca187aa97f396d2d69a5))

* Try this one more time. ([`2115e40`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2115e40353d49070bdb73d8920fa197fc565341a))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`92bf80e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/92bf80e822f393f8a2d3b3850a57ff262d665d7e))

* Merge pull request #104 from JRascagneres/master

SLNS-21: Expose spacecraft description field ([`e95ae40`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e95ae407b847f17808695ed21846afa9966335c4))

* SLNS-21: Expose spacecraft description field ([`ae92ea1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ae92ea195d7abd9a0a8ce30b165a66c4c32b909d))

* Fix Launcher Image upload. ([`7e55ef1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7e55ef1150f268cba01373e6c7fccf49a6c7433f))

* Try to solve performance/memory usage by checking if resize is needed. ([`e9f9281`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e9f92818656c1bf62bb7e1d2523eeb8136b70a00))

* Remove DebugToolbar in prod. ([`b39451e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b39451eb57a2db3a3f6aa6086c54d4fbfb154218))

* More performance tweaks ([`894ec28`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/894ec28fa2354c829c1a0ed187051312024a967e))

* Add debug logging and admin prefetching ([`5f5f573`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5f5f573ca509c2a63c6495d87e45b2d8ab39a04f))

* Merge pull request #102 from JRascagneres/dev

SLNS-11 &amp; SLNS-12 ([`cb662f4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cb662f4d46d0085c3472331de637c21567943665))

* SLNS-12: Implement docking event ordering ([`d9f1ada`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d9f1ada021191d3f3a7d6dc6ea371a33718c80d0))

* SLNS-11: Show docking location in dockings list ([`bea0c87`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bea0c87a4cf2519d59169e4db7414ee4d9bcf756))

* Remove Expeditions hotlink from SpaceStations ([`0372b37`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0372b378714862997ef7c189333c4395c316e40a))

* SLNS-10 - Add search bar to AstronautFlight ([`3a2bbf0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3a2bbf0560fa3a1b4f3985c3cdc616d8090d6691))

* Merge pull request #101 from ItsCalebJones/dev

Add a few filters. ([`57694cc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/57694cc607fbbd9f42a41362023b43cabc23c98b))

* Add a few filters. ([`cf45d61`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cf45d61194586bdcb951df60871c195297a22e7f))

* Drop in line SpacecraftFlight ([`da51178`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/da51178c5d179c5c60d6c77a60ae1197e670a559))

* Add rerun script to resize images. ([`21dc825`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/21dc8259e1c15d65667b39be457077b8dade26ec))

* Merge pull request #100 from ItsCalebJones/dev

API v3.3.0 - Astronauts, Spacestations, more ([`17d18d8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/17d18d80f4066d7da130b2aa3eab4e7f48544be0))

* Disable the Instagram bot. ([`d039ef7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d039ef746e93bbca98d1530f44e5ec1831233613))

* Third time is a charm. ([`e77662d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e77662d91c8de4c1994d6fd18c826421750aa71c))

* Derp ([`8dcbe33`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8dcbe336c231323af5a74a700c8158dea7f34d5e))

* Add thumbnail to spacestation serializer. ([`3e7deee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3e7deeeff0f1f708cbc20fb10ba39cd219993a9d))

* make image processor more stable ([`abed466`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/abed466ba0aef35c8f7434e4d6c047587c9a594e))

* Add upcoming/previous endpoints for Events. ([`bbe01ad`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bbe01ad1848f3f18ff3b25d5f43f19868ecf35e0))

* Add upcoming/previous endpoints for Events. ([`c792e99`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c792e99c4c10d0c8c603310b08a0ff95819836a5))

* Events ordering. ([`52bbd96`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/52bbd96bc8332727a7abab15c31919ed7d97e7b7))

* Fix div layout. ([`b2149fb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b2149fbe396cee0e07b28546f86878c6e02a8ad3))

* Finalize 3.3.0? ([`9d32966`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9d329669a7df9f735616a371e41348623ff8bc71))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`28fe9df`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/28fe9df12389d1085b474a1c29a04ebbcaf40c9d))

* Add new fields to events. ([`3661dbe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3661dbec86070dcfb59cf75baf77a02c622653c7))

* rename splashdown ([`65a2c6d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/65a2c6d115ee0062c32fcff5d6a6f1ef08a7798d))

* Add example config. ([`8b650c4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8b650c4fab25ff457a7a5fbc89d8d28c5e0234cf))

* Changes to DockingEvent ([`58bd4a6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/58bd4a6f678215f5eacd2e9f8fe4ceb736c30ec5))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`e7938e7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e7938e70f4daeac9305068c55f70b47b09ea97a0))

* Merge pull request #95 from JRascagneres/dev

Add space_station field to detailed docking event ([`e76a22c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e76a22c701377693b7226d3b6cd5140a97d6e577))

* Add space_station field to detailed docking event ([`e27f04e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e27f04e9c8d5d74afdd9cd7d6990cad5ff6f6cb5))

* Return status as object. ([`36395f6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/36395f609c4d3d73f5869413755e2ed0ff9571b6))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`61c556f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/61c556f8f21af82a084e92cb54f78efbe68e29bf))

* Merge pull request #94 from JRascagneres/dev

Swapped some StringRelatedFields for objects ([`0b29caa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0b29caa2e5ccb232383a3d1cf76a6e2ff57ae99c))

* Switched string related fields to objects ([`d397c32`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d397c32efc1231f223c2bb7955170b34f11481c9))

* Make SpacecraftDetailed ([`8386464`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8386464d09f6368a4edbd3642840dfc820df1ed9))

* Add image to agency ([`d9b8d65`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d9b8d65642b4317d5640e13f13da0cf8fdfb9254))

* Add agency mini to expedition ([`a7de13f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a7de13f33a75049175c5e93e388c3e3a10a7e45e))

* adjust how docked vehicles are done. ([`d031e24`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d031e2473d7acf5f0826a20c7988fd7d69283d54))

* De-orbited and fix serializer. ([`053092f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/053092fe5af18ef3ae031554ce5187804c6a1c79))

* Add image to DockingEvent Serializer ([`9cfe52f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9cfe52f25b2b528a3326af2952139959e6e7d3a1))

* Add new fields and SpaceStationType. ([`f836232`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f8362322607dd7a0e6adc2f4a8219e59cc1d46a1))

* Order flights. ([`9a6ea57`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9a6ea571422a3205b66fad03c4af56511de11c31))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`5dd773d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5dd773de89ec96b1c8a9458b601c835b4f9b8dfa))

* Fix issue. ([`0f26ac9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0f26ac9e1e9902d37ccb96e9ef369d734137c4ed))

* AstronautType changes. ([`1686586`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/16865866ed27e0200394a6ee5aadc1a681c603be))

* Rename astronaut model. ([`e2fd8fb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e2fd8fbafd267b5f0c75548bc03e62e4d1aca766))

* Add type to Spacecraft Configuration ([`7151eb2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7151eb285c12b298b29a1b5cd707be098fba20a4))

* Make Spacecraft Config maiden flight nullable and blank. ([`a45669d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a45669d7b8ddc5fa4b2d8de869aba89eb1e28a47))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`22a99ef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/22a99efdb36a872e39d179732a225a427adfd9f6))

* Merge pull request #93 from JRascagneres/dev

Added images for individual launchers ([`2405c20`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2405c2031b58443fdfadb9cd5f35e7bf04df24ae))

* Added resize saving ([`f8b66ec`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f8b66ec0bfd156195c762f325495a03f3daa1ec2))

* Added images for individual launchers ([`c4b1968`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c4b1968a24253d49b02278f6198b4635109caf99))

* Small adjustment to Details for astronauts ([`9a51d86`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9a51d864c0dce2d69499d524844a0edae4deaa4a))

* Fix silly bug. ([`a003d06`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a003d063a644c0f5edafc630b37f1a8f618fb58d))

* Option for launch list in Astronaut detail. ([`b8f0e57`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b8f0e578c5ed402b539286334ffc6a6147efa1de))

* Fix sorting issue, modularize shrinking code. ([`b9e3813`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b9e3813220b51cc03518f346a211a4645d9b009d))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`2c8284a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2c8284a14a2aa32e8bef9e033f278123d8991659))

* Merge pull request #92 from JRascagneres/dev

Added SpaceStation image and written compression code ([`fb4ef3a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fb4ef3a03e2118b638326635d0f854315867ac12))

* Added profile image thumbnail for detailed ([`9824ad1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9824ad1ed6d60234eb4c2cf34661e9b381d33fc5))

* Added SpaceStation image and written compression code

Compression code currently only present for LauncherConfig images, ideally needs to be put in a common location for all to use ([`f149ddb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f149ddbc0f86e121b0b5e39ef138276184da7e8a))

* Add missing setting. ([`6622d45`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6622d456a79d2c1b65a2590baa12b3e538d5eacd))

* Fix notifications ([`9e717b4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9e717b44f4d044443de1da1cd261533a618b3593))

* Add URL protocol. ([`561fa33`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/561fa33f6aa69d4e949ff142a1491d230207167b))

* Add thumbnail to astronauts. ([`9e99c00`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9e99c00d8ea2c0a0e413cd9f813936844f20649f))

* Add agency abbrev to search filter. ([`9170a7f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9170a7f61cdbe3c3071d745a9656946d0c55d54c))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`42f421b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/42f421b8a4d76b3765d9912e30eb6628aaada5fe))

* Merge pull request #91 from JRascagneres/dev

Added Rocket and RocketConfiguration mini to astronaut flights ([`6e84eeb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6e84eeb0334ec71c4426d5e456bfa266443bc462))

* Added ID to rocket - Vastly improves ability to cache ([`acdb468`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/acdb4689a45bd2b0ef2689ce72e8cdf7f10f435f))

* Added Rocket and RocketConfiguration mini to astronaut flights ([`dc8521d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dc8521df0a99a880d097a63bfc429dc4f0aecaa2))

* Fix missing image code and add extra minute checks. ([`f4982d2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f4982d20249dc11a394251da12718f406414baef))

* Pull image code from 3.2.0 API into 3.3.0 ([`66166a5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/66166a5528b21814fcf6f09a197faa5865b79472))

* Point to new API endpoint. ([`ff3df98`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ff3df98341abfdb4605e881f98e6002474cc09f0))

* Fix tests and documentation. ([`6a68050`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6a68050d9169cac894e1187a2c555d16ddedd280))

* Merge pull request #90 from JRascagneres/dev

Adjust AstronautFlightSerializer to show pad and location objects ([`e50c554`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e50c554c418053e45a7de75a64247a63e2f31802))

* Adjust AstronautFlightSerializer to show pad and location objects ([`21533cb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/21533cb1c6ce5c936f63d413fff169903160cbc4))

* Serializer adjustments. ([`c63d94e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c63d94e10af86a03a6d3bcabaf0c9f5f88c3d22c))

* send launch_uuid with notifications ([`964e59c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/964e59cd59d7d17171c5cce45473d550aab724fe))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`754b5a6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/754b5a65e0030c81d7eff2ff19acd7b85479c345))

* Filter astronauts by list of status ids. ([`e9f446a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e9f446acd1e57e9d240c90c2a5a68b48ad765451))

* Changes to support multiple active expeditions. ([`b3df3b4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b3df3b46bac19364cf52b8965a2db962f4fa0fef))

* A bunch of docs. ([`0039efd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0039efd8fcac83d57d35ed049e16e51bd8c7070a))

* Merge pull request #89 from JRascagneres/dev

WIP - Docs ([`82492ef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/82492ef759e81231d855a599e6ff72898c2fbcca))

* Done docs for TODOs ([`9c7bbd4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9c7bbd4ce0b9fb874e21d15d0f05659a5dfa9772))

* Small improvement to launch alert from bot. ([`159253e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/159253eaddcc5ba3a06a982621cb98a9a0878dcf))

* Doc work. ([`4e2ddc3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4e2ddc3b61b43954b91dc296de92d3f6f32b534c))

* Restructure the serializers. ([`3c0d91a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3c0d91a6fa4ab9dcbabf5b0f66406e2b6ee813e1))

* Remove name from list_filter for Astronauts ([`0b2acd1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0b2acd11353a31faaa043bfd88941838056be52e))

* Add Favicon ([`38ee4ab`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/38ee4ab22a8b385e01d3b88d8c45f0f284ec46f1))

* Null orbit ([`a04eab2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a04eab2d754f2ea0eb094dcb1240554f8368b1fb))

* Try to fix migration. ([`ff55a6c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ff55a6c0a586b6a320409e70f2bcf2ceea25a414))

* Fix font not loading, nearly wrap up serializers. ([`418ccea`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/418cceaebf4329abae1b9eaa52ff1c60fc373bd2))

* Almost there! ([`fea9c3c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fea9c3c6a467ffe93612ad46bad847d153ed74eb))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`d893882`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d893882f90d0d76637f4b4afa35cd620ae583a8b))

* Work on Models/Serializers ([`69c9b6f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/69c9b6f8a5c5c8eef4e515fe3bee5f9f506427f2))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`e7b5de2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e7b5de2b48ef5d67fd7bb0a5a44e932ab494dc8e))

* Fix issue of notifications not being created. ([`2588238`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2588238c4b38321bd268d0669eba779ff45115e9))

* SpaceStations have multiple owners, fix notifications. ([`e3e8819`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e3e8819753d1723ac90597ad3bc69279a1330349))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`0093280`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0093280c1ad0a127bf19797244f5f20647b91b05))

* Merge pull request #88 from ItsCalebJones/JRascagneres-dev

Add Admin interfaces for Spacecraft flight. ([`9cdbf4e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9cdbf4e8d2b25a28df601a88663297bef0d21bb5))

* Add Admin interfaces for Spacecraft flight. ([`f5ef73d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f5ef73d9513e43d08bad80d5b43898f20565ddfd))

* Merge branch &#39;master&#39; into dev ([`0e4a805`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0e4a80582c157989a0cd5dea35de8a67f0a834d3))

* Merge pull request #87 from JRascagneres/dev

Space Stations ([`c417877`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c41787716591fe1e8a5942a3221b1a03fccbe0e0))

* Fixed serializers and models ([`833cc5e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/833cc5e3ab9246b5200641c3264de434491c2cd0))

* Made docking a seperate admin page ([`aa36b5c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aa36b5ce588aaf32d733efec0db9e5c27fe5dabf))

* Figured out a better way imo ([`be48cb9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/be48cb9cdc398c66a73040906fbc6678a6d5a0c2))

* Serializers and admin panel ([`4d5ed3b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4d5ed3b729f2dba42ddae6970849da220e287a70))

* Added models &amp; admin ([`3c477bf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3c477bfd5c8fca99d085aee6a7f0f2dc075e20a6))

* Merge branch &#39;master&#39; into dev ([`93bee1f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/93bee1f142df500232518d5c3e586f42bdbfddad))

* Merge branch &#39;master&#39; into dev ([`e6b6473`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e6b6473efbc678833b8a4a09b302797ac5b97aa5))

* Merge branch &#39;master&#39; into dev ([`00675ca`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/00675caa6a998d823b2c7df5d82965bcde61f1ef))

* Added astro death field :( and removed twitter requirement (#81)

* Added astro death field :( and removed twitter requirement

* Added instagram

* Renamed death and birth fields ([`d069bbc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d069bbcf39c3402b55930a5a642f61d1ede558c3))

* Fix logging? ([`a62d3b3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a62d3b326f204a7769f0cec625e8799cf05e7dfd))

* Added astro: bio, profile_image, wiki &amp; bio field made bigger (#78)

* Added astro: bio, profile_image, wiki &amp; bio field made bigger

* Merged migrations ([`63b7f67`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/63b7f676e632a1ee699e5271359e25bef56928f0))

* Fix typo ([`4169e75`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4169e757911095967c522e467405d55120359f02))

* Fix merge issue. ([`d85b6f9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d85b6f9d1d291bef123aed2c56ab2d0c68c4fc4a))

* Merge branch &#39;master&#39; into dev ([`6d62ab3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6d62ab36447cf4b72dedad0f2841b32576440f98))

* Added Support for Crew Tracking and Orbiters (#76)

* Added models and migrations for crew support

TODO - Decide on compat for orbiter name change

* Migrations tested and added serializer &amp; endpoints

* More work on serializers and data change

* Models and serializers done

* Normal vs Detailed Serializers

* Tests Complete and Moved Status&#39; to Configuration

* Admin models moved ([`e44f23c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e44f23c3cab50bf57fc2bb2cc3c4a4d5eb15da8f))

* Merge branch &#39;master&#39; into dev ([`a9129a6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a9129a60810df93f9b94134b7a6e64d1fc3efa7e))

* Automatically sync status/details of existing cores, create new cores as found. ([`3372c72`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3372c72d0923c7b84fa9efa0e3e9aecac609eb21))

* Make it easier to re-import booster status. ([`ec3866f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec3866f431627b8667557d4f43ef75c8b5943d6b))

* Added maiden flight for Launcher Config and added first stage flight number (#69) ([`02109c6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/02109c6ce8f0b6894fdc48b636294adf7a2242d4))

* Merge branch &#39;master&#39; into dev ([`bae2fc5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bae2fc5680e34a15c0d58f917241c5c3663d97e5))

* Merge pull request #67 from JRascagneres/dev

Quick Fix To Not Count &#39;GO&#39; In First Stage Count ([`e87f77c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e87f77c05f41dea8f4c3567a6507cbbfaaf1c4e2))

* Quick fix to first stage count, added GO to not be counted ([`fe34f1b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fe34f1b99539a17e5a88d65a37e2f60529d8859f))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`b09f9ac`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b09f9acead71d8a9ae88da9f90ddcc75e0d70388))

* Merge branch &#39;dev&#39; of github.com:JRascagneres/SpaceLaunchNow-Server into dev ([`5c96b3b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5c96b3b42bb49d3e0fb1744fd9c8c485e384404c))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`4e07251`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4e072514fa95882c2fdd5312394f0349abb58889))

* Merge pull request #98 from dziban303/patch-3

Create daily_digest.log ([`7724ff0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7724ff064e50e8500ec603918597e826329e8e8e))

* Create daily_digest.log ([`c26d8a8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c26d8a83f8cfdbb3b7e272b433de44d383a1af80))

* Merge pull request #99 from dziban303/patch-4

Update README.md ([`90cf79a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/90cf79a855a4bde9d8d3bfda47c91e674ed6e74c))

* Update README.md ([`ebdf6f3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ebdf6f3c6160791824febbc11897074826e6bb97))

* Fix issue caused by Launch Library ID change. ([`a7a011e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a7a011e4d3eb3c4ba7c4e7c4faaa09ff9a0f3136))

* YouTube ([`e354829`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e354829812177ccf3d1673761031bf0ddce01081))

* Fix one issue withlayout. ([`097d6e0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/097d6e0e0ed037d250fb8e0f54afc7426008ac0d))

* Handle crahes and notificaitons sent too quickly. ([`3bbdb38`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3bbdb385dc042c5ed92500690105198049e0a69f))

* Catch broad exceptions. ([`a882507`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a8825079fcaae3e3bdc0ec8cc247325d15835c52))

* Fix looping notifications from ever happening. ([`a4cc7e3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a4cc7e33ebd1234e583145301c11bbf5ff867728))

* Use LLID for launcher config. ([`1b4ec6f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1b4ec6f5dbb645208241e70563c3d8b07384a9c3))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`6dadd95`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6dadd956af5ed40c1662f24661a08df89cc6c85d))

* Remove read-only to make it easier ([`0538c6e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0538c6e555e6768ebeccf95aaa455dccc72a48d5))

* Fix launch page. ([`931d845`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/931d845e0625e9b8581b8e6f92e8a3ffc080b5fc))

* IF LLid make sure LL bool is true. ([`0a072f4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a072f45d555fd1737394ebab40235be56fa0fad))

* Fix error searching for LL id on 3.2.0 ([`3088fea`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3088feaa8e7879d74a5da7bf5a9c441ec9cf09c3))

* Add filters. ([`34312c8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/34312c8b5f288902ef580dfcd49491d885f4c5c2))

* Fix status.id reference for Twitter. ([`993a05c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/993a05c1cad5706c5cf8aec7cca9543abcab8840))

* Fix issue in Notification Handler. ([`17b41a1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/17b41a1eed41474fb32cbdad16ad2ab43cb3de7f))

* Add additional log for debugging. ([`8bc6ff0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8bc6ff0b2480d1d10bcf5642d7a72289b0b4ad50))

* Make Location and Pad custom, make ll ids readonly. ([`5886355`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/588635544c5dca183a7fb560a7ae1c44e858b3bd))

* Better logic around holds. ([`63b9a5e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/63b9a5ed8480d06e89e2f9e70c68369e4125cacc))

* Show ID of Rocket instance, fix crash. ([`880e2a1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/880e2a1a1d8fa8ac225c0f2cd32e95bdb833c759))

* Fix all the things with custom launches. ([`efeb524`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/efeb5243f397043cef54d2eb61548c1af885a9bb))

* Finishing touches. ([`5bea69d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5bea69d98f4dc60b7c138a797d4e760ca443153f))

* Merge pull request #86 from ItsCalebJones/dev-fix-migrations

Fix alll the migrations ([`648fabe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/648fabe09d3a04315209e36331cee51f467f86de))

* Fix alll the migrations ([`419e3a1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/419e3a18c93c15e7ef8d77a1449655acc205c143))

* Reverse migrations. ([`ef0393b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ef0393b771448af856045f3531daf334460350ca))

* Empty ([`c9306c0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c9306c052d6ae7ae157239d4037fdf31da3fc4e1))

* Try one more thing ([`94cfd7e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/94cfd7e986be7e2a99dc7742194d3552895461f5))

* Fix migrations. ([`cb1617b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cb1617b5be3c46dbd99275d779ab6ca9fe9d22c3))

* Merge pull request #85 from ItsCalebJones/dev-custom-launches

Dev - Enable Custom launches. ([`e7c5e9f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e7c5e9f6fe0ffc5b7a14740d380170a6b76e4f27))

* Small addition to reach URLs for launch on page. ([`a94efc3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a94efc385d9f30b5cb88f05d34b4e8ad28d66f48))

* Small changes ([`fc90895`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fc90895f0b7f182ac77b100f6d27b5daba29ec12))

* launch_library field is default to False - only true if from LL ([`6e7fdd5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6e7fdd5d91d402cb0e4d66664545900d983c6d47))

* AutoField for Spacecraft, long form description, ll_id read only. ([`d3e6705`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d3e6705c749720f49790afd324874820b31544bf))

* Wrap up ability to have custom launches. ([`543a65a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/543a65ae25e03dadd58ac262ccf4c240b16b8329))

* Merge branch &#39;master&#39; into dev-custom-launches ([`0074ad9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0074ad9c3c9b270b77004c274ddec4e8cc868969))

* Dev - Redo Astronaut Roles (#84)

* Create original migration.

* Update all serializers, fix tests.

* Add detailed test in 3.0.0 and 3.2.0

* Fix small issues.

* Perhaps complete?

* Fix Migrations

* Fix more tests and edge cases, cleanup admin.

* Redo Astronaut roles. ([`5c0b720`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5c0b720a0a842b12a3e4de9015f977a8e4156119))

* Dev - Orbiter -&gt; Spacecraft (#83)

* Create original migration.

* Update all serializers, fix tests.

* Add detailed test in 3.0.0 and 3.2.0

* Fix small issues.

* Perhaps complete?

* Fix Migrations

* Fix more tests and edge cases, cleanup admin. ([`7d093e6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7d093e6beb94b926d87086647b97f6a94bb0219e))

* dunno how this got left out my git ([`cb4ae8a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cb4ae8ac6885d9b626bf0cec3a1dba27af9b5bcc))

* Add &#39;AstronautFlight&#39; ([`951bed1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/951bed16ea159f2dd3e085487bd7cb9b0f01075f))

* 1) Move PK to a UUID, move id to launch_library_id ([`137f8c7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/137f8c7e35dfedce934b961a5990c8759ca50867))

* Small changes to launch pages and landing data. ([`b433f16`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b433f168f056a2cae06ccab989ca812988510ce9))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`1f14bc1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1f14bc1bf8418fd22d7b0902605832df59afa13c))

* Try one more thing. ([`038341d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/038341d527c2433b5ecc792cb380f5eebe3b47e9))

* Small Astronaut updates. ([`0460a24`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0460a24a35e993f3dc6adc6dbf2d15423f87d5f6))

* Fix &#39;active&#39; and &#39;hover&#39; CSS. ([`2dc7fa2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2dc7fa25f7958cdab6fa7272bbf97f6897b8dcab))

* Improve cropping ([`13da6ca`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/13da6ca093445436b8f611904b18d749fafedaa0))

* Move ad from top of page. ([`7d011c9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7d011c9d0a95dc19b777b5738ed05c045ca6ae7c))

* Small update to astronauts page. ([`5201e9e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5201e9eaddcce30cfeec186be23c378e12fc3ed5))

* Small improvements to user flow. ([`d0a16bc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d0a16bc67b5021d9ef0a850b282039ce31dedb1c))

* FIx issue of referencing a field not availble to the OrbiterFlight model. ([`f836178`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f83617857b2ffe1b038e3b3158b781c603fc9460))

* Fix wiki links. ([`5a2e148`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a2e14830fb188baad1ea20fd7672928b8aa3510))

* Remove search bar. ([`2e6b2b5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2e6b2b5e0d08937e626f82cb4f1a03f0608088ad))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`2a83ad9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2a83ad91c837ef663e86d30c96c5d73d98f8db30))

* Add some filters for astronauts ([`4467582`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4467582c085f8858426854f2598fe20041411241))

* Improvements to Astronauts, show landing information on launch pages. ([`b8aa51b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b8aa51b3aa6a8580714d26dab1a5e0f4cf285e4b))

* Unblock slug, mark as readonly. ([`caa250d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/caa250dec21fe4ca1eed1750e7e24489ada69a1e))

* Better URL&#39;s. ([`9464fae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9464faefffefc95ce86a49f43a71408f55aba11a))

* Fix up new page. ([`1b9a6ee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1b9a6ee548696286a259eeecf00a607ae8b20189))

* Test initial Astronaut page. ([`9ebc395`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9ebc3954d0756829bf036075c260068f451934f5))

* Fix logging error in repository. ([`274dc31`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/274dc310f2db7399f505ed04f0ebb2b9ec0ba122))

* More logging errors. ([`4825d1f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4825d1ffe583c1d9bd92c9fb8ffbaa25af60e036))

* Fix a bug reporting error. ([`f2a78f6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f2a78f66f67671541a8ecdfcdd325d7ce23f785e))

* Astronaut field changes. (#82)

* Quick fix to first stage count, added GO to not be counted

* Added maiden flight for Launcher Config and added first stage flight number (#69)

* Make it easier to re-import booster status.

* Automatically sync status/details of existing cores, create new cores as found.

* Added Support for Crew Tracking and Orbiters (#76)

* Added models and migrations for crew support

TODO - Decide on compat for orbiter name change

* Migrations tested and added serializer &amp; endpoints

* More work on serializers and data change

* Models and serializers done

* Normal vs Detailed Serializers

* Tests Complete and Moved Status&#39; to Configuration

* Admin models moved

* Fix merge issue.

* Fix typo

* Added astro: bio, profile_image, wiki &amp; bio field made bigger (#78)

* Added astro: bio, profile_image, wiki &amp; bio field made bigger

* Merged migrations

* Fix logging?

* Added astro death field :( and removed twitter requirement (#81)

* Added astro death field :( and removed twitter requirement

* Added instagram

* Renamed death and birth fields ([`c37650c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c37650c5bcf830c7fcf8ac3b23eb3b463f214b97))

* Fix logging? (#80)

* Quick fix to first stage count, added GO to not be counted

* Added maiden flight for Launcher Config and added first stage flight number (#69)

* Make it easier to re-import booster status.

* Automatically sync status/details of existing cores, create new cores as found.

* Added Support for Crew Tracking and Orbiters (#76)

* Added models and migrations for crew support

TODO - Decide on compat for orbiter name change

* Migrations tested and added serializer &amp; endpoints

* More work on serializers and data change

* Models and serializers done

* Normal vs Detailed Serializers

* Tests Complete and Moved Status&#39; to Configuration

* Admin models moved

* Fix merge issue.

* Fix typo

* Added astro: bio, profile_image, wiki &amp; bio field made bigger (#78)

* Added astro: bio, profile_image, wiki &amp; bio field made bigger

* Merged migrations

* Fix logging? ([`2aac612`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2aac6128020ad7863ed5f70cbb51934beae48f12))

* Dev (#79)

* Quick fix to first stage count, added GO to not be counted

* Added maiden flight for Launcher Config and added first stage flight number (#69)

* Make it easier to re-import booster status.

* Automatically sync status/details of existing cores, create new cores as found.

* Added Support for Crew Tracking and Orbiters (#76)

* Added models and migrations for crew support

TODO - Decide on compat for orbiter name change

* Migrations tested and added serializer &amp; endpoints

* More work on serializers and data change

* Models and serializers done

* Normal vs Detailed Serializers

* Tests Complete and Moved Status&#39; to Configuration

* Admin models moved

* Fix merge issue.

* Fix typo

* Added astro: bio, profile_image, wiki &amp; bio field made bigger (#78)

* Added astro: bio, profile_image, wiki &amp; bio field made bigger

* Merged migrations ([`ab93e43`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ab93e43be0518ba1bd2dc6c3772a88c019273488))

* Fix small migration merge issue. ([`23d8cde`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/23d8cde7da6e0a55b4e8d3d4b0844db6980cff04))

* Dev - Orbiter/Astronaut data. (#77)

* Quick fix to first stage count, added GO to not be counted

* Added maiden flight for Launcher Config and added first stage flight number (#69)

* Make it easier to re-import booster status.

* Automatically sync status/details of existing cores, create new cores as found.

* Added Support for Crew Tracking and Orbiters (#76)

* Added models and migrations for crew support

TODO - Decide on compat for orbiter name change

* Migrations tested and added serializer &amp; endpoints

* More work on serializers and data change

* Models and serializers done

* Normal vs Detailed Serializers

* Tests Complete and Moved Status&#39; to Configuration

* Admin models moved ([`9522605`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/95226050e158c1a3dd725fd041c486aefda35976))

* Update field required ([`83ba84d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/83ba84dd6e963216fde1c2104051684f95710063))

* More delay and remove notes ([`731f97a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/731f97acc4a9514a039f2be426c1efa750e70a85))

* Derp ([`c71fc2f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c71fc2faa9ad5ea4cc037395a008a716a09f454b))

* Better bot logging. ([`fbd4ce9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fbd4ce9ef9b8b006558479564f6f4d72f1ad7be4))

* Add tests and fix found bugs. ([`5012a44`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5012a447be925d9b75124d7577edc586e66451bb))

* Clear instagram cache every 30 days. ([`605f84c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/605f84cab4e50d46fee39dffd99804fbb417d633))

* Add web tests. ([`a91b7b3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a91b7b36a003baea7dc532b974b72bf0bc6101f0))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`4c16d42`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4c16d42e03290ce4e40e7816e74db397ecbc7e00))

* Update README.md ([`86759a5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/86759a53325ab917baad22a794b96ee99b3d8a3c))

* Pass notification type. ([`bf0c706`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bf0c70699b4c4216fe17f3b6ff5dae9834d88cbc))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`95fb01f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/95fb01f680ed37d3a8703f0c83ddd6aa0c90a5c7))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`8893f65`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8893f659c75a5475b2198e8bdfd800b242472c37))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`ad0505e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ad0505eb8f04ff126fb38cd1ffdb0b1dc70f12b2))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`f5ec9c9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f5ec9c904ac7fe86cd71c2fedf8ec97d1d97f718))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`b7937ee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b7937ee1b3dd729fbca8c7e156a6c5c034f1c6c8))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`ccda36c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ccda36cfe70b481a6cd00c9fd67c8862713aac2d))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`1794568`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/179456863c9bbb549700459367d1476b8ea73e37))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`211b4c9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/211b4c9d26bbba69b5e0b86cae69850b170d9b38))

* XMerge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`801e8c4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/801e8c4d23a7d1a846ad2dbc1160ea1c5c2f39ab))

* add to allowed hosts ([`5d23361`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5d233614332e321ec1945fd000e9aabc3140d487))

* Fix notification bug - add some tests. ([`c542962`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c5429624be147caa82171b90593818fb54156503))

* write out a pid file. ([`ea475d5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ea475d583e78790045b25cd0e95e1faacfb82b9c))

* Better logging - next launch description. ([`cc853b4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cc853b4300ba5edb6706a8e4c141e01f41683ed1))

* I need sleep. ([`79f7746`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/79f7746e37d2df94b478d8b780deec56b1aadc0d))

* Fix filters. ([`e90023d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e90023d310bb38e9b49a2a39ca0d7644020144f9))

* Once more. ([`31e8ea3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/31e8ea3f05d6ad94af2d91da1cb89f33db69394b))

* Revert &#34;try again&#34;

This reverts commit edae063510947ed6b749a587f2071550af410d56. ([`b4d320f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b4d320fb03a6c062706d0939bf860aad93f2e6ac))

* try again ([`edae063`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/edae063510947ed6b749a587f2071550af410d56))

* Views clean up. ([`6a95387`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6a95387b68e737f367762e16effee126e0aa9f9f))

* Use thumbnails in launches. ([`2318d24`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2318d24a4b11c4e6b7abb5dedf9519c26212a0e0))

* defaults ([`d93a340`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d93a3406ff5e2a2dff0a5bb114b337d151fff2df))

* Modularize server settings. ([`86901d7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/86901d77cd5d34d02ed5fa221faaabfff0d5ce35))

* Try to get postgres working... (#75) ([`a014e41`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a014e41b508afa2a17a5795ad6f678b2366b1615))

* Add better forms for Librarians. ([`b9c0f27`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b9c0f277971f66ff6bb7221fd7dcc0cfa592d927))

* Add image resizing. ([`db75df0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/db75df0075f69f4c6ab4943de2f1b7fec7001c60))

* Hide link if empty. ([`06cc99d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/06cc99d952f8a0758bb987e27e49b553c03a93e0))

* Fix some bugs. ([`18a1e42`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/18a1e4261e66cc2c424dba1899f1f0abb48e4edb))

* Add model names. ([`1a43126`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1a431260648c82e7997852edc60645ca7935ffa7))

* Add flaticon attribution. ([`fa53c5b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fa53c5b4200ccb83568754b21d1e0b20e615d36f))

* Add bio and fix. ([`00b2aaf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/00b2aafc40a1f173e212f35d849fbbff462e6e1f))

* Dev app config (#74)

* App Config API

* New AppConfig / Translators.

* Add translator, start work on 3.2.1

* Work on translator page.

* Add About Us and Translators field.

* Breadcrumb ([`8bc7f8f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8bc7f8f7b77bac9af060e172c08836ad71bdfe45))

* Dev app config (#73)

* App Config API

* New AppConfig / Translators.

* Add translator, start work on 3.2.1

* Work on translator page.

* Add About Us and Translators field. ([`0967556`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0967556d267989025117966cb39e489cc1c2787f))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`9df5d9a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9df5d9ae08b7490b3d79512003a7019fc8cbff53))

* Small string fix. ([`f163c24`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f163c244ea3068900f21a03ffb68a686a792e438))

* Fix typo. ([`98def8e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/98def8e5d05cbc2a2083ef9722871efccba5a271))

* Add failure/partial failure notifications. ([`6bf7525`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6bf75254acc31e24c9b902460f6e71d219ea8711))

* Fix logging. ([`04c1071`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/04c1071a4d70714a9f5bee1651380155bce35850))

* Only initialize if required. ([`13c697d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/13c697dae0ccec3e983a303650f554f3cd55c7f7))

* Move getters to seperate tasks. ([`519feb8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/519feb80f2e593286a2cca9455f6b49762ab868d))

* Merge in new bot features. (#72)

* Get Started on Twitter

* Add Twitter Notifications to bot.

* Better help logs.

* Wrap up Twitter bot cog.

* Fix detailed!

* Fix detailed.

* Almost finished.

* Better logging - cleanup!

* Start on Reddit.py

* Wrap up Reddit / Twitter integration.

* Generate Migration

* Add news cog!

* Adjust timers. ([`8d258d8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8d258d81309135c1d1accc5220aa6f92ef18ab90))

* Add image to list view. ([`7245537`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/72455379cae6d8b03ab6166b7ee1e958c779c677))

* Update Django ([`5eb48ff`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5eb48ff26af37a118d1383aaeae87cdb1da1b245))

* Fix oneMinute notification. ([`fb24975`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fb249750fdd650b837906bf159910749192dc350))

* Test out logging. ([`f59f8f4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f59f8f4600e6f6e1a423aec84de443a7f9dc519d))

* Add Discord Admin for debugging. ([`aa8234d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aa8234d1e6b4916e6945468a2bc5772df2d53e28))

* Two small SEO fixes. ([`d5b761f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d5b761f3572953bf27ab8a89a383e1f197a316fb))

* Fix Title decsriptions. ([`a334411`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a334411d02a5542170e45b71cb132cfcbe8adfba))

* Small meta adjustments. ([`a731398`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a7313980736d85ea69d75b9fae5306d86b4078a2))

* Add robots.txt ([`190be2e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/190be2e7ca54b7b6286309fbf3919da30f3dfe13))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`d0f7b99`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d0f7b99a77aed6ac8f8fdfe4151bbb9c95fa09c3))

* Small changes. ([`221767c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/221767c7d994781c10f60640eb9deee3cb29dc4e))

* Add sitemap, fix fail reason. ([`4b3a8b6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4b3a8b60c3fa9e5fcbabe10b16ba52d261df4636))

* Better logging, disable delete of stale launches. ([`ec603ba`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec603ba144034c84237b47e8d5347cec8d8eb288))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`c67a9be`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c67a9bef859f45416070648e35f3437f85b10a6e))

* Add Android/iOS icons to navbar. ([`d2870ed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d2870ed61d1c99e9a8ddee1b4b8bb1f012c1c017))

* Fix a couple small issues. ([`1a39bef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1a39beffbac2c84f48db6afab45202a1680627eb))

* Add new filters for multiple locations and agencies. ([`8b18c4d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8b18c4de55d4164e25424a97542ab63a5f3cf5d9))

* Dev notifications (#71)

* Rewrite notification system, add in-flight and success notifications.

* I&#39;m a dummy

* Adjust timing.

* Finalize notifications.

* Adjust logging. ([`d36c5d7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d36c5d7bac92c2b6fa74bce31693278f2bf8b5d8))

* Fix issue with launch page meta data. ([`bb9e4c3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bb9e4c367cdaf57632cfc2ab7f53e00533fdf930))

* Fix issue with CEO field. ([`795fe51`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/795fe51566651c1c6fdd598a72b2f6f5c3eed68c))

* Change from kg to T for launch mass. ([`83d71b6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/83d71b69ef6147a3cd74e8ee80803eeae59c8070))

* Add flight_number, maiden_flight and SpaceX API management command. (#70)

* Quick fix to first stage count, added GO to not be counted

* Added maiden flight for Launcher Config and added first stage flight number (#69)

* Make it easier to re-import booster status.

* Automatically sync status/details of existing cores, create new cores as found. ([`9267f61`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9267f610399761924900211cd2e233bf203de1e6))

* Recent Previous check to every 5 minutes. ([`e0bce1d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e0bce1df39dc217f9d5b43df724f475b3df05e63))

* Adjust caching and query ([`0d792ae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0d792aee991e98d26d98754c752ced4236309c56))

* Quick fix to first stage count, added GO to not be counted (#68) ([`65f8212`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/65f821293334ed4aeec0096bdb0160c00536c190))

* Add orbit to list. ([`9433a8f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9433a8f2a3897c5b3356c060360a04673476eca5))

* Merge pull request #66 from ItsCalebJones/dev_admin

Add landing_status to list. ([`62f161b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/62f161b3f51800f4f034cea3bf0464d01f228493))

* Add landing_status to list. ([`7ec8515`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7ec85155fb3ae9cd24ee4ec088ab6b767da0dd23))

* Merge pull request #65 from ItsCalebJones/dev_admin

Use my local fork of django-jet. ([`9687f1a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9687f1a58280f0f76d41da9c0e6908e531ff1f9f))

* Use my local fork of django-jet. ([`da63f8e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/da63f8ece6bf811d4099c1e229e44dd356c847e5))

* Fix small UI issue - dont checkin log file. ([`790c10f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/790c10f90c1ac0bd33804645bbb5a013c505cffe))

* Revert &#34;Fix small UI issues.&#34;

This reverts commit f0eaa46336fb59254e824fc6f132191d1fe024dd. ([`d876396`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d87639637518f8bcc2d5302135550dc4eb1276cc))

* Fix small UI issues. ([`f0eaa46`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f0eaa46336fb59254e824fc6f132191d1fe024dd))

* Fix issue on front page. ([`e9f6051`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e9f60517bccd639dd4fd899302916d7b1efd6203))

* Hopefully fix unicode errors. ([`d3ddd0b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d3ddd0b7ba41202fb9dcb49b92b881f3bb87b953))

* fix silliness ([`8ecedbd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ecedbd29ff24eb60860898c55ea872442191e1a))

* Protect type field, make it non nullable. ([`4f103b0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4f103b09693f477031551b2fb5e5ce4d51f7a0bf))

* Prevent null status ([`96f818b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/96f818b66cbb5b90117eadb945ca0c043d0d4c09))

* Improve list mode. ([`06c04de`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/06c04de70a0b7e3a294f91bcdc411d3b19826c5e))

* Move reused to stage. ([`325b8e8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/325b8e879e162db9915bee3eb7c2af4a2e30ac2f))

* Add admin interface for FirstStageType ([`1e1a3a5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e1a3a5b98b6b55f1b309ccf68bc063c9f4ef164))

* Unbork migrations again, add FirstStageType and fix serializer performance. ([`9bb3d2a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9bb3d2aef013de010959935c4c3327dac2735197))

* Better way of preserving backwards compat. ([`b15cbb4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b15cbb42f459e3b7fa08a3cb07c7e7322c26a6e2))

* I dont understand how this broke. ([`b69d8f9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b69d8f9d3926c11e82d1aed05d51efa516763e29))

* Fix it for real this time? ([`d59d082`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d59d0820fc9149341d4f7d89afe5591348e504c5))

* Fix bug with Launcher&#39;s not showing in agency API. ([`5090ef3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5090ef36dd95d34a09f84c6ddfa4842c66a3d53d))

* Readd Status field. ([`3a5265b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3a5265b18eb17113173b8645824d4aa3125c4208))

* Fix launch number queries. ([`e9a2e8d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e9a2e8da81c5eebce39cea519caef8f309450dab))

* Unbork migrations ([`550416b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/550416bcd1067f62c9e72ee68fe118f897f82278))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`b73d88d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b73d88d2a40aaa7c300e91d291216dbcabb8034e))

* Remove silk ([`9536ae1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9536ae13239d314d91d6cae590925abc3a6ad2bf))

* Fix up caching and optimize DB queries ([`46edfea`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/46edfead06f596f5a3d62e311959cd78c55aec70))

* Fix crash trying to search by LSP ([`a5e3e04`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a5e3e049808a9c9b055ffac7ea25fdd4e69da6b7))

* Finalize a bunch of 3.2.0 changes, remove status_name and status. ([`47a18d7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/47a18d7afa2ba131fa8098ddaad95da49a8435e1))

* Add &#39;reused&#39; flag on Rocket, edit serializers a bit. ([`e13534b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e13534bb39477bbbfd785dda55106827d316f0f1))

* Fix views. ([`c296aae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c296aae765f595f80d3fa60592cb43c2d4c35b0e))

* Merge pull request #64 from ItsCalebJones/3.2.0_rocket

3.2.0 rocket - BETA ([`0cd720c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0cd720c5dfbd7fe55fdfec4aa6517c6ea14d015c))

* Fix all the broken services and web ([`160b707`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/160b70723338ad7908f1dce010479073cc677852))

* Move the UI to use 3.2.0 ([`c0bd3ee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c0bd3ee7a62e85c621437341108848362ecdb306))

* Fix exception on dates older then 1970 ([`8f1536c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8f1536ce63e276964648e2938a8200c1fb1dd3a7))

* Documentation ([`c3485f1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c3485f173e7c8db8051676c9b904f5a4ac984617))

* Remove ISO and EPOCH fields from model, preserve backwards compat. ([`21dc2e3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/21dc2e3b89a522b8a01457c469924165f1a211a6))

* Fix up admin ([`939eff6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/939eff6bc01d3b102cfd858a2f843248c339248a))

* Redo structure of launch/landing data to support Falcon Heavy ([`4424d0d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4424d0dfb94b7361e09e91c921b35dcd98d1de20))

* Add previous_flights ([`5d4de1f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5d4de1f513b5112b0d2490ec2942f999fd8cb5ba))

* Enable better error logging. ([`c96da97`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c96da97caf9f265686000fea3fa28ddf0d8aac23))

* TRy again ([`e8ff9ed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e8ff9edfd3ee081192251256ec47c2a8e08d9375))

* Edit serializer to support new field. ([`c84ec73`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c84ec73cfc8e2f6fdcea2289d2fd6bc862f703ce))

* Expose Status of Launchers. ([`14040cb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/14040cbb275509de8ef53462a153ffd7c00605e2))

* Easier sorting in Admin ([`ab60a3e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ab60a3e42430f7ee2fb83e4608b1c9925043f913))

* Add info_link to orbiter. ([`cebb54b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cebb54bd7305b1b2b53456349611d7b445407596))

* Final migration? ([`6cb480a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6cb480a7dbb780af109af67178048689f81c1dd9))

* Change from String to Date for maiden flight. ([`a10ae2a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a10ae2a76377bb8bd03185b5f323642573ad6fa3))

* Small migration change. ([`c2c833e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c2c833ea5fbc9c92d6094520e446685c88542a2e))

* Fix double notifications. ([`5a59242`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a592421505b1b346d87fa6aeabcbd52076ab57a))

* Add height, diameter, maiden flight, human_rated...

crew capacity, payload capacity, flight life, etc for spacecraft. ([`b861099`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b861099d33303e0d984a30457822aba2cabe0358))

* Derp ([`7f3a0f8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7f3a0f8628e396b1f3df86aa9ab1cbbe6971c1e5))

* Add a new parameter to return only agencies with orbiters. ([`2a3ad94`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2a3ad949dac8252b8ba7c269d689d2973563bd5f))

* Fix showing vidurls/info urls on 3.1.0 ([`7623315`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/762331507a3308f8374be873daf1a660cf5d71ac))

* Allow launches to stay for up to 24 hours on Upcoming endpoint, fix issue with filter. ([`d9fb0c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d9fb0c25cd0775457f2fe696936997cccd53e1ba))

* Fix bot crash. ([`951bc64`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/951bc6477a359fd53ae08e8c91a1adfca625ad75))

* Fix broken notification message. ([`ffa371c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ffa371cd71e49052c6759c1900702176267a0628))

* Fix a bug generating notifications. ([`7e9c9ed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7e9c9ed024bb02df49035251704efd3c4e40c248))

* Prevent un wanted deletions of parent objects. ([`533aaf8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/533aaf846f754712a44746eaff9f33d4fad53f3b))

* Small serializer change. ([`ec9fc04`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec9fc0492d8a4a9551daabb061cb69f60173882a))

* Add additional landing information fields.

Make it easier for librarians to input data, added landing object which is a one to one field on a launch object. Added serializer and confirmed backwards compatible. ([`866a1eb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/866a1eb17b6b6bd0fe7656027c29db639219253f))

* Add abbreviation of landing information to API. ([`a161f8c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a161f8c52c9d815a720befb8415206e4bd82e092))

* Fix 500 Error on landing data. ([`4a39b3b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a39b3b557cbb6e61da41989ed6c521bb61e2091))

* Merge pull request #63 from ItsCalebJones/dev

Reorganize - structure bot commands into seperate cogs. ([`e98658b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e98658badf7ebe970ba2e85d46d294ff41a03f98))

* Reorganize - structure bot commands into seperate cogs. ([`5e22942`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5e2294241eb9088eb85a553600a4f2d0f832b22b))

* Merge pull request #62 from ItsCalebJones/dev-discord

Dev-Discord -&gt; Dev - Merge Discord bot into dev branch, deployed to dev.spacelaunchnow.me ([`b7cb703`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b7cb70377cb32a9cc3eb734acbd2c213b1f5d9a7))

* Fix Serializer ([`7ccf043`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7ccf043d8a36affa3cca867538b0023e861d8e2a))

* Fix crash. ([`ea701c1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ea701c162978b72fa65bfd3ccdb1b33bfa99b9f4))

* Edit log location ([`a8b4fdf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a8b4fdffe6789e35b996c8b293cbd6d74584a375))

* BETA ([`bf8b801`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bf8b801807fb61ff193c02596bdefbe7c03badfe))

* venv ([`c2d8811`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c2d88114f84ab2d88d6c82e267dd7871987eba0a))

* Merge branch &#39;master&#39; into dev-discord ([`2ae4b5b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2ae4b5bc5a94ba527117c255c91211e89a6adc29))

* Starting Discord bot. ([`cbbe6ee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cbbe6eeff5e4667e5a56639e3e6852693e89e951))

* Update README.md ([`1456953`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1456953ae7b1b7b57c37f4d0d872bffafa3ffad7))

* Update README.md ([`e8a8768`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e8a876806b4f64bf6f9a759b9aed0b23fb0e3b53))

* Migrate, block null. ([`5edacf0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5edacf0eeeaa00a5d129f4dad3786c4d257657c5))

* ignore venv3 ([`f7173aa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f7173aa5cfabad0bdb826f36938a09291903b9cc))

* Add Fairing diameter, add verbose names. ([`11367f6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/11367f69fa1190b30c95b50ddfafd887488fdfef))

* Fix buttons. ([`56f1a75`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/56f1a75fbd4643af40460a56371bdc0a38828f91))

* Merge pull request #61 from ItsCalebJones/dev

BETA - 3.1.0 ([`177c9f0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/177c9f0fef294056fb484d93069ad8566a743f83))

* Move database configuration to config file. ([`1e29aac`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e29aac45004774de83ce51921e459d893c3260a))

* Add margin to button. ([`a8a1c5b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a8a1c5b3b415c1138aa32fac3bf13458d30d943b))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`6db2fe0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6db2fe0ad0bf5f6c95f9e75616939c3f5cb9c417))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`980f98d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/980f98dd5b42abf825ec6abf1ba06988c1f2e62e))

* Update badges. ([`01f211a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/01f211acb4b97093efd6d7e637c609b8d38c796c))

* Swap to Jet ([`41bef17`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/41bef177a484b1be129f79df62f9507a6c5ad2c2))

* Add launchers and method to import. ([`9530f4d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9530f4d5ee5bd14f4e110ede4c53a73c3cb7bf9d))

* Move configurations to another app. ([`88cfc0b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/88cfc0ba4f0e69d0451daeff209b618807251307))

* Add Launch Statuses ([`30511e1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/30511e111159db04a3daf855318d7c54ad9be4b2))

* Adjust mission sorting ([`36d70d5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/36d70d547e663e3869b66ac4e947d213be66dbc8))

* Merge branch &#39;master&#39; into dev ([`ecdc1c8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ecdc1c8fe0c33ad1193e147cffdc7a6ff5d4ecfd))

* Fix crash ([`212565e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/212565e97983bdf7159e9de06999fddc46967dbd))

* Remove Silk ([`6ef0578`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6ef05784f0b508868c99ccdf4d78036577a5f6f4))

* Add slug ([`7c461b0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7c461b0f72adcaba9298acd7105cc115ac676127))

* Add new fields, edit models, migrations. ([`c1d8e70`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c1d8e70d4cc66a5415168d21ee2f9923aba560e4))

* Add types properly. ([`486b574`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/486b574e20ed6d91f58fed31c045d4aa211ba865))

* Improvements to Index page. ([`43f02b3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/43f02b37dfb9740f0a46b2a1dd4580d62a76f582))

* Remove temp serializer info. ([`0e75eee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0e75eee2c3eafd1756522b026bb153aa7ce8eb7c))

* Fix routing issue. ([`796280c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/796280c5a35dfbb017da995482a5d1629eb649b1))

* Merge pull request #60 from ItsCalebJones/dev-payloads

Dev payloads ([`2fe9394`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2fe9394444e2989809a65fb11c68e9bbb2369d78))

* 3.1.0 - launcher model, configuration etc. ([`e8831e7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e8831e7e2e59300cbd8742c356e0b4d16ad87c3a))

* Revert &#34;Fix migrations&#34;

This reverts commit 34b197b6400854bc52e911a52c3fe6a2f9a5a720. ([`553c0e0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/553c0e033d38d94e57c22fcf33dbed18e018f83b))

* Fix migrations ([`34b197b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/34b197b6400854bc52e911a52c3fe6a2f9a5a720))

* Merge pull request #59 from JRascagneres/dev-launcher-specific

Added new models and renamed launcher ([`5a09fc3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a09fc36176479b11035c49bb679135c1b7be63d))

* Added new models and renamed launcher ([`160f2a0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/160f2a0d032b12d4cf5b048598b98af5f46fba5e))

* Merge branch &#39;master&#39; into dev-payloads ([`f3db3f1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f3db3f14f182872e115e454c8ba087e1ce59c81d))

* Updated Daily Digest. ([`2f08360`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2f08360856500c7fa6ff23aca2c72b23c8ae7eaa))

* Fix serializer oops ([`c80c544`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c80c544dd23942ef00f00982f6f4307c7c674684))

* Set max limit of 100 ([`2aa1d3c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2aa1d3c23c8c5fcb57eb229dbc68dce5d04e024d))

* Performance improvements. ([`74896fe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/74896fe9d3bbe35bbc34b8a95b0c5e91430c606c))

* Sort by Audited ([`1f4a204`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1f4a204c2104fad1caa3eda7fcbe2aeee18e743d))

* Merge branch &#39;master&#39; into dev-payloads ([`93c5400`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/93c540027e6f53150e47525b772231776f543f23))

* Descriptive ([`a2efe12`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a2efe12a4764d74c7f24988c4b5969180cd8de65))

* Update Admin page. ([`5b695df`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5b695dfec33d0e7592890532dc68d8e36ee8e62a))

* Enable signup ([`ad07c93`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ad07c9326a67087c333ba8b9ab7f936a463ae0e8))

* Payload Branch work in Progress ([`87a5bd7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/87a5bd781b574f3436bb771a6795abcac9ba2f8e))

* Testing 3.1.0 ([`9991e41`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9991e4163b641427f62d7c59f28fc2f3c15d1e7b))

* Add new query paramters. ([`3864716`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/38647164448c8b3dc8ec974b0ccee014240e9f88))

* Add Upcoming Filter ([`6cd430a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6cd430a470f4fb180a02a1c84059e3d922678616))

* Merge pull request #58 from ItsCalebJones/dev

Fix Vehicles ([`7383240`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/738324085e0319506bff9d33981521423e83435e))

* Fix Vehicles ([`b38082a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b38082a38c95ba0cd02edf1c416fcedfb7f33083))

* Merge pull request #57 from ItsCalebJones/dev

Add&#39; ([`c44bff1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c44bff12ce4f7140da47dbd14c42f15e72273bf7))

* Remove &lt;hr&gt; ([`7f69ebb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7f69ebb71846886199d50375251991509d7621ed))

* Change min.css ([`5308bc4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5308bc49b3d091f08f3f1081a9b381e56f951d77))

* Add group items ([`3062fa1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3062fa1f8e8c2c3d19e921020d0300eee0b543e3))

* Add Previous Launches to main page. ([`e851f41`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e851f41a9a5315155c62391cbbda7b5483d7aa20))

* Try again. ([`f18bc86`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f18bc865d323294717f428679d2ca8e526dabbb0))

* Fix image preview. ([`a3ae6ca`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a3ae6cad7a547e7429b9a68242f93223475a9256))

* add mode query. ([`52c962b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/52c962bcd15b276c0795f3a4abe41078f6812437))

* Handle stale launches. ([`c59c468`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c59c46832cc8045f7b9a4e8ce2c9f90056354316))

* Add List/Mini mode - details of LSP. ([`0a33483`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a334830c13ed00cc9448f2e41c23a154fb583c2))

* Try to fix double notifications. ([`914ba86`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/914ba864828ca6fd48de1dc1958e20da1826291b))

* Remove caching. ([`95231b4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/95231b41a1857874e2ae8a9e142a0be49912ee05))

* Attempt fix. ([`ec8eb6b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec8eb6bbd11b92eb653830ece87fe05cd1591174))

* Merge pull request #56 from JRascagneres/Launch-Data

Fixed fix_images command - Tested locally ([`1c5cb38`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1c5cb380561e1bdb775fdd357503efe21676e6de))

* Merge branch &#39;master&#39; into Launch-Data ([`adb2649`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/adb2649dd481ae558c3851f92b51284e42ec0653))

* Read debug from config. ([`bc6cddd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bc6cddd8e95282cc0a8ca0acb01864328bf7e1e8))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`b27ef03`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b27ef03ed2e43e096701b8410f4f925591746fb0))

* Merge pull request #55 from JRascagneres/master

Hot fix of previous querys commit ([`a23c8fd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a23c8fd681065d9a41ff8eb6a2d33a6055997332))

* Hot fix of previous querys commit ([`89a3f42`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/89a3f42764d7ab2be9b88b4a38d4b01a10083f00))

* Merge pull request #54 from JRascagneres/master

Added id querys ([`4e926c9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4e926c9aa5a2f6b4c9353628c92e3a39eee70e8b))

* Added id querys ([`5ca9bca`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5ca9bca12c783ab8a85553ea725eef55ccbf5b8f))

* Redo some logging. ([`7aacc79`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7aacc797777a88d8787e6f0dcd85b80a3ab2f592))

* Add cache timeout and fix query. ([`178342d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/178342dc7e3c2e14a284954de4f59c6aca51d71e))

* Add Instagram back. ([`3f77db3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3f77db39e4cca220f1b0caf3f3721154e968e74e))

* Fix images script. ([`e9a0882`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e9a0882e522adfc5aeb50f3782de7e3b7e5e6c9a))

* Merge pull request #53 from JRascagneres/Launch-Data

Launch Data Added &amp; API Fixes ([`b64739b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b64739b5515fc57fd6b81d4b34bd6f6299dbb18a))

* Fixed fix_images command - Tested local ([`d3fb221`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d3fb221cd668120ade4758b6c2ac0b6fc6a86d23))

* Made file uploads correct name format ([`07026e4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/07026e406596d475cd7d0138993cf3ddd0d573d6))

* Added invalid data removal to fix_images &amp; added recent previous launches to ensure in-flight status is updated ([`0c629a2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0c629a2ab7257ef084d7bdec2c319c5d239787b2))

* Merge branch &#39;Launch-Data&#39; of https://github.com/JRascagneres/SpaceLaunchNow-Server into Launch-Data ([`99a10db`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/99a10db847bb3fc6867823f47e965ab6c8a57138))

* Removed unused import that was adding during testing ([`3c4f926`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3c4f926f06c012881f2d112074d207d6358c35ba))

* Fixed launch image upload &amp; added fix_images one time runnable ([`cac7f0d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cac7f0d500925f0261e6c325ce58fa7cc68d83ab))

* Fixed indentation ([`0f5b0a8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0f5b0a8f684695c8061142b58c36bab7d2dfeaf9))

* Added longitude and latitude to launches. Made vidURLs and infoURls show in launches ([`eb07218`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/eb072183887e55f477b4557506faf69012e1a5bc))

* Remove Instagram from master. ([`e212427`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e212427fc675c09df64711f8b07f3a18e3a6d079))

* Merge pull request #52 from ItsCalebJones/dev-instagram

Dev instagram ([`8c3960c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8c3960cc18abdb2e930f85978b69744609a01b45))

* Add method to post Photos to Instagram. ([`0e32a58`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0e32a584b968995e7eef1715b1efe18ba02ddab1))

* Initial work on creating post. ([`271c7cb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/271c7cb5431c8a73dd130760fe411103ee764808))

* Fix bugs ([`ec0af66`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec0af664933017144a33d2fb7f5e691af0962c84))

* Fix slug. ([`b1c4dbd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b1c4dbd5a3f80d7a90562fa054fa7caeb3973749))

* Fix encoding ([`d87ac9a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d87ac9a5648aff1a16f848f4ba17c1911d856dcb))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`daff902`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/daff902e93d621c02bd783a83226831ab6ef8f5a))

* Merge pull request #51 from ItsCalebJones/dev-instagram

Dev instagram ([`4a02dce`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a02dcea7c88234b82c3a1142314f0fa1e0e5597))

* Merge branch &#39;master&#39; into dev-instagram ([`d74b772`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d74b7726640305fce735fd054eb7c1c73eae0f49))

* Instagram update profile on six hour schedule. ([`3b73631`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3b736317b9bf4b288806710f7df577d4bb0989b1))

* Add Instagram Library - integrate. ([`19339d6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/19339d665a995290e10d9565f5e1392e77be42ed))

* Add instagram to requirements ([`d0bba5c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d0bba5c5bc9dbbefec552cee8b10caf0d7ba4b2e))

* Update for iOS store. ([`7749351`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/774935183a38e84ef87f5ae9b832be91f57ddead))

* Add country-code abbrev ([`364ed72`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/364ed723424a3a4c79c0c2517cad250c5528bdc0))

* Add caching. ([`dac26ec`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dac26ece037ec8893fa89b419d3eb0bf2097a385))

* Custom 404 and 500 Error ([`2f45d2b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2f45d2bd9c3ee3806da788621922f90f288dd462))

* Merge pull request #50 from JRascagneres/api-additions

Added missing data points to 3.0.0 serializer ([`18ec691`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/18ec69103bafd38b2f709c26f27ae3dc44a4a061))

* Added missing data points to 3.0.0 serializer ([`3fc0d74`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3fc0d74dd30dd2db86e2221044bb6048944701eb))

* Merge pull request #49 from ItsCalebJones/dev-compression

Dev compression ([`5d7968e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5d7968ed2696e0069ceac75dda0ce7bc5d06c5bb))

* Use reduced size image. ([`673e872`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/673e8726fdb312005a52c5d64ebe493baedb945e))

* Comrpess image ([`dc43d4a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dc43d4a6ab412ba7b28f4314d1a0d3b764fad970))

* Compress Images ([`7da8326`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7da83266d9dbdb5ab65c240131da3abfda32111d))

* Preload ([`69270f5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/69270f5081a5ee64169a16851e5ebaf61afc664d))

* Try Preloading ([`07d1bda`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/07d1bda9e82989c29426ef046e44a6850d72f6e1))

* Try Preload a different way. ([`4195196`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/419519657fb477feb846fba56d2d12376b82caf5))

* Revert &#34;preaload CSS&#34;

This reverts commit bb6da9f554bf3821ef7aee62cd34ed203a08344a. ([`26e5300`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/26e5300ab1fe76d0562fe294c9a769fe91b74466))

* Revert &#34;ASYNC&#34;

This reverts commit abe785902d3de0d9a6365d32cd6fd106e54063d5. ([`89ac793`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/89ac793914f7c09913fd5675fc8107b433d9f6ce))

* Revert &#34;Fix issue with Stylesheet&#34;

This reverts commit 262b7b9334a3af43413f7776d0cd10b93e4f2590. ([`5986649`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5986649ba09b02fdc525d634eb88ab867d659f40))

* Revert &#34;preaload CSS&#34;

This reverts commit bb6da9f554bf3821ef7aee62cd34ed203a08344a. ([`de8b7ae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/de8b7aeba73616ff121741685d5c94998d8d69ed))

* preaload CSS ([`bb6da9f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bb6da9f554bf3821ef7aee62cd34ed203a08344a))

* Fix issue with Stylesheet ([`262b7b9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/262b7b9334a3af43413f7776d0cd10b93e4f2590))

* ASYNC ([`abe7859`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/abe785902d3de0d9a6365d32cd6fd106e54063d5))

* Minify images. ([`e798edd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e798edd33b7f56577c88e5d43734ce5420f0ccd6))

* Remove Image slider ([`abd3419`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/abd3419c49684a8e1dbc0aa64b0f39256b883d8a))

* Revert &#34;compression&#34; and use mini

This reverts commit cef0e6f7070cac11ae51e92a40ca73337cb7e58f. ([`a2c9081`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a2c908178d47a2b0106ff36f6d692fbf733a2320))

* Revert &#34;compression&#34;

This reverts commit cef0e6f7070cac11ae51e92a40ca73337cb7e58f. ([`73b8dae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/73b8dae476faba95c35f2e309b5b30a9b664275f))

* compression ([`cef0e6f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cef0e6f7070cac11ae51e92a40ca73337cb7e58f))

* fast collect static ([`a9a07ea`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a9a07ea5ce5b8fcf45a70ed2ec53a8ce7c7dafc0))

* minify shit ([`a94b9e2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a94b9e202e7e72f05023488dfc00bff1e834c21d))

* Fix v1 ([`aa76b5b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aa76b5b3283da1157d8a3fa2f741fb8acd6c8599))

* Fix 2.0.0 non-detailed ([`2be17e4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2be17e4b48b1731cae64e39d2bae4fa304256b98))

* Change default page size ([`28689c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/28689c2bdbe3c5c4fa3dd7fadd791133a8d4272f))

* API Changes ([`a940063`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a940063d220851f8345218f0fe617c11918111f0))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`f11dfa5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f11dfa573ae254499ddda3ffa8a9092f40f6cf14))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`054cbdd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/054cbddc184dcf624b8fc56b5bd9e81b7b0436a8))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`9791f0b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9791f0beebe4fd2bf986ce164971453de9c57af5))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`a85e75c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a85e75c31dc18a8ba040920850c7395a90dbdf44))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`44653d5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/44653d55dec0bba9d0b42b68ab74167d0582f97a))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`9fb9ec9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9fb9ec98905ed4d70a0adbee182920283a89fc58))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`dc5ff3f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dc5ff3fb4a8a4156a8f0c191466aa457ee0e5985))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`bf33889`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bf33889f47954e9f2d8863064d65f98e9f445aad))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`d39aa4a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d39aa4aa813d670268163058d5fed565d2f87aee))

* fixes to admin? ([`f6e39d7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f6e39d7e63205924b0e9d331dbdd2e4ea4bef4cc))

* Edit admin ([`28c5804`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/28c5804e4e45250f1978980dd27451657f899c7d))

* Make ID&#39;s editable. ([`1462473`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1462473ebdbc7362aa3a8849eb5917739e11f72a))

* Fix Serializer ([`0a4a702`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a4a702714ce3192f4e9076a508eed12b2d9670f))

* Fix serializer ([`1bec06d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1bec06d9efeb557bd5d941ce5608aed0671ee05a))

* Add last_updated and task for cleaning Notifications ([`b8ab051`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b8ab051f8034afba2894890a051be41d5ee382df))

* Fix launch_page ([`8e327be`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8e327be1704b07e63db2f6f88833ebedbc919c92))

* Change some fields. ([`1d55b5b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1d55b5b17690fda20a99051bd86551519592c9d3))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`74613cf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/74613cffe9466885f75eb79f8a22b53c3b44bbf0))

* Fix notifications ([`cbc7bbf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cbc7bbf73efc24d328bc7c716f6d8c1bdad26dc2))

* Fix issue with Check Next Launch ([`bfdb169`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bfdb1695655499179f9c6c54b7fa7fa3b36a121e))

* Remove DateRangeFilter ([`8ab21d6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ab21d630c02d25e19b469edb76a397c048d6565))

* Fix Images. ([`932afc9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/932afc9586c7e6fc439e0170b86a92f4c63ca30c))

* Remove unneeded CSS ([`d31da15`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d31da151e4b80bece1fb720f067e057860d2fe90))

* Fix daily crash ([`f071c21`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f071c21c3df60bcdabdbaf9b33eba657594b1adb))

* Add debug to Check Next Launch ([`1d7eac5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1d7eac5bb3c44321238102b697ac0d8b4e886935))

* Merge pull request #48 from ItsCalebJones/dev

Dev to Master ([`6de571b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6de571b7636641a2921c5452586a648967f19687))

* Merge pull request #47 from ItsCalebJones/dev-location-pad-serialization

New Site and API ([`db56bbb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/db56bbbcb3ca6abe653986bcd1d49a9668ddebdb))

* Change to 3.0 version ([`b804dfa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b804dfab7715a7973240681a2c0f4255681d2af1))

* Add more searching - filtering options to admin. ([`2f4599a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2f4599ace2fb4781aeaea7f5f533d19bfcc91f9a))

* Merge pull request #46 from JRascagneres/dev-location-pad-serialization

Admin panel changes and api ordering ([`255bc1c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/255bc1ca64e7bffcb95d812d0d32a8aace673a6b))

* Added more to admin panel, changed ceo to administrator (kept name as ceo in 2.0.0) &amp; ordering for api and admin ([`c28a4f3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c28a4f34aa6678fd6f0359c56060c076b3923150))

* Small URL changes. ([`c765c75`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c765c75e00c7a55293caa830b7eae72fdce31bef))

* CSS Change ([`0224a3c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0224a3c9218b593df44e0e2f020c111872401ad7))

* Final Ads? ([`871b4ad`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/871b4ad7f8221baeb46c614b09ad5546cf6a95fb))

* Ad changes. ([`15441a9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/15441a905a6064c121d8a52dba696d0bbaadd4a5))

* ad changes ([`1cebe64`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1cebe64cd0dcfcbf816dccc2e28f00ae361ef04b))

* Model Changes and URLs ([`5173b53`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5173b53640632d4bd7e919c96cebea508c4a07a3))

* UI Fixes ([`0ae72d7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0ae72d73eb5cb3ca238c1a445c806310a934fbfa))

* pull out URL ([`64c0114`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/64c01147a58aa1d28c1b1d9455b73b601aac5456))

* Small fix to orbiters ([`50692e9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/50692e9283a8bb543ed3dc247138772829837614))

* Some fixes ([`caa69a3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/caa69a331e69622e14643612cf3347a6cb0c8ac1))

* View fixes. ([`6f24cd4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6f24cd4ade6052877610331f8235b500244a5252))

* Merge pull request #45 from JRascagneres/dev-location-pad-serialization

Tidy up orbiters and featured agency importer ([`75b1daa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/75b1daa8864417920c8bd589ad769047373b2d88))

* Merge + added featured agency importer ([`76fc61e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/76fc61ef3acfc9c7d40b628ceff8a676826e4f91))

* Merge branch &#39;dev-location-pad-serialization&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev-location-pad-serialization ([`92f9341`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/92f9341693b967e94818828329ae93016d89a399))

* Merge pull request #44 from JRascagneres/dev-location-pad-serialization

Added orbiter conversion ([`bfb3a2e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bfb3a2e65975d1fd683935876d2617c360a3ba8e))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev-location-pad-serialization ([`b9c6872`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b9c6872c98797139decad03a3d66cdae2d67e7db))

* Merge pull request #43 from derkweijers/gitignore_bot_config

Ignore the bot/utils/config.py file ([`fdff834`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fdff83439da0f258d8053f0a79f04acf7f6d3f98))

* Ignore the bot/utils/config.py file ([`1fefba6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1fefba64d7536d2cfa6117a07dbe8972b664d5a8))

* Merge branch &#39;dev-location-pad-serialization&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev-location-pad-serialization ([`26b1406`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/26b1406f32ec615a0c803e07344508f26de5e597))

* Restore Launchers from JSON ([`c5d58df`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c5d58df1cfa9b828ea6c7f414cd6c814cc5b2cbd))

* Added orbiter conversion ([`9511887`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9511887074f1ce1bb206907962970b097d4e4da1))

* Fix Vehicle Class ([`c936d68`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c936d68b7045e48a20da8f3bbda9fd8ee7d0d5c2))

* Remove s_family from serializer ([`ab28a40`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ab28a40a7a4199590b5779c1b6909045ec267cbd))

* Fix crashes with bad fields. ([`387faf1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/387faf1b6e516ecee6c1b5b794773ab6d6db97c7))

* Remove LSP replace with Agency ([`5646785`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5646785950d5f0651af1bcabd64199acafd8f696))

* Merge branch &#39;dev-location-pad-serialization&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API into dev-location-pad-serialization ([`d19379d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d19379da762a403a2973ce4429bc3a4797377d86))

* Remove LSP Agency ([`85922d9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/85922d92765f05b3cd3bf4289dd85c46d47fd19e))

* Refactoring - add changes to models. ([`fbc71dc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fbc71dc5438f1b39a6891ac7fb975892f79ddd5e))

* Merge branch &#39;dev-location-pad-serialization&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API into dev-location-pad-serialization ([`a06cf96`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a06cf963e49ba8e8e0f1f93c3fbede58331d8af8))

* Another one. ([`12bc699`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/12bc69975575d66539f13eedfed0d5a192208250))

* Use my own version of bootswatch ([`bcab0ef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bcab0ef3d6ccf3fac386b40df742aa49ee85e4b3))

* Enable Pagination ([`194e11e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/194e11e0a0d04c1ec7a8ed64d566a33adb1e96d1))

* Not sure what this changed...yolo? ([`ba95df4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ba95df4db9fa1265d9f5784d60db09ffa254cdc6))

* Overhaul API ([`fa6c564`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fa6c564df0629ddffe0e1abc547d4545a0b706c2))

* Fully flesh out sync ([`b3bac6f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b3bac6fa1b93aa00a522fb522e64a6cc168e735c))

* Correctly run daily previous job. ([`69b55af`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/69b55afc2ce63f7966d73984a7739f5433636a5e))

* Try out new flatter structure. ([`38d59ee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/38d59ee14acc1ba46a157e3051616faaefb27289))

* Add launch data tasks ([`655f493`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/655f49302025e3eaea645111038123ad393f2ec6))

* Smaller icon ([`777e5b7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/777e5b748fe784c70c74bd919a8141ac5475577e))

* Final? ([`49f3e30`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/49f3e30ec01c8e782e8f640c9cec4204c4a7d569))

* Small updates - maybe final? ([`9fdbf09`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9fdbf091f74fa68f6cd4eac4be5b3f586f671d12))

* Changes. ([`e396dfa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e396dfa11ad1bfd067430abb508711a3f59e69a1))

* Almost? ([`a913b84`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a913b84524ef26af2275ac41382d0baf43a55e9b))

* Changes ([`4cbb983`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4cbb983352aaad6eab5399f139dc3e4e13386b2c))

* Nearly done ([`e3783c9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e3783c9287ac19ac3825e2fbb8a3f12470345dd4))

* Fix migrations and edit serializer ([`93f17fe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/93f17feae0bcc8c4897d44be9fa2fd10b8031ff6))

* Remove easy IP ([`0e5b5f1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0e5b5f18f9b8b5ccee94fef8a05c4ca9885c255b))

* migrations? ([`3d6bd36`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3d6bd3693f7b96d74ee954fa5634e58dcf3a6f28))

* Merge branch &#39;dev-api-proxy&#39; into dev-material-refresh ([`b0c8d87`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b0c8d87eb5a61564ead40aa7e3c740dc0c79308d))

* Merge branch &#39;dev-api-proxy&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev-api-proxy ([`100c3a1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/100c3a183d580184504547e28f0afa8ef86e949d))

* Small model change. ([`90f08f4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/90f08f4360be2756e8fb1b5e5a0fd4d820b9006e))

* Add new launch API ([`4885671`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4885671d66b30beb726b5f23547fe195a726814f))

* Try to figure out something. ([`c3e2ae5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c3e2ae5998a7b654a2bae750d656504e939710e3))

* Start adjusting model and adding new endpoints. ([`769017d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/769017d27fe590d7361a3f1b9abd9fc256a83d88))

* Nearly done ([`76fb35c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/76fb35cdf40afa9d9128bd07862463b31d098d6f))

* Nearly finished. ([`72166c1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/72166c16ace6d62a948deb4b2ab208022d34e2da))

* Edit custom CSS ([`63c4fc2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/63c4fc200a09ba7ce2915f6076ece83598d4d590))

* Start work on UI Refresh ([`848a653`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/848a653f12054d91b2d0b1a3f2a428e555ef6262))

* Merge pull request #42 from ItsCalebJones/dev-test

Dev test ([`938393e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/938393e2c475a88f1390301779c6197f294f2343))

* Add 2.0.1 ([`5a0222b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a0222b075923044cb4c658dca3d8f650e8bf099))

* Test ([`e4782b6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e4782b6f6703ffc7b0e4a8fe6a6b1002282d5341))

* Small change to notifications. ([`f184f1f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f184f1fa400fcee136c9af07f2241e3f0dcc2007))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`c514700`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c5147004e9489e079887b48d1c01c4d872fc49ab))

* Handle Flutter notifications better. ([`f8c8dad`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f8c8dad89132fd4f9f15e29dd331c13030109ba2))

* Well that was easy. ([`25cd4ac`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/25cd4acd74e9ba0b810cd174da94da095df54e69))

* Fix small issues. ([`3340fc7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3340fc7811a75ee4de8300a9ff893f05f6ff1de1))

* Remove debug code ([`0a54ba6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a54ba6cb884f298f098872d7696919429b21cd4))

* Fix Flutter notification crash ([`0858878`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0858878ec8d4c1a2c0e88b89518edb4dbe067729))

* Use notification_type topic. ([`c7fe666`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c7fe666033802305d96acf0fa00436bee1d2d4e5))

* Fix Digest ([`1d20e32`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1d20e323d78cf4a6f232fa6255478dbc0f925385))

* Optimize Imports ([`914d7b6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/914d7b6d127d67be4e35006e8beb880cbdfc3214))

* Fix strings in notifications ([`246369d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/246369de8f03f800c1c8cd5912a82ab090e64926))

* cleanup digest code ([`54a7622`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/54a762223a66f8b211179106e7a5992da3e06919))

* Merge pull request #41 from ItsCalebJones/dev

Update requirements and change capability ([`7087dd9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7087dd93b59384e5c35d8aa4d831d8dc7ea8d25f))

* Update requirements and change capability ([`a0e3b58`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a0e3b5839ada90651b4dda64f2c3a40656868105))

* Merge pull request #40 from ItsCalebJones/dev

Dev ([`dfb7d49`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dfb7d49948b88925231905eff148d323fa5239be))

* Merge pull request #39 from ItsCalebJones/dev_news

Dev news ([`360b30e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/360b30e5ba2e6cc2aaa7b3d270519e9ee3e9cc7e))

* Rename ([`46e7b03`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/46e7b037722810df37356aa822110badfe56c0ab))

* Send to Flutter devices. ([`4e974b0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4e974b042795708b17c4035ae009d2672714949b))

* Merge branch &#39;master&#39; into dev_news ([`fbbc307`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fbbc3070d7174d7406a24bc37b59b5f3706652b4))

* Fix notification bug. ([`b3ec7e2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b3ec7e27680fa4ce263da104ebaa0fb19920330e))

* Fix Typo ([`4fa75ae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4fa75ae8c79f7410a579a26289c6cd4e998a72b8))

* Email by Config file. ([`b5cd48d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b5cd48d133a5f47c6358916ae550d7f8a75700ab))

* Implement Zinnia base. ([`8baae61`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8baae6162b3531c613cda77ba254138af872ddf3))

* Add Blog ([`6c43b2a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6c43b2a584be2c8ae917dd6ed9ac5175f1d51524))

* Add Material Admin back. ([`2797649`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2797649ab149ddbf6833f8c3a76b2582652d1874))

* Merge branch &#39;master&#39; into dev ([`7a64b20`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7a64b208d29f28a744326e793a24c5ac05c49577))

* Finalize TOS and PRIVACY ([`02abebb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/02abebb6186470cf24a452c10e74a580f749e74a))

* Update Terms of use and Privacy ([`9448db4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9448db475b6ccd2f8fd17c10e8438c8d664f6ed7))

* Add Terms of Service ([`e40ad21`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e40ad21d7915c7119ddf48b17d58461f2b527541))

* Add Privacy page. ([`175757d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/175757d434ba2833a462a1afc362e6faaebf1553))

* Merge pull request #38 from JRascagneres/dev

Finished some TODOs and added Agency ID to serializer ([`5491a3a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5491a3ab621f8838a2baf5d7881e07b4bedb6c91))

* Removed duplicate imports ([`ae359ee`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ae359ee08c76e10cad0e230ddd09117cc80f8350))

* Added ID to v2 agencies serializer ([`35e370a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/35e370a26e80038f6cc4b8144d3362f1e93a5e31))

* Just a couple of TO-DOs ([`5acd974`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5acd97412389c039691cd189d272495a81ff4970))

* Merge pull request #37 from ItsCalebJones/dev

CSS, Events... ([`20c1c08`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/20c1c08180d5f7ff85a7b6c370cebcafe9d67d63))

* Revamp Launches - step one! ([`98d2de2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/98d2de2e1d91ee756cc137a465829f6e945a1f04))

* Merge pull request #36 from JRascagneres/dev

Added events ([`5154b6a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5154b6a40a10fbd02a9c6e9b49ea4c6787600310))

* Merge ([`dc339f0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dc339f02ba92468d80cb653e8d761a8c7c67f05f))

* Added events ([`3db610e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3db610ec3061fc30690bbf4088e3ba5811bb9016))

* Change tracking code to launch first. ([`a7fa5a9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a7fa5a9cad2266399538ab8b17de848c8d30e7e1))

* Merge pull request #35 from ItsCalebJones/dev

Updated images and Analytics. ([`ff145d8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ff145d8efa7b67cadf9204326ab76d27c82b76bb))

* Updated images and Analytics. ([`233dac2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/233dac2b49d46fd5800a6edcc17f4203c105f3c8))

* Merge pull request #34 from ItsCalebJones/dev

Better Permissions ([`496c1e3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/496c1e3eeec71448f073e4d26726f4540a4d473e))

* Add better permissions. ([`492b026`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/492b0264261c6247e38f9a9ab653e479e82df094))

* Merge pull request #33 from ItsCalebJones/dev

Add Fields filter. ([`80b1b80`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/80b1b807f7fd1cb409c24716635c0f7b11afdf51))

* Add Fields filter. ([`e63c65b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e63c65b2ec3e872207a8f7deff5236b174422b72))

* Merge pull request #32 from ItsCalebJones/dev

2.0.0 - with AWS and Google Analytics ([`c36bdd8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c36bdd81e6a3f12d9170962591e4537ebbfc2e2c))

* Add Google Analytics ([`0036a80`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0036a804a19444012307b96205ad325d82697949))

* Remove legacy image URL&#39;s from v200 ([`fdb221a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fdb221a2e5dadec1f95d90f6e8fc96e8d563accd))

* Remvove CORS library, add CloudFront integration. ([`069977f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/069977fae9dda559caeaf49db243a27e1e4d2285))

* Merge pull request #31 from JRascagneres/dev

Switched all images to S3, added legacy field which v1 uses ([`5776d71`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5776d71f0322713b0f2ad41a96c025b21475736f))

* Switched all images to S3, added legacy field which v1 uses ([`edd0f46`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/edd0f460e0c8ffbce57764de113bcd7be1b9896a))

* More reliable way to determine extension. ([`c23cd1d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c23cd1d88103494ac4c32fe8ebbbe99d9516ee84))

* Make it so that other categories can branch out from a media bucket. ([`f50928c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f50928ccf78526933bebc7b97e0f946b106fdc55))

* Merge pull request #30 from ItsCalebJones/aws_static_files

AWS Static Files + Media Upload merge ([`08a298e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/08a298e14ef6939fb862ddb1e89b71c221c8fead))

* Merge branch &#39;dev&#39; into aws_static_files ([`d5dbd39`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d5dbd3931ec9fdef16538e0db0343751070be117))

* Merge pull request #29 from JRascagneres/dev

Added Logo Upload to Amazon S3 server ([`e5cd2a6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e5cd2a63f10229fa60b0df410def5730b6af782a))

* Finished automatic upload capability ([`9dbc44d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9dbc44d387d1708392f1c9ab8eec65c0c65f1d0e))

* auto ([`4c1d896`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4c1d8964b340c35ef7a257221e05821dded49ffa))

* Add migration ([`d0d9d26`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d0d9d26f0f710de4632d46ecf4e7055f877d5ec2))

* Fix CEO field ([`78b8578`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/78b85785e4853bd1db1b96f5905d34a37c05e78f))

* Merge pull request #28 from ItsCalebJones/dev

Version 2.0.0 with Migrations ([`4726ce7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4726ce7dcc9369b46e0a4efee94d6a579dcdf7f3))

* Serve Static files via AWS ([`50a7d83`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/50a7d83b62522873b00a15935acf4d7019db49e1))

* Merge pull request #27 from JRascagneres/dev

Fixed bold name - Super Important! ([`b14fd2c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b14fd2c6f050d3af5ed6d505715d2cedb75059c2))

* Fixed bold name - Super Important! ([`25df255`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/25df2558d0212eb8256a461e670ceedf8a490c12))

* Nearly finalized - ready to stage. ([`23281b3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/23281b3d4ae9a2ede5b4a3c9861d9cba6ed6d5d8))

* PEP8 ([`06583b1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/06583b14ea26aa08b32eae59bfbd1cef8eb31de6))

* Time out periodic tasks. ([`beba805`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/beba805f0d3e0939e1c1f50e121e234db98f5683))

* Code consistency. ([`03ffce5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/03ffce50ee46d19050f428d686c7a2b0762ea842))

* Fixed - final migration. ([`2598f36`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2598f36d7bd2a0850da708102abf2b1f9304ee87))

* Merge pull request #26 from JRascagneres/dev

Changed a small bug in automatic importer ([`d0d2583`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d0d258376bc2e3ac5ba3da46b15cc74d1aa705e7))

* Changed a small bug in automatic importer ([`3e582df`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3e582df1c589d6d5642491467286f90dda07c86a))

* Super close to figuring it out ([`d8ca63d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d8ca63d942a60b570061d2e1156f38db30ab98c6))

* Merge pull request #25 from JRascagneres/dev

If the agency already exists it now modifies the ID instead ([`17eda7d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/17eda7d7547a9ae5d9d23d440068b74a2f59d231))

* If the agency already exists it now modifies the ID instead ([`be781ea`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/be781eacb888191abad0b0361120be1ebce76be3))

* Merge pull request #24 from JRascagneres/dev

Changed v1 views using featured field and also make description not-required ([`5a8f48a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a8f48a2d43fb52eb3221f15825648651c8542b9))

* Added myself as contributer ([`2a251ed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2a251ed5852e457e3e35cbe58b574fbd88c2b562))

* Changed v1 views to appear the same, utilising featured filter, also made desciption a non-required film ([`01576c1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/01576c1fa604f75c6b8147851b7a57e4e42ebd66))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`6d00e33`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6d00e339ad67fc2c1d5200422b773531e935e448))

* Fix admin view issues ([`c7470ed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c7470ed2db108f040e57aaa79d3655b83019190d))

* Merge pull request #22 from ItsCalebJones/dev

Dev ([`5f166b5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5f166b56acb697d296ac28a8d97ff781ed19db9d))

* Merge pull request #23 from JRascagneres/dev

Added Featured and Automatic Adding From LL ([`ef90c7a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ef90c7a16a93d1cb621dc3dee6274206f75cacd9))

* Changed default value for ID ([`768c294`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/768c29445d849959f88968e8d2780472fc8fa7bf))

* Featured ([`66a66f0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/66a66f09883b15df9cbc29f8e5eb4781100cb76e))

* Merge plus auto add ([`580c777`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/580c7774078c9bc6ff63be77391cecc47e5d4f0b))

* Fix issue with Unicode ([`3a13fc1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3a13fc1bc7edb3ce478634ef9d32db724d78f223))

* No need to specify serializer. ([`622c3cd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/622c3cd4cb8711cbe2146dad8d4ab11f43e37876))

* Merge branch &#39;dev&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server into dev ([`76ac208`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/76ac20895fca33f4323fc1bb8ed99dec1871b759))

* Merge pull request #20 from JRascagneres/dev

Dev ([`7f5a3a1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7f5a3a1ed1344304538763c5fb7adeeb893a2730))

* Add pagination - move to using config file. ([`b28e56b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b28e56bcc9b564362e5b729803d3f2a1c1ddaff8))

* Importer ([`3c138e0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3c138e085c334a08b0f02b7c04a83a8b59c0df56))

* Merge branch &#39;dev&#39; into dev ([`8c873a8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8c873a82a7a3614514937573c9b01bafa0ad24e9))

* Removing config file from git ([`ddb66c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ddb66c231e5f1a2db7cc76a2b39668eb13b798fe))

* Merge branch &#39;master&#39; into dev ([`c13f0c5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c13f0c599f35a421df05603e99ab29d76752d469))

* Conflicts resolved ([`ab4a9d8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ab4a9d8e90c1d2b30fcf1b79b7aa50c11ecbe773))

* Fix notif issue ([`0463f62`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0463f62666392a3e13dac79284033a3fb7afe295))

* Fix crash ([`6d4a661`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6d4a661d7085c1fe34462c500091deed316f206c))

* Merge remote-tracking branch &#39;origin/master&#39;

# Conflicts:
#	api/admin.py ([`f763b5e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f763b5e810311e8dda268e2107046a5f02becf4d))

* add fullName field ([`8ca82ac`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ca82ac550cfbe8969fc3a6b5ac17dc3e826a8e8))

* Add Alias to Admin ([`4a093d9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a093d91aa6b8eee28c4968879575e9526bcaf9b))

* Serializer Changes ([`f2de008`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f2de00874ba704bdb88b9066aa4b4835d2d8b768))

* Change serializer. ([`3d8aef1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3d8aef18f495f8f498b34e9c37b2c4fe0bf61d7b))

* Agency URL ([`6c49784`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6c49784e41893e0d42651d7f389d13211c76ad94))

* Add filter option. ([`0d443da`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0d443da0ea1607aab7c0e31b12f00054b8399a30))

* Description length ([`21e24e4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/21e24e4d13232db7bdef4a578e3434e8bbe32433))

* Fix from migration ([`417848f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/417848fb10f54448734bbe1f7435df4f2406926d))

* Done ([`8e58e99`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8e58e999ac2fd884c9dec33e973849233cd54767))

* Admin Changes ([`8539763`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8539763d2ba4b5c8cf7b884b8f876aabfd47f119))

* if launch was within 24 hours send netstamp notification ([`69ff088`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/69ff088c1f4a9d7a1961939e244f6e4b6c77d065))

* Fix Notifications ([`4b0a41b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4b0a41bc40e6f3d3c2a8ea53d7bab9e728f6764f))

* Allow blank fields. ([`49b4936`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/49b493610e78bc47f077475764705f3d2468bf0c))

* Go back to page_size ([`0540db6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0540db610460ad283b4247dcbc40521c96e5d0fd))

* move from page to offset ([`ccc9b60`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ccc9b60cccf8633c893feef9430d22f273d3ec1c))

* Add filter to RocketDetail ([`bc59efb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bc59efb347d92af0bb1fc2976ca4e11c96f5917c))

* Bug fixes - NEEDS TESTING ([`529a4ef`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/529a4ef4c452f75ad3d63c2ce976e45c2c6878b8))

* Add discord link ([`03c8527`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/03c8527aed468a6e127a238020ac4e2040af286e))

* Backoff criteria ([`ac3bf24`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ac3bf24e053624fc7a439922d62b91690dcb46a7))

* Slight template change. ([`88be7c2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/88be7c2c7869375c383916f59575a93884f0bc8b))

* Im an idiot ([`4083e65`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4083e6521dde63db8f95d9ab5d182f6960f7f22b))

* Fix error ([`ce59281`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ce592810a85ab9f26764125a1cc94b2f764e1d09))

* Fix the thing. ([`451eaae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/451eaaed33ec4e2872d4b5f2e3e60b27714de0a7))

* Fix logging usage. ([`375eb7b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/375eb7b6ef1cd08e8a4878e350413b5a4f66982d))

* Fix for netstamp changes. ([`c57fe27`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c57fe273a283c8fbe12d02e68a9ab0d687d5ca5b))

* Fix looping notifications. ([`97a73bf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/97a73bf05db3c0f4fb578e58b85d0564afaa38ab))

* Merge remote-tracking branch &#39;origin/master&#39;

# Conflicts:
#	bot/app/digest.py ([`1093e2d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1093e2dd76a2e4cc3c1d724f18de8b79cbf91b3d))

* Add ToDo note. ([`09f9f5c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/09f9f5c597b82bdb27de69a93792ce6963893f03))

* Progress - send notification_type.

Allows clients to decide if app settings allows receiving notificaitons. ([`e496ea8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e496ea88b01e02d851af0c1d2339759103c1e920))

* Bot changes - support notifications push website a bit more. ([`2692bfd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2692bfdde99ae0ab6bf330ac9fdcda522996f6be))

* Dont send image if its blank. ([`0c1e80a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0c1e80a33414b8196f8e03dceee4919cef831cbb))

* User Agent fixed, mobile embed size fixed ([`840b847`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/840b8473af652956eb2a228b388c46175bc9a906))

* Fix User Agent implementation ([`8afdcb5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8afdcb56855ead5f10995a748798f2669a85a46d))

* Browser detection ([`3f3d2e6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3f3d2e6ff8785d9056561dc1a58ed7910706f64a))

* Ad layout ([`939c1f3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/939c1f345e4711c05fc0707eacc0a1f549811969))

* Merge pull request #11 from ItsCalebJones/dev

Dev ([`0c3fc06`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0c3fc063e4bfe52e9f8880d3bc1336483aa4d90d))

* Last ad fix ([`5b3c6cd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5b3c6cdb456cc0b090e2eebccb86683e4708a205))

* Merge pull request #10 from ItsCalebJones/dev

More ad layout fixes ([`6d77bdf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6d77bdfc72b81b5739b61e66d6e349074f429af9))

* More ad layout fixes ([`2c3f858`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2c3f858d302073ea256a0a16562e2d2a0a5d56d8))

* Merge pull request #9 from ItsCalebJones/dev

Ad bug layout fix ([`ef794df`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ef794dfbd29060a8a746f5d64ae895d7abdba1fe))

* Ad bug layout fix ([`1d72ef5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1d72ef585f610df8f6398c79dc4a55e23aa63598))

* Merge pull request #8 from ItsCalebJones/dev

Dev ([`e937aa2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e937aa27d80124c7ec1ae52470a0096bf7b516d6))

* Add Adsense ([`d54254c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d54254c9d61f95127ae01edc89f06e04306215de))

* Improve some SEO. ([`6969855`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6969855ed36678107089bc5a42c6b2790d004a86))

* Merge pull request #7 from ItsCalebJones/dev

Add Notifications - Digest ([`865d377`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/865d3772ddcaa82fd1596c7b9a33ec5a4bdcb53e))

* Add Notifications - Digest ([`a26b205`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a26b2055fa4ceb0e4608e55aa21ecf066b939273))

* Merge pull request #6 from ItsCalebJones/dev

Dev ([`b3422a9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b3422a989e7ed96b42bb9770514a7879a81c8c30))

* Fix error in notifications ([`480a808`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/480a8085068042da961a086f33c9ebf8dd53901c))

* Add icons ([`f689c4f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f689c4f94a5e7f988f3c3a8e187ff2f8ab5dd9a8))

* Merge remote-tracking branch &#39;refs/remotes/origin/master&#39; into dev ([`5d87d34`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5d87d341f7f3eb8012e1025dbdf2883d856a9fdd))

* Updates to URLs fixes for model changes. ([`f349ddb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f349ddb47171b7660f932477cc399f85832c32a4))

* Merge pull request #5 from ItsCalebJones/notification_launches

Notification launches ([`abc6810`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/abc6810a946b3bf00773dfd2e076131788a3f11f))

* Add Admin UI ([`5b9e5e2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5b9e5e2bb17d92818ad7b795d75e41a0c47c216b))

* Merge pull request #4 from ItsCalebJones/notification_launches

Notification launches ([`6ffe278`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6ffe2783960e35c372a8c7d53a79a83c7c8a69f3))

* Update boots watch ([`7bdef54`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7bdef544ba34d8e86cbfe7ade978ecadbc4387e5))

* Merge pull request #3 from ItsCalebJones/notification_launches

Notification launches ([`17154ce`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/17154cee24bf44c68775eea04955e9a7b46ac196))

* No longer send URL ([`7384313`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/73843137e505c0e28f0bb1f29c62fe70cf464417))

* Add filtering server side. ([`ea6c52c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ea6c52ce268cb786a0ad239919260bc4022ebfd9))

* LSP launch data ([`b45d72f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b45d72f46917a5629acd39d371ed686d4774c5fe))

* Progress! ([`868b4e5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/868b4e5a0e52a048bd2315e5bf21776477fc9113))

* model changes WIP ([`81f6d0a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/81f6d0aa0e28791093e236776f06895afc65aee6))

* Push changes. ([`413079e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/413079eda3eb35dd0057259961e2114b12f889e0))

* Working on notifications ([`9ff8b85`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9ff8b858045915939df067e686fc779478c6fbd7))

* variable name changes ([`9aef7d9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9aef7d9cb50c29d6d23396f973bd2645d590587d))

* Fix a few things. ([`23d8efb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/23d8efb738324e09898572397330a3fa88975d8c))

* Remove JS issue, for now. ([`f3ec6bd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f3ec6bd910912b598ef9403924fb93df1c8896ff))

* Rename webapp package, fix JS bug. ([`acff5ba`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/acff5ba994d855c7c5cda258c13950d8d1b61bc5))

* Fix license, add https for JS ([`aa78029`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aa780296c92ab93f68f13cefe695f17291dcb089))

* Update README.md ([`acc390a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/acc390af42406d2c6722ff45068f509831ef4c10))

* Update README.md ([`3061c41`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3061c41ac9ec4196d481636b57c7ea64fc7af728))

* Update README.md ([`bdf4c07`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bdf4c07dc8fbe90d263e12d8f12d3353eda12cc2))

* Update README.md ([`54a4867`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/54a486757ff7a3cfeb7aa9bed702a45aea28431d))

* Update requirements.txt ([`b9b4b90`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b9b4b906b94530308bb366c25197f39fed36a511))

* Create README.md ([`8de244e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8de244ebfb68baa4cbbc257e39aa95aaa27c17f0))

* Fix / ([`48fd495`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/48fd4950095bc4245fa60d8fce0979cba66306dc))

* Images ([`c2bf599`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c2bf599c842df5b19af2b1611529625c6e2548af))

* Default image. ([`3214b93`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3214b93d94d3fc72c42a8f597490e218743a90e7))

* Remove code ([`1ac8f08`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1ac8f087bb784354c58ea49e4a9717ea83cd3772))

* default ([`ac49fa8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ac49fa8ffd0f0d8c9150795134a40b132154d7c0))

* Add default image width ([`814e489`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/814e4893749fb36b87cc66d5e8d47123bd8c88df))

* App ID ([`61e6b86`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/61e6b86b04f74976cc53d68cacc8f65ca266f49b))

* Try secure image ([`875dab5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/875dab5c4fde6064a8edfff64eb5abd3410f739b))

* Fix type ([`8ea1881`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ea18813b6a4ded67fd6cc776704aa670f5b31b7))

* fix www SSL error ([`be56d0f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/be56d0fc01891cc26cf255621fe74db50314e7c2))

* Fix clock, add meta tags. ([`7867581`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/78675817da3ff174b586687e929427ec92eaaf52))

* Change to using 1.2.2 ([`cc8c617`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cc8c617943a0722f53a9ac46d6c62184b6aaa803))

* Merge remote-tracking branch &#39;origin/master&#39;

# Conflicts:
#	templates/_layouts/base.html ([`771b30a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/771b30a95ac17c6e1250381d995d9808e0581e28))

* Add favicon ([`16e9aa9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/16e9aa9b9448551b1e3a62ce9c63be0762c0635f))

* Updated ([`a7d58ff`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a7d58ff0e9b51ed536644121c0d2e82053e23da3))

* Add a countdown timer. ([`23f8b6c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/23f8b6c0d85ff8fdfc1cb229bf661a3a7d7386b8))

* Fix bug ([`932b79e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/932b79e9fc1bd4247485d96dc67f56efde2fd113))

* Commit ([`8a42535`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8a425356ce8975efbd0db289c8bc8c31745c82cb))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`76a71e4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/76a71e4904e237f11f832d4605e86c95ed6d090b))

* Merge pull request #2 from ItsCalebJones/web_app

Web app ([`87665f8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/87665f8b71a8a8c0fab2e2b330d7ff4285809f23))

* I think its done. ([`291dd4d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/291dd4d887c57bac88b023ff4e6ad6e894f2912f))

* UPDATED almost working ([`f73391b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f73391b3f5cc1d291aa19ef3c7bfed284888cf7d))

* WIP ([`253eb15`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/253eb153e8bc0c01cb978dfe4c4f9bb8cc7fe800))

* fix settings ([`01af7c1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/01af7c183fb0a414b5c17ee88a3fe509e7e783a7))

* Add images to tweets ([`e1bbde1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e1bbde1e1a7401a415ffdf1557137dc5385e0bd0))

* WIP Next Launch ([`7c01e9c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7c01e9cb34acf1168ba11c4233b6c5b7fdc21658))

* Add Index page ([`4b1cf18`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4b1cf1829a30b3719fd14e0d5a99741944eae213))

* Dont panic! ([`5421777`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/542177731355f9b6fa0e987d20e3288ab5000faa))

* Fix notifications ([`4ebae68`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4ebae68165a846a954e20454af6bd2b99ab69d21))

* Logic/Format fixes. ([`f154e07`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f154e07daeee9736adee0f43ef2635e81e001e38))

* Merge pull request #1 from ItsCalebJones/dev

Merge to Master ([`c2d1099`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c2d1099423dea28829335b29e5f4beef19b500e8))

* Improved logging, fix notifications? ([`1e35539`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1e35539f90eb6094d6245e64ef00a533ef863033))

* Better logging ([`06f1419`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/06f14199b1f44281630e3627b5f71f4adeb169dd))

* Logging ([`cae0881`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cae08819d7e9f73f635ffa27e89dffa735415df0))

* Finish import script. ([`2e52c27`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2e52c27da301e01364a12b9e6392e07a94f72337))

* Attempt versioning, start Android client testing ([`92b34b9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/92b34b9e4681ca22d0f3215af7db73d94281172f))

* Notifications, import. ([`6402510`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6402510f4190cfb94240a4bdb089175fb661cef7))

* Merge remote-tracking branch &#39;origin/master&#39;

# Conflicts:
#	bot/app/digest.py ([`caad524`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/caad524f80d6aa2079dcd4eba22ce687895df1af))

* JSON seriliazer ([`a1f2dfd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a1f2dfd1843fd843387ddf24a74d428291624ad7))

* Better logging, better validation ([`b81c599`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b81c599ce42f975a281938437a354b8b2d1b0875))

* Ops. ([`b0780ab`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b0780abe0f7897d068286f6458bcd16f48fd8444))

* Save launches properly. ([`665debf`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/665debfb9edb9bc9d629230e05f6675a681d4d8e))

* update class names ([`3609930`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/36099307a5c8754859d0b9196483ecb2ce78c93e))

* Add JSON to data. ([`c40c0b2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c40c0b2ee7191a7a0b84f968a80f5c1028f146fb))

* Count fix, add data? ([`3a49b84`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3a49b84261236e8280385217bf9bfbc51e80e9f6))

* Remove daily_analysis from serializer ([`7fb8150`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7fb815046011ab1bb5c6a16ca80143b828f9d63b))

* Fix for bug i created ([`24aac74`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/24aac74036a0f2ee00df1f2285d390927de5b842))

* Lots of changes! ([`244b62a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/244b62a58972aef4042deee4bea40ce8f7406d4c))

* Daily bug fix. ([`da3a7e7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/da3a7e7791e9dddc9221d2fb1f925f27d02baec0))

* Fix notification bug ([`5551eae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5551eae4a1c0fa525f045a58454bcb3b8cb925d6))

* Improvements to commands and notification bug fix. ([`d88ce52`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d88ce522127d31ce653462c6433b6a2accee590a))

* Fix bug in notifications ([`6ea57b6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6ea57b60c7d0a09376c4b4078215c278647e9d4a))

* Update to check_next_launch() ([`8aab608`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8aab608efa6f7a53de061f57da64bebc54adf143))

* Publish update to api.spacelaunchnow.me ([`08829dd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/08829dd46e49f8dd5b5777f5491aea962bbb1adb))

* Changes to util class. ([`5725d8d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5725d8de66a9e01d85724904309f624e840e4f79))

* Slight changes to update logic. ([`6c53c60`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6c53c609f24d4a601eb1f40251dfceb6ff7c29c1))

* Split long names ([`f83ea30`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f83ea301139ffaeea82f1e26ddb7682ffc9f8a9a))

* Add another logging change ([`b8bc525`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b8bc5256eb4deae2047f703849d5ad04d24f3b3a))

* Update logging, try num2words ([`53e728e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/53e728ed61189f25c991e670cec8bbc153c16344))

* Improve logic for determining if daily is allowed. ([`22e3079`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/22e30790e0afc4a149a727dd4dce258cf4efef31))

* Fix silliness ([`499ea74`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/499ea74e8294b1248212212d3c79e5455cdab976))

* Fix merge issue ([`e1d794c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e1d794c4e2e04df7a199602a7ec1333a2612dd56))

* Fix issue with notifications ([`ea00069`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ea00069febe8e6a3b97fbe9e159adc46bb18de96))

* Updates to Digest ([`f2d031e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f2d031e061bb3ce0025b187038ff17c7de6753c2))

* Edit cron schedule ([`c7c8a92`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c7c8a92d89537ffedfd53941c6708abd1da07b95))

* Finish up Notifications ([`6b909ab`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6b909ab63c86fced7853a2e35cb7ab343c491c58))

* Add TwitterHTTPError ([`8858aed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8858aed9e9c50d8be9358a5ba246a26e993c3ff9))

* Merge changes ([`88ef14e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/88ef14e920df436d6440acc3951b9df5cedb5b70))

* Get Daily/Weekly working. ([`7dd2754`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7dd2754da15e8333547eb582fa99034f6e7a0301))

* Get Periodic Tasks working. ([`3292bf9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3292bf9ea7af4d653c286c5d5094dc84a8049ec4))

* Implement Celery for background tasks. ([`ecb6337`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ecb6337d990cd5d10815097d7fcff3030fe957f7))

* Add Notification model, check model before sending ([`5d37d96`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5d37d96c7b3bd70bc8bc30cb9e4068f21412a417))

* Model changes... ([`3225d13`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3225d1305998c731558d31e9ff104db4ab7d22f9))

* Incremental changes ([`727b705`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/727b705d04a37b47a9c7171b1bcf60f0d5992f4b))

* Get HTTPS working in production ([`b4df856`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b4df856ced3752e90cb6a5bac68fbcbcef9a5c7e))

* remove tacking debug log ([`993bc9e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/993bc9ea5a97ba2a71ef9a0dff5e8771c0d6ce4b))

* merging ([`7da4b34`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7da4b34099bd642fb333b19aa0b93965391f6ba6))

* Hello! ([`35426e1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/35426e115a98ea4347b52563dbff3c3dd52e2b9b))

* Fix merge issues ([`f3dba84`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f3dba8404f77a4dde93e3e0caa70da3ab9b735c7))

* progress ([`18012c8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/18012c82635eaf3e724985ead83d4a6f43531293))

* Changes! ([`be81020`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/be81020fe88a37e18b78beb3e46806bc3ce7ce62))

* Incremental changes... ([`910dac1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/910dac1c3d7fbe8f169cacd8a17588ad3178802f))

* Ignore venv ([`0e24fbb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0e24fbb096b9f6a9d0e71cdea0a336c14bc80e3a))

* Wierd merge conflict ([`1953d4c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1953d4c80d7fe104f24ba38d946068d86c3b0ad4))

* Opps. ([`b326bdc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b326bdc640578ed037ed9e4feb70e240d4d80e57))

* Added extra agency fields ([`421aad3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/421aad38c6106115faa1a1403212bbe30bbce20f))

* ops ([`46096f5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/46096f5340353ad16289a49cf1f0f2a07db25655))

* Merge pull request #19 from ItsCalebJones/dev

Edit API Base HTML ([`3686512`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/368651297a5acaea7188b12f774da36783082cfd))

* Edit API Base HTML ([`9b57879`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9b5787967d37c468a7282157781287952d046eb1))

* Fix Merge issue ([`52ab3f3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/52ab3f3a84c0526748ea35ac4ec8029c31e14878))

* Merge pull request #18 from ItsCalebJones/dev

Reformat file, basic auth, token auth, etc. ([`2075893`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2075893875b1740988ba57dcfdc560e629c9f3cf))

* Reformat file, basic auth, token auth, etc. ([`038d71c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/038d71cae09cc8db10130fbcee74fdd21c4e37f1))

* Fix mail ([`b4fc283`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b4fc28357ba1f3f7928a7786487ca2d90c46f0ab))

* Edit settings ([`21624d6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/21624d6434f2c47577d464ec57d44c479c9b43d7))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`c1bd30c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c1bd30c5dcab21d36fc3d9f06f9788d637b4026f))

* Merge pull request #17 from ItsCalebJones/dev

Password Reset ([`4639c57`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4639c57b407a5e8e6f8c06d959ba4b80324a642c))

* Password Reset ([`8510404`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/85104042494346ee416e5477121dc24c3f58bb63))

* Use SMTP server ([`6346fc4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6346fc42d6447aa707914506b41f56fcd6383945))

* Fix merge ([`bd41985`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bd41985a5b6d02f43b8b6fa4159c33dbf0e1decb))

* Merge pull request #16 from ItsCalebJones/dev

Versioning ([`b48c65a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b48c65abc8431e5e1fa4f847c9a39ac5140652b8))

* Add Versioning ([`fcfa3d4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fcfa3d4c383abd14de4b20c4a58b30f25e72a8e1))

* Remove Admin CSS - move to JET for a dashboard. ([`e4be675`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e4be67569015e03baebb5acc3ad0e646442a8565))

* Start work on 2.0.0 ([`58e7ab9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/58e7ab9e75571cf93b769727483554cd59812789))

* Remove config.py ([`fad44d7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fad44d76011324e2ae2754eb6457f05595b0d5ca))

* Merge pull request #15 from ItsCalebJones/dev

Dev ([`e52131b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e52131b6fb3f03bbafb0529b8e427024d76c7616))

* Add rate limiting ([`aa85765`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/aa8576565eef383fd50cada84f5f134e65ff3e9a))

* Merge branch &#39;master&#39; into dev ([`51d37cd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/51d37cd3a279362c55651b96a72e655b338d7f68))

* Add Production topic. ([`811d90a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/811d90a697081d4bb8834abadcaf2caed3bad620))

* Merge pull request #14 from ItsCalebJones/dev

Log result. ([`3ac96cb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3ac96cb666690839895ec7c5eaf8017f751b944c))

* Log result. ([`3b393ad`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3b393ad0f13bb5e46ad7ce36107c0c29812bbe58))

* Merge pull request #13 from ItsCalebJones/dev

Dev - Firebase Messaging ([`be6ffea`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/be6ffea244e5d8401bbdc3bf6bdfb519ca93cf3a))

* Merge pull request #12 from ItsCalebJones/firebase-messaging

Firebase messaging ([`4a4553e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a4553e981fd54feb1ad21e0a35031988cd1b2fc))

* Time to Live - and exclude. ([`794aa13`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/794aa13e0ed853ca4949bdc8928914a8a585bac4))

* Add firebase messaging ([`f6b525c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f6b525c60ea98c2a93e4fae3a0e7f27a57da01da))

* Fix logging. ([`f562001`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f5620018ce49bc770fb0d2c16913c62f21144704))

* Conflicts resolved ([`d50ebf4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d50ebf4712a6e4a292ed0b5a5ffb0f0b8d08eedc))

* Merge branch &#39;master&#39; of https://github.com/ItsCalebJones/SpaceLaunchNow-Server ([`d9d33a3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d9d33a34d7ac9eed85ecb225d2bb5199a402a811))

* fixed untracked files ([`65ca92b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/65ca92b1c6a923d7388efcad6c131c4c587f03e6))

* Fix Security Vuln ([`6793658`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/679365837b92e769de55a189f50ad8dbbfa9239a))

* Fix notif issue ([`43c5853`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/43c585376c0a3cd35579fa793aa7289a2cbe2079))

* Fix crash ([`709550f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/709550fc89055871cda8c87e6d49eda336b910ee))

* Merge remote-tracking branch &#39;origin/master&#39;

# Conflicts:
#	api/admin.py ([`874fc82`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/874fc82b8451662c8b3b9c8d20511fe71d3c151c))

* add fullName field ([`0e4f726`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0e4f7260ad707cdcc021051c86d5cfe0b74a0f80))

* Add Alias to Admin ([`686e49b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/686e49b27b9b06fadfba4775a858b3c2eb7912c0))

* Serializer Changes ([`14149af`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/14149afa7e4600af8ba6f4422e848f23730cafc9))

* Change serializer. ([`15110df`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/15110dfe0e773f024f4fd2e562d5d5e9d605c748))

* Agency URL ([`537dc73`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/537dc73cd64e929065e8112e1bb1961c3b0fb945))

* Add filter option. ([`2818f74`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2818f74ec1fabe38345859eda31ebd909c740674))

* Description length ([`95d6e93`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/95d6e93b197188a2a8ae20b1151dd1e146a08af8))

* Fix from migration ([`6ef909f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6ef909f6dddee5a72aa5dcf11de5c6b9239b1f81))

* Done ([`0363b1e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0363b1e856128e9bd1b0af0a93ab1dedc090c595))

* Admin Changes ([`7d3ba98`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7d3ba98f7d8e3f35dac915963580c28fff4d3880))

* if launch was within 24 hours send netstamp notification ([`f4e43bc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f4e43bc7c3351b8b88ad2161b2e239daaba63dd6))

* Fix Notifications ([`a227053`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a227053146b79481be3405257324faf2aa5bed5b))

* Allow blank fields. ([`83aa4fd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/83aa4fdb71bc0dce3505195a0e11d295a50a9cc1))

* Go back to page_size ([`8d4a3cd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8d4a3cd9bbd4943299eb51b6f56a4cc524d9351b))

* move from page to offset ([`82f1350`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/82f13500a6535d6f4ccc6bd802d62dd26d2c686a))

* Add filter to RocketDetail ([`bfa4c6d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bfa4c6da996f83e0ab651216a809402dff091bbe))

* Bug fixes - NEEDS TESTING ([`771d589`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/771d58908502830e2f83aa78445944a3a60b3ed4))

* Add discord link ([`b10a535`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b10a535ec4201ce164b58519b5f89b42ac0ca347))

* Backoff criteria ([`1f86a83`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1f86a831d68ae8fec647ade74b3722d119188ee8))

* Slight template change. ([`22e00b8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/22e00b8c10b605e73b482593824afdc8e1d646e3))

* Im an idiot ([`e7b4c41`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e7b4c416eb8bfa3a52f405e9104bbfe29d691bce))

* Fix error ([`d2c5826`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d2c582612228a4e707a3058f9eba028b4a4a013a))

* Fix the thing. ([`cfdd878`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cfdd878bc487343ef5b895400e756e2637aaf03d))

* Fix logging usage. ([`eb38648`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/eb386486e804ae56e3227b54842d1a39b8cb0262))

* Fix for netstamp changes. ([`208a091`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/208a0910859994479c972dcf2389a33e72c01096))

* Fix looping notifications. ([`65c5443`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/65c54435bc509643216c826266ca551c2a079e6c))

* Merge remote-tracking branch &#39;origin/master&#39;

# Conflicts:
#	bot/app/digest.py ([`8ea294c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ea294c3ea6221d0b44a03efe5ec9446542f35ee))

* Add ToDo note. ([`5c5afeb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5c5afebb38a54c4b2a299780e35f9bafb6d8741d))

* Progress - send notification_type.

Allows clients to decide if app settings allows receiving notificaitons. ([`251225a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/251225a9e5dadc108e527ba813f41fbabf9181a2))

* Bot changes - support notifications push website a bit more. ([`0f2b03c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0f2b03cfe4c9c8ebf8d7d1c9dd11866bc4e836d8))

* Dont send image if its blank. ([`48a336c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/48a336c164c38d1433854d1764e5fc7d09dd82f2))

* User Agent fixed, mobile embed size fixed ([`b120b7b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b120b7b891367e72296686c3ac8b5270a30de4d8))

* Fix User Agent implementation ([`544b98e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/544b98e768a0d24883d6d457b1469852fa2a30a9))

* Browser detection ([`9b2cc8d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9b2cc8d01efd56516293c421362f2a7e83225440))

* Ad layout ([`c4583a1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c4583a101a83063a163a012ba466a0e1225508cd))

* Merge pull request #11 from ItsCalebJones/dev

Dev ([`306d3af`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/306d3afa6cabedd4fc770ce0a08ac009cf625565))

* Last ad fix ([`6a3328b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6a3328bb34c8adebf137b78722b8e874d0e0260f))

* Merge pull request #10 from ItsCalebJones/dev

More ad layout fixes ([`d7c45c6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d7c45c68b056b75e19de0282018afe919cd5b602))

* More ad layout fixes ([`591d2ed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/591d2ed8fdbef2d089b8f296f58725d0093e92c7))

* Merge pull request #9 from ItsCalebJones/dev

Ad bug layout fix ([`7cb0bfb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7cb0bfb6522305623ee4a218b77d0fb345332fcc))

* Ad bug layout fix ([`f86061e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/f86061ef7b7cdb47cf30ae79a7f68e936f383be0))

* Merge pull request #8 from ItsCalebJones/dev

Dev ([`e05736a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e05736a23434db1391a307d3eb652249480b7fe3))

* Add Adsense ([`fe18447`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fe1844799db970dc2b3e7ed1b1d51249d530edd6))

* Improve some SEO. ([`fbd2af6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fbd2af69fb76095aabc701bfd0970de86079fdcc))

* Merge pull request #7 from ItsCalebJones/dev

Add Notifications - Digest ([`3515d5f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3515d5f337f938c04ef8aa4da49c1657c8e38e37))

* Add Notifications - Digest ([`e5b426c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e5b426ccf7cff6fce157d44e6a144c5010228cc2))

* Merge pull request #6 from ItsCalebJones/dev

Dev ([`a50c484`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a50c484b3c0e06d9c81fc5bcdb750e99b2f4ab0f))

* Fix error in notifications ([`fbb21c8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fbb21c873fa2faf5676ea3e6276b1a0f7b8d4c5d))

* Add icons ([`ec3dd08`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ec3dd08a8d9de7387774d5655b9b76c9b6069904))

* Merge remote-tracking branch &#39;refs/remotes/origin/master&#39; into dev ([`971f024`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/971f02444bc4cdff71116eb0586013957ad13aa6))

* Updates to URLs fixes for model changes. ([`d77639e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d77639e16b2c98b112279f35f72d3550db607b34))

* Merge pull request #5 from ItsCalebJones/notification_launches

Notification launches ([`bdac65e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bdac65ed4facd51c8dd6648a636f5742d206114d))

* Add Admin UI ([`7583341`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7583341b08c0e9a65356a2b28704a135d2e1b48e))

* Merge pull request #4 from ItsCalebJones/notification_launches

Notification launches ([`646a1f7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/646a1f708e7a785c5cfa7c7471d18cdc19f87c67))

* Update boots watch ([`6011342`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6011342a7cece6e514193bd10f5f2c42e1987116))

* Merge pull request #3 from ItsCalebJones/notification_launches

Notification launches ([`888c4bc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/888c4bc8fe86bde98ab296244fcf65dfb4e5a4a7))

* No longer send URL ([`1de3e14`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1de3e1466d63f54a1c00eb0e8c7e55786c150e9d))

* Add filtering server side. ([`d2d8da5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d2d8da58eb8d64a0f36fe272cbc1c092b0278b0b))

* LSP launch data ([`711eba8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/711eba899b4ec125de1fcaa0477aba1dee3a3351))

* Progress! ([`536cd77`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/536cd779fe3795835f0c488e01f15ac697c5cd05))

* model changes WIP ([`1265e20`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1265e20a2722f1b5e618a56c10f3af49d24323c9))

* Push changes. ([`26d083e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/26d083e2b0058be20aafa451b91ad3402d4ac1e7))

* Working on notifications ([`44ee330`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/44ee330ca20777a49aaa815e163c5e1a4c307d28))

* variable name changes ([`ff81ef7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ff81ef70e462b973691ba3800cbfe7aeff784ca7))

* Fix a few things. ([`468bb01`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/468bb018c6b9813f740608ddb07c23931b4795b3))

* Remove JS issue, for now. ([`2abefb1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2abefb1c6f8b1be678c28fa3dc15ed95c4e50f8b))

* Rename webapp package, fix JS bug. ([`b4a4152`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b4a4152602fe16e2177428b0429975b551368f41))

* Fix license, add https for JS ([`a31d479`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a31d4791ffc2928abc97497120e4c55d74774e4f))

* Update README.md ([`e9843f6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e9843f6e372ed6e0f93dabbc77a2916d0ede2733))

* Update README.md ([`8e118dd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8e118ddf5bbfe9ee288bf1ab6b2608b2475780f8))

* Update README.md ([`0c8651b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0c8651b03ca4b258a45ccd373a2b77a9733261ed))

* Update README.md ([`e937c02`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e937c02afd1648744b1180afa561c1f530c20e20))

* Update requirements.txt ([`37c67da`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/37c67da9fa7acbabf1888949d43049a92156eb73))

* Create README.md ([`dac678f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dac678f1a2c403360e7d412a843849cb0974ea68))

* Fix / ([`89b9257`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/89b9257dc55c85c8d9d3b6036362059bd754bdf0))

* Images ([`3f92408`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3f92408dd59cd3c2c7e01665e3fcc88fade71cdf))

* Default image. ([`3398110`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3398110b5133a6641953179a1f1bbfabeb3a5a1a))

* Remove code ([`23c96da`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/23c96da8aa6360bef8a03bd97ca192e565823ac9))

* default ([`ef2c3fc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ef2c3fcebb0d9b7c1c866e2040119492a4b0273d))

* Add default image width ([`b60a807`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b60a8071b3b214492e8912d7347fa472be333dba))

* App ID ([`0d6292c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0d6292cf2bc6acf3a13843db6b6e2d1b77c57bf7))

* Try secure image ([`e6d4e83`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e6d4e83b58a301791493dcec11dc25a2fb342e4c))

* Fix type ([`541f6fb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/541f6fbacd338f02991c9b1440ecccc19bb6f38b))

* fix www SSL error ([`7a5af37`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/7a5af3747402ee3d84b8a1f07e074ebdbdfac63c))

* Fix clock, add meta tags. ([`cd14ffd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cd14ffd4cd5fbbb04b037154cc2573872870024c))

* Change to using 1.2.2 ([`30c9cbb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/30c9cbb7447de881b929c7e9f504d2293bbfbeeb))

* Merge remote-tracking branch &#39;origin/master&#39;

# Conflicts:
#	templates/_layouts/base.html ([`6b841d4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6b841d4bb12274e405b017f12327c5effc4f9a5c))

* Add favicon ([`144fbd7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/144fbd7235faa47328aaad41af88ed027f057d4a))

* Updated ([`09256b0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/09256b029a46bc33de54703f4ce7c30ba3bbd669))

* Add a countdown timer. ([`e634af3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e634af3f37997f8316f5a10dbfb4f60a9834be7e))

* Fix bug ([`bc6de30`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bc6de303d5519348b026c981fe43117120d75dd8))

* Commit ([`b085134`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b08513474c13fd9dd47151daf80a714db9a03fe7))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`a19c138`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/a19c138f503ea72c767161cc38e33a47c071d405))

* Merge pull request #2 from ItsCalebJones/web_app

Web app ([`b5df7d2`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b5df7d2d1844d12687ba1d61fbaf545e59c29dbc))

* I think its done. ([`297a84e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/297a84e9593e8c2bedf214d15d1685d25f651c0c))

* UPDATED almost working ([`b159594`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b1595946e5145e2a4a2f18a0c015c28cd4428fb9))

* WIP ([`76dca78`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/76dca788391721510d17e4d9a8e637d0b5aefb9e))

* fix settings ([`c1d01a8`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c1d01a89f850953d5d0f75433a584239e8e2c9a6))

* Add images to tweets ([`d792a97`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d792a9721421373e3a4155bc383de7cccfa278ef))

* WIP Next Launch ([`50e45b5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/50e45b51f08dd2784de98c7fa575df9366f078f9))

* Add Index page ([`9ec1b99`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9ec1b9925bcfe9473abaf2ff7ca75fdac24757da))

* Dont panic! ([`766d2ae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/766d2ae8179fd527aba75d1e8700cf8b47b187b9))

* Fix notifications ([`8ce65af`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ce65afebbf66bd71dabb9859cc738c2832233aa))

* Logic/Format fixes. ([`484af77`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/484af777a696a412ba30d1e3f1eab5e69d01920f))

* Merge pull request #1 from ItsCalebJones/dev

Merge to Master ([`22199eb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/22199eb878b1d21f96d829783968f5eee26f9e4f))

* Improved logging, fix notifications? ([`70d784e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/70d784eb642583b59336f37655cf646a0687ce45))

* Better logging ([`bf8b7aa`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bf8b7aa7c44afec719659f270d295ccda72f68f6))

* Logging ([`c38eba6`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c38eba6cbc47f6f54eacc25d16052e2733eab988))

* Finish import script. ([`ea27fd1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ea27fd1eaee6a6faad024bd510155820aed7fe06))

* Attempt versioning, start Android client testing ([`3b31bf0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3b31bf0c5e8df899a6e8847f0de4e3a8a8882022))

* Notifications, import. ([`09ff999`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/09ff99950581494689a2dc1797c9972e3376a405))

* Merge remote-tracking branch &#39;origin/master&#39;

# Conflicts:
#	bot/app/digest.py ([`fa485b0`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fa485b01d002909f2782a6adca53f8cab17615f1))

* JSON seriliazer ([`e017749`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e0177498ba4c70647c4c6e0e825232c8957dd05a))

* Better logging, better validation ([`d2be0fc`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d2be0fca8f2d1588f5b892442dba032765233ad0))

* Ops. ([`21d9a4c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/21d9a4cf1d204dc8a04164cbf6d530729a9b6db3))

* Save launches properly. ([`812ba6b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/812ba6bfc2c07914c1fe5630e179a708bd7e3f9a))

* update class names ([`b153fc9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b153fc90950920f14b3126c069352f2e483cb06b))

* Add JSON to data. ([`d89252a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d89252a2bbbe0677d2ad184f4c519e2b4d6ee9bd))

* Count fix, add data? ([`8abd89c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8abd89cd09b7e0c11edcd5e721bc60bb4f1bae4b))

* Remove daily_analysis from serializer ([`d8bc156`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d8bc156ceef68ad4dfa563cb5e9f409e3bf3a7d6))

* Fix for bug i created ([`438bd84`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/438bd842a68518025991d73da454ecba6f3a41f2))

* Lots of changes! ([`2c0e8e3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2c0e8e3a3596ecf41b33515d3b2e1c00b90bc104))

* Daily bug fix. ([`0aaf73d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0aaf73d97603d67e254b0b01643df10f18897596))

* Fix notification bug ([`07e8bed`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/07e8bed956075760ad8c7c201fd3619f95dfec45))

* Improvements to commands and notification bug fix. ([`d49ef00`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d49ef00e616989ad84252643494ade92d3c1183e))

* Fix bug in notifications ([`8ace17d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8ace17d882de14a35937ea73dc0706a71be7e8f9))

* Update to check_next_launch() ([`5a3e511`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5a3e511638292e872dedf7520599b9710f8301ce))

* Publish update to api.spacelaunchnow.me ([`bfa2ba7`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bfa2ba7259a88a5fa682b3aa646f655d0e13e547))

* Changes to util class. ([`e855a81`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e855a812480dbb3dc1c18c79c7dda648baf5868a))

* Slight changes to update logic. ([`db0aeae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/db0aeae4c1d022e2b21e9c5bdc3164c7bce5bb0d))

* Split long names ([`b69ff53`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b69ff530c4704cd46dfa761da26dddba02959bce))

* Add another logging change ([`616ea5d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/616ea5d93292df94c84e39df5b7836cd17717007))

* Update logging, try num2words ([`941da0f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/941da0f26014c1e675398bd95eb032e9b426cc0a))

* Improve logic for determining if daily is allowed. ([`b3b19cd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b3b19cd2a370f2b5a0c4a0e65657536297fe37ea))

* Fix silliness ([`51de9bd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/51de9bd740450413c1d7572c20e65dc5f52dab0e))

* Fix merge issue ([`1331159`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/133115926f70feea569afc28a25fb2d576b5bdf3))

* Fix issue with notifications ([`6eb92c4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6eb92c4ec28b369296760e724cf1278c045199bd))

* Updates to Digest ([`090a392`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/090a3922f2b8a4dd5381a3e4e648339b928214e0))

* Edit cron schedule ([`0fae0d9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0fae0d907f76e638320af91db5916f2e202a9504))

* Finish up Notifications ([`57dd1eb`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/57dd1eb23c52bbca8c533a227a2941567224e870))

* Add TwitterHTTPError ([`8e5e029`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8e5e02906e66f4ea63fddd71ccc85a51906505bf))

* Merge changes ([`3bb8d32`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3bb8d32fdd30f481ad9f3b811d188cc6ab84eef9))

* Fix imports. ([`5c6943a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5c6943aa03a687f1e1cc6f6902e1689e64f7ac04))

* Add config to .gitignore ([`8958da5`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8958da512a30ed7651752742a021cd175ed7fe88))

* Add commands and tasks ([`61cef68`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/61cef68601eac97ae03262181fc6cf67c7b0ba41))

* Get Daily/Weekly working. ([`9d98a88`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9d98a883536e6641a00834ace010120fbf1ab1d8))

* Get Periodic Tasks working. ([`df9d0c3`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/df9d0c3d310810a9818b1df4b59428a8669a86dd))

* Implement Celery for background tasks. ([`fa9c383`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fa9c383aa777fd2b24c10cdab0155615695d2ba9))

* Add Notification model, check model before sending ([`41c0f96`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/41c0f965f8ce044db58fe69eb435dadbed1f5be9))

* Model changes... ([`380e46b`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/380e46b00ec5e2aa7fb3b58fd2b3eb660c0ed525))

* Incremental changes ([`1c6cbb9`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1c6cbb9864cd9e40ab2a79cb1e85e263e741b771))

* Get HTTPS working in production ([`640ae36`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/640ae3651cb9d6ff632c70b3bfba842a7c984e67))

* remove tacking debug log ([`3f3f2d4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3f3f2d44cda535fad29387f2db2e77c3bdca2d2e))

* merging ([`cf4f4bd`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cf4f4bd924e1ea75e2c607ca099ed14aa9ec42c3))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`b807ede`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/b807ede58c8b77a4872e9ade011b9b75a86dd565))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`fa45928`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/fa45928bc507d195da2b62968b5187ac70c679e5))

* Allow connections... ([`c2b4fae`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c2b4fae67ecf717f3ec38a023a462e4326a4be6e))

* Hello! ([`ffa92a1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/ffa92a1e36c2cc9fab9acacab84b3cb9f0d9210a))

* Fix merge issues ([`888e32f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/888e32faa561f21adf1eeb95940e171bd525d0e7))

* progress ([`c6dd79f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c6dd79f8693c10d96f64b328d7659d19ab9e4485))

* Changes! ([`d5c640a`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/d5c640ade84607e1a9b4f382e16f25c012606895))

* Incremental changes... ([`0a676a4`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/0a676a4193207e42d2f2047e539b4b1af0f9a58b))

* Progress on adding bot. ([`cb94d3d`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/cb94d3dda311fec2b9fb5dd202701c48911a2d74))

* Add bot path, static files, remove .idea ([`1bc7816`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/1bc78162579ef8282568bcae3b3fef4fe3e2b69f))

* Starting new app for background Twitter bot stuff ([`bcf2ebe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/bcf2ebeaf38512f948e918b867258a20adab3d15))

* Updated template... ([`e5c4f40`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/e5c4f40adaf191ceb80cf7430cb4c16c2a269471))

* Testing templates...x2 ([`6c3dc2c`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/6c3dc2c0dd9e55d051b0c06517805a50c85c9cae))

* Testing templates... ([`52d4d1e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/52d4d1e1379942234d132d6563c381ddfbc62608))

* Add static files ([`4a22e7e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/4a22e7eb16831a5e1e7096f9d60f4f62b767dd98))

* Productifiy Django SpaceLaunchNow api. ([`8952c81`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/8952c81be997420b426ac9d29803b39042b16817))

* Add docs, try to get template working... ([`5ca347f`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/5ca347ff5b946004d199960d2756f581a8e8bb7d))

* Ignore SQL file. ([`9dd79f1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/9dd79f1e64b287a14045477a744731b052def979))

* Stop tracking env ([`2929e30`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/2929e3026495900436f525f33b40b171c4ee70d4))

* Nearly working example... ([`400a7b1`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/400a7b167b22ba909976c48770a1ef9bca63cd3d))

* Merge branch &#39;master&#39; of github.com:ItsCalebJones/SpaceLaunchNow_API ([`3b0760e`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/3b0760e7861597e04b95cd5e37fc2a6b749f866e))

* Initial commit ([`dae69ff`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/dae69ffd40d4188f1718c8e38f40eff75911ccc7))

* First commit ([`c9cadbe`](https://github.com/ItsCalebJones/SpaceLaunchNow-Server/commit/c9cadbebd38dfc6a73ab30addc95aaf8f85f8246))
