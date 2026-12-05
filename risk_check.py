import pandas as pd

# ---------- 1. Risk register: score = likelihood x impact (each 1 to 5) ----------
risks = pd.DataFrame({
    "Risk":       ["Demand falls short", "Raw material price rise",
                   "Supplier disruption", "Key staff leaves"],
    "Likelihood": [4, 3, 2, 3],
    "Impact":     [4, 4, 5, 2],
    "Control":    ["Pre-orders", "Fixed-price contract",
                   "Second supplier", "Succession plan"],
})
risks["Score"] = risks["Likelihood"] * risks["Impact"]
risks["Level"] = risks["Score"].apply(
    lambda s: "High" if s >= 15 else "Medium" if s >= 8 else "Low")

print("RISK REGISTER")
print(risks.sort_values("Score", ascending=False).to_string(index=False))

# ---------- 2. Scenario analysis ----------
INVEST = 1_000_000   # upfront cost
RATE = 0.10          # discount rate
YEARS = 5

def npv(yearly_profit):
    return -INVEST + sum(yearly_profit / (1 + RATE) ** t for t in range(1, YEARS + 1))

scen = pd.DataFrame({
    "Yearly_profit": [400_000, 300_000, 100_000],
    "Probability":   [0.25, 0.50, 0.25],
}, index=["Best", "Base", "Worst"])

scen["NPV"] = scen["Yearly_profit"].apply(npv)
expected_npv = (scen["NPV"] * scen["Probability"]).sum()

print("\nSCENARIOS")
print(scen.round(0).to_string())
print(f"\nExpected NPV (probability weighted): {expected_npv:,.0f}")

# ---------- 3. Break-even: minimum yearly profit for NPV = 0 ----------
annuity = sum(1 / (1 + RATE) ** t for t in range(1, YEARS + 1))
breakeven = INVEST / annuity
print(f"Break-even yearly profit: {breakeven:,.0f}")

# ---------- Decision ----------
print("\nDECISION:", "GO" if expected_npv > 0 else "NO GO",
      "| Worst case loss:", f"{scen.loc['Worst', 'NPV']:,.0f}")