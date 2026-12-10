# 10-Dec-2026-app-review-reply.md

Author: Claude Opus 5.5 Medium
Date: 10-December-2026
PURPOSE: Why 0.8.3 came back from App Review, what was done for 1.0.0, and what is left before it goes back.

## What Apple said (9-Dec-2026, both iPhone and Mac)

Guideline 2.1, Information Needed. Not a bug. Apple wants a screen recording from a physical device (starting at app
launch, typical use) and written answers on purpose, audience, how to use it, outside services, regional
differences, regulated or licensed material, and in-app purchases. The reason appears only on the App Review page
(website, signed in); the emails and the API just say "rejected".

## Done on 10-Dec-2026

- Version 1.0.0 in the project (the Boss named it version 1); pushed, so the TestFlight job uploads build 53 or later
  for both platforms.
- Both rejected store versions renamed 0.8.3 -> 1.0.0 through the API (a rejected version can be renamed).
- The answers are in store/review/app-review-notes.md and saved as each version's App Review notes.

## Recordings and reply (10-Dec-2026)

- Mac: recorded on the Mac Mini with scripts/record-window.swift (ScreenCaptureKit, the game window only, even when
  covered). iPhone: the Breakdown iPhone 17 Pro iOS 27.2 simulator (the Boss's call; iPhone Mirroring would not
  connect). Both are on the public release app-review-1.0.0 and linked in the reply; full-size originals in
  /Volumes/Team 4TB/breakdown-build/review-rec/.
- The reply is saved on each App Review page as a draft; App Store Connect sends it when the version is resubmitted.

## Resubmitted (10-Dec-2026, 12:28 Eastern)

Both 1.0.0 versions (build 53) are WAITING_FOR_REVIEW. What it took after a 2.1 rejection: attach the new build, send
the reply (the dialog's Reply button, not Save Draft), then press "Update Review" on each version page (Distribution >
iOS or macOS > the version). Until that press, the API refuses resubmission with "Version is not ready to be submitted
yet" and the website's Resubmit button stays greyed out. After it, the API's submitted=true went through.
