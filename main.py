#!/usr/bin/env python3
"""Total up recurring subscriptions and show what they cost per year.

Reads data/subscriptions.csv, normalises every billing cycle to a monthly
and annual figure, prints the total spend and each subscription ranked by
annual cost.

Usage:
    python main.py

Reads: data/subscriptions.csv
Columns: name, cost, billing_cycle, category

Standard library only.
"""

import csv
import os
import sys

DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data", "subscriptions.csv"
)

# Multiplier to turn one charge into a per-year figure.
CYCLES = {
    "weekly": 52.0,
    "monthly": 12.0,
    "quarterly": 4.0,
    "yearly": 1.0,
}

FLAG_ABOVE_ANNUAL = 100.0


def load_subscriptions(path):
    """Return a list of subscription dicts. Empty on failure."""
    if not os.path.exists(path):
        print("Data file not found: %s" % path)
        print("Add your subscriptions to it. See README.md for the format.")
        return []
    subs = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            name = (row.get("name") or "").strip()
            cycle = (row.get("billing_cycle") or "").strip().lower()
            if not name:
                continue
            try:
                cost = float(row.get("cost"))
            except (TypeError, ValueError):
                continue
            if cycle not in CYCLES:
                continue
            subs.append(
                {
                    "name": name,
                    "cost": cost,
                    "cycle": cycle,
                    "annual": cost * CYCLES[cycle],
                    "category": (row.get("category") or "Uncategorised").strip(),
                }
            )
    return subs


def main():
    subs = load_subscriptions(DATA_FILE)
    if not subs:
        print("No subscriptions to audit. The data file is empty or unreadable.")
        return 0

    total_annual = sum(s["annual"] for s in subs)
    total_monthly = total_annual / 12.0

    print("Subscription Audit")
    print("-" * 60)
    print("Subscriptions found: %d" % len(subs))
    print("Total per month:     $%s" % format(total_monthly, ",.2f"))
    print("Total per year:      $%s" % format(total_annual, ",.2f"))
    print("That is per day:     $%s" % format(total_annual / 365.0, ",.2f"))

    subs.sort(key=lambda s: s["annual"], reverse=True)

    print()
    print("%-26s %-10s %12s %12s" % ("Name", "Category", "Per month", "Per year"))
    print("-" * 60)
    for s in subs:
        print(
            "%-26s %-10s %12s %12s"
            % (
                s["name"][:26],
                s["category"][:10],
                "$%s" % format(s["annual"] / 12.0, ",.2f"),
                "$%s" % format(s["annual"], ",.2f"),
            )
        )

    flagged = [s for s in subs if s["annual"] > FLAG_ABOVE_ANNUAL]
    if flagged:
        print()
        print("Over $%s a year (%d):" % (format(FLAG_ABOVE_ANNUAL, ",.0f"), len(flagged)))
        for s in flagged:
            print("  - %s: $%s/yr" % (s["name"], format(s["annual"], ",.2f")))

    print()
    print("Cancel one $15/month subscription and you keep $180 a year.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
