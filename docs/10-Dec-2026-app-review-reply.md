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

## Left

1. Recordings: iPhone from the Boss's own phone; Mac recorded on the Mac Mini while he is away (no screen takeover
   while he is at it).
2. Attach the new build to each version (PATCH appStoreVersions/<id>/relationships/build).
3. Reply on each App Review page (website only) with the answers and the recording, then press Resubmit to App Review,
   or run scripts/store-submit.py with the two version ids.
