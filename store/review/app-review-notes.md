<!--
Author: Claude Opus 5.5 Medium
Date: 10-December-2026
PURPOSE: The answers to App Review's Guideline 2.1 "Information Needed" questions for Breakdown 1.0.0 (iPhone, iPad
         and Mac). The text between the two rules is pasted as the reply in App Store Connect and saved as the App
         Review notes (appStoreReviewDetails.notes) so later submissions carry it. Facts checked against the code on
         10-Dec-2026: App/GameCenter, App/TeachersLink.swift, App/PrivacyInfo.xcprivacy and the project's Info keys.
SRP/DRY check: Pass - the one copy of the review answers; README.md describes the game for developers.
-->

---

Breakdown: See the Physics is a single-player pool and billiards game. It is complete and ready for customers. There is no account, no login, no in-app purchase and no user-generated content.

1. Screen recordings (each starts at app launch and shows a typical session: lessons or trick shots, the Physics Lens replay, and an eight-ball game against the computer)
Mac, recorded on a Mac mini: https://github.com/Autoresearch-Arena/breakdown/releases/download/app-review-1.0.0/breakdown-mac-review.mp4
iPhone, recorded on the iPhone 17 Pro simulator (iOS 27.2): https://github.com/Autoresearch-Arena/breakdown/releases/download/app-review-1.0.0/breakdown-iphone-review.mp4

2. Purpose and audience
Breakdown is a pool game that shows the physics of every shot. Each shot is worked out by the game's own physics engine. After a shot the table can turn into a blueprint view (the Physics Lens) that draws each ball's path, shows speed and spin with arrows, and explains where the energy went. Players can slow the replay, scrub through it, ride along with the balls and try again. It is for pool players who want to understand why a shot worked, people curious about physics, and teachers and students. On a real table a shot is over in a second and you cannot see spin or forces; Breakdown lets you see them and change one thing at a time.

3. How to use it
No setup, login or sample files are needed. Open the app and pick from the menu:
- Aim by dragging around the white ball; shoot by pulling back from it and pushing through (on Mac, with the mouse or trackpad), or use the Shoot button.
- Lessons: six short lessons (stop, follow, draw, throw, masse, jump).
- Games: eight-ball and nine-ball against the computer (easy, medium, hard), plus bumper pool, five-pin and bar billiards.
- Trick shots and Behind the 8-Ball: thirteen trick shots and twelve escape puzzles.
- After any shot, open the Physics Lens or Ride to replay it.

4. External services
- Apple Game Center, only for the daily board and achievements, and only if the player chooses to sign in.
- Apple Photos, only when the player chooses to save a replay clip (the system asks first).
- One optional link to a page for teachers on the developer's website.
No analytics, ads, tracking, AI service, payment processor or data provider. All physics runs on the device.

5. Regional differences
None. The app works the same in every region, in twelve languages.

6. Regulated industry or third-party material
Not applicable. The game is original work; its tables, balls and sounds are made in code, and its opening music was made by the developer with a music-generation tool. No licensed brands, characters or names.

7. In-App Purchase
None. Breakdown is a paid app with the whole game included.

The same answers are in the App Review notes for both versions. We are also sending a new build, 1.0.0, with this reply.

---
