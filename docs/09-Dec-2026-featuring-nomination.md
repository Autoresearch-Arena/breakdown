# 09-Dec-2026-featuring-nomination.md

Author: Claude Opus 5.5 Medium
Date: 9-December-2026
PURPOSE: Records the App Store featuring nomination for Breakdown, sent through the App Store Connect API with
scripts/store-nominate.py (no website sign-in): what was sent, why the date, and Apple's answer.
SRP/DRY check: Pass - the nomination record only; how the API is called lives in the script.

## State

- Nomination id 00b9f875-1183-4fe9-a3f2-490803f51114, state SUBMITTED, submitted 2026-12-09 20:55 UTC.
- No earlier nominations existed in any state (DRAFT, SUBMITTED, ARCHIVED were all empty before this one).
- Type APP_LAUNCH. Related app: Breakdown (6833700596). Devices: iPhone, iPad, Mac (the folding iPhone Duo counts as
  iPhone; the API has no separate value). Locales: the twelve the listing ships in (en-US, de-DE, es-ES, fr-FR, it, pt-BR, pt-PT, ru, ja, ko, zh-Hans, ar-SA).
- No in-app events, no pre-order, not launching in select markets first, no supplemental materials.

## Publish start date: 4-January-2027

Apple's "Getting featured" page asks for at least two weeks' notice, and up to three months for wider consideration.
Two weeks from today is 23-December, inside Apple's usual late-December slowdown, so the first Monday of the new year
is the soonest sensible start. Version 0.8.3 is set to release as soon as App Review approves it, so the app should be
live well before then. The release setting was not changed.

## Name

Breakdown: See the Physics - launch

## Pitch (description, 959 of Apple's 1000-character limit)

Breakdown is a pool game that shows you its physics. Every shot is worked out by the game's own solver. Switch on the Lens and replay any shot in slow motion: magenta where a ball slides, cyan where it rolls, speed passed from ball to ball, spin you can see, and one plain sentence for each moment that matters, with the real equation behind it. Nothing is random: the same shot always plays the same way.

Eight-ball and nine-ball against a computer that tells you why it chose each shot. Six short lessons, eleven trick shots, and Behind the 8-Ball: twelve hooked spots to kick, bank, jump or massé out of. Bumper pool, five-pin and bar billiards. Ten surfaces, from tournament cloth to ice and the Moon.

Made for iPhone, iPad, Mac and the folding iPhone Duo, where the open phone gives the table one half and the explanation the other. Twelve languages, screen reader support, controller play. One purchase: no ads, no in-app purchases, no data collected.

## Notes to the editors

Launch nomination for version 0.8.3, the first public release, now waiting for App Review on iOS and macOS and set to release as soon as it is approved, so it should be live well before the start date. The start date gives the two weeks' notice you ask for and clears the late-December holidays. The physics explanations (the Lens and the plain-sentence cards) are the heart of it and work the same on every device; the Duo layout is built for the open fold.

## How it went

- The first create was refused with a 400: description is capped at 1000 characters. The pitch was cut and resent.
- Created as a draft, read back (Apple upper-cases the locales), then submitted with a PATCH.
- To check later: GET /v1/nominations?filter[state]=SUBMITTED with the same API key. Rerunning the script is safe: it
  finds the submitted one by name and only prints it.
