#!/usr/bin/env python3
# Author: Claude Sonnet 5.5 Medium
# Date: 9-December-2026
# PURPOSE: Sends the App Store version drafts (iPhone/iPad and Mac) to App Review through the App Store Connect API.
#          Usage: ~/.appstoreconnect/venv/bin/python scripts/store-submit.py <ios-version-id> <mac-version-id>
#          Version ids come from scripts/store-record.py (it prints them) or GET /v1/apps/<app>/appStoreVersions.
#          If Apple refuses, it prints Apple's own reasons; see docs/09-Dec-2026-store-submission-handoff.md for the
#          ones seen so far (price, App Privacy, China declarations) and where each is answered.
# SRP/DRY check: Pass - submitting only; the API helper (token, call) is reused from store-upload.py, not repeated.
import importlib.util
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("store_upload", here / "store-upload.py")
su = importlib.util.module_from_spec(spec)
spec.loader.exec_module(su)

if len(sys.argv) != 3:
    sys.exit(__doc__)
for platform, version_id in (("IOS", sys.argv[1]), ("MAC_OS", sys.argv[2])):
    # One review submission per platform, holding that platform's version.
    sub = su.call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": platform},
        "relationships": {"app": {"data": {"type": "apps", "id": su.APP_ID}}}}})["data"]["id"]
    su.call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
        "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": sub}},
        "appStoreVersion": {"data": {"type": "appStoreVersions", "id": version_id}}}}})
    state = su.call("PATCH", f"/v1/reviewSubmissions/{sub}", {"data": {"type": "reviewSubmissions", "id": sub,
        "attributes": {"submitted": True}}})["data"]["attributes"]["state"]
    print(f"{platform}: {state}")
