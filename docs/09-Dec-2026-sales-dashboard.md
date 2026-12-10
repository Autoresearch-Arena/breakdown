# 09-Dec-2026-sales-dashboard.md

Author: Claude Opus 5.5 Medium
Date: 9-December-2026
PURPOSE: Where Breakdown's sales page is, when it updates, where the daily Discord line goes, and how to run it by hand.
SRP/DRY check: Pass - the only doc for the sales puller; API key details stay in the store submission handoff.

## What it does

scripts/sales-dashboard.py uses the App Store Connect API key in ~/.appstoreconnect (the same one the store scripts
use; nobody logs in) to:

- pull Apple's daily sales summary for every day since 9-Dec-2026 that is not cached yet;
- pull Apple's monthly financial statement once Apple posts it (early in the following month);
- keep only Breakdown's rows (app id 6833700596, SKU breakdown-ios-001);
- rewrite the page below, and, when run by the schedule, post one line to Discord.

## Where things are

- The page: ~/.appstoreconnect/sales/dashboard.html (open it in any browser on the Mac Mini). Units sold, money to
  the Boss after Apple's cut, by day, by country, by device, Apple's monthly statements, and an estimated next
  payout. Money in other currencies shows as "about" in dollars until Apple's statement gives the real amount.
- Cache: ~/.appstoreconnect/sales/raw (Apple's reports as sent), daily/ and monthly/ (Breakdown's rows only),
  announced.json (which days were already posted). All outside the repo; never commit or publish them.
- Log: ~/.appstoreconnect/sales/run.log.

## When it runs

launchd job net.markbarney.breakdown-sales (~/Library/LaunchAgents/net.markbarney.breakdown-sales.plist), every day
at 8:00 and 14:00 Eastern on the Mac Mini. Apple posts a day's report the next morning; the 14:00 run catches a late
one. A day Apple still has nothing for after three days is settled as "no sales".

## The daily line

Posted to Discord #video-game (channel 1567884952979120198, the Breakdown channel: the repo's audio notes link to it,
and OpenClaw's directory names it), through OpenClaw's own sender, only when there are sales not announced before,
for example "Breakdown 10 Dec: 3 sold, $20.97 to you; total so far 5 sold, $34.95." A new monthly statement gets its
own line. Days with no sales are silent, and a day is never posted twice.

## Run it by hand

    ~/.appstoreconnect/venv/bin/python ~/GitHub/breakdown/scripts/sales-dashboard.py

Hand runs refresh the page and never post. Add --day 2026-12-10 to fetch one day again and see Apple's answer.
Add --post only to do exactly what the schedule does. Reload the schedule after editing the plist with
launchctl bootout gui/$UID then launchctl bootstrap gui/$UID on that plist.

## Known state on 9-Dec-2026

Apple answers "Invalid vendor number" for sales reports on vendor 95049431 while the finance endpoint accepts the
same number and answers "no sales". Apple does this until an account's first sales report exists, so the script
treats it as "nothing yet". If it is still happening three weeks after 9-Dec-2026, the script prints a warning in the
log and on the page: then check the vendor number under Payments and Financial Reports, or that the key has the
Sales and Reports or Finance role.

## Review alerts and the one-week reminder (added 9-Dec-2026, Claude Opus 5.5 Medium)

The same daily job also reads Breakdown's App Review state through the key. When the iPhone/iPad or Mac version
becomes approved, approved-and-waiting, or rejected, it posts one line to #video-game, once per state change. On or
after 16-Dec-2026 it posts one reminder with the review state, sales so far and the 4-January featuring nomination.
What it has already said is kept in ~/.appstoreconnect/sales/review.json; a failed post is retried on the next run.
