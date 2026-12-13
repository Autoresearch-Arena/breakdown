<!--
Author: Claude Sonnet 5.5 High
Date: 13-November-2026
PURPOSE: Record project changes, including documentation and licensing readiness without altering gameplay.
SRP/DRY check: Pass — checked existing README, specification and history; links retain one source for detailed design.
-->
# Changelog

All notable changes to this project are listed here, newest first. Versions follow SemVer.

## 1.0.1 - 12-December-2026 (Claude Opus 5.5 Medium)
- What: Breakdown 1.0.1. A new App Store preview video and picture order; the game is the same as 1.0.0.
- Why: the Boss did not like how the store page opened. Looked at as a visitor sees it, the page led with three
  preview videos whose poster frames were all the same empty table seen from far off (Apple's default poster, five
  seconds in), each then holding still on small Lens text that cannot be read with the sound off, and ending on a black
  title card. A live version's media is locked, so a new version carries the change.
- How: one preview instead of three, so the pictures follow straight after it. It is cut fresh from the current game
  (scripts/store-video.sh records, scripts/store-video-cut.sh cuts): the cue ball jumping the 8 from the ride camera,
  slowed through the jump, then the massé ride, the break melting into the Physics Lens, bumper pool and the massé on
  the Moon, about 18 seconds with a cut every three to four seconds. Each beat carries a large caption taken from the
  screenshots' translated captions (store/screenshots/video-captions.swift draws them), since the preview autoplays
  muted. Beat times count from the end of each recording's launch black, so one set of times fits all twelve
  languages. The poster frame is set to the cue ball in the air over the 8 (scripts/store-preview-upload.py). The
  pictures now open with the match against the computer and the strike numbers, since the video already shows the
  jump (store/screenshots/captions/*.json key order). MARKETING_VERSION 1.0.1.
- Release fix: scripts/testflight.py no longer retires a build that an App Store version uses. The first 1.0.1 push
  retired build 53 while the Mac's 1.0.0 was in App Review on it; the Mac version was moved to 1.0.1 (build 55) and
  resubmitted.

## 1.0.0 - 10-December-2026 (Claude Opus 5.5 Medium)
- What: Breakdown 1.0.0, the first App Store version. Same game as 0.8.3; only the version number changes.
- Why: App Review stopped 0.8.3 asking for information (Guideline 2.1), not for a fix, and the Boss named this
  release version 1.
- How: MARKETING_VERSION 1.0.0 in the project; the rejected 0.8.3 store versions are renamed 1.0.0 and given the new
  build; Apple's questions are answered in store/review/app-review-notes.md, which also goes in the App Review
  notes field. docs/10-Dec-2026-app-review-reply.md has the steps.

## Unreleased - review alerts in the daily sales job (9-Dec-2026, Claude Opus 5.5 Medium)
- What: the daily sales job now posts to Discord #video-game when App Review approves or rejects Breakdown on either
  platform, and posts one "where things stand" reminder on 16-Dec-2026.
- Why: the Boss never opens App Store Connect and asked to hear about the approval and be reminded in a week.
- How: watch_review() in scripts/sales-dashboard.py, run only by the scheduled job; state in
  ~/.appstoreconnect/sales/review.json. Docs: docs/09-Dec-2026-sales-dashboard.md.

## Unreleased - 9-December-2026 (sales dashboard)

### Daily sales page and Discord line, no App Store Connect login

Author: Claude Opus 5.5 Medium.

- What: new scripts/sales-dashboard.py and a launchd job (net.markbarney.breakdown-sales, 8:00 and 14:00 Eastern)
  that pull Apple's daily sales and monthly finance reports with the API key, rewrite a local page at
  ~/.appstoreconnect/sales/dashboard.html, and post one line to Discord #video-game when there are new sales;
  docs/09-Dec-2026-sales-dashboard.md.
- Why: the Boss wants to know if Breakdown makes money without ever logging into App Store Connect.
- How: the token comes from store-upload.py; reports and the page stay outside the repo; Discord goes through
  OpenClaw's own sender and never repeats a day; a day holding only free updates or re-downloads is not posted.
  No app code changed.

## Unreleased - 9-December-2026 (featuring)

### Breakdown nominated for App Store featuring

Author: Claude Opus 5.5 Medium.

- What: a new scripts/store-nominate.py and docs/09-Dec-2026-featuring-nomination.md. An app launch nomination for
  iPhone, iPad and Mac in all twelve languages, start date 4-January-2027, is submitted to Apple.
- Why: the Boss asked for featuring and never signs in to App Store Connect, so it goes through the API key.
- How: the script checks for existing nominations, creates a draft, reads it back, then submits it; on an error it
  prints Apple's whole answer. No app code changed.

## Unreleased - 9-December-2026

### 0.8.3 store pictures re-taken and the version submitted to App Review

Author: Claude Sonnet 5.5 Medium.

- What: new store screenshots in the 0.8.3 design on every device in twelve languages; a new scripts/store-submit.py;
  docs/09-Dec-2026-store-submission-handoff.md (state, steps, lessons).
- Why: every earlier store picture predated the November redesign, and the drafts could not be submitted without a
  price, App Privacy answers and the two China declarations.
- How: captured one device at a time, framed with compose.swift, uploaded with store-upload.py, price set by the API,
  the other answers on the App Store Connect website; both versions were then submitted. No app code changed.

## Unreleased - 8-December-2026

### Mac store screenshots open their window again

Author: Claude Opus 5.5 Medium.

- What: scripts/store-shots-mac.sh sends every launch switch that has no value as "<switch> YES", and MAC_FRAME=none
  leaves the window's stored frame out.
- Why: a lone switch made macOS read a later word (the language "(en)", a pause time) as a file to open, so the game
  opened no window and every Mac capture came back empty. The old stored frame also named a screen layout this Mac no
  longer has.
- How: the game only checks that such switches are present, so the added "YES" changes nothing in the game.

## [0.8.3] - 27-November-2026

### One design for the whole game

Author: Claude Opus 5.5 Medium, coordinating builders at the same level in five waves. Plan:
plans/26-Nov-2026-ui-rethink-plan.md, packages 2 to 12; the rules: plans/26-Nov-2026-design-language.md.

- What: Every screen now follows one design: one calm dark panel, one style of number with its unit, one shape of button, the same card for every mode, the table always the biggest thing on screen, a thumb dock on the phone, marks only on the folding phone's table half, a new Ride camera, achievements with Try it, one share picture, and one name for each shot.
- **The rules and the kit (packages 2 and 3).** One text scale by role, one figure family (lead, control, inline) with
  grey units never under the caption size, one precision rule per unit, spacing steps, three corner radii. A
  component kit in App/Kit (primary, secondary and quiet buttons, panel, mode, result and ruling cards, difficulty
  dots, figure tiles, chips, progress chips, list rows, section labels, the sheet page, the scoreboard, the shot reel,
  the swing bar). The old font names are gone, and scripts/design-lint.py finds no bare colour, font size or corner
  radius left in the app.
- **The shot console (4).** One console on every big screen: "Your strike" with what the ball gets, then the controls
  with Shoot and Try again; planned against delivered only in the Last shot card; the reel only after a shot. Beside
  a big screen's column the reel and the Physics Lens, Ride and Aim tabs sit under the table, and the controls keep
  their whole height so Shoot always shows. The first minute is the table, one sentence, the tip, the swing and Break.
- **The mode frame (5).** Every mode fills in the same mode, result and ruling cards; five difficulty dots
  everywhere; a scoreboard on every match; the lists use one row with a small table drawing; the cloth card spells
  out its figures; How forgiving tiles where a mode sets up a shot.
- **The front door and the sheets (7).** On big screens the table fills the stage and the menu is a side column;
  every sheet uses the sheet page; Options in four groups; Tables as full cards with real figures.
- **The Physics Lens notebook (9).** One current beat drives the chip, the row and the reel's tick; repeats fold into
  one row; the full key opens from the legend; the jump side view gives height and clearance in cm.
- **The phone (6).** Three zones: the title row, the whole table, the thumb dock with a fixed word strip and More, the
  reel and the action row; every action in the dock.
- **The open folding phone (8).** The table half draws marks only; every label moves to the panel's top line.
- **Achievements and sharing (10), shot names (11), Ride (12).** A summary band, the real threshold on each shot
  achievement and Try it; one share picture drawn from the real table; stop, follow, draw, throw, massé and jump named
  one way everywhere; a low chase camera for Ride that says what it is showing.
- 161 new phrases translated into the eleven other languages.
- Not done here: the store pictures are not re-shot for the new design yet.

## [0.8.2] - 26-November-2026

### The design review's visible bugs, and one meaning per colour

Author: Claude Opus 5.5 Medium. Plan: plans/26-Nov-2026-ui-rethink-plan.md, packages 1 and 2 (the design language is
plans/26-Nov-2026-design-language.md).

- What: The aim marks stay on the balls in a narrow Mac window; the strike panel shows the shot you are about to play, with the last shot in its own section; no card covers another on the Mac; the swing scale's numbers no longer run together; no dark squares behind the balls in the Physics Lens; pink now means sliding only, and fouls and misses are red-orange.
- **Aim marks on the balls (Mac).** Every drawing layer over the table assumed its own frame was the 3D view's. In a
  narrow Mac window they differ, and the aim ring, line, ghost ball and labels sat well above the balls. The aim
  layer, the last-try ghost, the target badge and the pointer preview now project through the 3D view's own measured
  frame (AimProjector.forLayer), as the Lens rings already did.
- **The strike panel describes the next shot.** Once a shot has played out and the next can be aimed, the panel shows
  the live plan; the last shot's planned against delivered moved to a "Last shot" section under it. During the replay
  the comparison shows as before.
- **No card over another (Mac).** The notebook's strike column measures the hint, status and playback heights instead
  of guessing; a wrapped hint in a narrow window used to push the controls up over the physics band.
- **Swing scale labels.** Every whole number keeps its tick; only every first, second or fifth carries a label, the
  smallest step that leaves room at the bar's width; the last label (with m/s) always shows.
- **No squares in the Lens.** Each ball's soft contact shadow is a square patch that sat just above the Lens grid and
  blotted it out once the table faded; the shadows now step aside while the Lens shows.
- **One meaning per colour.** New palette roles from the design language: warning (red-orange) for fouls, misses,
  refusals and losses; paper2 and paper3 for secondary and tertiary text; panel, panelSunken; one contact colour for
  strikes and hits; pocket and cushion take the language's values. Headings, try counts, tags, difficulty and day
  labels no longer wear the sliding magenta; the target ring on the cloth is paper; the swing bar's warm stretch is gold.
  The delta yellow is retired: the delivered figure and its marks are paper, the worded difference paper2. The window tint is the cyan, so no system blue or green. Units never fall under the
  caption size.
- Not done here: the upright phone's strike sheet has no Last shot section yet (its caption still names the largest
  error during the replay; the phone's dock is package 6); the Lens store frame is not re-shot yet (no simulator runs
  at night); and packages 3 to 9 of the plan
  (the shared component kit, the shot console, the mode card, the phone's thumb dock and the rest) are still ahead.

## [0.8.1] - 26-November-2026

### Shot of the day, the strike panel, a front door that shows the table

Author: Claude Opus 5.5 Medium, coordinating eight builders at the same level in two waves. Plans: start at
plans/25-Nov-2026-award-scores-order-plan.md; how it was built: plans/26-Nov-2026-v0710-coordination.md.
Built as 0.7.10; the Boss named the version 0.8.1 for the size of the change.

- What: A new Shot of the day, the same for everyone, with five tries, a score, a streak, a share card and Game Center boards; before every shot the strike in real units, and after it planned beside delivered; a menu that no longer hides the table; shorter captions that never move faster than you can read; honest store words; and controls for either hand, without colour or timed gestures.
- **Shot of the day.** One shot a day for every player, chosen by the date in Coordinated Universal Time, from a bank
  of 105 shots in a weekly rhythm (Monday an easy pot with position, Tuesday a bank or kick, Wednesday a combination
  or carom, Thursday spin, Friday bumper pool, five-pin or bar billiards, Saturday a strange surface, Sunday a jump or
  massé). Five tries; the score is points for the try that made it plus points for stopping the white ball near the
  mark. The answer stays hidden until the day is finished. The streak, a share picture that gives nothing away, three
  new achievements. It is the first row of the menu. From the second launch on, an unplayed shot of the day waits on
  the table behind the menu; the first launch is unchanged. Trick shots and daily shots now start on their own table.
  BreakProbe has a new "daily" command that authored the bank; "verify" plays every one of them.
- **Game Center.** A daily board that resets at midnight UTC, a longest-streak board and every achievement, set up on
  App Store Connect by scripts/gamecenter-setup.py. The game never asks to sign in at launch: only the first press of
  Board does. No corner badge over the table. "Hide the board" in Options turns it all off. The privacy page says the
  game itself still sends nothing.
- **The strike panel.** While aiming on iPad, Mac and the open folding phone, the notebook half shows the strike in
  numbers: swing, the speed the ball leaves at, push, force (marked "about"), energy, spin, tip, cue angle, cut and
  bridge. Tap a tile to type an exact value. After the shot each tile shows planned and delivered. The tip picker,
  power bar and a new cue-angle dial are large on big screens; one hint, under the table. The upright phone opens the
  same panel from its swing figure. A mode that sets its own cue angle locks the dial.
- **Fewer words.** Every caption has a short form (heading, one figure, one sentence) with the full text behind a tap;
  the lit caption never changes faster than it can be read; a break is one row; Reduce Motion stops the list
  scrolling by itself. Rough edges fixed: "Foul" said twice, the cloth card drawn twice, zero tiles before a shot, a
  caption cut off with an ellipsis, "Player 1" in store pictures.
- **Honest claims.** The store page in all twelve languages, the README and the store notes claim only what a reviewer
  can check: "Nothing is faked" and the "real" boasts are gone. A stylus line and a line for the classroom added.
  Not uploaded until the Boss has read the English.
- **Front door and table view.** One line per menu row in three groups (Today, Ways to play, More), the table in view
  behind it, the game's own accent colour; the Tables page shows the four tables as pictures. On an upright iPad the
  table's half ends where the table does. The floor round the table is lit instead of black. When the Lens zooms in,
  a small plan of the table shows where the camera is looking.
- **Everyone can play.** Sliding paths are dashed for everyone, rolling solid; the scrub bar's marks differ by shape;
  zoom has a button and a menu as well as gestures; "Controls on the left" in Options mirrors the controls and swaps
  the halves; the daily mark, result and strike tiles are spoken; the daily result card works from the keyboard and a
  controller. A page for teachers (store/pages/teachers.md), linked from How to play.
- Fixed at the merge: a daily shot's surface is never saved as the player's own.
- **No wasted space while aiming (looked at on a Mac window and an upright 13-inch iPad).** The Boss found the big
  screen's notebook split in two while aiming: a small controls card under an empty half, the strike's tiles squeezed
  into the other. While "Your shot" is open the notebook is now one column at every width; the twelve tiles sit in
  even rows (six, four, three or two a row) and grow to fill the room, with larger figures when tall. Where the
  controls card has no room for one row, it is the tip picture, the cue-angle dial and Shoot on one row and the power
  bar with the small buttons under it, so nothing floats alone.
- **The aiming panel, redesigned (Claude Opus 5.5 Medium; plans/26-Nov-2026-aiming-panel-redesign-plan.md).**
  What: while aiming on iPad, Mac and the open folding phone the panel reads in three bands. What the ball gets (the
  cut, the speed it leaves at, top or back spin, side spin) in four big white figures; the physics (push, force,
  energy) on one quiet line; and what you set, where each control carries its own figure, printed once: a flat
  technical tip drawing with its two millimetre figures, the swing over a power bar with a metres-per-second scale and
  its calm-limit mark, a cue-angle dial with degrees, the bridge with minus and plus, and Shoot as the biggest control
  in the corner under your hand ("Rolling" in an outline while the balls move). Cyan only on what you can move; a
  dotted underline means "tap to type it"; after a shot a warm yellow marks only what came out different from the
  plan, drawn on the controls themselves and worded ("+4.8 vs 11.9 planned", "as planned"). The plain sentence sits
  on top; "Step by step ›" is a link. The upright phone's strike sheet is short and opaque so the table and aim line
  stay in view.
  Why: the Boss found the aiming screen did not look good: twelve identical boxes, figures printed two or three times,
  cyan on everything, a power bar with no scale, and the controls squeezed into a strip.
  How: a shared instrument kit (App/Strike/Instrument.swift: handle, figure line, readout, delta chip, band surface);
  figures split into number and unit (StrikeWords.FigureText, units through UnitSymbol with their existing
  translations); the lead band and physics line replace the tile grid (StrikePanel); the shot panel's roomy layouts
  become the What-you-set band, three columns on the upright iPad and stacked on the Mac, the iPad sideways and the
  fold, which takes the notebook's leftover height (NotebookPanel.strikeColumn); new Palette.delta and flat surface
  colours. No physics changes. Accessibility kept: spoken values per figure (planned then delivered), keyboard and
  controller reach, Controls on the left mirrors the band, one figure a row at the largest text sizes. New words in
  localization/pending/v081-aiming.json with all eleven translations. Built and looked at on the Mac only (a
  1440 × 900 window and a narrower, taller one); the upright iPad's three-column band and the phone sheet are built
  but not yet seen on a device.
- **The aiming panel on the upright iPad and phone, fixed (Claude Opus 5.5 Medium).** On the upright 13-inch iPad the strike froze about 70 points taller than itself (its scroll-or-not switch remade the panel, which measured two by two for a frame) and the What-you-set band, short by that and by an undercounted dial column, was cut off at the bottom; now no gap, every control whole, Try again worded, the swing label beside its figure when the band is short; the cut's line clears its dotted underline; the phone's strike sheet is as tall as its figures, with no half-hidden hint above it, and the target-ball badge follows the camera so the side-spin labels keep off it. Seen on the iPad, the iPhone and two Mac window sizes (store/review/fixed-*.png).

## [0.7.9] - 25-November-2026

### The jump replay, whole

Author: Claude Opus 5.5 Medium (with three builders at the same level for the clip, the tests and the store preview
route). Plan: plans/24-Nov-2026-jump-replay-plan.md, "Next".

- What: The jump replay comes in closer and tells the whole story. A side picture shows the cue coming down on the ball, the push into the table and the bounce back up, then every hop until the ball settles, and it shows in shared clips too.
- **Closer on the jump, for real.** The Boss found the zoom weak. Measured on the iPhone 17 Pro simulator
  (-frameDebug), the jump over a blocker held its take-off at 1.3 times. Two causes: the take-off's rectangle held
  every hop within a second, and the ball "jumped" was the wrong one. CaptionEngine.flightTop counted the 11, which
  the cue ball flies into at the end of its flight, as passed over with a rounding error to spare, so the card said
  it "passes over the 11 with 0.0 cm to spare", the side view drew the 11 as the blocker and the frame ran all the way
  to it. flightTop now leaves out any ball the flight touches; the card names the 6 (1.3 cm to spare). The take-off
  frames its first flight only, cut a ball's width past the ball it clears (PacePlan.takeOff). The landing card had
  the same kind of slip: after the mid-air hit on the 11 it said the cue ball "comes down 1 cm from where it left the
  cloth"; the distance now runs from where the ball last left the cloth, across a mid-air touch (about 80 cm).
- **Nothing covers the jump on the upright phone.** The explanation blurb, anchored under the cue ball, now also keeps
  clear of the jump's framed stretch and moves once if the camera's glide brings it underneath (PhoneExplanation), and
  a jump's moment sits a little higher there (MomentFrame.flightShareScale) so the blurb fits below it. On that screen
  the side view sits inside the blurb, under its figures (Blurb's new picture slot, FlightSideView's inline style);
  there is no room for a separate panel as well. Other layouts keep the floating glass panel.
- **Why it jumps.** When a raised cue strike made the jump, the side view now starts at the strike: the cue comes down
  onto the ball at its real tilt (CaptionEngine.raisedCueAngle, read back from the take-off exactly as the strike's
  caption reads it), with an arrow down into the slate and an arrow back up off the cloth, both on one scale for the
  whole jump, so the slate's smaller give-back shows as a shorter arrow. A faint band under the cloth stands for the
  slate.
- **Through the landing.** The side view is the jump's whole story (FlightShape.story): every hop from the first
  take-off until the ball stays on the cloth, split where it comes down. It stays up from the strike's caption through
  the take-off's and every landing's (one panel per jump, FlightStoryKey), so it no longer vanishes halfway. A
  landing's caption brightens the distance that flight carried along the cloth and the arrows of that landing's push.
  The height marker is always the first flight's, the number the take-off card's title says.
- **In shared clips.** Lens clips draw the same side view on a dark card (glass cannot go into a video), from the
  strike's or take-off's hold until the ball has finished flying, fading in and out, placed clear of the note and
  never left out (ClipFlight, ClipOverlay). A clip of a trick shot or a lesson now holds the same moments as the
  game's own replay of it (ClipOffer.source takes model.paceSignature when there is no highlight): without them the
  App Store's short jump clip had let the take-off go. The self-test that films the App Store previews works the
  trick's moments out from its -trickPlay name, since the trick only sets them once its answer has played. The App
  Store's jump preview is filmed again with all of it, in all twelve languages.
- The panel is a little taller (124 points, or 184 by 92 when crowded) to fit the arrows under the cloth. No new words.
- Tests: BreakdownTests/JumpReplayTests.swift (the story and its parts) and BreakdownTests/ClipFlightTests.swift (which
  clip frames carry the side view, and where it goes).

## [0.7.8] - 24-November-2026

### The jump replay

Author: Claude Opus 5.5 Medium. Plan: plans/24-Nov-2026-jump-replay-plan.md. The Boss found the jump replay hard to read:
small balls, and the flight height printed over and over.

- **Closer on the jump.** The take-off beat frames the flight and the ball it clears, without the roll after landing
  (the landing beat frames that), and may zoom to 6 where other beats stop at 3.5 (PacePlan.focusZoom,
  MomentFocus.cap).
- **Each number once.** The take-off card leads with the flight height (the chip and its tile), then speed down and
  bounce up; its sentence tells the story without figures and keeps only the gap over the jumped ball. The flight
  distance stays on the landing card. One new sentence, translated into all eleven other languages.
- **The jump seen side on.** A small glass panel beside the flight (FlightSideView) draws the cloth, the jumped ball,
  the arc and a marker from the cloth to the ball's underside at the top, at true scale and the same way round as the
  table. The whole arc shows while the beat holds; the flown part brightens as the replay plays. It sits below, above
  or beside the flight, clear of the card, the chip, the phone's blurb (which now reports where it sits) and the
  balls, on the table half of an open Duo, and is left out when nothing fits. It is as wide as the table allows (up to
  330 points) and shrinks on a crowded screen. The height is no longer repeated beside the ball for a take-off.
- The removed take-off sentences stay in the catalog until Xcode marks them stale. Shared clips get the closer
  framing and the shorter card; the side view is drawn on the live screen only.
- Tests: BreakdownTests/JumpReplayTests.swift, on the authored jump over a blocker.

## [0.7.7] - 23-November-2026

### Five new features

Author: Claude Opus 5.5 High (coordinator), with five planners, five critics and five builders at Claude Opus 5.5 High. Plans: plans/23-Nov-2026-v077-coordination.md and the five feature plans beside it.

- What: Five new things to try. Share any good shot as a short clip with the Lens explaining it. Big hits now freeze for a moment with the camera swinging round the balls. Replay your shot on every surface at once. An Achievements list in the menu. And Make it again, which saves a lucky free-play shot as your own challenge.
- Why: The Boss picked these five on 23 November 2026; clips to share is the top priority.
- How: each feature planned, checked against the code by a second reader, built by its own developer in its own worktree, then merged, compiled once and tested.

### Fixes after the first clips

Author: Claude Opus 5.5 High.

- What: Clips now show the table as bright as the game does; the room round the table has no wood left (a dark carpet and painted wall panels), so the table's rails stand out; a jump in the Lens replay is framed on its whole flight and the ball it jumps, instead of one ball on an empty grid.
- Why: The Boss found the room's wooden walls fighting the table's rails, and the jump replay hard to read.
- How: the clip's rendered picture is read as linear light (it was being darkened twice); SurfaceTextures.roomFloorImage and TableRoom's wainscot and waist rail; PacePlan.focusRegion frames take-offs and landings with a new flight(of:around:in:).

### Lens clips to share

What: After a shot worth watching, one tap makes a short film of it, ready to save or send through the device's own share sheet. The film shows the shot at full speed on the warm table with its real contact sounds, then the melt into the Physics Lens, a silent rewind, and the explained replay. The replay stops on up to four moments, each with a ring on the ball and one plain sentence in the game's language. A quiet end card closes it with the shot's name and the game's name. A film runs about 25 seconds and never more than 40. It is upright by default on iPhone and wide on iPad and Mac, and the other shape is one more choice in the menu. While the clip is made, a small note shows a progress bar and Cancel. Then it says "Your clip is ready" with Share and Close. Starts: the upright phone strip's "Share clip" after a remarkable shot has been watched or its card closed; the More menu; a round share button beside the Surface button on a sideways phone, iPad, Mac and the open Duo; the highlight card; "Share your best shot" on the cleared table; and the Mac's Playback menu (Shift-Command-E). Nothing is offered in the first minute and nothing pops up by itself.
Why: The Boss called sharing Lens clips a huge priority. A shot explained by the Lens is the game's own hook, and a short film of it is the easiest thing for a player to pass on.
How: The film is made frame by frame from the recorded shot on a second, offscreen copy of the table. It uses RealityKit's offscreen renderer, Core Image and the system video writer, and the game keeps playing meanwhile. A new scene clock lets that copy's camera and Lens eases run on the film's own time, so the same shot always makes the same film. The sound uses the game's own contact voices, mixed offline exactly as play would sound them, with nothing while a ball rolls. The file quietly carries the shot's settings for a later "open a shared shot". New code is in App/Clips with tests in BreakdownTests, and shared files carry small hooks marked "0.7.7 clips:".

### Bullet time on the hit

What: Bullet time on the hit. Once in a while, on a hit worth stopping for, the game stops the clock. This happens on a jump that lands on its ball, the end of a curving shot, a kiss that sends a ball into a pocket, a near-full-power break, or a thin cut that drops. Playback slows as the ball arrives, the click and a firm buzz come on the touch, and the two balls turn a little glassy. The camera drops to the cloth and swings round them while the line of the push, the tangent and the split of their speeds hang in the air between them. A short line of words names the moment. Then time lets go and the camera rises back to the table. Why: the moments people remember deserved a beat of their own in ordinary play, without opening the Lens. How: a pure judge reads the shot once at the strike, and a ration keeps the common kinds rare. It never happens during the opening, a lesson, the drill, a timed game, the what-if, the Lens, Ride or a replay. Scrubbing, Replay, a new shot or leaving the table ends it at once, and the camera eases back instead of cutting. A switch in Options, "Freeze the big hits", turns it off. With Reduce Motion the camera stays still. No new sound was added: only the contact's own click plays. On the upright phone the words are the title row's small status line, beside the table they sit in the header label, and on the open Duo they go to the notebook half. Author: Claude Opus 5.5 High.

### Achievements

What: A new Achievements entry in the main menu lists, in five groups (Shots, Games, Lessons, Trick shots, Behind the 8-Ball), the interesting things the player has done. Shot achievements cover a dead stop, a draw, a massé curve, a jump over a ball, a thrown pot, a combination, a kick, a bank, a carom, two at once, a ball in off the jaw, a ball rattled out, a ball too fast to drop, a big break, running the rack, off a bumper and the red pin alone. The rest are beating the computer at each level, a shot on every table and every surface, each lesson and every lesson, each trick shot and every trick shot, and a medal on every Behind the 8-Ball spot. Every one is always listed. An earned one shows its date, one plain sentence about the physics and a small drawing of the player's own shot; its page has "Watch it in the Lens", which takes the player to that table and surface and replays their shot slowly, holding the moments that made it special. Afterwards a small note says "That was your Bank shot", with a button back to the list. When one is earned, a small note shows only after the balls stop. It makes no sound, has nothing to dismiss, fades by itself and never covers the middle of the table. Nothing shows during the first-launch opening, and the first menu carries no "new" sign.

Why: The Boss liked the physics-journal idea and asked for it as an achievements list.

How: The new folder App/Achievements/ holds the catalogue, the words, the kept shot as a recipe that is solved again through solverCopy, a pure judge that reuses ShotHighlightJudge and adds the jaw, rattle, carom, jump-over and big-break checks, the save (one UserDefaults key, lenient decoder), the live book the model owns, and the views. Small hooks marked "0.7.7 achievements" sit in ShowpieceModel (strike, finishStrike, advance, the book accessor, watchAchievementShot, three readers), ShowpieceView, NotebookPanel (a new achievements page) and TitleScreen (the menu row and its mark). Everything stays on the device; Game Center can be added later without changing anything the player has earned. Strokes the game plays for the player, and test launches, never earn. New words with all eleven translations are in localization/pending/v077-achievements.json. Three new test files cover the judge, the save and the book.

### Same shot, every surface

Same shot, every surface (Claude Opus 5.5 High). What: after your own shot has come to rest, "Every surface" (phone More menu, the Surface menu, the Mac's Playback > Every Surface... with Shift-Command-U) plays the exact same stroke on all ten playing surfaces at once and fans the struck ball's path for each over the table in its own colour, each ending in a tag with that surface's symbol, with one plain sentence on the most striking difference ("On Ice the cue ball travels 6.1 m; here it went 2.0 m.") and the surface's own explanation behind a tap. Pick a surface to watch its balls roll as ghosts beside yours; Watch them roll replays with every ghost; in free play, Play on switches the game to that surface and plays exactly the line that was drawn. Works on all four tables and after a judged try at a trick shot (where it also says when another surface would have made it), a lesson or a Behind the 8-Ball situation, where it is for looking only. Silent, never opens by itself, never on a break, in a match or in the first minute. Why: the Boss asked for the same shot on every world (23-Nov-2026). How: one task group solves the nine other surfaces in parallel from the attempt's own input, table and physics generation (ShowpieceModel.solverCopy), each landing as soon as it is solved; two new package readings, BallTravel (how far a ball went and how much of it skidding) and WorldContrast (the first difference that holds, in a fixed order, and which surface the fan's sentence is about), pick the words from the recordings; the phone shows a chip panel in the bottom bar and an anchored blurb, other layouts a card (the notebook on iPad, Mac and the open Duo, so the table half shows only lines and tags); the controller's d-pad picks, A plays on, B closes once the balls stop.

### Make it again

Make it again (0.7.7) - Claude Opus 5.5 High.
What: after a shot in free play that drops a ball, without the cue ball going down, a new button, Make it again, keeps the table as it stood before the shot, what the shot did and the exact stroke that did it. That becomes the player's own challenge on a new shelf, "Your shots", at the end of the Trick shots list. The button is on the worth-watching card and the upright phone's blurb, in Shot options after Undo last shot, in the Mac Playback menu (Shift-Command-S) and on a controller's left stick click. Once saved it reads Play it now. A saved shot plays like any trick shot. The goal is in words ("Pot the 3 into the foot-left corner pocket. Touch the 3 first.") and the pockets are ringed on the cloth. Watch it replays your own stroke exactly, then slowly in the Lens. A miss gets the judge's usual advice. Each row shows the line that worked, can be renamed or deleted inside the row (no pop-up covers the table on the open Duo), and shows whether it has been made again. Saving makes no sound, and the first minute is unchanged.
Why: the Boss picked it for 0.7.7, so a lucky or great shot can be kept and practised rather than lost.
How: new App/OwnShot.swift (the saved challenge as plain stored numbers, rebuilt bit for bit), OwnShotProof.swift (re-solves and checks the saved stroke, measures how forgiving it is once per build, arms Watch it through the model's kept strike), OwnShotShelf.swift (rules, background checks, the file Application Support/Breakdown/own-shots.json), OwnShotWords.swift and OwnShotViews.swift. Small marked hooks in ShowpieceModel (a saved shot is solved on its own table), TrickShots (TrickShot.table), TrickShotMode (Watch it, Next shot, made marks kept off the authored progress), TrickSignature, TrickShotViews (the section, and bed-hole rings), FreePlayViews, FreePlayPhoneBlurbs, ShotPanel, MacChrome, ControllerInput and NotebookInfo. Tests are in BreakdownTests/OwnShotTests.swift and OwnShotFlowTests.swift.

## [0.7.6] - 22-November-2026

### The rest of the phone plan

Author: Claude Opus 5.5 Medium, with four builders at Claude Opus 5.5 Medium.

- What: The last pieces of plans/22-Nov-2026-phone-ui-plan.md on the upright phone. The strip's glass pieces fade in and out instead of popping. A what-if's result sits beside the point where the two futures part, with a leader line, instead of at the top. Shot options lists "Show the hint again" again. The target ball's label ("1 Solid") is small, on plain material rather than glass, and stays clear of the rack.
- Why: These were in the plan but never built.

### Numbers and units in every language

Author: Claude Opus 5.5 Medium.

- What: Every number on screen is written the way the game's language writes it, so French, German, Spanish, Italian, Portuguese and Russian show "6,7 m/s" even on a phone set to the United States (App/NumberStyle.swift). The figure tiles print their unit in the shown language (Russian м/с, Arabic م/ث), Arabic sentences use Arabic unit symbols throughout and Chinese speeds use m/s throughout. Three lines that showed in English in every language are translated: the ride's status, the swing speed caption and the spoken page count. At the largest text sizes the strip's "Lens" moves into the More menu instead of being cut to "Le...".
- Why: The Boss asked for commas in French and German; Apple writes numbers by the phone's region, not the game's language.

### The upright phone on Liquid Glass

Author: Claude Opus 5.5 Medium (coordinator), with a foundation builder and four builders at Claude Opus 5.5 Medium. Plan: plans/22-Nov-2026-phone-ui-plan.md.

- What: On a phone held upright the cards are gone. Every word is a small blurb sized to its text: the explanation sits above or below its moment with a leader line, while the Lens key, rulings, the first-minute instruction, the trick or lesson idea and the Lens tips dock at the top of the table. The title row is a clear-glass back button, the shot's name (a tap opens its idea) and a More menu holding Surface, What if, Show the maths, the lists, Watch again and End match. The bottom is one slim glass strip: a scrub rail with a speed capsule, play and replay joined, "Lens" and "Ride" as words with a two-colour underline when on, and one white button for the next step ("Watch it", "Continue", "Your turn", "Try again", "Next shot", "Your shot"). The aiming panel is two rows (tip and swing speed; put away, cue angle, shot options, Break or Shoot) and grows out of the white button. The table gets everything between the title row and the strip, and a guided Lens replay frames its moment about a third of the way down so the explanation has room under it. Every button is worded the way each language would say it rather than translated word for word, and the white button during a trick or lesson replay now says "Try it".
- Why: The Boss's notes on 0.7.5 and the 0.7.6 attempt: cards took the middle of the screen for a few words, the buttons were too big and their icons meant nothing, and the action was too small.
- How: a foundation builder first (blurb, placement with unit tests, title row, strip, primary action, layout and framing), then four builders on separate files (explanation, tricks and lessons, matches and free play, aiming panel and what-if); one compile after the merge. Then an adversarial check of every button (seven fixes: blurb buttons and the title now take 44-point touches, no white button beside a match choice, Try again after an off-script shot, the drill's Again on its blurb, the computer's shot can be skipped, the strip no longer moves Ride into the menu for nothing) and a localization manager plus a native skeptic per language. The iPad, the Mac, the open folding phone and the sideways phone keep their panels unchanged.

Author: Claude Opus 5.5 High (coordinator), with nine phone-bug finders, a hundred and thirty skeptics, eight builders, two more builders (Ride hand-over, caption figures) and twenty-two translators at Claude Opus 5.5 High. Plans: plans/22-Nov-2026-phone-bug-hunt.md, plans/22-Nov-2026-v076-phone-plan.md, plans/22-Nov-2026-ride-handover-plan.md, plans/22-Nov-2026-phone-ui-plan.md.

- What: The phone bugs from the hunt are fixed; guided Lens replays come in on the moment being explained, hold each explanation for its full reading time and page long ones; the Lens drawings never shrink below a readable size; the Ride camera has a hand-over (the clock holds while the camera comes down to the struck ball and back, each step named, a small table map, the hit held with its drawing); explanations carry their figures; no sound while a ball travels and no reverb on the hits; short labels fixed in eleven languages.
- Why: The Boss's look at 0.7.5 on a regular iPhone: overlapping cards and labels, the moment too small and too fast, a Ride view that did not say what it showed, a loud hiss while balls rolled.
- How: a code-wide phone bug hunt with two skeptics per finding, eight builders in their own worktrees with disjoint files, then the Ride and figures builders on the merged code; one compile after each merge.
- Not done: the phone layout itself. The Boss rejected the explanation card's fixed room and the stacked cards ("they need to not be cards"); plans/22-Nov-2026-phone-ui-plan.md is the plan for a new session. New words from this version are English only in the other languages for now.
- Checked: the app tests, the package tests, BreakProbe verify (45 of 45) and the Mac build pass; the first screen of a fresh install on the iPhone 17 simulator (the regular iPhone size). Not yet checked by hand: the Ride hand-over and the figures.

## [0.7.5] - 22-November-2026

Author: Claude Opus 5.5 High (coordinator), with six gap hunters, seventy skeptics, three what-if designers, a judge, seven builders and seven reviewers at Claude Opus 5.5 High. Plan: plans/22-Nov-2026-v075-whatif-and-gaps-plan.md.

- What: The what-if replay. After a shot of your own in free play, or a judged try at a trick shot, a lesson or a Behind the 8-Ball situation, the branch button opens "What if": nudge the aim, the power, the follow or draw, the side, or the cue angle of a raised shot, and the other future is solved on the real physics and drawn in violet beside the real one, with a marker where the two part and one plain paragraph saying what changed, what happened differently at the hit, and how a fraction of a degree at the cue became centimetres at the finish. "Play both" runs them together, "Where they part" jumps to the moment they split, and "Keep this one" makes it your next try: shooting without touching anything plays exactly the future you saw. It never plays by itself, never appears on a break or in a match, and the first minute is unchanged. Around it, every verified gap from a sweep of the whole game (sixty-five of seventy survived a skeptic) and fourteen found by playing are fixed, so the game works end to end: the match talks to you as "You", ends with "You win" or the computer's win and why, and keeps one saved game per game, so starting bumper pool no longer ends a five-pin game in progress; the opening aim in a match points at a ball the rules allow (five-pin opened aimed at the red); the computer's ordinary shots are no longer offered as worth watching and its foot-cushion kick reaches the ball; the other tables stop naming pool numbers, pockets and the cue ball; the Lens on an upright phone keeps its buttons on screen, slims the match card and never lets an explanation cover Shoot; five-pin's castle is marked on the cloth and its icon is a cluster of pins; the trick-shot gallery draws small tables; menus, keys and the controller stop acting behind the menu; Practice always racks the pool table.
- Why: The Boss: find more gaps, build the what-if replays, and bring the game home as a really workable game, with the bigger goal of an Apple Design Award for a game that is deep and fun and shows its physics.
- How: Section 4 of the plan made a foundation commit (version, the what-if model hooks, a kept strike, a shared slim-card flag, stubs); seven streams built in their own worktrees with disjoint files and each was reviewed; the coordinator merged them one at a time with a compile after each, then wired the seams between streams (the computer's highlight rule into the match, the spoken scores, Your shot quiet on the computer's turn), added the per-game saves, fixed the kick's pace and aim against the solver, pinned the phone's playback row under its scrolling cards, moved the explanation strip under the table, aimed new and resumed turns at a legal ball, and let Try again fall back to its arrow. Details by area follow.
  - What-if replay: The what-if replay. After your own shot in free play, or a judged try at a trick shot, a lesson or a Behind the 8-Ball situation, a "What if" button (a branch symbol) sits beside Replay. It opens one card in the card slot (below the table on a phone, in the notebook on iPad, the Mac and the open Duo) where you move one setting at a time in clicks: the aim (a quarter degree), the power (a twentieth of the bar), follow or draw and side (2.5 millimetres each), and the cue angle on a raised shot (one offered angle). Within moments the other future is drawn in violet beside the real one: dotted paths, hollow ghost balls that roll with the real balls when you play both, rings where its balls stop, a "What if" label at its cue ball, and a diamond where the two futures part (on the table and on the scrub bar). The card says, in a few plain sentences, what changed, what happened differently at the hit, what the result was, and, for an aim or side change, how a few millimetres at the first hit grew into centimetres at the finish; in a trick shot it also says whether this version makes the shot. Play both, Where they part, Reset and Close; Keep this one turns the other future into your next try, and Shoot with nothing touched then plays exactly the future you saw, with the retry card naming the change. Never on a break, in a match, in the first minute or during the computer's turn; nothing plays by itself, and nothing is judged or marked done by a what-if. Also: the speed menu starts with Auto, which hands the pace back to the paced replay; Replay's spoken hint no longer promises slow motion while Ride is on; the scrub bar's impact tick respects Vibration off; the Mac's time readout writes its decimals the way your language does; the last-try contact mark follows the ball you struck on every table; and the spec's status note lists the what-if as built. How: Two package parts: ShotNudge and WhatIfInput (BreakdownPhysics) change a delivered shot in place, a turn by a unit vector, a speed scale, tip offsets with the stroke's own side clamp and a cue angle, so a zero change is the input bit for bit; TimelineFork (BreakdownTimeline) reads two recordings of one shot for the first story difference (ball by ball, phase changes left out, near-simultaneous contacts compared as a set), the first parting along the paths (5 mm, bisected on the clock, so a power change that keeps the line parts only after the contact), the departure at a shared first contact, the gaps at the first hit and at rest, and the changed balls. In the app, WhatIfFork builds the nudged input on the main actor (the same cue pick, launch-speed ratio and clearing raise the model uses, the house cue in the authored modes), solves it through ShowpieceModel.solverCopy on the attempt's own table, cloth and physics generation off the main actor, one solve at a time with an eight-entry cache, and never touches the model's recording, clock, layout, attempts or solving state. Keep goes through the mode's own Try again and then ShowpieceModel.keepFuture, only when the retry was armed from the real attempt. WhatIfWords writes whole localized sentences; WhatIfOverlay draws through the live camera like the last-try ghost; WhatIfViews holds the button and the card. 60 new strings in eleven languages (localization/pending/v075-whatif.json).
  - Menus and flow: The first minute loses its pulsing "Break cue picked" card: the hand-over shows a racked pool table and one instruction, and the break cue is still picked. Practice, the intro-end card's Practice and Watch the intro always rack or play on the pool table, even after another table was played, and the intro-end card's Practice opens Your shot. Trick shots, Learn and Behind the 8-Ball open one list at a time, and every route into play (Practice, Watch the intro, Continue match, a match, the stroke drill, a trick shot, a lesson or a situation starting) closes any list left open. Continue match is offered only for a saved game that can really be loaded; a Continue that fails keeps the menu up and the row goes. The menu names a saved game with the match words' own sentence, the one the Tables pages use. The computer's level is remembered across launches. The Tables list ticks the table actually on screen, and none while a trick shot, lesson, situation, the drill or a match is up. Watch the intro's end card now also appears after the intro was paused or scrubbed, and Menu then Continue during the intro keeps it playing with its sound. Continue on a paused held moment plays on. The speed menu's Auto is ready for the views (it brings back the paced Lens replay). A guided Lens replay turns Ride off only for as long as it plays, and Ride comes back when it ends or is left; Watch it in the Lens on a plain match break is guided too. Behind the menu, a stroke, Play or Pause, a speed (Auto included) and Try again do nothing. Opening the menu during or after a Lens replay turns the Lens off, so the Lens is not left drawn behind the menu and the table is in the ordinary view on Continue. The eight-ball rules add one sentence: from behind the head line, a ball also behind the line can't be hit first unless the cue ball crosses the line. How to play and the Tables list no longer overflow the Mac's notebook panel. Out-of-date header text in the menu and the opening's views now says what a first launch really does. How: In ShowpieceModel, startGame and watchBreak put free play back on the pool table (stored as the choice) before they rack or solve, and end any trick shot or situation that is up; showList, closeAllLists, tableOnScreen, setAutoRate and holdRideForGuidedReplay are filled in; the Continue row is seeded from a save that decodes, and continueSavedMatch's result decides whether the menu closes; computerLevel is stored under a new GameSettings key; advance notes the intro's end whenever the balls are at rest and gives held Ride back at the end of a guided replay; closeMenu plays the intro on; nextBeat plays on after ending a hold; fireStroke, togglePlay, setRate, setAutoRate and both forms of tryAgain return at once while the menu is open, recording no refusal; openMenu ends a guided Lens replay (not a lesson's or trick shot's own demonstration, not the intro). EquipmentCard draws nothing during the hand-over. The free-play cards step aside while a what-if is showing and shrink to their heading during a guided Lens replay on an upright phone. The new rules sentence is its own string, so the paragraph before it keeps its translations; it is translated in all eleven languages.
  - Matches: In a game against the computer, and in bar billiards alone, the match now talks to the person as "you": "Your shot", "You have the solids.", "You shoot again.", "Ball in hand for you.", "You win!", and score and player rows read "You". A name the player types is kept and used instead. The names editor only offers your own seat ("Your name") and can never rename the computer. The shot that ends a game is headed "You win" with a trophy, or the computer's win with a flag, and says why (an eight-ball loss card is no longer empty, three fouls in a row says the game was lost); the win sound plays only when you win. When the computer answers a choice it says what it chose ("Computer (Hard) takes the table as it lies."). The result card adds your record against this level ("Against Hard: won 3 of 7.") and, from the second game in a row, "This sitting: you 2, computer 1." Nine-ball's banner says who is on two fouls. Ball in hand behind the head line explains that a ball also behind the line can't be hit first, and the new head-line foul has words. The saved game's line says "Your shot." or "The computer's shot.", and a saved game that could never be continued is deleted. A match break's "Watch it in the Lens" now waits for a tap instead of vanishing after a second and a half. On the other tables: the banner never says "to break", describes the computer's turn instead of giving you orders, and fouls name the balls by colour ("the red was hit before the yellow", "the struck ball touched no ball"), never "the cue ball" or a number. Bar billiards alone no longer shows "This break: 0", no longer repeats "Time is up." after every shot, says the white peg costs "this break's" points, says the game also ends when nothing is left on the table to hit, and its Rematch says it racks a game against the clock. While a guided Lens replay plays on an upright phone, the ruling card shrinks to its heading and its button. How: MatchWords gains personSeat and you (the seat that is not the computer, or the only seat alone, while its name is still the default, in this language or English for old saves, or empty) and a second-person form of every sentence that names a seat; nothing ever stores "You". The game-over reason in a ruling now gives the end sentence, and when the game was won by pocketing the 8 or the 9 the pot line leaves that ball out (it lists only what else dropped), so the winning ball is said once. A choice answer gives one sentence naming the chooser in place of the re-rack, spotted-ball and "shoots again" lines; ball in hand and a turn passing are still said after it (nothing after a re-rack, which already says who breaks). MatchWords.foul takes a FoulContext (the game, the shooter, whether that is you, and five-pin's target ball, MatchMode.targetBall) so the table games get their own words. MatchMode: moment(for:winnerIsComputer:) reads the winner from the after-state at both call sites; the computer's answer becomes the settled banner line; an in-memory sitting tally (sittingWins, sittingGames) bumped where each finished game is recorded, kept by rematch, never saved; the settle beat does not run while a break's ruling offers the Lens; setPlayerName ignores the computer's seat; SavedMatchSummary gains computerToShoot; loadSaved deletes a save that does not decode, has another format, is over, or seats two people with no computer (a file that cannot be read from disk is left alone). MatchViews: the ruling heading branch for a result, trophy or flag from the person's seat; the result card drops the reason the ruling card already gave and adds the level record (OpponentWords.levelRecord) and the sitting line (OpponentWords.sitting), also in the spoken result; the End-this-game confirmation uses MatchMode.confirmingEnd (from the foundation) so the menu back button can stand aside; the aiming card's Lens offer, which the model never offered there, is removed; lensReplayCompact slims the ruling. TableGameWords: the computer's-turn banner lines, the person's foul-points lines, "You" in spoken scores, and the reworded time-up line and rules step. 57 new strings are translated in all eleven languages (localization/pending/v075-match-ui.json).
  - Rules and the Lens: Eight-ball now has the behind-the-head-line rule: with ball in hand behind the line, hitting first a ball that also started behind the line, without the cue ball crossing the line before that hit, is a foul (a tie with a ball beyond the line goes to the shooter; a ball on the line counts as behind, as in the placement check). The computer never aims a pot, placement, safety or plain hit at such a ball; when every ball it may hit is behind the line it kicks off the foot cushion, which crosses the line first. Leaving a match while the computer thinks now stops its pool search at the next step instead of letting it run on. Bar billiards never leaves a white or the red standing inside a peg's spot (the red goes back near its own spot, a white to the nearest free place beside where it stopped, also on the last table of a finished game), and once time is up a bed with nothing left to hit ends the game in that shot, with its points counted. Easy five-pin no longer drives its own ball through the castle when the other ball lies beyond it: it looks for a clear full hit, then a thinner hit, then a one-cushion kick. In the Lens, the other tables' captions name balls the way the table does ("A white hits the bumper", "The red drops into the hole", "The marked red..."), never "the cue ball" or "the 3 ball"; a bar-billiards hole is "Into the hole", a bumper-pool cup "Into the cup", a peg knocked over is "Peg down" with what it costs (the black peg the whole score, a white peg the points of this break), and the side-spin title says "the ball" off the pool table. A cue strike on a still table gets no caption. The hit diagram fades out with the camera instead of vanishing when a held hit ends. The five-pin castle has a faint ring round it in the Lens, and bar billiards' pegs are no longer drawn with a red one. Nine-ball's and eight-ball's file headers describe play against the computer, not two people on one device. The pool table's captions are unchanged. How: ShotFacts records where each first-touched ball started, the farthest the cue ball got along the table before its first contact (worked out exactly from the recorded segments, not sampled) and the table's length; EightBallRules places the head line at a quarter of that length (a deliberate restatement of NextShot.headLineX, because the rules module may not import the physics module; a package test pins the two together) and reads the new foul only when the shooter's ball in hand was behind the line. Nine-ball needs no copy: none of its rulings gives ball in hand behind the line. OpponentPlanner gains directTargets, used by the candidates, safeties, placements and easy's look, and a foot-cushion kick in its fallback; it checks Task.isCancelled after its sweep and before its ball-in-hand fallback. BarBilliardsRules.nextLayout moves any ball that blocks a peg (TableSpots.blocksAPin) with TableSpots.nearestFree, after the spare white takes the next striker's place and before the next white is set on the D, and on the game-over return; outcome ends a timed game when the red is out of the game and no white in the game rests on the table. FivePinPlanner's easy fallback checks every line with the castle-distance test and the red's clear-path test. CaptionEngine names balls through TableWords.ballName with the solved table and the striking ball, and chooses the hole, cup, peg and bumper words by table. LensLayer keeps the contact drawing's last pose and fades it from its current opacity over the same quarter second it fades in; a new held hit during that fade carries on from the opacity on screen; it is still cut at once when the Lens leaves, the recording is rebuilt or the hold is not a hit, and none of it is in the Lens fingerprint. The castle ring is a thin annulus at 0.35 opacity in the paper colour, 12 mm outside the outer pin marks. Fourteen new strings, translated in all eleven languages (localization/pending/v075-rules-lens.json).
  - Trick shots, lessons and Behind the 8-Ball: The trick shots, the lessons and Behind the 8-Ball read the cue angle properly. Your turn after Watch it keeps the raised cue you had set. A trick shot or lesson struck at the wrong cue angle is told "Raise the cue more. A level cue cannot do this one." or "The cue is too steep. Lower it a little." instead of "So close" or a line about the aim. "Too full" and "too thin" are only said for a direct shot, never for a kick or a raised cue. The draw, follow and side advice says how far to move the tip ("Not enough draw. Strike about 10.5 millimetres lower on the cue ball."), and the fine controls show the tip and the side in millimetres beside the word ("follow, +8.5 mm"). The tip picture snaps each axis to its centre line on its own, so a plain draw carries no stray side. The Massé, Jump the Blocker and the Draw-Massé Carom are struck on angles the cue-angle menu offers (20, 30 and 15 degrees), and the carom on a tip-height window you can set. In Squirt and Side Off the Rail a tap on a ball points the cue itself at it, so allowing for the squirt is yours to do, as the shot teaches. Behind the 8-Ball judges the angle the shot was struck with and shows one cue-angle control (the shot panel's), not two, and its Lens replay puts Ride back afterwards. Stop Dead draws its finish circle. Changing the cloth while a trick's answer or a lesson's demonstration plays no longer stalls the explanation. The three cards step aside while a what-if is open and shrink to their heading and main button during a guided Lens replay on a phone held upright. On the Mac the three lists fit the notebook. The pull-back's ticks follow the Vibration option, and the spoken bar-billiards ruling says a fallen white peg loses "this break's points". How: TrickShotJudge has one cue-angle check (cueAngleLine), run before the ranking of aim, power and tip whenever the answer raises the cue: a trick uses the run of offered angles its answer makes it on (AuthoredTricks.cueAngleBands, carried by TrickShot.cueAngles), a lesson passes its own marked band, and LessonMode.judge now relies on it (the two sentences are the lesson's old ones, word for word). tooThick returns nil when the answer has an elevation or the attempt's own recording has the cue ball meeting a cushion before its first ball. TrickShotMode keeps the attempt's elevation (and the control's, before the answer plays) in the player's settings; EightBallMode hands its judge attempt.elevation and calls model.holdRideForGuidedReplay. The re-authoring is a new BreakProbe search ("tricks masse-offered jump-offered draw-masse-carom", TrickAuthoring.swift): the old strike first, moved onto each offered angle within 12 degrees and re-centred in its windows; only when none keeps the shot's checks, a grid near it on those angles. Every result is kept only if a level cue still misses (for the carom also no draw and no side), and its tip-height window is at least 1.5 mm each side. The Massé: the old stroke at 20 degrees (it also makes it at 25 only with its own aim; 20 was nearer the hard band), aim 51.68, power 1.55 m/s, tip centre, side +13.5 mm; makes it only at 20. The Jump: the old stroke at 30 degrees, aim 26.94, power 5.05 m/s, tip -1.0 mm; makes it at 30, 40, 50 (and 70). The Carom: no offered angle kept the old stroke, so a grid of 184,080 strokes; at 15 degrees, aim 353.63, power 3.10 m/s, tip -6.0 mm (window -7.5 to -4.0 mm), side +9.0 mm; makes it at 5, 10 and 15. Each elevation is AuthoredLessons.sine(forAngle:) exactly, and the windows and runs are in AuthoredTricks' comments with the log paths (Team 4TB drive, breakdown-build/v075-learn-modes-*.log). BreakProbe verify now also reports every raised-cue trick and lesson at every offered angle beside the band its judge uses, without changing the exit status. Surface changes: both modes fill recordingReplaced (the shared part is RecordingFollow in TrickShotMode.swift): the versions they keep follow the re-solved recording; a trick answer being explained is rebuilt from the new recording (its path, its moments) and replayed in the Lens; a lesson's moment is found again and a replaying or paused demonstration replays to it. Stop Dead's circle and every goal ring are drawn by one GoalMarks (TrickShotViews.swift) for both layers, on the ghost overlay's ring path. The per-axis snap is 0.09 of the dot's travel (about 1.5 mm), off on an axis a lesson marks. In Squirt and Side Off the Rail (TrickGoal.side set) AimOverlay.aimLaunch points model.aim(toward:) at the spot and skips AimGeometry.cueAim(forLaunch:), and the spoken answer adds "The cue points at the 2 ball; the side will push the ball off it." The Mac lists' minimum frames are nil when the inlinePages environment value is true.
  - Layouts: Nothing acts on the table from behind the menu any more: the title row, the phone's controls and the side column go quiet (no Return or Escape from hidden buttons), the back button gives up Escape while the menu is open or End-this-game is asking, and on the Mac the Shot and Playback menus and the toolbar's play, replay, speed and Your shot are greyed. With the side column (a phone turned sideways, a small window) the menu covers the whole window and the column goes blank behind it without the table moving. On the Mac, Learn, Trick Shots and Behind the 8-Ball open at once and close each other and any page; Continue Match, New Free Game, the drill and Watch the Intro close any page, and a Continue Match whose save will not load leaves the menu up; Game > Tables re-racks on every pick and ticks only the table actually on screen; Next Explained Moment moves a guided Lens replay on; Speed has Auto; Playback has What If... (Shift-Command-T); the toolbar's Your shot is plain and greyed on the computer's turn. A controller's buttons leave the table alone while the menu or a list is up; its Menu button opens the menu or goes back to the game; A continues a held Lens moment; the options button is Try again and a right stick click Replay with the Lens (Watch it in the Lens when a shot is on offer). The notebook (iPad, Mac, the open Duo) gets Continue for a held moment above its controls, the Lens colour key in its own row under the top bar (with Explanations off too), shows only its one line during the opening instead of the friction constants, never draws onto the table, and with Explanations off in two columns moves the cards into the empty half. The open Duo's table and the table beside the notebook are framed without a phantom title row, so they are a little larger, and the caption chip stays on the table half. With the notebook put away on a wide window the controls take less height and the title row reaches the corners. On a phone held upright a guided Lens replay slims the mode cards and Your shot waits closed until the balls stop, and in a match Your shot also waits closed while a ruling, hand-over or result card with its own button is up. iPad's "Play here" now says the game in the other window ends. How: ShowpieceView disables the title row and bottom stack behind the menu, makes MenuBackButton's Escape optional, draws TitleScreen in the outer ZStack for the side-column layout, hides and disables the side column while the menu is up, reads the window's own shape for the bottom stack's height caps (0.45 or 0.62 on a wide window, 0.74 or 0.62 on a phone) and caps only the controls at 760 points, sets lensReplayCompact on the bottom stack, keeps one remembered-panel flag for both the guided replay and the match card (ruling card, hand-over, result), closes an open what-if when Your shot opens, and reports the stage's frame to LeaderState.stageRect, which CaptionLeader's chip placement now bounds and clamps to. StageChrome gains hasHeader, so SceneBridge.request() and the Lens callouts fall back to the bare safe area where there is no title row. NotebookPanel clips to its frame, shows the now internal ContinueButton at the top of its lower edge while the model holds a beat, puts LensLegendChip in a measured row under the top bar (subtracted from the one-column budget with its gap) and moves the cards to the second column when Explanations is off; NotebookStory leaves out the surface card while the opening runs, the panel's numbers strip (which carries the same figures) waits for the opening to end too, and the story no longer carries the key. MacChrome wraps the Shot and Playback menus in a disabled group behind the menu, routes the lists through model.showList, makes Tables a menu of toggles that always call playTable with the tick from model.tableOnScreen, adds Auto (model.setAutoRate) and What If... (model.whatIf.open, enabled by canOpen), and Next Explained Moment calls nextBeat while guided. ControllerInput has one page-up check for every button but Menu and for the sticks, a toggling Menu button, A's nextBeat before the play and pause fallbacks, and the optional options and right stick buttons; How to play's Controls page reads the updated mapping. Nine new strings are translated in all eleven languages (localization/pending/v075-layouts.json).
  - Polish: The "worth watching" card stops naming ordinary shots: a draw only counts when the shot also sent something down (a pocket, a cup, a hole, or a pin that scores) or the cue ball came back well over a metre, and a shot the computer played is offered only when it was rare (a jump, a curve, a throw, a combination, a kick), a break, or it scored. Five-pin's menu icon is a small cluster of dots instead of a bowling figure. On the five-pin table the pins are a brighter white and a clear red, and a faint castle mark (a thin ring just outside the pins and a soft disc under each one) shows where the target is from the playing camera on a phone. The trick-shot gallery's drawings are small tables: a dim cloth-green bed with a rail edge, six dark pocket dots, the balls in their own colours and slightly thicker paths. How: ShotHighlightJudge gains sentBallDown (an object ball in any pocket or hole, the struck ball in a bed hole, or a five-pin pin knocked by a ball other than the struck one) and plainDrawFactor; the draw rule now needs sentBallDown or twice drawDistance, so it only narrows (nothing that offered no card before can offer one now). HighlightOffer.offersComputerShot is the computer rule as one pure function; its call belongs in MatchMode.rule (match-ui's file), noted for the coordinator. TableKind's five-pin symbol is circle.hexagongrid (SF Symbols 3; the five-dot cross is the menu's Play button). FivePinTable: new pin finishes (these dress both the stand-in pins and the turned Blender pins), the code-built stand-in pins drawn at the pin's true 10 mm width, and one translucent flat mesh (MeshBuilder) for the castle ring and spot discs that lightens whatever surface is down; no pin, radius, height, position or parameter changed, so every five-pin shot solves exactly as before. Once the turned pins load they replace the stand-ins, so there only the new colours and the cloth mark show. TrickPathThumb's drawing only: the bed, rail, pocket dots, ball colours (BallTextures.swatch, the 3D balls' own palette) and line widths; TrickPath's data, the row size and the hidden-from-VoiceOver drawing are unchanged. No new user-facing words, so no translation fragment.
- Checked: every merge compiled; the app tests (227, one skipped), the package tests (244) and BreakProbe verify (45 of 45 authored shots, the re-authored raised-cue answers included) pass, after one new test caught the computer's kick dying short of the ball; the translation check reports no problems across twelve languages. On a fresh install of the iPhone 17 Pro Max simulator: the first minute (racked pool table, one instruction, no equipment card, a normal-speed break, nothing after it); a what-if in free play (a quarter-degree nudge, the violet future, Play both, Keep, and an untouched Shoot that finished exactly the predicted distance from the first try); a five-pin game (You, the opening aim on the yellow, Your shot greyed on the computer's turn, the castle mark, the Lens table filling the top half with its buttons on screen and the yellow named as the yellow); per-game saves (bumper pool started without touching five-pin, Keep my saved game resumed five-pin aimed at the yellow); the trick-shot gallery; the Mac build. Not checked by hand: the open folding phone, iPad, the Mac window, a controller, and a what-if in a trick shot, lesson or Behind the 8-Ball situation (covered by the what-if tests).

## [0.7.4] - 22-November-2026

Author: Claude Opus 5.5 High (coordinator), with a design panel, a lead judge, six builders and six reviewers at Claude Opus 5.5 High. Plan: plans/22-Nov-2026-v074-glow-up-plan.md.

- What: The computer plays every table. Bumper pool and five-pin join eight-ball and nine-ball against the computer at Easy, Medium and Hard, from the Play list, the Tables pages and the Mac's New Game menu; at bumper pool it banks its balls off the bumpers into its cup, at five-pin it drives its ball into yours to scatter the pins, and "Why that shot" explains each stroke. Around it, the release guides players to watch the coolest shots and see the physics, always as an invitation, never a gate. Every guided Lens replay of a trick shot or a remarkable shot stops on the moment the shot is about (the jump's take-off and landing, the end of the masse's curve, the throw, the kick's rail, the bank's cushion, the combination's hit) and is short. A held hit between two balls draws the line of centres, the tangent at the contact and the momentum triangle, with a gentle close-up. After a remarkable shot of your own in free play (a jump, a curve, a thrown pot, a combination, a kick, a bank, two at once, a big draw, a dead stop, a bumper into the cup, the red pin alone), one quiet card names the physics with "Watch it in the Lens" and, when a trick shot teaches it, "Try the trick shot"; it goes the moment you aim, and nothing plays by itself. In a match the computer's best shots are offered the same way. Table cleared offers "Watch your best shot". Watch the intro ends on a card offering Trick shots and Practice. The trick-shot list is a gallery drawn from each answer's real solved path, a make offers "Watch yours in the Lens", and after a try "Show the answer's path" lays the answer beside yours. Two new trick shots teach side spin: Squirt and Side Off the Rail. The Lens view now draws bumper pool's bumpers and five-pin's pins (each pin until it falls), which it never did, so a moment off a bumper or into the pins shows what it is about. Trick shots sits directly under Play in the menu, and How to play ends on the trick shots.
- Why: The Boss asked for the computer player with the bigger goal in mind: a game deep and fun enough for an Apple Design Award, where the trick shots and the physics are the coolest part, and players are guided a little more to watch the coolest shots.
- How: Two new planners (BumperPoolPlanner, FivePinPlanner) share a search over the real solver (TableOpponentSearch) that is capped by a count of solves, so a plan is the same on every device; pool planning is unchanged. A new judge (ShotHighlightJudge) reads each shot for its remarkable moments and TrickSignature names each trick shot's; PacePlan holds those as headline beats. LensContactGeometry and the Lens draw the hit; SignatureCloseUp eases the zoom. HighlightOffer keeps the cards rare (rare kinds every time, common ones once a rack), and the model judges nothing until the first-launch opening is over, so the first minute is exactly as calm as 0.7.3. TrickPathThumb draws the gallery. The two new shots were found by BreakProbe searches and are kept only because the same stroke without side fails. Every new line is translated in all twelve languages.
- Checked: one compile after the merge; the app tests, the package tests and BreakProbe verify (every authored shot, the two new ones included) pass; the computer played whole games against itself on both new tables (every game finished, and hard beat easy every time); on a fresh install of the iPhone 17 Pro Max simulator the first minute is as calm as 0.7.3 (racked pool table, one instruction, a normal-speed break, nothing new after it), the menu, the trick-shot gallery, a bumper-pool game (the computer sank its marked ball off a bumper and offered it in the Lens) and a five-pin game were played; the Mac build passes. Not checked: the open folding phone, iPad and Mac by hand.

## [0.7.3] - 22-November-2026

Author: Claude Opus 5.5 High

- What: Two players on one device is gone. The Play list is the computer (eight-ball and nine-ball at three levels), Practice and the Straight stroke drill; the other tables offer bar billiards alone and Practice; the Mac's New Game menu lists only those games.
- Why: The Boss: passing one phone between two people is not a game worth offering.
- How: TitleScreen loses the Two players row and its list; TableGamePage loses its Two players button; MacChrome's New Game menu covers eight-ball and nine-ball against the computer and bar billiards alone; bar billiards' rules page describes the game played alone. The match engine still runs two seats (the computer is one), so nothing underneath changed. Bumper pool and five-pin are practice-only until they have a computer player.
- Checked: the Play list on the iPhone 17 Pro Max simulator; the Mac build, the app tests and the translation check pass.

## [0.7.2] - 22-November-2026

Author: Claude Opus 5.5 High (coordinator), with three builders at Claude Opus 5.5 High

- What: No more orange: the interface and the Lens use magenta for a sliding ball, cyan for a rolling one. The Lens draws every pocket as a real hole, so a lesson's table no longer looks like it has none. The approved momentum artwork is the app icon again, on iPhone, iPad and Mac. The game offers play against the computer: the Play list starts with its levels and eight-ball and nine-ball against it, and two players on one device is a plain last choice, no longer advertised anywhere.
- Why: The Boss's look at 0.7.0 and 0.7.1: the orange read as another product's colour; the lesson tables looked pocketless; the icon had changed without his say (a 0.7.0 builder replaced it with a new layered icon, which the app folder then built in over the approved one); and passing one phone between two people is not the game's offer.
- How: Theme's sliding colour and every interface use of it are magenta (the lamp, wood, balls and cloth keep their own colours; the bronze medal has its own bronze); the Lens grid picture draws each pocket and bed hole as an opaque dark disc at its capture size with a light rim, on a slightly lighter bed; App/AppIcon.icon and its renderer are gone and the asset catalog's icon is the approved picture byte for byte, with the Mac sizes made from it; TitleScreen, the Play list, the match words, the Mac Game menu, README and the store text lead with the computer, and the hand-over line says "Sam to shoot." instead of "Pass the device to Sam." Every changed line is translated in all twelve languages. The 0.7.0 entry's "a layered icon" is undone here.
- Checked: on the iPhone 17 Pro Max simulator from a fresh install: the first screen is the pool table with the instruction and magenta in place of orange; a lesson's Lens table shows six holes; the menu leads with Play and the Play list with the computer. The iPhone and Mac builds, the app tests and the translation check pass.

## [0.7.1] - 21-November-2026

Author: Claude Opus 5.5 High

- What: A calm first minute. A new player lands straight on the pool table with the cue in hand and one line saying how to shoot; no intro plays first. Your own break plays at normal speed and you carry on shooting, with no slow-motion Lens replay or lessons card in between. Later launches open on the menu over a still table, with Play first and highlighted. The game always starts on the pool table. The close-up of the lamp is gone.
- Why: The Boss's first look at 0.7.0 found the opening far too fast and too busy, the lessons pushed at him, and a first table with no pockets. That table was the last one chosen (five-pin or bar billiards, which have none), opened at launch. None of this had been played before 0.7.0 shipped.
- How: ShowpieceModel starts every launch on the pool table, sends a first launch straight to the hand-over on a fresh rack, ends the opening after the first break by reopening Your shot, plays every break the player strikes at real speed in the ordinary view (as matches already did), and no longer starts the looping replay behind the menu. TitleScreen drops the "Next: Lesson" row, puts Play above Learn and highlights it, and its intro line now leads with playing. TableStage switches off the lamp shot. OpeningHandover's line is just how to shoot. Watch the intro still plays the full slowed-down opening under the Lens.
- Checked: on the iPhone 17 Pro Max simulator, from a fresh install with five-pin saved as the last table: the first screen is the racked pool table with its pockets and the instruction; the break plays at normal speed and the next shot is ready; a relaunch opens on the menu with Play highlighted. The iPhone and Mac builds and the app tests pass.

## [0.7.0] - 21-November-2026

Author: Claude Opus 5.5 High (coordinator), with thirteen builders and two gap closers at Claude Opus 5.5 High.

- What: Everything from 0.6.6, with every bug the review of it found fixed. The first instruction now matches the stroke (pull back from the white ball, then push through it), your first break is no longer scolded, and the opening is shorter. Pinching and panning never move the aim or play the shot. Matches flow without a Continue tap after every routine shot, the computer takes a visible turn, easy really is easy, and a saved match can be ended. The Lens draws jumps, curves, throw and side-spin push. The game picks a cue for the shot and says so, the rest is drawn when you need it, each table has its own balls, and the cue ball is spotted so spin shows.
- Why: Build 31 shipped a day's worth of new work that had not been played; a read of the whole code found bugs where the pieces met. The Boss asked for all of them fixed in one version, 0.7.0.
- How, in parts (plans/21-Nov-2026-bugs-after-0-6-6-plan.md has every item):
  - The stroke and the first minute. One instruction per input in the hand-over, the hint and How to play, which gains a Controls page. A push needs a real backswing first; a lifted finger keeps the power where the finger is; the contact click waits until a shot is accepted; a refused shot says why. The break has its own calm zone. A stroke inside the drawn groove counts as straight, and the result line names the drift whenever it changed what happened. The bridge finger works in either order and its mark sits beside the groove; a long bridge gets a higher calm top. The opening holds its headline moments, with their equations, and the skip layer no longer hides under the buttons. The first break ends with one short card pointing at the lessons. Later launches play the opening behind the dimmed menu, and the menu names your next step.
  - Touch and pointer. One arbiter decides what each touch is (aim, stroke, bridge, zoom or moving a ball) and restores the aim and power if a pinch or double tap follows. A pinch during the replay zooms without skipping it. Mac and Pencil hover only preview; a click sets the aim. The Mac gets Zoom menu items and arrow-key panning. Free play's "place the balls" rack lets you move every ball.
  - Lessons. Every lesson is re-authored on lines a standing player reaches. Soft and medium speeds get most of the pull. Lessons not about power hold the power. The tip snaps into a band. Pencil tilt only changes the angle past a writing grip and never under a lock.
  - Matches. A stroke with no call plays the suggested call or is refused before it starts. Breaks in a match play at normal speed with "Watch it in the Lens" offered. Routine rulings settle into the turn banner. The computer thinks while the card is up, its turn locks your controls, and its stroke is staged. Easy shoots its best pot without safeties. The Continue row names the game, a new match asks before replacing a saved one, End match exists, and records count games against the computer by level. The Mac Game menu mirrors the Play list. Bar billiards' end, banner and rules page agree. Each of the three other tables plays with its own ball set and words.
  - Physics and the Lens. The rail keeps more of a ball's spin (a coupled rail model), miscues follow the stroke instead of a dice roll, the jam that stalled an ordinary break is fixed at its cause, and tournament and dive-bar cloth are re-tuned apart from standard. Every trick shot, lesson and challenge is re-authored on the final physics from one shared library that the app and the content check both read, and every escape's aim window is at least one aim step wide. To get there Kick-Bank Cross-Side is re-laid, and the hero kick in No Way to Make It, a sliver no player could find on the new physics, is gone (its kick safety stays). The Lens draws a ball in the air at its height with a landing ring, names the bend of a curve, the throw and the line of centres, gives a skip over a hole and a settled jam their own marks, and shows rails as what a ball keeps.
  - Equipment and look. The other developer's cues and the swan-neck rest are in the game; it picks the jump, massé, break or house cue for the shot and names the pick on the stance card. Power stays swing speed, so a heavier cue sends the ball faster. A raised cue really clears the ball under it and the strike uses that angle. The better corner pocket and a matching side pocket replace the built ones. The intro opens under the lamp. Ball pictures switch per ball, the cloth relief can show, and the far wall is lit.
  - Sound, access and release. A made-it sound for a passed lesson, a made trick shot and a medal. A controller can play a whole match. French and Russian use one informal register. VoiceOver speaks lessons, tables and the side-spin aim from one queue. A layered icon for iPhone, iPad and Mac; one push uploads both the iPhone and Mac apps; the upload gate also runs the app tests and the translation check. The store listing is rewritten in every language. The privacy and support pages are live on the studio site.
- Checked: one iPhone build and one Mac build of the merged source pass; all package tests pass; the app tests pass; the content check passes every authored shot. Not checked on a device: feel, sound, the new look, cues and pockets, VoiceOver, a controller, iPad and Mac windows.

## [0.6.6] - 21-November-2026

Author: Claude Opus 5.5 High (coordinator), with builders at Claude Opus 5.5 High; the cues, the carom trick shot and the higher shot speeds by GPT 6.2 Astra High and GPT 6.2 Sol.

- What: Real games of pool, real physics, and a way in for new players. Play eight-ball or nine-ball with a friend or against the computer (easy, medium or hard), and bumper pool, five-pin billiards and bar billiards now keep score. Six short lessons teach stop, follow, draw, cut, curve and jump. Power now means how hard you swing, and a wobbly or over-hard stroke drifts. The physics is tuned against real-table behaviour: rails, off-centre hits, side spin, miscues and pockets that refuse fast balls. The table has a room around it, new sound, and can be played with VoiceOver, a controller or one finger. iPad and Mac get their own layout.
- Why: The award-gaps review of 21 November found a game that was wide and thin: no game of pool to play, unproven physics, no way in for a newcomer, a silent table for blind players, a stretched phone layout on big screens, thin sound and no tests before an upload. The plans in plans/21-Nov-2026-*.md, split between two developers, were coordinated into this one build.
- How, in parts:
  - Physics. A model-generation switch put every physics change behind one setting. The new generation has rails whose nose meets the ball above its centre (livelier at walking pace than at break speed, pushing the ball into the cloth), a cue strike that launches off-centre hits slower, pushes the cue ball off line with side spin and miscues past the tip's grip, and pockets a fast ball can skip across. A jam guard brings wedged, chattering balls to rest, so a shot can no longer freeze the app, and shots are solved off the main thread. Eleven real-table checks (lag, stop shot, draw, the thirty-degree rule, throw, rail energy and angle, table lengths, spin-down, side-spin push, jump) and a sweep of nearly twenty thousand combinations chose the tuned numbers, which are now the default; the old physics stays reachable with the -oldPhysics launch flag. Every trick shot, lesson, Behind the 8-Ball escape and the opening break was re-checked on it and re-authored where needed; all 44 pass. The spec's missing physics tests are written.
  - Games. A shared reading of a recorded shot feeds pure rules for eight-ball, nine-ball, bumper pool, five-pin and bar billiards. Matches save after every ruling and continue after a quit. Free play has ball in hand, Move cue ball, undo, the raised cue, three racks and a table-cleared card. The computer opponent tests real shots on the solver, plays safe when nothing is good enough, and can explain "Why that shot". A small record of games played and won sits on the menu.
  - First minute. A first launch plays the opening, hands over the cue and lets the player break before the menu appears. The menu is reordered with a line under each entry; power reads in plain words; trick shots are easiest first; the Physics Lens explains itself once; How to play has rules pages.
  - Lessons and retries. Six lessons, each watched, then tried with controls locked, then one control open with a target band, then all open, then a pass shot. A retry now restores every input, compares honestly, and can jump to the moment of contact.
  - Stroke. The pull-back on the cue ball is the stroke: its straightness sets the drift, a second finger can be the bridge hand, practice strokes steady it, and the Pencil's tilt sets the cue angle on iPad. Keyboard, controller and VoiceOver get a fixed drift set by speed. A Straight stroke drill is in the Play list. Cue profiles start with the house cue; new cues plug in there.
  - Reach, without a body. The game works out where the player must stand for every shot (normal, a stretch with one foot off the floor, behind the back, sitting on the rail, or the rest when the cue ball is out of reach, walking round to the easier side), and a ball under the cue means raising it. Each step lowers the calm zone and makes the stroke wander more; authored shots stay makeable. A chalk ring on the cloth marks where the bridge rests, and a small card with a drawn figure says the stance in one line ("Stretch: one foot off the floor", "Cue raised over the 5"); it is the one card a future automatic cue choice will use. Drawn hands were tried and dropped.
  - Review fixes from the other developer: changing the cloth during a match now takes effect from the next shot, so the shot being ruled is always scored; the aim preview and the replay cue follow the ball actually struck (five-pin and bumper pool); lessons always play on the standard cloth they were authored on.
  - Look and sound. A dim pool room with a lit lamp, moulded pockets, cloth that holds up close, contact shadows, a badge naming the target ball, pinch to zoom. Sound is rebuilt in code: richer hits at four strengths, placement left and right, rolling and sliding voices, pocket knocks, match moments; the Moon uses the ordinary sounds.
  - Access. Every ball and pocket is a VoiceOver element that says where it is; the aim is spoken as a target; each shot is narrated; trails are dashed or solid when colour is not enough; controller support; tap to aim.
  - iPad and Mac. The folding phone's notebook layout now serves any big window, with Mac menus, a Settings window, pointer and Pencil hover aiming.
  - Release safety. The upload script runs the package tests and the authored-content check before it builds; the app has its own unit tests (96); a privacy manifest and the games category are set; a translation check passes for all 1,234 strings in twelve languages; README and roadmap describe the game as it is.
- Checked: one iPhone build and one Mac build of the combined source pass; 210 package tests and 96 app tests pass (one rail test, the exact order of draw, stun and roll rebound distances, is marked as a known gap with its measurements); the content check passes all 44 authored shots on the default physics. Not checked on a device: feel, sound, the look of the room, pockets, cloth and balls, the Lens callouts, VoiceOver walk-through, controller hardware, iPad and Mac windows; the Mac store pictures and device measurements are still to do.

Also in 0.6.6, from earlier the same day:

- Trick Shots includes Draw-Massé Carom. Strike the 4, then bring the cue ball back around to touch the 9. The lesson uses an original layout, and the solver passes it with elevation, draw and side spin. — GPT 6.2 Sol

- Players can now hit an ordinary shot at up to 13 m/s and a rack break at up to 16 m/s. Try the same layout at two powers to see how the cue ball finishes. The puzzle judge uses the full selectable speed range. — GPT 6.2 Astra High

Author: Claude Sonnet 5.5 Medium

- What: The opening music is now one of three takes chosen at random each launch: the Pool Table Take, or one of two new thirty-second jazz-funk clips (electric piano, and wah guitar with organ), each opening on a pool break with ball clacks through it.
- Why: The Boss did not like the old opening track and approved these two new ones as alternatives.
- How: The clips are Google Lyria clips made 21-November-2026 and stored beside the original in App/Audio; TitleMusic picks one per launch. All other rules are unchanged: once per launch, Sound setting honoured, faded out when play starts.
- Checked: the iPhone build passes and all three tracks are inside the built app; not yet listened to in the app.

## [0.6.5] - 21-November-2026

Tables (build 30), Claude Sonnet 5.5 Medium: choosing bumper pool, five-pin or bar billiards now really changes the game. The cause was that a table change was stored but not shown while a trick shot or Behind the 8-Ball situation was up (those are always on the pool table), so it looked like nothing happened. Tables are now their own button on the main menu ("Tables", a list with the pool table, bumper pool, five-pin billiards and bar billiards); choosing one ends any trick shot, changes the table and puts its start layout on screen. The Surface button now holds only surfaces. On the open Duo the list is a page of the side panel. The Moon is a plain grey bed, with no craters or pebbles. This also fixes the build, which the earlier polish change broke (a missing return in the bottom stack).

Polish (build 29), Claude Sonnet 5.5 Medium: the Duo commentary shows each explanation in full with soft fades at the edges instead of cutting it off; the numbers tiles keep their labels on whole words (German and Russian shortened); the lower cards of the closed Duo have more room; and on right-to-left languages the status badges stay clear of the table.

Author: Claude Sonnet 5.5 Medium

- What: The open iPhone Duo has its own layout now. The table fills one whole half with nothing over it, and the other half is a full-height notebook: the shot's explanation runs live as a list of every explained moment (the one on the table lit, a thin line from it to the ball, tap any row to jump the replay there), under the cards for what you are playing, with the numbers of the shot (cue speed, ball hits, rail hits, pocketed), the surface and its four constants, and the controls. Trick shots show how forgiving each shot is (how far aim, power and tip can stray) and, once you have seen the answer, the idea and its equation; Behind the 8-Ball shows your balls and, after a shot, the lesson and the trick shots that teach it. The main menu, the trick-shot and 8-ball lists, How to play, Options and the fine controls are pages of that panel instead of sheets, so nothing ever covers the table. Before any shot has been played the notebook still has something to read: the surface and the table the shot will be played on, what each does to the balls, and its four constants. Propped open like a laptop, the table goes on top and the notebook splits in two columns beneath it. Everything else (iPhone, iPad, Mac, the closed Duo) looks as before, apart from card buttons that no longer fit on one row now wrapping onto two rows instead of one each.
- Why: The Boss, looking at the first Duo layout, wanted the whole right side used for rich text and full information, no menu or sheet covering the table, and a layout special to the Duo.
- How: New files DuoPanel (the panel, its pages and top bar), DuoStory (the live commentary, built from the same captions the Physics Lens uses, with a probe so the list redraws only when the lit caption changes), DuoInfo (the numbers and the mode details); ShowpieceView lays the screen out as the table panel plus DuoPanel on a hinge, and tells the sheet-hosting views, through a new environment value, to stay out of sheets. TitleScreen takes optional How to play and Options hooks, ShotPanel opens its fine controls inside the panel, PlaybackControls has a compact size, and a new WrappingRow wraps the trick-shot and 8-ball card buttons. Nine new strings in all eleven other languages.
- Checked: on the Duo simulator open, upright (propped like a laptop) and closed: free play with the Lens, a trick shot at each stage, an 8-ball situation before and after a shot, the menu, the trick-shot list, a shot picked from it, and Arabic (mirrored, table on the right), German and Russian; the iPhone, iPad-width and Mac builds pass.

## [0.6.4] - 21-November-2026

Author: Claude Opus 5.5 Medium

- What: On the iPhone Duo opened up, the screen now splits at the fold: the table fills the whole left half and everything you read or tap (the menu, the aiming card, the trick-shot and 8-Ball cards, the captions and the Physics Lens, Ride and Your shot buttons) sits on the right half, with nothing on the hinge. Propped open like a laptop, the table goes on the upright half and the rest on the flat half. Closed, the phone plays as before. The main menu's one-line description is never cut off with "…" any more, and How to play and Options never shrink to "How to p…".
- Why: Testing on the Duo simulator showed the open phone using the ordinary sideways layout, with the table and the menu card running across the fold and a narrow empty column beside them. The Boss asked for the table on one whole side and all the text on the other.
- How: ScreenLayout.fold reads the hinge the system reports as a division region (iOS 27.1 and later), including when the phone lies flat and the system marks it inactive. ShowpieceView lays every layout out in one switchable stack, so the 3D table keeps its built scene while the phone turns, folds and unfolds; on a fold it sizes the table to the panel before the hinge, leaves the hinge empty and gives the other panel to the column, with the controls and the main menu there; while that menu is up the table panel takes no touches, so nothing can be aimed behind it. The menu card is centred by its scroll view instead of being forced to the screen's height, which had squeezed the description to one line, and its two small buttons drop their icons, then stack, rather than truncate.
- Checked: on the Duo simulator closed, half open and flat open, at the menu and while aiming, including folding and unfolding with the game running, turned upright (table on the top half, menu below), dragging on the table behind an open menu (nothing moves) and opening a trick shot from the list; on an ordinary iPhone running iOS 26.5, upright and sideways look as before; the iPhone and Mac builds pass.

## [0.6.3] - 21-November-2026

Author: Claude Opus 5.5 Medium

- What: Behind the 8-Ball no longer freezes after a shot. When the balls stop, the card says "Scoring…" while the judge works, and the scorecard follows; the table and buttons stay live meanwhile. A verdict that arrives after the player has already moved on (Try again, Next, another situation, leaving the mode) is dropped instead of covering what came next. Scoring is also much quicker on point-blank's steep jump, which took about five seconds even in a Release build.
- Why: Recording the App Store video showed the screen frozen for several seconds before each scorecard: the judge re-solves the shot many times on the main thread.
- How: EightBallMode starts the judgement on a background task in a new Scoring phase, counts the try at once, and applies the verdict only if it is still the latest judgement for the same situation and the card is still waiting for it. The judge was already a pure function with lock-guarded caches. Its window sweep now solves with an event budget (a new PoolSolver.simulate(_:eventBudget:) in the package; the normal solve is unchanged): in a narrow band of speeds point-blank's jump wedges the cue ball against a ball and the solver ground through its full event guard, so such a solve now counts as a miss after a small budget. It was never a make, so no score changes. The escape check prints each judgement's time.
- Checked: the escape check passes every line with every escape scoring exactly as before; the slowest Release judgement is now under a fifth of a second (was about five seconds); package tests (with a new event-budget test) and the iPhone and Mac builds pass; in the simulator the massé escape played as a try shows "Scoring…" and then its scorecard with no freeze.

## [0.6.2] - 21-November-2026

Author: Claude Opus 5.5 High

- What: New App Store screenshots and a gameplay video, in all twelve languages, plus a refreshed store listing. Ten framed screenshots per language for 6.9-inch iPhone and 13-inch iPad (Behind the 8-Ball's jump, the call, the gold-medal scorecard, the real-table card, the Physics Lens, the bridge shot, the surfaces, the new tables and both lists), and a 29-second gameplay video per language with the title music, as an App Store preview and a larger copy for sharing. In the game, six trick-shot strings that were never translated ("Watch it", "Watch again", "Made it!", "Missed", "Hide the maths" and a VoiceOver hint) are now in every language, a piece of English slang left in six translations of a Behind the 8-Ball story is gone, and a Spanish typo in eight trick-shot strings is fixed.
- Why: The Boss asked for new marketing material showing the best of the game, localized, and a good video of the most impressive gameplay.
- How: scripts/store-shots.sh and store-shot.sh open the app straight into each moment with its own launch flags (new test-only flags: -pauseAt, -trickAim, -eightAim, -eightWatch, -eightRide, -eightRealTable, -rackShoot; -trickList and -eightList now open over a shot's table when given with -trick or -eight), with stored settings pinned on the launch line so no scene leaks into the next. store/screenshots/compose.swift frames the shots with translated headlines at App Store sizes. scripts/store-video.sh records clips and store-video-cut.sh cuts them. Raw and finished files live on the Team 4TB drive; store/screenshots/README.md explains it all. Nothing is uploaded.
- Checked: one reviewer per language looked at every iPhone frame, every iPad frame and every video beat; the fixes they called for (untranslated buttons, headline wording, beats starting inside a fade) are in. The listing checker passes for all twelve languages. No Mac set yet: capturing it means opening game windows over the Mac's desktop.

## [0.6.1] - 21-November-2026

Author: Claude Opus 5.5 High

- What: Behind the 8-Ball, a new mode under Trick shots. Twelve real eight-ball spots where you are hooked, each on a full table: call your ball and pocket (tap them on the table or on the card) or call Safety, then get out with a kick, bank, jump, massé, swerve, combination or a shot off the bridge. The scorecard gives 5 for making it as called, up to 5 for difficulty and up to 5 for style, with bronze, silver and gold medals and a running total. After each shot "On a real table" gives the aim in diamonds, the cue angle, the speed, the tip and the common miss in plain words beside the solver's numbers, plus the cloth's friction and cushion numbers when it is not standard cloth. Watching a way out is there as a hint and caps style at 2. Every string is in all eleven languages.
- Why: The Boss wanted real game situations that show off the trick shots, so a player feels they could step up to a table and make them, with the numbers kept as part of the appeal.
- How: App/EightBall holds the types, the twelve situations (each escape found and checked with the physics solver, in BreakProbe's eightball command), the judge (fouls, made as called, difficulty from how wide the window of working strokes is, named style points) and the screens. A jump or massé stroke is treated as a short punch, so the judge does not call the authored jumps double hits. The -eightJudgeCheck launch flag runs the judge's own checks and judges every authored escape; -eightPlay plays one escape as a scored try.
- Checked: in the app every authored escape is made as called with no foul and all the judge's checks pass; in the simulator the list, calling by tap, the hint, a foul, a made kick (silver), a made massé on tournament cloth (gold) and both real-table cards work; package tests and the iPhone and Mac builds pass.

## [0.6.0] - 21-November-2026

Author: Claude Opus 5.5 High

- What: Three new tables in the Surface menu, under Tables: bumper pool (a small table with rubber posts and a cup at each end), five-pin billiards (no pockets, five small pins in the middle that fall when hit) and bar billiards (holes in the bed and pegs that must not fall). Each has its real size, ball size and layout, an opening shot, and props modelled in Blender. Also the Behind the 8-Ball design is in docs.
- Why: The Boss asked for these games as new tables, built in parallel and shipped as one bundle at version 0.6.
- How: The solver gained fixed round posts, pins that are knocked down once (with an unequal-mass impulse and a "pin down" event), holes anywhere in the bed, and a no-pockets table; pool-table recordings are unchanged. TableKind picks the table; each table fills its own file in App/Tables; the scene rebuilds the table when it changes, draws bed holes and topples pins as a pure function of the clock; the Lens has captions for post rebounds and falling pins. Trick shots stay on the pool table.
- Checked: package tests pass; iPhone and Mac builds pass; in the simulator all three tables draw, the five-pin opening knocks over three pins, the bumper-pool shot banks off the posts and the bar-billiards shot drops into a 50 hole.

## [0.5.13] - 21-November-2026

Author: Claude Opus 5.5 High

- What: The Surface menu now works in trick shots: the chosen surface is the one the shot is played on.
- Why: The Boss could not switch surfaces in his build. Trick shots silently stayed on cloth while the menu showed the new choice, so it looked broken.
- How: ShowpieceModel.physicsSurface is always the chosen surface, and setSurface re-solves the shot on screen in trick-shot mode too. A trick's answer was authored on cloth, so on other surfaces it may miss, and the Physics Lens explains why.
- Checked: in the simulator, Stop Dead switched to ice and to dive-bar felt and played on them, with the friction and cushion numbers in the caption; free play switching still works.

## [0.5.12] - 21-November-2026

Author: Claude Opus 5.5 High

- What: Two real pool cloths join the Surface menu: Tournament cloth (new worsted cloth in tournament blue, slick and fast, with lively cushions) and Dive-bar felt (old napped felt, faded with a bald break lane and faint chalk, grabby and slow, with dead cushions).
- Why: The Boss wanted regulation cloth compared with worn bar felt, with the real friction numbers, as groundwork for the Behind the Eight Ball mode.
- How: Each is a set of PoolParameters at the ends of the measured ranges (sliding friction 0.15 and 0.3, rolling resistance 0.005 and 0.015, spin deceleration 5 and 14, cushion restitution 0.9 and 0.65, bar cushion friction 0.22); their pictures are drawn in code; their cushions wear the same cloth as the bed; the strike caption also says how much speed their rails give back. The felt is worn but not damaged: no burns or stains that would look like bumps.
- Checked: both surfaces seen in the simulator; iPhone and Mac builds pass; the new strings are translated in all eleven languages.

## [0.5.11] - 21-November-2026

Author: Claude Opus 5.5 High

- What: The approved opening music, Pool Table Take, plays under the main menu, and the 3D cue and bridge now actually appear while aiming (in 0.5.10 they never showed).
- Why: The other session delivered the music for this build; and testing 0.5.10 in the simulator showed the cue and bridge were loaded but never placed, because the scene was not told when the shot panel was open.
- How: TitleMusic plays an unchanged copy of docs/audio/pool-table-take.mp3 once per launch while the menu is up, only with Sound on, never looping, and fades it when the menu closes or Sound is switched off. The shot panel's open state now reaches the scene (SceneBridge.showCue) so CueRig gets the aim. The cue keeps a slight rise so it clears the rail; the bridge head is satin chrome so it no longer reads as black; the Bridge label moved clear of the head.
- Checked: in the simulator, the Long Bridge Draw shows the cue resting in the bridge notch, Jump the Blocker shows the raised cue and its follow-through, the break shows the cue behind the cue ball, and the music starts on the menu and fades when Free play starts. The iPhone and Mac builds pass, with the music and both models in each app.

## [0.5.10] - 21-November-2026

Author: Claude Opus 5.5 High

- What: The cue and the mechanical bridge are real 3D objects on the table: a pro cue (blue tip, ivory ferrule, maple shaft, steel joint, ebony forearm, linen wrap) that pulls back with the power, tilts up for the massé and the jump, and follows through when the shot is played; and a chrome bridge whose notch carries the cue on the Long Bridge Draw.
- Why: The Boss asked for the cue and bridge in 3D, so the jump and massé show the raised cue and the bridge shot shows the rest it needs.
- How: Both are modelled in Blender by scripts in Tools/blender (make_cue.py, make_bridge.py) that export geometry-only USDZ files to App/Models and check them on read-back; CueRig.swift loads them, paints them with materials in the table's style and places them from the aim (power, tip offsets, elevation, bridge) and, for the first half second of a replay, from the cue ball's recorded start. The flat 2D stick and bridge in the aim layer are gone; the "Bridge" label stays.
- Checked: the iPhone and Mac builds pass; both models are in the app bundle.

## [0.5.9] - 21-November-2026

Author: Claude Opus 5.5 High

- What: The app has its new icon: the cue ball driving into the red ball, the struck balls' arrows, and the momentum equation p = m·v on the blueprint cloth.
- Why: The Boss approved this artwork (added to the repo by the other assistant) and asked for it to be the icon.
- How: The approved 1024-pixel artwork replaces the old icon picture in the app icon set; it has no transparency, as the App Store requires.
- Checked: the iPhone build passes.

## [0.5.8] - 21-November-2026

Author: Claude Opus 5.5 High

- What: Two new surfaces, Moon and Cork, and the surfaces now explain themselves. The Moon keeps the cloth's friction but has one sixth of Earth's gravity, so everything skids and rolls about six times farther and jumps fly high. Cork is soft and grippy. Off cloth, the opening explanation names the surface, gives its sliding friction and rolling resistance next to cloth's, and says how many times farther a ball skids and rolls because of them; the skid-to-roll explanation gives the surface's friction, the gravity and how long that skid really took. Each surface in the picker has a one-line description under its name. Ice and glass no longer show a blown-out white disc from the lamp: ice is pale blue-grey with a soft sheen, glass a soft polished reflection.
- Why: The Boss asked for a Moon surface with low gravity and a cork board, asked that the effect of each surface's friction be really explained when it is shown, and found the light on the ice reflected very weirdly.
- How: Every number in the new sentences is read from the surface's own solver settings and the recorded shot (a skid's time is the length of the ball's recorded sliding stretch). Friction pushes back with the friction number times the ball's weight, so skid and roll distances scale with one over friction times gravity, which is how the "times as far" figures are worked out. The glare came from a near-mirror finish reflecting the one small, very bright lamp; a little roughness and a softer coat spread it. New text is translated into all eleven languages.
- Checked: the iPhone and Mac builds pass; ice, glass, cork and moon were looked at in the iPhone 17 Pro Max simulator, and the Moon explanation read on screen. Not checked: how long a full Moon break takes to watch (roughly six times a cloth break).

## [0.5.7] - 21-November-2026

Author: Claude Opus 5.5 High

- What: Play on different surfaces. A new round glass button at the top right picks the playing surface: Cloth, Ice, Glass, Sand, Carpet or Rubber. The shot on screen replays on the new surface right away. On ice the break skids everywhere and keeps rolling; on sand the balls plough to a stop near the rack; rubber grabs, so a skid turns to a roll almost at once. The Physics Lens now shows spin: an amber band round a ball that is skidding (spin that does not match rolling, such as draw or follow), and a blue ring on the cloth for side spin, both fading with how much there is.
- Why: The Boss asked to see the physics on ice, glass and other crazy surfaces, and asked about ball rotation and spin.
- How: Each surface sets the solver's own friction, rolling, spin-decay and bounce numbers; cushions, ball contact and gravity stay the same. Each bed is drawn in code and made only when it is picked; only the bed changes, because the cushion is the rail rubber. Trick shots always play on cloth, since they were worked out on cloth. The spin markers read the recorded spin at the playback time, so scrubbing shows the same thing either way. New words: Surface and the six surface names, translated into all eleven languages.
- Checked: the iPhone and Mac builds pass; the break was watched on ice and one frame on each other surface in the iPhone 17 Pro Max simulator, and the spin band seen on the struck ball over the Lens. Not checked: how long the longest ice shot runs; the caption wording still says "cloth" on other surfaces.

## [0.5.6] - 21-November-2026

Author: Claude Opus 5.5 High

- What: Ride is now a chase view of the cue ball. The camera sits behind and above the cue ball for the whole shot instead of hugging it at rail height and then jumping to the ball it hits. After the first hit it lifts up and back, so on the break you see the whole rack open, and on a pot you watch the ball run into the pocket. The explanation card under the table is now plain Apple glass that is only as big as its words, and it is gone when there is nothing to say. Replay moved into the scrub bar, so the Physics Lens, Ride and Your shot buttons share one row.
- Why: The Boss found the ride view weird: the cue ball filled half the screen, the rack was a wall of giant balls, and it switched to riding the yellow ball. He wants to be the cue ball, in a chase view. He also found the explanation box covering the table with a lot of empty glass, and Your shot sitting alone on its own row.
- How: The ride camera's height, distance and look point were changed, the hand-over to the struck ball was removed, the cue ball's heading only turns after the hit when the cue ball really travels on, and the lift is a smooth blend timed from the hit, so scrubbing still gives the same view for the same moment. The strip still keeps its room so the table does not jump, but the glass now hugs the text and sits on the controls. No new text to translate (the Ride button's old hint was dropped because it described the hand-over).
- Checked: the iPhone and Mac builds pass; the straight pot and the full break were watched with Ride on in the iPhone 17 Pro Max simulator.

## [0.5.5] - 20-November-2026

Author: Claude Opus 5.5 High

- What: The break replay now stops at each important moment of the break, starting with the cue ball hitting the rack and the energy running through it, and holds there long enough to read before moving on. It speeds through the quiet stretches. A Continue button skips ahead. On a phone held upright the explanation sits in a fixed strip below the table instead of over it. On the table, a short label by the ball names what is happening. The Lens is now named the Physics Lens on its button and its colour key.
- Why: The Boss found the opening rushed past the interesting physics, and the explanation card covered the top of the table. He also found the Lens unclear.
- How: Every caption is now kept (before, all but one per quarter second were dropped, which threw away most of the rack). A new pace plan picks the moments worth stopping on from the shot's own events and sets a reading pause for each. The pause is a real-time hold, not a slowed clock. Guided pacing runs on the slow replay and whenever the Lens is up with the speed left on Auto; picking a speed or riding the shot turns it off. The strip keeps one height from caption to caption, so the table does not jump. No new text to translate: the labels reuse caption titles, and the button reuses "Continue" and "Physics Lens".
- Checked: the iPhone build, the Mac build and the physics package tests pass. Not checked: anything on a device (the Boss tests it himself).

## [0.5.4] - 20-November-2026

Author: Claude Opus 5.5 High

- What: All ten trick shots are playable. New: The Called Break (break a short rack and call the 3 into the top-right corner), Throw It In (two touching balls lined up to miss; side spin drags the 8 in anyway), The Massé (a raised cue bends the cue ball round the 4 onto the 9) and Jump the Blocker (a raised cue hops the cue ball over the 6 to sink the 11). The massé and the jump raise the cue for you on Watch it and on Your turn. The trick-shot text from the last pass is now translated into the eleven languages.
- Why: The Boss asked for ten trick shots including a trick break, the jump and where you strike the ball.
- Localization finish (Claude Sonnet 5.5, with Claude Haiku 5.5 High earlier): the last untranslated screen text is now in the String Catalog in all eleven languages (the menu entries, the trick-shot list and card buttons, the Ride camera labels, the Bridge label, the Vibration switch, the how-to trick-shot step and the Lens colour description). Every language now speaks to the player informally (tu, du, ты, tú and so on), including the Russian store listing line.
- How: Each answer was found with the physics solver and kept only if it still works within a measured window of aim, power and spin; the throw, massé and jump were also kept only if they fail without the thing they teach (no side spin or no ball friction; a level cue). The search tool now uses at most three threads (it once took every core of the shared Mac). Trick settings carry the cue elevation as the solver's sine, and the table takes it from the shot.
- Checked: the iPhone build succeeds. Not checked: anything on a device or simulator (the Boss tests it himself), the Mac build and package tests this round, translations for the four new shots' text (wrapped, awaiting the next translation pass).
- Also (Claude Opus 5.5 Low): Breakdown now ships itself to TestFlight. Every push to main that changes the app is built on the Mac Mini's own build runner and uploaded; older builds are retired so testers only see the newest, the new one joins the public link's group with its "What to Test" note taken from the newest changelog entry, and Apple's beta review is requested. Pushes that only touch notes or docs do not build. The repo is public, so the build runs only on pushes to main, and outside pull requests need approval before any workflow runs. Files: scripts/testflight.py and .github/workflows/testflight.yml.

## [0.5.3] - 20-November-2026

Author: Claude Haiku 5.5 High

- What: Breakdown is localized. Every line the player reads (menus, buttons, tips, the how-to steps, options, the shot panel, playback, the Mac menus and tooltips, the shot captions and the retry comparison) now has a translation into the same eleven languages the dog game ships in: Spanish, French, German, Italian, Portuguese, Brazilian Portuguese, Japanese, Korean, Simplified Chinese, Russian and Arabic. English stays the source.
- Why: The Boss wants the next build to ship in the same languages as the dog game, and wants all new player text written so it can be translated from the start.
- How: All translations live in one Apple String Catalog in the App folder. Text built in ordinary code (captions, the retry comparison, stage titles, the how-to steps, the tip words) is wrapped in the catalog's own lookup so whole sentences reach translators and can be reordered. Numbers are placeholders and are formatted with the player's own decimal style. Translation was done by six subagents, two languages each, and each translation must keep the same placeholders as its English line. The project lists the eleven languages as known regions. The rule for future work is written into the coding standards as section 13. Build number moves to 8 for the next TestFlight upload.
- Checked: Not compiled or tested in this session, by the Boss's instruction; the TestFlight session builds and checks the Mac and iPhone targets and the physics package tests.
- Not checked: Arabic needs a right-to-left check on the phone; the drawn labels in the Lens colour key and the table text are drawn in code and may need a look in each language.

- Also in 0.5.3 (Claude Opus 5.5 High, trick-shot pass):
  - Trick shots are now what the game is for. Trick shots is the first choice on the menu and opens a list: Stop Dead, The Long Bridge Draw (played off the mechanical bridge), Follow-Through Train, Two-Rail Kick, Cross-Side Bank and Combination Chain are playable; The Massé and Jump the Blocker show as coming next. Each shot has Watch it (the answer, replayed) and Your turn (the same table, your own aim and spin); a miss gets one line on what to change, a make gets a glow and a tick that stays. Every answer was found with the physics solver and still works within a small window of aim, power and spin, so it can be learned, not lucked.
  - Ride the shot: a Ride camera sits low behind the cue ball, follows it into the first ball it hits, then rides the struck ball toward the pocket before rising to the full table, easing into slow motion around the contact. Watch it uses it; a Ride toggle sits in the playback controls (Command-E on the Mac). Scrubbing gives the same camera for the same moment. Under Reduce Motion it cuts instead of flying.
  - The table fills the screen: no reserved explanation box (the card floats over the top edge only while there is something to say), the colour key is a small chip beside the back button, the warm table is framed lower and closer, and the rails may tuck under the glass controls.
  - Raised-cue physics: a strike can come from a raised cue, so the cue ball can curve (massé) or leave the cloth, fly, bounce and land (jump), clearing a ball in its way; a ball that flies off the table is out. Level shots are exactly as before.
  - Not yet: The Called Break and Throw It In are not authored, and the massé and jump trick shots are waiting on their settings; they come in the next build.
  - Localized (Claude Haiku 5.5 High): the trick-shot text (shot titles, hooks, goals, the ideas and maths, the praise, the miss advice, the list and card lines) is wrapped for translation and translated into the same eleven languages as the rest of the game.

## [0.5.2] - 20-November-2026

Author: Claude Opus 5.5 High

- What: Real pocket edges. Every pocket now has a mouth between two rounded knuckles where the cushion ends, and two angled jaw faces leading back into the hole. A ball that clips a knuckle or a jaw bounces off it instead of being swallowed, so near misses rattle and spit out the way they do on a real table, and only balls that really get into the throat drop. The table you see is built from exactly the same numbers: the cushions stop at the knuckles, their ends are cut along the jaw lines, and the holes are sized to the drop circles. When a ball is turned away by the pocket, the explanation says "Off the jaw" or "Clipped the point" instead of calling it a cushion.
- Why: The Boss asked for the pocket edges next. Before this a pocket was only a circle that swallowed anything touching it, so players could not trust what the Lens taught them about a near miss.
- How: Pocket model version two in the physics package: corner mouths a little under five inches between knuckles with jaws cut at 142 degrees to the cushion, side mouths a little over five inches with jaws at 104 degrees (regulation nine-foot practice), drop circles centred on the cushion lines. Jaw faces are straight contact segments and knuckles are rounded points, both exact events like every other contact and both using the existing cushion impact. Cushion events now say whether they hit the rail, a jaw or a knuckle. The table description carries the jaws, so the drawn table and the Lens read the solver's own geometry; the old hard-coded pocket sizes are gone.
- Checked: physics tests all pass, including new ones: slow straight balls drop in all six pockets; a ball that clips a corner knuckle hits the knuckle first and stays out; firm off-centre shots rattle between the jaws; a seeded sweep of about three thousand random shots ends with no impossible state (nothing inside rubber, nothing off the table unless dropped, no cushion contact adding energy) and repeats exactly. The opening break still drops balls. iPhone simulator and Mac builds succeed; close-ups of a corner and a side pocket on an iPhone 17 Pro simulator show the jaws leading into the hole.
- Not checked: a real device; the side pocket looks a little lopsided from the low camera angle; how often real players now see rattles in normal play.

## [0.5.1] - 20-November-2026

Author: Claude Opus 5.5 High

- What: A real main menu, options, a way back, a table with room to breathe, and Try again and compare.
  - Main menu: the game opens on Play, Watch the break, How to play and Options, over the dimmed table. A back button at the top left of the table opens it again at any time (Escape on a Mac or keyboard); the table freezes behind it and Continue picks up exactly where you were, or New game racks again. Play goes straight to a fresh rack with the aiming controls open, so your own break is one tap away; Watch the break plays the showpiece opening with the slow-motion Physics Lens.
  - Options: Sound, Vibration, Shot explanations, Show the maths, Aim guide (turn off the ghost ball and follow-on lines to judge the angle yourself), show the aiming tips again, and the version.
  - Less text over the table: the wordmark and the "Table" status label are gone from play (the status only shows while the opening tells its story); the explanation slot under the header takes no room unless the Lens is up with explanations on, so the warm table gets the whole screen; the explanation card leads with words and keeps the equation behind Show the maths; play and pause sit in the scrub row and speed is a small menu there instead of four segments; while aiming the scrub row steps aside for the shot panel, so the controls are two rows instead of four; the Lens colour key is just Sliding and Rolling (its third phrase ran out of the box).
  - Try again and compare: once a shot of yours (or your own break) has played out, Try again puts every ball back where it started with the same aim, power and spin. Your last try stays on the table as a faint dashed path for the cue ball and the first ball it hit, with a "Last try" ring where the cue ball stopped, while you line up, while the retry plays and in the Lens. When the retry finishes a short card says what you changed and what happened differently. Command-T on the Mac.
- Why: The Boss played the TestFlight build: no proper menu, no options, no way back, and the table crowded by text. Try again is the moment the game is built around: rewind your own miss, change the spin, see why. Version steps by patch (the earlier 0.6.0 label was wrong).
- How: New files GameSettings (options and the Options sheet), ShotAttempt (one attempt, the plain-words comparison, the ghost paths sampled once so they never depend on the playback clock), GhostOverlay (the faint paths and the comparison card). TitleScreen is now the main menu plus a How to play sheet. The model's one-way title hold became an open-and-close menu that freezes the table. Sound and haptics read their options when they play. Launch flag -retryDemo runs a shot, an identical retry and a retry with the spin changed, and logs both comparisons.
- Checked: iPhone simulator and Mac builds succeed, the physics tests pass. On an iPhone 17 Pro simulator: the menu, Play to a fresh rack with the controls on one row, the Lens with the shorter card and two rows of controls, back to the menu and Continue, the Options sheet. A retry with identical settings gave an identical recording, and the comparison said so; with the spin changed it described the change.
- Not checked: a real device, iPad and the Mac window by eye, the largest text size, VoiceOver on the new menu and card, landscape.

## [0.5.0] - 20-November-2026

Author: Claude Opus 5.5 Low (title screen by Claude Haiku 5.5 Medium, 18-November-2026)

- What: The app now opens on a proper title screen over the dimmed table: the name, a short plain description of what Breakdown is, three steps (watch the break, read the Lens, take the cue) and a Start button. The break waits until Start is tapped. This is also the first TestFlight build since the early builds of 11 November, so it carries everything since then: the new table look, the Lens, the camera framing and touch aiming.
- Why: The Boss had never seen the app on his phone. The TestFlight builds were from before all the glow-up work, and the title screen had been written but never committed.
- How: New TitleScreen file; the model holds the opening at the title until Start is pressed; launch switches that open a specific screen skip it (and -noTitle skips it outright). The project's version fields were far behind the changelog, so they now match this entry, with build number 4.
- Checked: iPhone simulator build succeeds; screenshot of the title screen on an iPhone 17 Pro simulator, then a tap on Start, which started the break. Not checked: a real device, iPad and Mac, the largest text size (the Start button sits just below the fold on a phone and is reached by scrolling).

## [0.4.2] - 13-November-2026

Author: Claude Sonnet 5.5 High

- What: You now aim by touching the table. Open Your shot, drag anywhere on the table and the aim line swings to follow your finger. Put your finger on the white ball and pull back to set the power; a bar beside the table fills as you pull, a percentage shows by the ball, and the cue stick on screen draws back. Let go and the power stays; tap Shoot (or Break on a fresh rack). A small picture of the cue ball sets the tip: touch it for follow, draw, or left and right spin. The table also shows what the shot will do before you take it: the first ball the cue ball will hit, a ghost ball where they touch, and short lines for where each ball heads next (or the line to the cushion when nothing is in the way). The old sliders did not go away: More, then Fine controls, opens them in a sheet with spoken values, so VoiceOver and keyboard users have a full route. The panel is now one short row under the table instead of a stack of sliders, so the table stays whole above it. The first time the panel opens, a short hint explains the gestures and can be dismissed. On the Mac the pointer works the same way and the arrow keys fine-tune (left and right turn the aim, up and down change power, Return shoots). The break works the same way (drag chooses how far off the front ball you hit, now up to nearly a full ball width either side instead of about half, and the break has side spin too).
- Why: The Boss judged the old look awful. Three sliders in a panel that covered the table you were aiming at was the worst of it. A new player should be able to break without instructions.
- How: New files AimGeometry (the first-contact calculation and the screen-to-table camera maths), AimOverlay (the touch layer: gestures, keys, drawing), AimGauges (cue-ball picture and power bar). The touch is turned into a table position through the live camera, so it is right in portrait, landscape and mid-melt, with no copy of the camera numbers. The ghost is a plain geometric check against ball centres, not the solver, and it is a guide: the solver still decides what really happens, and the physics package is untouched. ShowpieceModel gained "active" power and tip values that point at the break values while racked and the shot values afterwards, so the gauges and the sliders always agree. The old fixed-length aim line in the 3D scene is switched off while the new overlay is up (its code in the Lens layer is left as it was). New launch flags for testing: -aimDemo and -aimDemoRack open the aiming panel without tapping, -aimDemoSheet opens the fine controls, and -aimScript break, shots or scratch drives a scripted aim, pull and shot through the same handlers a finger uses; -aimHintSeen NO shows the hint again. All stay silent with -muteSound. Also fixed: the left and right labels on the fine-aim nudge buttons were the wrong way round.
- Checked: iPhone simulator (iOS 27.2) and Mac builds succeed, the 15 physics tests pass. On the iPhone simulator and an iPad simulator I looked at screenshots of: the aim line and ghost over a long shot, pulling back with the percentage showing, a shot playing (guide hidden, Shoot greyed until the balls stop), a second shot, a scratch (the cue ball dropped and came back on the head spot, aim ready again), a break from the full rack, the fine-controls sheet, and the largest text size. The scripted run checked that a pull of 55 percent gave 4.6 metres a second as the gauge says.
- Not checked: real finger touches. The tool that sends taps to the simulator was not allowed in this run, so every drag in the screenshots came from the scripted run, which calls the same handlers but skips the system's touch delivery. A phone turned sideways (the wide layout was checked on iPad instead), the Mac window by eye (it builds and launches and stays up, but no screenshot was taken), real VoiceOver, Reduce Motion and Increase Contrast, haptic ticks on hardware. Whether the one-time hint is enough for a stranger to break unaided cannot be judged from screenshots; it needs a person who has never seen the game. The fine-controls sheet, at half height, covers the lower half of the table while open.

## [0.4.1] - 13-November-2026

Author: Claude Sonnet 5.5 Medium

- What: The app opens faster and dark. The launch screen is now the room's dark colour instead of white, and a dark cover over the window fades away once the table is built, so the table lights up instead of popping in. The pockets look right up close: every pocket now has a complete metal rim (the side pockets only showed part of a ring), and the cushion ends follow the pocket's round mouth with a rounded jaw face instead of a flat slanted block. The cloth hole is now exactly the size of the physics capture radius, so a ball taken near the pocket edge is no longer cut by cloth.
- Why: The Boss judged the first glow-up slow to appear, with a blank first frame; wave one's review also listed the pocket flaws above.
- How: A new StartupAssets file draws cloth, wood, floor, pocket wall, all sixteen ball faces, the Lens grid and the reflection environment on background threads the moment the app launches; the main thread only turns finished pictures into textures. The picture functions now return plain images and touch nothing shared. The launch colour comes from a colour asset plus a one-key Info.plist fragment (Config/Launch-Info.plist), because the generated settings cannot name a launch background. Launch argument -logStartup prints timings. Measured on a simulator (Apple silicon Mac, machine under heavy load, so rough): main-thread scene building in a Debug build fell from about 2.0 s to about 0.26 s (pictures now finish on background threads about 0.55 s after launch, before the table needs them); in a Release build it was already about 0.22 s and is now about 0.19 s, so Release gains little on this Mac. A real iPhone was not measured. Physics untouched; the 15 physics tests pass; iPhone simulator and Mac builds succeed.
- Not checked: a real device, landscape or iPad screenshots, a ball caught mid-drop in a screenshot (the hole size follows the capture radius by construction), the Mac window launched, Increase Contrast launch colour (the launch screen is the standard dark). The cushion end still reads as a small angular face from some angles.

## [0.4.0] - 13-November-2026

Author: Claude Sonnet 5.5 High

- What: The table is now framed in the space that is really free. On a phone held upright the caption card has its own slot under the title, so it no longer sits on the top rail, the pockets and the balls, and the table fills everything between that slot and the controls. On iPad, in landscape and on the Mac the table is framed inside the table area beside the caption column, centred and clear of the title and controls (before, it was framed against the whole window and slid under the column, and the colour key was cut off at the left edge). The colour key is one short row and only takes room from the table when there is no spare room above it. The Lens trails now fade properly: the newest second is bright, older path drops quickly to a faint, thinner line, so a frame late in the break reads clearly instead of looking like a scribble. The camera pushes in a little on the break and settles back as the balls stop (and eases in from slightly further back when the app opens); with Reduce Motion on, none of that happens and the camera holds one steady angle. The opening title now fades up with the system's smooth motion and leaves the same way, and the app no longer flashes white before the dark table appears.
- Why: The Boss called the look awful. The caption hid the table, the table used a small part of the screen, the trails were still a dense scribble by the end of the break, and the first moments were a hard cut from a white screen.
- How: The screen now measures the real edges of the title row, the caption slot and the control strip and hands them, with the safe areas, to the camera (new StageChrome and FramingRequest), replacing a guessed fraction of the height and the window read. The caption slot is as tall as the tallest caption of the shot, found by laying every caption out invisibly. Framing, the push-in and the settle live in the camera as a scale on the fitted distance, so they cannot fight the framing; the push is a function of the playback clock, so scrubbing either way shows the same camera. The free rectangle eases over a tenth of a second when layout changes. Trail brightness and width are baked into the one trail picture as functions of age, so the fade is still a pure function of the playback clock. Extra launch switches for checking: -frameDebug (prints the measured space), -noPushIn (turns off the push, settle and opening pull-back), -forceLandscape (iPhone). New small files: Breakdown-Info.plist and a LaunchGround colour for the dark launch screen. Touched outside the package list, minimally: ShowpieceView (measuring, caption slot, opening title), TableScene (hands the clock to the camera), the project file (points at the new plist).
- Checked: iPhone simulator (iOS 27.2) portrait and landscape, iPad simulator portrait, and the Mac app window (one picture of the Lens at the end of the break, taken of that window only), launched with the sound muted every time; 15 physics tests pass; a scratch sweep of 2400 shape, margin, angle and orientation cases (iPhone, iPad, Mac shapes) puts every table corner inside the free space and touches its edge (as large as it can be); scrubbing a tour of clock times and back gave a pixel-identical frame to going straight there, both with the camera push off (Lens up) and with it on (warm table), and the Lens self-test passes. Largest text size on a phone upright shows a small table because the control strip fills most of the screen (not changed here). In portrait on a phone the Lens table is a little smaller than before, because it now sits below the caption instead of under it. Not checked: a real device, the Mac window with the warm table, iPad sideways (the simulator ignored the forced turn), Increase Contrast and Reduce Transparency screenshots for the new legend, VoiceOver, and the push-in as motion (only still frames at its start and end were compared).
## [0.3.1] - 13-November-2026

Author: Claude Sonnet 5.5 High

- What: The Physics Lens now fits and glows. The whole table sits inside the screen, clear of the status bar, the title and the controls, in portrait and landscape on iPhone, iPad and Mac window shapes. Trails glow (a bright core inside a soft halo, with the system bloom added where the system has it), fade with age so the newest second or two is bright and older path stays as a faint trace, and stay exact when you scrub back and forth. Impact rings and velocity arrows glow and sit above the trails. The grid is quieter and now shows the cushion line, the rail outline and a ring at every pocket. A small legend (amber is sliding, cyan is rolling, thicker is faster, older fades) appears the first time trails show. With Reduce Motion on, the table and Lens cross-fade under one steady near-overhead camera instead of swinging.
- Why: The Boss called the look awful: the table ran off the screen and behind the title in portrait, the trails were thin flat scribbles that all stayed on screen, and nobody could read a paused frame.
- How: Camera framing is now exact maths (new CameraFraming file) fed by the window's real size and safe areas; trails are two meshes whose vertices carry the time the ball was there, with a generated picture slid along by the playback clock, so the fade is a pure function of the clock and no trail piece is ever switched on or off; rings use a fixed span of clock time. Bloom is behind an availability check (iOS 27 and macOS 27 only; the app targets 26). Checked: iPhone simulator (iOS 27.2 and 26.5) and Mac builds succeed, the 15 physics tests pass, a 170-case framing sweep passes, scrub exactness passes by fingerprint and by identical screenshots after a forward-and-back tour. Not checked: a launched Mac window, a real device, the largest text size. Physics untouched.

## [0.3.0] - 13-November-2026

Author: Claude Sonnet 5.5 High

- What: Every control is now a standard Apple control. Buttons are Liquid Glass, play and pause morph with the system symbol effect, speed is a segmented control (a menu at the largest text sizes), and Lens and Your shot are toggle buttons whose label never changes, so the buttons beside them no longer jump. The caption has moved off the action: under the title on a phone held upright, in a side column on iPad, Mac and any sideways screen, with a ring around the ball it describes and a thin line back to the card. The shot panel (break, then shot after shot) works exactly as before but is built from standard sliders and buttons, and the table now moves up to clear it instead of being covered. The status label at the top right wraps instead of running off the edge. The scrub bar has a full-size touch area, a light haptic tick at each impact as you drag, and speaks its position to VoiceOver. On the Mac there is a real window toolbar, a Playback menu (space play or pause, Command-R replay, Command-L Lens, Command-1 to 4 speed, Command-Y your shot), pointer hover feedback and a minimum window size.
- Why: The Boss judged the old look awful. The glow-up plan (package 3) asks for standard parts, one palette, text that scales, safe areas, 44 point touch targets and VoiceOver support, and a Mac build that has been looked at.
- How: ShowpieceView was split into ShowpieceView (layout), TableStage (hosts the 3D scene), PlaybackControls, ScrubBar, CaptionViews, ShotPanel, Surfaces, MacChrome and Theme. Colours live once in Theme with light, dark and increased-contrast values. All text uses system text styles. The controls get their room from a measurement, so large text pushes the table up instead of hiding it. The ring is found by projecting the ball's table position (from the recorded timeline) through the camera; no model change. Not changed: the physics package, ShowpieceModel, the table, Lens, camera and sound files. Checked: iPhone simulator and Mac builds succeed, the physics tests pass, and screenshots on an iPhone 17 Pro simulator (portrait, landscape, largest text size, Increase Contrast, and Reduce Transparency compared on against off), an iPad Pro simulator and the Mac build were looked at, and the Mac Playback menu was clicked through. When the ball a caption describes is hidden behind the caption card (phone portrait puts the card across the top of the table) the ring is left out; the camera needs a top margin to fix that properly. Not checked: a real device, a real VoiceOver run, haptics on hardware, the look with Reduce Motion on (the setting is honoured in the code, but no motion was compared), light appearance (the app stays dark because the table is a dark room).

## [0.2.5] - 13-November-2026

Author: Claude Sonnet 5.5 Medium

- What: The break now has a proper sound and, on phones with a haptic motor, a feel. A sharp crack when the rack bursts, soft clicks for light contacts and brighter ones for hard hits, a weighty thump on the rail (heavier for harder hits), a short tock for the cue tip, and a thud followed by a rattle when a ball drops. The phone taps along with the same events, harder for stronger impacts. Nothing changes on a Mac or in the simulator, which have no haptic motor, and the mute launch switch still silences everything.
- Why: The break should feel like something hit something. Before, thirty contacts at the same instant were played as a pile of identical clicks, and nothing was felt.
- How: A new mapping file turns the impacts crossed in a frame into a few cues (one crack plus a few scatter clicks, not thirty sounds), scaled by each impact's recorded strength. Sound and haptics both read those cues. Haptics only fire while the clock plays forward live, so dragging the scrubber stays quiet and still. Haptics stay on under Reduce Motion, since that setting is about on-screen movement; the system's own haptics switch is still respected. A new launch switch, log feel, prints each cue for checking against the recording. Checked: builds and physics tests (see the work report). Not judged by ear or by hand: the actual sound and feel were not heard or felt, only checked through the cue log.

## [0.2.4] - 13-November-2026

Author: Claude Sonnet 5.5 High

- What: The table now looks like a real pool table in a real room. The cloth stops exactly at the cushions (no more green sheet sticking out), the cushions have a rounded sloped nose, the wooden rails have a rounded edge, a real wood grain and pearl diamond sights, and each pocket is a proper well with a metal rim that a ball visibly drops into. There are head and foot spots on the cloth, legs under the table, and a dark floor with a warm pool of lamplight and a soft table shadow. The lamp is now a spotlight hung over the middle that casts shadows under every ball. Ball numbers are now real-sized discs at both ends of each ball's stripe line, drawn crisp and turned toward the camera, so in the resting rack nearly every number can be read on a phone.
- Why: The Boss judged the old look awful. This is package 1 of the Apple showcase glow-up plan: a still of the resting table should pass for a product photo at a glance.
- How: Lighting route confirmed against the installed Xcode 27.2 SDK: a SpotLight with shadows (available since iOS 18) as the key light, and the existing generated lamp picture kept as image-based light and retuned. New files for custom mesh building (TableMeshes), and for cloth, wood and floor pictures drawn in code (SurfaceTextures); the table builder and ball pictures were rebuilt. Everything new sits under the one table group, so the melt into the Lens still fades it all, and the Lens view shows none of it. Physics code is untouched. Checked: iPhone simulator stills at rest, mid-break and at four points of the melt; iPhone and Mac builds; physics tests. Not checked on a real device. Known gaps: no soft penumbra control on shadows (RealityKit offers none), the felt weave is drawn into the colour rather than a normal map, and the Lens still shows the old trails (package 2).

## [0.2.3] - 13-November-2026

Author: Claude Sonnet 5.5 Medium

- What: Nothing changes on screen. The drawing code is now split into separate files for the table, the Lens, and the camera, with a short coordinator on top.
- Why: The glow-up plan has three people changing the table look, the Lens, and the camera at once. One big file would have made them collide.
- How: The old single scene file became four files, each with a header saying what belongs in it. Checked: iPhone and Mac builds succeed, the physics tests all pass, and screenshots from the iPhone 17 Pro simulator match the old build (the title and table frames are identical to the pixel; the Lens frames show the same grid, trails, rings, arrows and caption). Not checked on a real device.

## [0.2.2] - 11-November-2026

Author: Claude Sonnet 5.5 Medium

- What: First look pass. The balls now reflect a warm lamp so they look glossy, the table is lit warmer, trails are wider where a ball is faster and have a soft glow strip, and all text uses Apple's own fonts (New York serif for titles and equations, the standard system font for labels, its monospaced cut for numbers) under one shared colour set. Controls are a solid dark strip instead of frosted glass. A new launch argument, -muteSound, silences the game for testing.
- Why: The game looked generic and janky. This is the first slice of the plan to make it worth featuring on iPhone Duo. Gameplay and physics are unchanged.
- How: New Theme file shared by the screen and the 3D scene; a lamp reflection image drawn in code and applied as image-based light; trail pieces get per-point width from the recorded speed plus a wider faint child strip. Still to do: trail pieces still appear in small steps (a shader-driven trail is the next rendering job), no bloom (iOS 27 only, needs an availability check), rails are still plain boxes, pockets are still flat discs. Checked: iPhone and Mac builds succeed, physics tests unchanged, and screenshots on the iPhone 17 Pro simulator before and after the Lens melts in. Not checked on a real device or the Duo.

## [0.2.1] - 11-November-2026

Author: Claude Sonnet 5.5 Medium

- What: The game now builds for iPhone, iPad and Mac, and the TestFlight build runs on iPad as well as iPhone.
- Why: The earlier build was set to iPhone only to get past Apple's first checks. The Boss wants all devices.
- How: Turned iPad support back on and allowed all four screen orientations, which Apple requires for iPad. Checked clean builds for Mac, iPhone and iPad hardware and the simulator. Build number 3.

## [0.2.0] - 11-November-2026

Author: Claude Sonnet 5.5 Medium

- What: You can now keep playing after the break. Take shot after shot from wherever the balls stopped: aim with a slider and nudge buttons, set power, cue-tip height (follow and draw) and side spin, then shoot. A scratched cue ball goes back on the head spot, pocketed balls stay gone, and Re-rack starts a fresh game. The new app icon (drawn by the other assistant) is in this build.
- Why: Until now the game was one break and a replay. This turns it into something you can play, which is the next milestone on the roadmap.
- How: A small new piece of the physics package carries the resting layout from one recorded shot to the next, with tests for the layout, the scratch respot and repeatability. The app panel switches from break controls to shot controls after the first shot. Pocket jaws and knuckles are still not built. Build number 2.

## [0.1.3] - 11-November-2026

Author: Claude Opus 5.5 High

- What: Recorded the Boss's decision to ship the pool launch natively in Swift for iPhone Duo and keep Unreal for the later smashing phase. Corrected the Duo research note against Apple's own pages.
- Why: Apple counts an app as optimized for iPhone Duo only when built with the iOS 27.1 SDK or later, and Unreal does not yet target it; the Duo simulator, needed for pose testing and store screenshots, also favours the native app.
- How: Updated the Duo research note (new decision section and corrections: no second live display through scene accessories, hinge as a smoothed control only, confirmed screenshot sizes), spec section 14, README and roadmap. No code changed.

## [0.1.2] - 11-November-2026

Author: Claude Sonnet 5.5 Medium

- What: Added the app version (0.1.1), build number 1, the no-special-encryption declaration, a placeholder app icon, and made the iOS build iPhone-only.
- Why: App Store Connect refused the first TestFlight uploads: empty version fields, no app icon, and iPad orientation rules.
- How: Build settings in both configurations plus an asset catalog with a generated 1024-pixel icon; no gameplay code changed.

## [0.1.1] - 10-November-2026

Author: GPT-6.1 Sol (inherited reasoning)

- What: Added the MIT license, clear setup and project scope, roadmap, dependency/research notices and repository-readiness review. Expanded exclusions for local credentials and build folders.
- Why: Prepare the original game repository for review without overstating finished work, ownership or program acceptance.
- How: Preserved the original history and private visibility, reviewed all published historical files, and checked existing tests and both platform builds. No gameplay code changed; see the readiness review for exact evidence and remaining decisions.

## [0.1.0] - 03-November-2026

Author: Claude Sonnet 5.5 Medium

- What: First running app. Hand-written Xcode project (iPhone and Mac, deployment targets 26), the BreakdownCore package (event-driven pool solver, recorded timeline, event model, twelve passing tests), the table scene, the cold open (break, freeze, melt, rewind, slow motion), the Physics Lens (grid, phase-coloured trails, velocity arrows, impact rings, captions with equations), replay controls and generated sound.
- Why: The spec's milestone one: a running app that shows the break and the table melting into the physics.
- How: Solver finds exact contact times with a quartic root finder, uses closed-form segments per motion phase, and records everything; playback only reads the timeline. Deviations from the spec: the cushion uses the flat-normal Level A model with no tilt yet; equations and captions are a SwiftUI card, not billboards in the scene; rack jitter is a fifth of the gap so no ball pair starts overlapping; the iPhone cold open was checked in the simulator, the Mac build compiles and launches but was not looked at yet.

## [0.0.2] - 03-November-2026

Author: Claude Opus 5.5 Medium

- What: Finalized the product and build spec after three reviews (Apple API check, physics check, fit with the Boss's ask).
- Why: Reviews found physics test errors, a determinism rule that contradicted itself, missing pocket and audio work in the first milestone, and a Part One question that was not a real decision.
- How: Applied the findings that held up; deployment targets moved to 26 so everything is testable here; milestone one split into 1a and 1b with a Step Zero.

## [0.0.1] - 02-November-2026

Author: Claude Opus 5.5 Medium

- What: Created the repository with the README, this change log, a Swift/Xcode ignore file, and the product and build spec in docs.
- Why: The Boss wants a native iPhone and Mac physics game. Pool comes first, with the table "melting" into the physics. Scan-and-smash with the iPhone's depth scanner comes later. The spec settles what we are building before any code is written.
- How: Four research passes (pool physics, Apple SDKs checked against the copies installed on this Mac along with a test build in the Simulator, game and physics-view design, scan-to-smash). One writer drafted the spec. Three reviewers checked it for Apple API accuracy, physics correctness, and fit with what the Boss asked for. A final pass applied their fixes.
