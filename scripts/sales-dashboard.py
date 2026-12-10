#!/usr/bin/env python3
# Author: Claude Opus 5.5 Medium
# Date: 9-December-2026
# PURPOSE: Shows whether Breakdown makes money, with no one logging in to App Store Connect.
#          1. Pulls Apple's DAILY SALES SUMMARY report (gzipped tab-separated text) for every day since 9-Dec-2026
#             that is not cached yet, through the App Store Connect API key in ~/.appstoreconnect (the same key
#             store-upload.py uses; the .p8 and the tokens never leave this machine and are never printed).
#             Apple answers 404 for a day with no sales or a day not posted yet; that is normal and quiet.
#          2. Pulls the monthly FINANCIAL report (consolidated, region ZZ) for each month once Apple posts it.
#          3. Keeps only Breakdown's rows (Apple Identifier 6833700596, or a purchase whose parent is its SKU),
#             caches raw and parsed copies in ~/.appstoreconnect/sales/ (outside every git repo), and rewrites
#             one self-contained dark HTML page there: ~/.appstoreconnect/sales/dashboard.html.
#          4. With --post (the daily launchd job passes it), sends one short line to the Breakdown Discord channel
#             (#video-game) through OpenClaw's own sender, only for days or months not announced before and only
#             when they hold real sales. Hand runs never post.
#          5. With --post, also watches App Review: posts once when either platform's version changes review state
#             (approved and on sale, approved and waiting, rejected), and posts one reminder on or after 16-Dec-2026
#             saying where things stand (review, nomination, sales), so the Boss does not have to remember.
#          Usage: ~/.appstoreconnect/venv/bin/python scripts/sales-dashboard.py [--post] [--day YYYY-MM-DD]
#                 --day: fetch that one day again (prints what Apple said) before the normal run.
#          Schedule: ~/Library/LaunchAgents/net.markbarney.breakdown-sales.plist (8:00 and 14:00 Eastern).
#          Docs: docs/09-Dec-2026-sales-dashboard.md.
# CHANGES: 9-Dec-2026 (Claude Opus 5.5 Medium, review) - a day with only free updates or re-downloads no longer
#          posts a "0 sold, $0.00" line to Discord.
#          9-Dec-2026 (Claude Opus 5.5 Medium) - review-state alerts and the one-time 16-Dec reminder.
# SRP/DRY check: Pass - the only sales/finance reader. The token comes from store-upload.py (not repeated); its
#          call() helper is not reused because it exits on any HTTP error and parses JSON, while here a 404 is the
#          normal answer and the body is gzip.
import argparse
import csv
import gzip
import html
import importlib.util
import io
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("store_upload", HERE / "store-upload.py")
su = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(su)

APP_ID = su.APP_ID                  # 6833700596, Breakdown (config.json's app_id is a different, older app)
SKU = "breakdown-ios-001"
VENDOR = "95049431"
FIRST_DAY = date(2026, 12, 9)       # the Paid Apps agreement went Active this day; nothing can be sold before it
OUT = Path.home() / ".appstoreconnect" / "sales"
RAW, DAILY, MONTHLY = OUT / "raw", OUT / "daily", OUT / "monthly"
STATE = OUT / "announced.json"
DASHBOARD = OUT / "dashboard.html"
OPENCLAW = "/Users/macmini/Library/pnpm/openclaw"   # absolute: launchd's PATH does not hold it
CHANNEL = "channel:1567884952979120198"             # #video-game, where Breakdown's own work is posted
# A day Apple still has no report for after this many days is treated as a final "no sales" day; younger empty
# days are asked again on the next run, because Apple sometimes posts late.
SETTLE_DAYS = 3
# Rough dollars per unit of each currency, only to estimate a USD total before Apple's monthly statement converts
# the real amounts. Every figure built on these is labelled "about" on the page and in the Discord line.
ROUGH_USD = {"USD": 1.0, "EUR": 1.08, "GBP": 1.27, "CAD": 0.73, "AUD": 0.66, "JPY": 0.0067, "CNY": 0.14,
             "KRW": 0.00073, "BRL": 0.19, "MXN": 0.055, "INR": 0.012, "CHF": 1.13, "SEK": 0.095, "NOK": 0.093,
             "DKK": 0.145, "PLN": 0.25, "RUB": 0.011, "SAR": 0.27, "AED": 0.27, "TRY": 0.03, "ZAR": 0.055,
             "SGD": 0.74, "HKD": 0.128, "TWD": 0.031, "NZD": 0.6, "ILS": 0.27, "IDR": 0.000063, "THB": 0.028}
