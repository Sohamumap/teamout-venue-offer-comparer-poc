"""Compare hotel offers for a company retreat on what they really cost, not the headline rate.

A retreat contract has terms that only bite when headcount moves: a room block with an attrition
allowance, a food and drink minimum, a cancellation schedule, and fees like service charge and tax.
This prices each offer under several attendance scenarios and reports the expected cost and the
worst case, so a planner can see which offer is cheap only if everyone shows up."""


def cost(offer, attendees, nights, days_before_event_cancelled=None):
    rooms_needed = attendees  # one room per person
    block = offer["room_block"]
    rooms_paid = max(rooms_needed, int(block * (1 - offer["attrition_allowance"])))
    room_cost = min(rooms_needed, block) * nights * offer["room_rate"]
    attrition = max(0, rooms_paid - rooms_needed) * nights * offer["room_rate"] * offer["attrition_charge_pct"]
    extra_rooms = max(0, rooms_needed - block) * nights * offer.get("overflow_rate", offer["room_rate"])
    fnb_spend = attendees * nights * offer["fnb_per_person_per_day"]
    fnb_shortfall = max(0, offer["fnb_minimum"] - fnb_spend)
    fnb = fnb_spend + fnb_shortfall
    fnb *= 1 + offer["service_charge"]
    total = (room_cost + attrition + extra_rooms) * (1 + offer["room_tax"]) + fnb * (1 + offer["fnb_tax"]) + offer.get("meeting_room_fee", 0)
    lines = {"rooms": room_cost, "attrition": attrition, "overflow": extra_rooms, "fnb_shortfall": fnb_shortfall}
    if days_before_event_cancelled is not None:
        pct = 0
        for row in sorted(offer["cancellation"], key=lambda r: r["days_before"]):
            if days_before_event_cancelled <= row["days_before"]:
                pct = row["pct"]
                break
        return {"total": round(total * pct, 2), "lines": {"cancellation_pct": pct}}
    return {"total": round(total, 2), "lines": {k: round(v, 2) for k, v in lines.items()}}


def compare(offers, scenarios, nights, cancel_days=None):
    out = []
    for o in offers:
        results = {s["name"]: cost(o, s["attendees"], nights) for s in scenarios}
        expected = sum(results[s["name"]]["total"] * s["prob"] for s in scenarios)
        row = {"hotel": o["hotel"], "headline_rate": o["room_rate"], "expected": round(expected, 2),
               "by_scenario": {k: v["total"] for k, v in results.items()},
               "per_person_low_turnout": round(results[scenarios[0]["name"]]["total"] / scenarios[0]["attendees"], 2),
               "penalties_low_turnout": round(results[scenarios[0]["name"]]["lines"]["attrition"] + results[scenarios[0]["name"]]["lines"]["fnb_shortfall"], 2)}
        if cancel_days is not None:
            row["cancel_cost"] = cost(o, scenarios[-1]["attendees"], nights, cancel_days)["total"]
        out.append(row)
    return sorted(out, key=lambda r: r["expected"])
