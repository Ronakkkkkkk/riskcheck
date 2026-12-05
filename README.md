# RiskCheck: Simple Project Risk Assessment

A small Python tool that checks whether an investment is worth the risk, using three standard corporate risk techniques.

## What it does
1. **Risk register:** scores each risk as Likelihood x Impact (1 to 5) and labels it High, Medium, or Low.
2. **Scenario analysis:** computes NPV for Best, Base, and Worst cases and a probability-weighted expected NPV.
3. **Break-even:** finds the minimum yearly profit needed for NPV = 0.

## Concepts
| Concept | Formula |
|---|---|
| Risk score | Likelihood x Impact |
| NPV | Sum of Profit / (1 + r)^t, minus investment |
| Expected NPV | Sum of Probability x NPV |
| Break-even profit | Investment / annuity factor |

## Sample output
- Best / Base / Worst NPV: about +516,300 / +137,200 / -620,900
- Expected NPV: about +42,500
- Break-even yearly profit: about 263,800
- Decision: GO, but risky (worst case loses most of the investment)

![output](images/output.png)

## How to run
```bash
pip install -r requirements.txt
python risk_check.py
```

## Limitations
- Inputs are illustrative, not real company data.
- Risk level cutoffs (15 and 8) are a common convention, not a fixed standard.
- Yearly profit is assumed constant across all 5 years.

## Tech stack
Python, Pandas