# Product type codes for a first purchase of the app (iOS universal, iPhone, iPad, Mac, and the other app kinds).
# Updates (7...) and re-downloads (3...) are listed too but are not money; they are left out of "sold".
SOLD_TYPES = {"1", "1F", "1T", "F1", "1E", "1EP", "1EU", "IA1", "IA1-M", "IA9", "IA9-M", "IAY", "IAY-M", "IAC"}


REVIEW_STATE = OUT / "review.json"
REMIND_ON = date(2026, 12, 16)      # one week after launch day: one "here is where things stand" post
# Review states worth a Discord line, in plain words. Anything else (waiting, in review) stays quiet.
REVIEW_NEWS = {"READY_FOR_SALE": "approved and on sale", "PENDING_DEVELOPER_RELEASE": "approved, waiting for release",
               "REJECTED": "rejected by App Review (the reason is in App Store Connect; ask Claude to fix and resubmit)",
               "METADATA_REJECTED": "rejected for its store listing (ask Claude to fix and resubmit)"}
PLATFORMS = {"IOS": "iPhone and iPad", "MAC_OS": "Mac"}


NO_REPORTS = object()   # fetch()'s answer when Apple has never made a sales report for the vendor number


def fetch(path):
    """GET a gzip report. Returns the decoded text, or None when Apple says there is nothing (404)."""
    request = urllib.request.Request(su.API + path, headers={"Authorization": f"Bearer {su.token()}",
                                                             "Accept": "application/a-gzip"})
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            body = response.read()
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        detail = error.read().decode()
        if error.code == 400 and "Invalid vendor number" in detail:
            # Apple gives this until the account's first sales report exists (seen 9-Dec-2026, the day the Paid
            # Apps agreement went Active, while the finance endpoint already accepted the same number). Treat it as
            # "nothing yet"; main() raises the alarm if it is still happening three weeks after FIRST_DAY.
            return NO_REPORTS
        # Anything else (401 key revoked, 403 no access, 400 bad filter) is a real fault: stop and say what it was.
        sys.exit(f"Apple said {error.code} for {path.split('?')[0]}: {detail[:400]}")
    return gzip.decompress(body).decode("utf-8") if body[:2] == b"\x1f\x8b" else body.decode("utf-8")


def ours(row):
    """True for Breakdown's own rows (the app itself, or a purchase made inside it)."""
    return row.get("Apple Identifier") == APP_ID or row.get("Parent Identifier") == SKU or row.get("SKU") == SKU


def number(text):
    try:
        return float((text or "0").replace(",", ""))
    except ValueError:
        return 0.0


def pacific_today():
    # Apple dates its reports in Pacific time, so "yesterday" is Pacific yesterday.
    return datetime.now(ZoneInfo("America/Los_Angeles")).date()


def pull_day(day, force=False):
    """Fetch one day's sales report into the cache. Returns 'rows', 'empty', 'waiting' or 'cached'."""
    parsed = DAILY / f"{day}.json"
    if parsed.exists() and not force:
        return "cached"
    text = fetch(f"/v1/salesReports?filter[frequency]=DAILY&filter[reportType]=SALES&filter[reportSubType]=SUMMARY"
                 f"&filter[vendorNumber]={VENDOR}&filter[version]=1_0&filter[reportDate]={day}")
    if text is NO_REPORTS:
        return "waiting (Apple has made no sales report for this account yet)"
    if text is None:
        # No report: either no sales that day or Apple has not posted it. Only old days are settled as empty.
        if (pacific_today() - day).days > SETTLE_DAYS:
            parsed.write_text("[]")
            return "empty"
        return "waiting"
    (RAW / f"sales-{day}.tsv").write_text(text)   # the full raw report, all apps on the account
    rows = [r for r in csv.DictReader(io.StringIO(text), delimiter="\t") if ours(r)]
    parsed.write_text(json.dumps(rows, indent=1))
    return "rows" if rows else "empty"


def pull_month(month):
    """Fetch one month's consolidated financial statement. Returns 'rows', 'empty', 'waiting' or 'cached'."""
    parsed = MONTHLY / f"{month}.json"
    if parsed.exists():
        return "cached"
    text = fetch(f"/v1/financeReports?filter[reportType]=FINANCIAL&filter[regionCode]=ZZ"
                 f"&filter[vendorNumber]={VENDOR}&filter[reportDate]={month}")
    if text is NO_REPORTS:
        return "waiting"
    if text is None:
        # Apple posts a month's statement early in the next month; give up asking after about two months.
        y, m = map(int, month.split("-"))
        if (pacific_today() - date(y, m, 1)).days > 75:
            parsed.write_text("[]")
            return "empty"
        return "waiting"
    (RAW / f"finance-{month}.tsv").write_text(text)
    # The statement has a header line, rows, then totals; only lines under the header with our app count.
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if "Vendor Identifier" in line), None)
    rows = []
    if start is not None:
        for r in csv.DictReader(io.StringIO("\n".join(lines[start:])), delimiter="\t"):
            if r.get("Apple Identifier") == APP_ID or r.get("Vendor Identifier") == SKU:
                rows.append(r)
    parsed.write_text(json.dumps(rows, indent=1))
    return "rows" if rows else "empty"


