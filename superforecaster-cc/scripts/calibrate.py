#!/usr/bin/env python3
"""
Brier Score Calibration — Superforecaster Portfolio Agent
Scores resolved probability forecasts. Pure stdlib, no dependencies.
Usage: python3 scripts/calibrate.py
"""

import json
import os
import statistics
from datetime import datetime

LEDGER_PATH = os.path.join(os.path.dirname(__file__), '..', 'state', 'forecast_ledger.json')


def load_ledger():
    if not os.path.exists(LEDGER_PATH):
        return []
    with open(LEDGER_PATH) as f:
        return json.load(f)


def save_ledger(ledger):
    os.makedirs(os.path.dirname(LEDGER_PATH), exist_ok=True)
    with open(LEDGER_PATH, 'w') as f:
        json.dump(ledger, f, indent=2)


def brier_score(probability: float, outcome: int) -> float:
    """Lower is better. 0 = perfect, 1 = perfectly wrong, 0.25 = random."""
    return (probability - outcome) ** 2


def add_forecast(ticker: str, claim: str, probability: float, resolves: str):
    """Add a new forecast to the ledger."""
    ledger = load_ledger()
    entry = {
        "id": len(ledger) + 1,
        "ticker": ticker,
        "claim": claim,
        "probability": probability,
        "resolves": resolves,
        "created": datetime.today().strftime('%Y-%m-%d'),
        "outcome": None,
        "brier": None,
        "resolved_date": None
    }
    ledger.append(entry)
    save_ledger(ledger)
    print(f"Added forecast #{entry['id']}: {ticker} — {claim} (P={probability:.0%}, resolves {resolves})")


def resolve_forecast(forecast_id: int, outcome: int):
    """Resolve a forecast. outcome: 1 = happened, 0 = did not happen."""
    ledger = load_ledger()
    for entry in ledger:
        if entry['id'] == forecast_id:
            entry['outcome'] = outcome
            entry['brier'] = brier_score(entry['probability'], outcome)
            entry['resolved_date'] = datetime.today().strftime('%Y-%m-%d')
            save_ledger(ledger)
            print(f"Resolved #{forecast_id}: outcome={outcome}, Brier={entry['brier']:.4f}")
            return
    print(f"Forecast #{forecast_id} not found.")


def print_report():
    """Print calibration report for all resolved forecasts."""
    ledger = load_ledger()
    resolved = [e for e in ledger if e['outcome'] is not None]
    pending = [e for e in ledger if e['outcome'] is None]

    print(f"\n{'='*60}")
    print(f"SUPERFORECASTER CALIBRATION REPORT")
    print(f"Generated: {datetime.today().strftime('%Y-%m-%d')}")
    print(f"{'='*60}")
    print(f"Total forecasts: {len(ledger)} | Resolved: {len(resolved)} | Pending: {len(pending)}")

    if resolved:
        scores = [e['brier'] for e in resolved]
        mean_brier = statistics.mean(scores)
        print(f"\nMean Brier Score: {mean_brier:.4f}")
        print(f"  (0.00 = perfect | 0.25 = random | 1.00 = perfectly wrong)")

        print(f"\n{'ID':<4} {'Ticker':<8} {'P':>5} {'Out':>4} {'Brier':>7}  Claim")
        print("-" * 70)
        for e in sorted(resolved, key=lambda x: x['resolved_date'], reverse=True):
            print(f"{e['id']:<4} {e['ticker']:<8} {e['probability']:>4.0%} {e['outcome']:>4}  "
                  f"{e['brier']:>6.4f}  {e['claim'][:45]}")

    if pending:
        print(f"\nPENDING FORECASTS ({len(pending)}):")
        print(f"{'ID':<4} {'Ticker':<8} {'P':>5} {'Resolves':<12}  Claim")
        print("-" * 70)
        for e in sorted(pending, key=lambda x: x['resolves']):
            print(f"{e['id']:<4} {e['ticker']:<8} {e['probability']:>4.0%} {e['resolves']:<12}  "
                  f"{e['claim'][:45]}")


if __name__ == '__main__':
    import sys

    if len(sys.argv) == 1:
        print_report()

    elif sys.argv[1] == 'add':
        # Usage: python3 calibrate.py add TICKER "claim text" 0.75 "2026-12-31"
        if len(sys.argv) != 6:
            print("Usage: calibrate.py add TICKER 'claim' probability 'YYYY-MM-DD'")
            sys.exit(1)
        add_forecast(sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5])

    elif sys.argv[1] == 'resolve':
        # Usage: python3 calibrate.py resolve 3 1
        if len(sys.argv) != 4:
            print("Usage: calibrate.py resolve FORECAST_ID OUTCOME(0|1)")
            sys.exit(1)
        resolve_forecast(int(sys.argv[2]), int(sys.argv[3]))

    else:
        print("Commands: (no args) = report | add | resolve")
