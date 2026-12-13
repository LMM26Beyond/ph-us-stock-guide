"""Settings shared by the fetchers and the analysis."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
REPORTS_DIR = ROOT / "reports"

MARKETS = ("ph", "us")

# Market indexes kept alongside the stocks (Yahoo Finance symbols).
INDEXES = {
    "ph": {"PSEI": "PSEI.PS"},
    "us": {"SPX": "^GSPC", "NDX": "^IXIC", "DJI": "^DJI", "RUT": "^RUT", "VIX": "^VIX"},
}
# The index each market's stocks are compared against.
BENCHMARK = {"ph": "PSEI", "us": "SPX"}

# How far back the first download goes.
PH_START = "2000-01-01"
US_START_YEARS = 10

# Stocks trading less than this on average per day (in local currency,
# 20-day average of price x volume) are left out of buy recommendations.
MIN_DAILY_VALUE = {"ph": 5_000_000, "us": 5_000_000}

# What the PSE buy list does when an outside shock is on (stockguide/macro.py):
#   "warn"            show the warning only; the lists stay as they are
#   "keep_defensive"  sell everything except mining, power and food stocks; buy only those (chosen)
#   "sell_all"        sell everything; buy nothing until the shock clears
SHOCK_MODE = "keep_defensive"
DEFENSIVE = ("Mining", "Electricity", "Food")   # PSE subsectors that fell least in past shocks