def months_since_start(today):
    month, out = date(FIRST_DAY.year, FIRST_DAY.month, 1), []
    while month < date(today.year, today.month, 1):     # the current month has no statement yet
        out.append(f"{month:%Y-%m}")
        month = (month + timedelta(days=32)).replace(day=1)
    return out


def summarise_day(rows):
    """Units sold and money to the Boss for one day's rows: exact by currency, plus a rough USD figure."""
    units, money = 0, defaultdict(float)
    for r in rows:
        n = number(r.get("Units"))            # refunds come as negative units, so they subtract by themselves
        if r.get("Product Type Identifier") in SOLD_TYPES:
            units += n
        # Developer Proceeds is per unit and in the row's Currency of Proceeds.
        money[r.get("Currency of Proceeds") or "USD"] += n * number(r.get("Developer Proceeds"))
    return int(units), dict(money)


def rough_usd(money):
    return sum(v * ROUGH_USD.get(c, 0.0) for c, v in money.items())


def exact_in_usd(money):
    """True when every amount is already in US dollars, so no estimate is involved."""
    return all(c == "USD" or abs(v) < 1e-9 for c, v in money.items())


def dollars(amount, exact=True):
    return ("" if exact else "about ") + f"${amount:,.2f}"


def load_days():
    return {date.fromisoformat(p.stem): json.loads(p.read_text()) for p in sorted(DAILY.glob("*.json"))}


def next_payout(days, months):
    """Apple pays roughly 33 days after each fiscal month ends; estimate the earliest month not paid yet."""
    today = pacific_today()
    by_month = defaultdict(lambda: defaultdict(float))
    for day, rows in days.items():
        for c, v in summarise_day(rows)[1].items():
            by_month[f"{day:%Y-%m}"][c] += v
    for month in sorted(by_month):
        y, m = map(int, month.split("-"))
        month_end = (date(y, m, 1) + timedelta(days=32)).replace(day=1) - timedelta(days=1)
        pay_day = month_end + timedelta(days=33)
        if pay_day >= today and rough_usd(by_month[month]) > 0:
            return month, rough_usd(by_month[month]), exact_in_usd(by_month[month]), pay_day
    return None


