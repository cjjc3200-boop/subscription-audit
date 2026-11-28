# Subscription Audit

Adds up every subscription you pay for and shows what it actually costs you per year.

## What it does

1. Reads your subscriptions from `data/subscriptions.csv`.
2. Converts each to a **monthly** and **annual** cost (handles weekly, monthly, quarterly and yearly billing).
3. Prints the total annual spend, the cost per day, and each subscription ranked by annual cost.
4. Flags anything that costs more than a threshold you set.

Most people guess their subscription total at about half the real number. The point of this script is the number it prints.

## How to run it

Standard library only — no installs:

```bash
python main.py
```

Python 3.7+.

## Build your own list

Open `data/subscriptions.csv` and replace the sample rows with your real subscriptions. Check your bank statement for the recurring charges you forgot about — that's where the surprises are.

```
name,cost,billing_cycle,category
Netflix,15.49,monthly,Streaming
```

Valid `billing_cycle` values: `weekly`, `monthly`, `quarterly`, `yearly`.

## Changing the threshold

At the top of `main.py`:

```python
FLAG_ABOVE_ANNUAL = 100.0   # flag anything over this per year
```

## Files

```
subscription-audit/
├── README.md
├── main.py
└── data/
    └── subscriptions.csv
```
