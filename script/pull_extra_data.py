"""Pull extra pregame data from the College Football Data (CFBD) API.

Writes three files to data/:
  lines.csv     betting line per game (spread and over/under, median across providers)
  rankings.csv  AP Top 25 rank by week
  talent.csv    team talent composite by season

Usage (your API key stays in your terminal, never in the code):
  export CFBD_API_KEY="your-key-here"        # Windows PowerShell: $env:CFBD_API_KEY="your-key-here"
  python3 script/pull_extra_data.py
"""
import os
import sys
import time

import pandas as pd
import requests

KEY = os.environ.get("CFBD_API_KEY")
if not KEY:
    sys.exit("Set CFBD_API_KEY first (see the top of this file).")

BASE = "https://api.collegefootballdata.com"
HEAD = {"Authorization": f"Bearer {KEY}", "Accept": "application/json"}
YEARS = [2024, 2025]
OUT = os.path.join(os.path.dirname(__file__), "..", "data")


def get(path, **params):
    r = requests.get(BASE + path, headers=HEAD, params=params, timeout=60)
    if r.status_code != 200:
        sys.exit(f"{path} {params} -> HTTP {r.status_code}: {r.text[:200]}")
    time.sleep(0.3)
    return r.json()


# 1. Betting lines (known before kickoff)
rows = []
for y in YEARS:
    for g in get("/lines", year=y, seasonType="regular"):
        for ln in g.get("lines", []):
            rows.append({"id": g["id"], "season": g["season"], "week": g["week"],
                         "homeTeam": g["homeTeam"], "awayTeam": g["awayTeam"],
                         "provider": ln.get("provider"), "spread": ln.get("spread"),
                         "overUnder": ln.get("overUnder")})
lines = pd.DataFrame(rows)
for c in ["spread", "overUnder"]:
    lines[c] = pd.to_numeric(lines[c], errors="coerce")
lines = (lines.groupby(["id", "season", "week", "homeTeam", "awayTeam"], as_index=False)
              .agg(spread=("spread", "median"), overUnder=("overUnder", "median")))
lines.to_csv(os.path.join(OUT, "lines.csv"), index=False)
print("lines.csv", lines.shape)

# 2. AP Top 25 by week
rows = []
for y in YEARS:
    for wk in get("/rankings", year=y, seasonType="regular"):
        for poll in wk.get("polls", []):
            if poll.get("poll") == "AP Top 25":
                for rk in poll.get("ranks", []):
                    rows.append({"season": wk["season"], "week": wk["week"],
                                 "school": rk["school"], "rank": rk["rank"]})
rank = pd.DataFrame(rows)
rank.to_csv(os.path.join(OUT, "rankings.csv"), index=False)
print("rankings.csv", rank.shape)

# 3. Team talent composite
rows = []
for y in YEARS:
    for t in get("/talent", year=y):
        rows.append({"season": y, "school": t["school"], "talent": float(t["talent"])})
talent = pd.DataFrame(rows)
talent.to_csv(os.path.join(OUT, "talent.csv"), index=False)
print("talent.csv", talent.shape)
