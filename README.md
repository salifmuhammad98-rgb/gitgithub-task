# SQE Refactoring & Git/GitHub Practical Assignment

This repository tracks the before-and-after progression of three Python examples using Git commits:

1. **`Legacy Code`** — original code examples placed in `legacy/`.
2. **`Refactored Code`** — improved, cleaner versions to be added in `refactored/` in the next commit.

## Current Structure (Legacy Stage)

```text
gitgithub-task/
├── .gitignore
├── README.md
└── legacy/
    ├── price_with_tax.py
    ├── shipping_cost.py
    └── student_report.py
```

## Examples

- `legacy/price_with_tax.py` — computes item subtotal plus 17% tax using cryptic variable names and a hard-coded tax rate.
- `legacy/shipping_cost.py` — computes city shipping fees with an `if/elif/else` chain and hard-coded amounts.
- `legacy/student_report.py` — prints student subject pass/fail status, total marks, and percentage with duplicated conditional blocks and magic numbers.
