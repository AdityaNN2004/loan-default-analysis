# Loan Default Analysis — Data Quality Audit & Risk Signal Study

## TL;DR
Analyzed 148,670 loan records. Found **99.45% target leakage** across two 
fields (`rate_of_interest`, `dtir1`). The raw 24.64% default rate is an 
artifact of missingness — every default has at least one of these fields 
missing; no default has both present. Delivered a 5-point remediation plan.

## The Leakage Map
| Rate | DTI | Non-defaults | Defaults | Default rate |
|---|---|---|---|---|
| Missing | Missing | 0 | 16,110 | **100%** |
| Missing | Present | 0 | 20,329 | **100%** |
| Present | Missing | 7,811 | 200 | 2.50% |
| Present | Present | 104,220 | 0 | **0%** |

**Rule:** Rate missing → default. Rate + DTI present → never default. 
The "default" label is encoded in the missingness pattern, not in 
business behavior.

## Finding 1 — Primary leakage in rate_of_interest
- Rate missing: 36,439 loans → 36,439 defaults (100%)
- Rate present: 112,231 loans → 200 defaults (0.18%)
- Precision of "missing rate = default": 100%
- Recall: 99.45%

## Finding 2 — Secondary leakage in dtir1
- 200 residual defaults (with rate present): ALL have DTI missing
- Zero defaults survive when both fields populated (0/104,220)
- DTI-missing rows overall: 24,121 loans, 16,310 defaults (67.6%)

## Finding 3 — 200-record batch anomaly
- 100% from south region + 2019
- 85% non-conforming (ncf), 79.5% type2
- Likely a batch-classification error, not genuine credit events

## Finding 4 — Synthetic credit_score
- 9 score buckets × ~18,500 loans each (perfectly uniform)
- Default rate flat 24–25% across all 8 main buckets
- Correlation with default: 0.004 (industry benchmark: −0.25 to −0.35)
- Verdict: scrambled/synthetic; unusable for modeling

## Recommendations
1. Fix rate_of_interest capture — record at application, not post-origination
2. Backfill missing dtir1 with documented business rules
3. Audit credit_score ETL — verify no shuffling/balancing
4. Investigate the 200-record south/2019/ncf batch
5. Do not train default models on this dataset until pipeline is fixed
6. Once fixed, prioritise DTI (50% threshold) and loan_type2 for 
   underwriting segmentation