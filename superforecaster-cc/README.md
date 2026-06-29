# superforecaster-cc

Concentrated quality-compounder portfolio monitoring agent.
Built on Claude Code — no paid API layer, uses your existing Pro/Max subscription.

## What it does

- Daily proximity check across all positions (fast, one-line-per-name output)
- Full prosecutorial review post-earnings or on THESIS_EVENT
- CAP audit (Mauboussin framework) embedded in every full review
- Brier-scored probability forecasts for calibration over time
- Adversarial prosecutor/judge architecture — bear case forced before verdict

## Setup

### 1. Clone or copy this project to your machine

```bash
# If pushing to GitHub first (recommended):
cd superforecaster-cc
git init && git add . && git commit -m "initial setup"
gh repo create superforecaster-cc --private --push --source=.

# Then on any machine:
gh repo clone yourusername/superforecaster-cc
```

### 2. Install Claude Code if not already installed

```bash
npm install -g @anthropic-ai/claude-code
```

### 3. Run it

```bash
cd superforecaster-cc
claude
```

Then trigger with natural language:
```
> run the daily proximity check
> run the superforecaster review on WM
> any thesis breaks this week?
> run full CAP audit on SPGI
> review ASML ahead of Q2 earnings
```

## Project structure

```
superforecaster-cc/
├── .claude/
│   └── skills/
│       └── superforecaster/
│           └── SKILL.md          ← methodology (auto-loads in this project)
├── config/
│   └── portfolio.yaml            ← thesis registry, break/strengthen signals
├── scripts/
│   └── calibrate.py              ← Brier score tracking (stdlib only)
├── state/
│   └── forecast_ledger.json      ← auto-created on first forecast
└── reports/                      ← agent writes review memos here
```

## Brier score tracking

After each review the agent emits a falsifiable forecast. Record it manually:

```bash
python3 scripts/calibrate.py add WM "Core price >4.5% in Q2 2026" 0.75 "2026-07-28"
python3 scripts/calibrate.py report
python3 scripts/calibrate.py resolve 1 1   # 1 = happened, 0 = did not happen
```

## Catalyst calendar (as of June 2026)

| Date       | Event                          | Action                        |
|------------|--------------------------------|-------------------------------|
| 2026-06-26 | MBGL listing (SPGI Mobility)   | Monitor RemainCo re-rate      |
| 2026-06-29 | HONA spin distribution         | Entry decision                |
| 2026-07-15 | ASML Q2 earnings               | TRIM-TO-TARGET; re-entry ≤€1,150 |
| 2026-07-22 | Deutsche Börse H1 results      | Entry trigger €230-240        |
| 2026-07-28 | WM Q2 earnings                 | Buy trigger <$205             |
| 2026-09-XX | Aena DORA III decision         | Thesis resolution             |

## Hard guardrails (never override without explicit re-underwrite)

- VINCI: full weight 5%, no further buying
- Novo Nordisk: exited June 2026, exclude from all reviews
- Unilever: exited April 2026, exclude from all reviews
- CoStar: sold June 2026, exclude
- PDD: hold 1-2%, no adds until Q1 2027 re-underwrite