def write_dashboard(days, months, status):
    """One self-contained page: totals, by day, by country, by platform, monthly statements, next payout."""
    all_rows = [r for rows in days.values() for r in rows]
    units, money = summarise_day(all_rows)
    exact = exact_in_usd(money)
    by_country, by_platform = defaultdict(lambda: [0, 0.0]), defaultdict(lambda: [0, 0.0])
    for r in all_rows:
        u, m = summarise_day([r])
        for key, table in ((r.get("Country Code") or "?", by_country), (r.get("Device") or "?", by_platform)):
            table[key][0] += u
            table[key][1] += rough_usd(m)
    day_lines = []
    for day in sorted(days, reverse=True):
        u, m = summarise_day(days[day])
        day_lines.append((f"{day:%a %d %b}", u, rough_usd(m), exact_in_usd(m)))
    payout = next_payout(days, months)

    def table(head, rows):
        body = "".join("<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in r) + "</tr>" for r in rows)
        return (f"<table><tr>{''.join(f'<th>{h}</th>' for h in head)}</tr>{body}</table>"
                if rows else "<p class=dim>Nothing yet.</p>")

    # A simple bar per day (last 30), drawn as plain divs so the page needs nothing from the internet.
    recent = sorted(days)[-30:]
    peak = max([rough_usd(summarise_day(days[d])[1]) for d in recent] + [1])
    bars = "".join(f"<div class=bar title='{d:%d %b}: {dollars(rough_usd(summarise_day(days[d])[1]))}' "
                   f"style='height:{max(2, 100 * rough_usd(summarise_day(days[d])[1]) / peak):.0f}%'></div>"
                   for d in recent)
    statements = []
    for p in sorted(MONTHLY.glob("*.json")):
        rows = json.loads(p.read_text())
        totals = defaultdict(float)
        for r in rows:
            totals[r.get("Partner Share Currency") or "?"] += number(r.get("Extended Partner Share"))
        statements.append((p.stem, ", ".join(f"{v:,.2f} {c}" for c, v in totals.items()) or "no sales"))
    payout_text = (f"{dollars(payout[1], payout[2])} for {payout[0]} sales, around {payout[3]:%d %b %Y}"
                   if payout else "nothing owed yet")
    page = f"""<!DOCTYPE html><html lang=en><head><meta charset=utf-8><title>Breakdown sales</title>
<meta name=viewport content="width=device-width,initial-scale=1"><style>
body{{background:#111;color:#ddd;font:16px/1.45 -apple-system,Helvetica,sans-serif;margin:2rem auto;max-width:900px;padding:0 1rem}}
h1{{font-weight:600;margin:0}} h2{{font-size:1rem;color:#9a9;margin:2rem 0 .5rem;text-transform:uppercase;letter-spacing:.05em}}
.big{{display:flex;gap:2.5rem;flex-wrap:wrap;margin:1.5rem 0}} .big div b{{display:block;font-size:2.2rem;color:#fff}}
.dim{{color:#888}} table{{border-collapse:collapse;width:100%}} td,th{{padding:.3rem .6rem;border-bottom:1px solid #2a2a2a;text-align:left}}
th{{color:#888;font-weight:500}} .chart{{display:flex;align-items:flex-end;gap:3px;height:120px;border-bottom:1px solid #333}}
.bar{{flex:1;background:#6b9;min-width:4px}}</style></head><body>
<h1>Breakdown: is it making money?</h1>
<p class=dim>Updated {datetime.now():%a %d %b %Y, %H:%M} on the Mac Mini. {html.escape(status)}</p>
<div class=big><div><b>{units}</b>sold so far</div><div><b>{dollars(rough_usd(money), exact)}</b>to you after Apple's cut</div>
<div><b>{html.escape(payout_text)}</b>next payout (estimate)</div></div>
<h2>Last 30 days</h2><div class=chart>{bars}</div>
<h2>By day</h2>{table(["Day", "Sold", "To you"], [(d, u, dollars(v, e)) for d, u, v, e in day_lines])}
<h2>By country</h2>{table(["Country", "Sold", "To you"], [(k, u, dollars(v, k == "US")) for k, (u, v) in sorted(by_country.items(), key=lambda kv: -kv[1][1])])}
<h2>By device</h2>{table(["Device", "Sold", "To you"], [(k, u, dollars(v, exact)) for k, (u, v) in sorted(by_platform.items(), key=lambda kv: -kv[1][1])])}
<h2>Apple's monthly statements</h2>{table(["Month", "Apple's figure"], statements)}
<p class=dim>Daily numbers come from Apple's daily sales report, posted the morning after (Pacific time). Sales in other
currencies are shown as "about" in dollars until Apple's monthly statement gives the real amount. Payout dates are
estimates: Apple pays about a month after each of its fiscal months closes.</p></body></html>"""
    DASHBOARD.write_text(page)


def post(text):
    sent = subprocess.run([OPENCLAW, "message", "send", "--channel", "discord", "--target", CHANNEL, "--message", text],
                          capture_output=True, text=True, timeout=120)
    if sent.returncode != 0:
        print(f"post failed: {sent.stderr.strip()[:300]}")
    return sent.returncode == 0


def has_sales(rows):
    """True when a day's rows sold (or refunded) a unit or moved any money."""
    units, money = summarise_day(rows)
    return units != 0 or any(abs(v) > 1e-9 for v in money.values())


def announce(days):
    """Post one line for sale days and statements not announced before. Days without sales are never posted."""
    state = json.loads(STATE.read_text()) if STATE.exists() else {"days": [], "months": []}
    # A day counts only when it moved money or units: a report holding nothing but free updates or re-downloads
    # of Breakdown has rows, but posting "0 sold, $0.00" for it would be noise.
    new_days = [d for d in sorted(days) if str(d) not in state["days"] and has_sales(days[d])]
    new_months = [p.stem for p in sorted(MONTHLY.glob("*.json"))
                  if p.stem not in state["months"] and json.loads(p.read_text())]
    if not new_days and not new_months:
        print("nothing new to announce")
        return
    total_units, total_money = summarise_day([r for rows in days.values() for r in rows])
    parts = []
    if new_days:
        units, money = summarise_day([r for d in new_days for r in days[d]])
        when = f"{new_days[0]:%d %b}" if len(new_days) == 1 else f"{new_days[0]:%d %b} to {new_days[-1]:%d %b}"
        parts.append(f"Breakdown {when}: {units} sold, {dollars(rough_usd(money), exact_in_usd(money))} to you; "
                     f"total so far {total_units} sold, {dollars(rough_usd(total_money), exact_in_usd(total_money))}.")
    for month in new_months:
        # Apple's own figure for the month, per currency (the statement is what the payout is built from).
        totals = defaultdict(float)
        for r in json.loads((MONTHLY / f"{month}.json").read_text()):
            totals[r.get("Partner Share Currency") or "?"] += number(r.get("Extended Partner Share"))
        figure = ", ".join(f"{v:,.2f} {c}" for c, v in totals.items())
        parts.append(f"Apple's {datetime.strptime(month, '%Y-%m'):%B} statement for Breakdown: {figure}.")
    if post(" ".join(parts)):
        state["days"] += [str(d) for d in new_days]
        state["months"] += new_months
        STATE.write_text(json.dumps(state, indent=1))
        print("posted:", " ".join(parts))


def watch_review(days):
    """Post when a platform's review state turns into news, and the one-time reminder. Remembers what it said."""
    seen = json.loads(REVIEW_STATE.read_text()) if REVIEW_STATE.exists() else {"states": {}, "reminded": False}
    versions = su.call("GET", f"/v1/apps/{APP_ID}/appStoreVersions?limit=10"
                              "&fields[appStoreVersions]=platform,versionString,appStoreState")["data"]
    # Newest version per platform: Apple lists newest first, so keep the first one seen for each platform.
    latest = {}
    for v in versions:
        latest.setdefault(v["attributes"]["platform"], v["attributes"])
    lines = []
    for platform, v in latest.items():
        key = f"{platform} {v['versionString']}"
        state = v["appStoreState"]
        if seen["states"].get(key) != state and state in REVIEW_NEWS:
            lines.append(f"Breakdown {v['versionString']} for {PLATFORMS.get(platform, platform)}: {REVIEW_NEWS[state]}.")
        seen["states"][key] = state
    if not seen["reminded"] and pacific_today() >= REMIND_ON:
        review = "; ".join(f"{PLATFORMS.get(p, p)} {v['appStoreState'].replace('_', ' ').lower()}" for p, v in latest.items())
        units, money = summarise_day([r for rows in days.values() for r in rows])
        lines.append(f"Reminder, one week since Breakdown went to the App Store. Review: {review}. "
                     f"Sold so far: {units}, {dollars(rough_usd(money), exact_in_usd(money))} to you. "
                     "The featuring nomination is in for 4 January. Sales post here by themselves; nothing for you to do.")
        seen["reminded"] = "pending"
    if lines and not post(" ".join(lines)):
        return  # keep the old memory so the news is posted on the next run instead of lost
    if seen["reminded"] == "pending":
        seen["reminded"] = True
    REVIEW_STATE.write_text(json.dumps(seen, indent=1))
    print("review:", " ".join(lines) or "no news")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--post", action="store_true", help="send the daily Discord line (the launchd job only)")
    parser.add_argument("--day", type=date.fromisoformat, help="fetch this one day again and print Apple's answer")
    args = parser.parse_args()
    for folder in (RAW, DAILY, MONTHLY):
        folder.mkdir(parents=True, exist_ok=True)
    print(time.strftime("%Y-%m-%d %H:%M:%S"), "sales run")
    if args.day:
        print(f"{args.day}: {pull_day(args.day, force=True)}")
    today = pacific_today()
    counts = defaultdict(int)
    day = FIRST_DAY
    while day < today:                       # today's report never exists yet
        counts[pull_day(day)] += 1
        day += timedelta(days=1)
    for month in months_since_start(today):
        counts["month " + pull_month(month)] += 1
    if any("no sales report" in k for k in counts) and (today - FIRST_DAY).days > 21:
        # Three weeks with no report at all means the vendor number or the key's access is wrong, not "no sales".
        print("WARNING: Apple still refuses the vendor number for sales reports; check docs/09-Dec-2026-sales-dashboard.md")
        counts["WARNING vendor number still refused"] += 1
    status = ", ".join(f"{v} {k}" for k, v in sorted(counts.items())) or "no full day since 9 Dec yet"
    print("days/months:", status)
    days = {d: rows for d, rows in load_days().items() if d >= FIRST_DAY}
    write_dashboard(days, months_since_start(today), "Last pull: " + status + ".")
    print("dashboard:", DASHBOARD)
    if args.post:
        announce(days)
        watch_review(days)


if __name__ == "__main__":
    main()
