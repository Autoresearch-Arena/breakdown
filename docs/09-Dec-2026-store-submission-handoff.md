# 09-Dec-2026-store-submission-handoff.md

Author: Claude Sonnet 5.5 Medium (with Claude Opus 5.5 Medium earlier in the same job)
Date: 9-December-2026
PURPOSE: Where the 0.8.3 App Store submission stands, how it was done, and what the next developer does next.

## State at the end of 9-Dec-2026

- Breakdown 0.8.3, build 51 (TestFlight), is submitted to App Review on both platforms; both showed
  WAITING_FOR_REVIEW. iOS version id 31b5c34c-3352-4b73-a210-aad5fe6e681c, Mac version id
  1578513f-ea8f-41da-a7d5-7b6ba6b4baa2, app id 6833700596.
- Price: $9.99 USD (set through the API, appPriceSchedules). App Privacy: "Data Not Collected", published. App
  Compliance (China mainland): Security Assessment = No, AI Generated or Synthetic Content = No, both Active.
- Screenshots: all five sets (mac, iphone-6.9, ipad-13, duo-inner, duo-outer) re-taken in the 0.8.3 design in all twelve
  languages and framed. Uploaded: mac, iphone-6.9, ipad-13 and duo (the open screen only, DUO_PICKS in
  store-upload.py). duo-outer is taken and framed but not uploaded.
- Raw shots: "/Volumes/Team 4TB/breakdown-build/store-shots/raw/<device>/<lang>/"; framed:
  ".../final/<device>/<lang>/". Builds and logs: ~/farm-nas/scratch/breakdown-store-083/.
- Mac shots are 1440 x 900 (taken on a 1x screen), framed to 2880 x 1800 by compose.swift.

## Next

1. Watch App Review (App Store Connect > Distribution). If rejected, the message names the fix; resubmit with
   `scripts/store-submit.py <ios id> <mac id>` (needs a new draft version once a version has been rejected or released).
2. Nothing else is owed on the store page. The iPad "Why that shot" card is caught mid-fade in some frames; harmless.

## How the submission went (and what blocked it)

Apple refused the first submission with four reasons, shown only by reading the full 409 body of
POST /v1/reviewSubmissionItems (store-upload.py's `call` prints just 500 characters):
1. No price. Fixed by the API (appPriceSchedules, base territory USA, the 9.99 price point).
2. App Privacy answers. The API no longer has appDataUsages (404). Answered on the website: Distribution > App
   Privacy > Get Started > "No, we do not collect data" > Save > Publish. The code agrees: no analytics, no network
   except the teachers link (App/TeachersLink.swift), Game Center goes through Apple (see App/PrivacyInfo.xcprivacy).
3 and 4. "Security Assessment" and "AI Generated or Synthetic Content": China mainland compliance forms, website only:
   Distribution > App Compliance > Add Info > No (no messaging, no AI content).
The API cannot answer 2 to 4, so a signed-in browser is needed; the built-in Claude browser pane works once the
person signs in there. Never type their password.

## Capture lessons (all in the script headers too)

- Mac: scripts/store-shots-mac.sh. Opens real windows on the screen in use, so only run it when the person is away.
  Valueless launch switches get "YES" (a lone switch made macOS read the next word as a file to open and the game
  opened no window). MAC_FRAME=none stores no window frame.
- One capture at a time, never the Mac and a simulator together: that pushed the Mac Mini's memory to its limit on
  8-Dec. Check swap first (a local language-model app held 23 GB on 9-Dec).
- Simulators: one booted at a time, docs/simulators.md. Install from a local copy of the app, not the NAS share.
  Mute the Mac (osascript) while capturing.
- Folding phone: set posture with the simulator tool (open for SIM_DISPLAY=3, closed for SIM_DISPLAY=1); store/
  screenshots/README.md has the rest. Apple only requires Duo shots from April 2027.
- Counting new shots: compare file dates, not names; stale scene names from older frame lists sit beside the new ones
  and compose.swift/store-upload.py ignore them.
