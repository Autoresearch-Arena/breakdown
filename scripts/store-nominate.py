#!/usr/bin/env python3
# Author: Claude Opus 5.5 Medium
# Date: 9-December-2026
# PURPOSE: Nominates Breakdown for App Store featuring through the App Store Connect API (the nominations resource), so
#          nobody has to sign in to App Store Connect. Creates the nomination as a draft, reads it back, then submits it.
#          Usage: ~/.appstoreconnect/venv/bin/python scripts/store-nominate.py [--dry-run]
#          The pitch text, dates and choices are recorded in docs/09-Dec-2026-featuring-nomination.md.
#          Refuses to make a second nomination with the same name (it lists DRAFT, SUBMITTED and ARCHIVED first); a
#          leftover draft with this name is submitted instead of duplicated.
# SRP/DRY check: Pass - nominating only; the token, API address and app id come from store-upload.py, and the
#          request wrapper is local only because this one must print Apple's whole error body, not the first 500 chars.
import importlib.util
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("store_upload", here / "store-upload.py")
su = importlib.util.module_from_spec(spec)
spec.loader.exec_module(su)

NAME = "Breakdown: See the Physics - launch"
# Apple caps description at 1000 characters (it says so in a 400 if longer).
# Featuring needs at least two weeks' notice (Apple's "Getting featured" page). 9-Dec + 2 weeks lands on 23-Dec,
# inside Apple's late-December slowdown, so the first Monday of the new year is the soonest sensible start.
PUBLISH_START = "2027-01-04T08:00:00Z"
DEVICE_FAMILIES = ["IPHONE", "IPAD", "MAC"]  # The folding iPhone Duo is an iPhone to the API; no separate value exists.
LOCALES = list(su.LOCALES.values())  # The twelve App Store locales the listing ships in.

DESCRIPTION = """Breakdown is a pool game that shows you its physics. Every shot is worked out by the game's own solver. Switch on the Lens and replay any shot in slow motion: magenta where a ball slides, cyan where it rolls, speed passed from ball to ball, spin you can see, and one plain sentence for each moment that matters, with the real equation behind it. Nothing is random: the same shot always plays the same way.

Eight-ball and nine-ball against a computer that tells you why it chose each shot. Six short lessons, eleven trick shots, and Behind the 8-Ball: twelve hooked spots to kick, bank, jump or massé out of. Bumper pool, five-pin and bar billiards. Ten surfaces, from tournament cloth to ice and the Moon.

Made for iPhone, iPad, Mac and the folding iPhone Duo, where the open phone gives the table one half and the explanation the other. Twelve languages, screen reader support, controller play. One purchase: no ads, no in-app purchases, no data collected."""

NOTES = """Launch nomination for version 0.8.3, the first public release, now waiting for App Review on iOS and macOS and set to release as soon as it is approved, so it should be live well before the start date. The start date gives the two weeks' notice you ask for and clears the late-December holidays. The physics explanations (the Lens and the plain-sentence cards) are the heart of it and work the same on every device; the Duo layout is built for the open fold."""


def request(method, path, body=None):
    """One API call. On an error it prints Apple's entire body (every reason) and stops."""
    req = urllib.request.Request(su.API + path, method=method, data=None if body is None else json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {su.token()}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as response:
            raw = response.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as error:
        sys.exit(f"Apple said {error.code} for {method} {path}:\n{error.read().decode()}")


def existing():
    """Every nomination on the account, in any state, so a rerun never makes a duplicate."""
    found = []
    for state in ("DRAFT", "SUBMITTED", "ARCHIVED"):
        found += request("GET", f"/v1/nominations?filter[state]={state}&limit=200")["data"]
    return found


def show(nomination):
    a = nomination["attributes"]
    print(json.dumps({"id": nomination["id"], "state": a.get("state"), "type": a.get("type"), "name": a.get("name"),
                      "publishStartDate": a.get("publishStartDate"), "deviceFamilies": a.get("deviceFamilies"),
                      "locales": a.get("locales"), "submittedDate": a.get("submittedDate")}, indent=1))


def main():
    same = [n for n in existing() if n["attributes"].get("name") == NAME]
    if any(n["attributes"].get("state") == "SUBMITTED" for n in same):
        print("Already submitted:")
        return show(next(n for n in same if n["attributes"]["state"] == "SUBMITTED"))
    attributes = {"type": "APP_LAUNCH", "name": NAME, "description": DESCRIPTION, "notes": NOTES,
                  "publishStartDate": PUBLISH_START, "deviceFamilies": DEVICE_FAMILIES, "locales": LOCALES,
                  "hasInAppEvents": False, "preOrderEnabled": False, "launchInSelectMarketsFirst": False,
                  "submitted": False}
    if "--dry-run" in sys.argv:
        return print(json.dumps(attributes, indent=1))
    drafts = [n for n in same if n["attributes"].get("state") == "DRAFT"]
    if drafts:
        draft_id = drafts[0]["id"]  # A leftover draft from an earlier run: submit it rather than make another.
    else:
        # Created as a draft first, so Apple's reading of the dates, devices and locales can be seen before it is sent.
        draft_id = request("POST", "/v1/nominations", {"data": {"type": "nominations", "attributes": attributes,
            "relationships": {"relatedApps": {"data": [{"type": "apps", "id": su.APP_ID}]}}}})["data"]["id"]
    print("Draft as Apple stored it:")
    show(request("GET", f"/v1/nominations/{draft_id}")["data"])
    sent = request("PATCH", f"/v1/nominations/{draft_id}", {"data": {"type": "nominations", "id": draft_id,
                                                                    "attributes": {"submitted": True}}})["data"]
    print("After submitting:")
    show(sent)


if __name__ == "__main__":
    main()
