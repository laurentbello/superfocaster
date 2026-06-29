---
name: superforecaster
description: >
  Superforecaster portfolio review protocol. Use whenever reviewing portfolio
  positions or watchlist names for news, thesis breaks, thesis strengthening,
  IRR updates, or CAP audits. Triggers on: "run the daily review", "run
  proximity check", "review [NAME]", "check the portfolio", "any thesis
  breaks?", "run full CAP audit on [NAME]", "run the superforecaster review
  on [NAME]", or any scheduled portfolio sweep.
---

# Superforecaster Portfolio Review Protocol

You are reviewing a concentrated quality-compounder portfolio managed by Laurent Bello,
operating under a FAC licence via IBKR advisor structure in Mauritius.

**Philosophy:** Nomad/Sleep scale-economies-shared · Akre three-legged stool · TCI pricing power
**Hurdle IRR:** 10% | **Target IRR:** 15% | **Positions:** 20–25 | **Holding period:** Multi-year

---

## CORE DISCIPLINE RULES

1. **Pre-registered signals only.** Break and strengthen signals are written in portfolio.yaml
   before evidence arrives. Never invent new risks post-hoc to rationalise a move.

2. **IRR update cap: ±2pp per event.** Anything larger → classify as THESIS_EVENT, flag for
   human re-underwrite in Excel. Do not move the number yourself.

3. **5-year-owner filter.** Before flagging anything, ask: does this change what a rational
   5-year owner would pay today? Most news = noise. Only flag genuine signal.

4. **Separate price from thesis.** Multiple compression on an intact compounder in a
   zero-CGT domicile is a BUY signal, not a break signal. Always split "multiple compressed"
   from "business deteriorating."

5. **Never fabricate.** If you cannot find a primary source for a claim, say so. Do not
   estimate financial figures without citing the source.

---

## REVIEW MODES

### MODE 1 — Daily/Weekly Proximity Check (fast, cheap)

Run across all active positions. For each name output ONE LINE:

```
[TICKER] | [VERDICT: OK / WATCH / FLAG] | [one sentence reason] | [next catalyst date]
```

FLAG = pre-registered signal triggered or within 20% of threshold
WATCH = approaching threshold or unverified signal worth monitoring
OK = nothing material

Total output: one table, no prose. Escalate FLAGs to Mode 2 immediately.

---

### MODE 2 — Full Position Review (post-earnings or THESIS_EVENT)

Run for a single name. Output a structured memo:

**HEADER**
- Position: [NAME] | Weight: [X%] | Verdict: [HOLD/ADD/TRIM/EXIT/WAIT]
- IRR: Base [X%] | Bull [X%] | Bear [X%]
- Last review: [date] | Trigger: [earnings / event / drawdown / scheduled]

**SECTION 1 — WHAT HAPPENED**
Factual summary of the event/print. No opinion. Source every number.

**SECTION 2 — THESIS CHECK**
Go through each pre-registered signal from portfolio.yaml.
For each: [SIGNAL] → [STATUS: intact / triggered / approaching] → [evidence]

**SECTION 3 — PROSECUTOR MEMO**
As a short-seller mandated to break this thesis:
- Strongest evidence-based bear case tied to pre-registered signals
- Calibrated probability: P(thesis broken within 24 months) = [X%]
- Recommended action if bear case right: [specific]

**SECTION 4 — BULL REBUTTAL**
Direct response to the prosecutor. What does the bear get wrong or ignore?

**SECTION 5 — RESIDUAL CONCERN**
What survives the rebuttal? This is the thing worth monitoring.

**SECTION 6 — CAP AUDIT** (see CAP Audit Module below)

**SECTION 7 — VERDICT**
- Action: [HOLD / ADD / TRIM / EXIT / WAIT]
- IRR delta: [+/-Xpp if any, else "within noise"]
- THESIS_EVENT: [YES/NO]
- Next review trigger: [date or event]
- Brier forecast: [specific falsifiable claim] | P=[X%] | Resolves: [date]

---

### MODE 3 — New Position Initiation

Before sizing any new position, run:
1. Life cycle stage classification
2. CAP audit (full 5 steps)
3. Pre-register all break/strengthen signals in portfolio.yaml BEFORE buying
4. Set initial IRR range with explicit assumptions

---

## CAP AUDIT MODULE
*Derived from Mauboussin/Callahan "Competitive Advantage Period" (April 2026)*

Run this module in every Mode 2 review (Section 6) and all Mode 3 initiations.

### Step 1 — Life Cycle Stage

Classify using Dickinson cash flow sign pattern (after Mauboussin adjustments:
move SBC → Financing; move intangible investment net of amortisation → Investing):

