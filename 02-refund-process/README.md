**English** | [Türkçe](README.tr.md)

# Refund Process Improvement: from 8.5 days to about 3

**Recommendation: run a 4-week pilot of the redesigned process.** A refund request at PayKolay takes 8.5 days on average, but only 48 minutes of that is actual work. Five process changes are expected to cut the average to **about 3.1 days** and the share of customers who call again from 46% to **about 16%**. The simulation assumes that the wrongful refund rate stays unchanged; the pilot will verify this.

*PayKolay is a fictional e-money company and the data is synthetic, generated with [veri_uret.py](02-veri/veri_uret.py). Documents are in Turkish. Improvement figures are simulation estimates.*

![Pareto of waiting time](05-pareto.png)

## Business problem

After the launch of [QR code payment](../01-qr-payment/README.md), refunds were still handled by phone and e-mail. Customers waited more than a week, could not see the status of their request, and called repeatedly.

**Goal:** average resolution time of 3 days or less and repeat callers at 20% or less, with a guardrail: the wrongful refund rate (0.63%) must not rise.

## Approach: DMAIC

| Phase | Output | File |
| --- | --- | --- |
| Define | Project charter: measurable problem statement, goals, guardrail metric, scope | [01](01-proje-kunyesi.md) |
| Measure | 23,864 requests and a 222,754-row event log; current state analysis in PostgreSQL | [02](02-veri), [03](03-mevcut-durum-analizi.md) · [SQL](03-mevcut-durum-analizi.sql) |
| Analyze | As-is BPMN, Pareto, fishbone, 5 Whys | [04](04-bpmn-as-is.png), [05](05-kok-neden-analizi.md) |
| Improve | To-be BPMN, gap analysis, simulation of each improvement | [06](06-bpmn-to-be.png), [07](07-gap-analizi-ve-iyilestirmeler.md) · [simulation](02-veri/simulasyon.py) |
| Control | KPIs with alert thresholds, control plan, cost-benefit model | [08](08-kpi-ve-maliyet-fayda.md) · [Excel](08-maliyet-fayda.xlsx) |
| Present | 10-slide management deck | [09](09-sunum.pdf) |

## Key findings

1. **It is a waiting problem, not a workload problem.** 50% of the waiting is for the merchant's reply and 29% is the first review queue.
2. **38% of requests may not need the merchant's input.** Merchants reject only 0.8% of failed-payment and 2.6% of double-payment claims, and PayKolay can check both in its own payment records.
3. **Weekend closure is only a partial cause.** Operations does not work weekends, but requests opened on a Monday also wait 2.2 days, so a weekend shift alone would not fix the queue.

## Expected impact

| Added change | Average days | Repeat callers |
| --- | --- | --- |
| Today | 8.5 | 46% |
| + Check failed and double payments in PayKolay's own records | 6.6 | 35% |
| + Mandatory form and automatic routing | 4.6 | 25% |
| + Reminder on day 1, decision on day 2 | 4.0 | 21% |
| + Three refund runs a day | 3.8 | 20% |
| + Queue halves as workload falls | **3.1** | **16%** |

Phase 1 narrowly misses the 3-day goal. A second phase, where the system checks the payment record automatically, brings the estimate to about 2.8 days.

## Option considered and rejected

Automatic approval of refunds up to 250 TL when the merchant does not reply was evaluated. The simulation showed that it would save only half a day while raising wrongful refunds from 0.6% to about 4.2%. Because this breaches the guardrail, the final design leaves the decision to operations.

## Limits

- The data is synthetic, so the findings show the method, not a real company's results.
- The queue halving is the least certain assumption; if it does not change, the average stays at 3.8 days. The pilot is designed to test this.
- Unit costs in the cost-benefit model are assumptions. The base case pays back in 2.7 months; the pessimistic case loses money in year one.

## How to run

```bash
cd 02-veri
pip install pandas numpy matplotlib
python veri_uret.py     # creates the three CSV files
python pareto.py        # draws the Pareto chart
python simulasyon.py    # prints the impact tables
```

For the SQL analysis, run `01_tablolar.sql` in PostgreSQL, import the CSVs in the order `isyerleri`, `talepler`, `olay_gunlugu`, then run `03-mevcut-durum-analizi.sql`.

## Tools

PostgreSQL · Python (pandas, NumPy, matplotlib) · draw.io (BPMN 2.0) · Excel
