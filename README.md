# SQE Refactoring & Git/GitHub Practical Assignment

This repository tracks the before-and-after progression of three Python examples across two Git commits:

1. **`Legacy Code`** — original code examples in `legacy/` (preserved unchanged).
2. **`Refactored Code`** — improved, cleaner versions added in `refactored/`.

## Project Structure

```text
gitgithub-task/
├── .gitignore
├── README.md
├── legacy/
│   ├── price_with_tax.py
│   ├── shipping_cost.py
│   └── student_report.py
└── refactored/
    ├── price_with_tax.py
    ├── shipping_cost.py
    └── student_report.py
```

## Summary of Refactoring Techniques Applied

| File | Legacy Code Problems | Refactoring Techniques Used |
| --- | --- | --- |
| `price_with_tax.py` | Cryptic names (`f`, `p`, `q`, `t`), magic number `0.17`, reused variable `t` | Rename Method/Variable, Replace Magic Number with Constant (`TAX_RATE`), extract `tax_amount`, optional `tax_rate` parameter, type hints |
| `shipping_cost.py` | Hard-coded `if/elif/else` chain mixing data and logic, magic fallback `400` | Replace Conditional with Data Lookup (`SHIPPING_RATES` dictionary), Replace Magic Number with Constant (`DEFAULT_RATE`, `SAMPLE_CITIES`), type hints |
| `student_report.py` | Repeated pass/fail `if/else` blocks, cryptic names (`show`, `n`, `a`, `b`, `c`, `t`), magic numbers `50` and `300` | Extract Method (`get_status`, `calculate_percentage`), Remove Duplicate Code (loop with `enumerate`), Rename Method/Variable, Replace Magic Number with Constant (`PASS_MARK`, `MAX_MARKS_PER_SUBJECT`, `TOTAL_MARKS`), type hints |

## Verification

Run each script directly with Python 3:

```powershell
python legacy/price_with_tax.py
python refactored/price_with_tax.py
python legacy/shipping_cost.py
python refactored/shipping_cost.py
python legacy/student_report.py
python refactored/student_report.py
```