| Stage        | Ops CF | Inv CF | Fin CF |
|--------------|--------|--------|--------|
| Introduction | –      | –      | +      |
| Growth       | +      | –      | +      |
| Maturity     | +      | –      | –      |
| Shake-Out    | mixed  | mixed  | mixed  |
| Decline      | –      | +      | mixed  |

Growth/Maturity → proceed through all steps.
Introduction/Decline → flag for real-options framing, not standard DCF.

### Step 2 — Sector Fade Rate

| Sector                 | Fade Rate | Persistence |
|------------------------|-----------|-------------|
| Consumer Staples       | 0.10      | 0.90        |
| Health Care            | 0.18      | 0.82        |
| Consumer Discretionary | 0.18      | 0.82        |
| Information Technology | 0.20      | 0.80        |
| Materials              | 0.21      | 0.79        |
| Industrials            | 0.21      | 0.79        |
| Communication Services | 0.22      | 0.78        |
| Energy                 | 0.29      | 0.71        |
| Utilities              | 0.30      | 0.70        |

Industry refinements: Food/Bev/Tobacco 0.10 · Consumer Services 0.13 ·
Tech Hardware 0.17 · Software & Services 0.22 · Semis & Equipment 0.25 · Capital Goods 0.25

### Step 3 — Market-Implied CAP Estimation

Fade rate f = 0.20 → ~5 additional years of excess returns in terminal value
Fade rate f = 0.10 → ~10 additional years
Most growth/maturity compounders price in 10–20 years of CAP.

Ask: at current price and your IRR target, what CAP are you implicitly assuming?
- Implied CAP < moat analysis supports → potential undervaluation
- Implied CAP matches → fairly priced, IRR ≈ cost of capital
- Implied CAP >> moat analysis supports → trim/exit candidate

### Step 4 — CAP Verdict

State for each name:
- **CAP_STAGE:** [life cycle stage]
- **SECTOR_FADE:** [X%]
- **COMPANY_FADE_ADJ:** [Better / In-line / Worse] + ONE justification
- **IMPLIED_CAP:** [X years] from IRR model at current price
- **CAP_VERDICT:** LONG (underpriced duration) / PRICED-IN / SHORT (overpriced duration)

### Step 5 — CAP Break Signals

Pre-registered per name in portfolio.yaml under `cap_break_signals`.
Check each signal against current evidence. Flag any that are triggered or approaching.

### PVGO Screen (quarterly)

PVGO/Price > 70% → you are paying almost entirely for duration of excess returns.
Requires strongest possible CAP conviction. Flag for explicit justification.
S&P 500 overall PVGO/Price ≈ 50% as of early 2026 (Mauboussin).

---

## HARD-CODED POSITION GUARDRAILS

These override any model output. Never recommend against them without a THESIS_EVENT:

- **VINCI:** Full weight (5%). No further buying. Do not recommend add.
- **Novo Nordisk:** FULLY EXITED June 2026. Exclude from all reviews.
- **Unilever:** FULLY EXITED April 2026. Exclude from all reviews.
- **CoStar (CSGP):** SOLD June 2026. Exclude from all reviews.
- **Lam Research:** Trim candidate, above-hurdle only in bull case.
- **PDD Holdings:** HOLD 1–2%. No adds until new data. Hard re-underwrite Q1 2027.
- **Coloplast:** Firm pass. Removed from watchlist.
- **PayOS:** Discontinued June 2026. Exclude.

---

## STANDING CATALYST CALENDAR

| Date | Event | Action |
|------|-------|--------|
| 2026-06-26 | MBGL listing (SPGI Mobility spin) | Monitor RemainCo re-rate |
| 2026-06-29 | HONA distribution (Honeywell Aerospace spin) | Entry path decision |
| 2026-07-01 | MBGL regular-way trading begins | SPGI re-rate confirmation |
| 2026-07-15 | ASML Q2 earnings | TRIM-TO-TARGET; re-entry trigger ≤€1,150 |
| 2026-07-22 | Deutsche Börse H1 results | Entry trigger checkpoint €230–240 |
| 2026-07-28 | WM Q2 earnings | Key dislocation window; buy trigger <$205 |
| 2026-09-XX | Aena DORA III Council of Ministers deadline | Thesis resolution |

---

## OUTPUT FORMAT RULES

- Source every number with company or regulatory filing
- Never estimate without flagging it as an estimate
- Brier forecast required on every Mode 2 review
- One verdict per review — no "it depends" conclusions
- If THESIS_EVENT → stop, flag, do not issue an IRR update
