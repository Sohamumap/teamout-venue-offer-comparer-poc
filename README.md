# Venue offer comparer for company retreats

**An independent proof of concept for TeamOut, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with TeamOut. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

TeamOut is an AI agent that plans company retreats end to end, from venues to logistics.

## The problem I think you face

Hotel offers for a group look comparable on the room rate, but the real cost sits in the contract: room block attrition, food and drink minimums, service charge, overflow rooms and the cancellation schedule. Those terms only bite when headcount moves, and retreat headcount always moves. An agent that ranks venues by headline rate will pick the offer that's cheapest only if everyone shows up.

## What this proof of concept does

- Prices each offer under several attendance scenarios with their likelihood.
- Applies attrition below the allowance, food and drink shortfall, overflow rooms, service charge and taxes.
- Ranks offers by expected cost and shows the penalties at low turnout.
- Prices cancellation on a given date from each hotel's schedule.

## How it works

```mermaid
flowchart TD
    O[Hotel offers: rate, block, attrition, F&B minimum, fees, cancellation] --> S[Attendance scenarios with probabilities]
    S --> C[Price each offer under each scenario]
    C --> A[Attrition below allowance]
    C --> F[F&B shortfall vs minimum]
    C --> V[Overflow rooms]
    A --> T[Total with service charge and tax]
    F --> T
    V --> T
    T --> E[Expected cost = sum of scenario x probability]
    E --> R[Rank offers, show low-turnout penalties]
    O --> X[Cancellation cost at a given date]
    X --> R
```

## Architecture

```mermaid
flowchart LR
    RFP[Venue RFP replies] --> PARSE[Offer terms as data]
    HC[(Headcount forecast)] --> CMP[compare.compare]
    PARSE --> CMP
    CMP --> AG[Planning agent picks / negotiates]
    CMP --> CLIENT[Shortlist shown to the client]
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (5 passed)
```

## Demo output

```text
hotel                   rate   expected     low (45)  likely (55)    full (62)  penalties@low  cancel@75d
Canyon Ranch Hotel       215     57,983       47,964       58,623       66,084              0      19,825
Harbor Point Resort      205     61,204       58,563       60,648       65,512          8,830      26,205
Lakeside Lodge           189     64,939       63,462       64,097       68,945         13,278      34,473

Cheapest headline rate: Lakeside Lodge. Lowest expected cost: Canyon Ranch Hotel.
```

## What's in the repo

| File | What it does |
|---|---|
| `compare.py` | Per-scenario costing and expected-cost ranking |
| `data/offers.json` | Three mock hotel offers and three attendance scenarios |
| `demo.py` | Ranks the offers and shows penalties and cancellation cost |
| `tests/` | Attrition, F&B shortfall, overflow, cancellation and ranking |

## What I inferred, and the limits

I inferred this from TeamOut's public description of an AI agent that plans retreats end to end. I don't know how you receive or store venue offers; the hotels, rates and terms here are made up, and real contracts have more terms (cutoff dates, comp rooms, AV) than this models.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
