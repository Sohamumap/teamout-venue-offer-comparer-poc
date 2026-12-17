import json
from compare import compare
d = json.load(open("data/offers.json"))
rows = compare(d["offers"], d["scenarios"], d["nights"], cancel_days=75)
print(f"{'hotel':22} {'rate':>5} {'expected':>10} " + " ".join(f"{s['name']:>12}" for s in d["scenarios"]) + f" {'penalties@low':>14} {'cancel@75d':>11}")
for r in rows:
    print(f"{r['hotel']:22} {r['headline_rate']:>5} {r['expected']:>10,.0f} " + " ".join(f"{v:>12,.0f}" for v in r["by_scenario"].values())
          + f" {r['penalties_low_turnout']:>14,.0f} {r['cancel_cost']:>11,.0f}")
cheapest_rate = min(d["offers"], key=lambda o: o["room_rate"])["hotel"]
print(f"\nCheapest headline rate: {cheapest_rate}. Lowest expected cost: {rows[0]['hotel']}.")
