import json
from compare import cost, compare

O = json.load(open("data/offers.json"))

def offer(name):
    return next(o for o in O["offers"] if o["hotel"] == name)

def test_attrition_only_below_allowance():
    o = offer("Lakeside Lodge")
    assert cost(o, 54, 3)["lines"]["attrition"] == 0
    assert cost(o, 45, 3)["lines"]["attrition"] == 9 * 3 * 189

def test_fnb_shortfall():
    o = offer("Lakeside Lodge")
    assert cost(o, 45, 3)["lines"]["fnb_shortfall"] == 21000 - 45 * 3 * 95

def test_overflow_rooms_at_overflow_rate():
    o = offer("Canyon Ranch Hotel")
    assert cost(o, 62, 3)["lines"]["overflow"] == 7 * 3 * 215

def test_cancellation_schedule():
    o = offer("Lakeside Lodge")
    full = cost(o, 62, 3)["total"]
    assert cost(o, 62, 3, 75)["total"] == round(full * 0.5, 2)
    assert cost(o, 62, 3, 200)["total"] == 0

def test_headline_cheapest_is_not_expected_cheapest():
    rows = compare(O["offers"], O["scenarios"], O["nights"])
    assert rows[0]["hotel"] != "Lakeside Lodge"
