# agentic-commerce-sim

A small, open simulation of what happens to a retailer when customers start shopping through personal AI agents such as Meta Muse, OpenAI Dots and Google Tasks, and what a work agent such as Claude Duet does for the head office.

All data is synthetic. "Oasis Retail Group" is fictional. Every number is an assumption in one file, `sim/assumptions.json`. Change it and re-run. The point is the shape of the trade-offs, not the exact figures.

Every simulation chart carries a SYNTHETIC DATA badge. Published market data used in the article (Checkout.com, Salesforce, Forter, Adobe, BCG) is shown separately and cited in `blog/`.

![Scenarios](https://github.com/RajaMDM/agentic-commerce-sim/blob/main/charts/04_scenarios.png?raw=true)

## The three choices

A. Block agents. Agent shoppers who cannot get in buy elsewhere.

B. Let agents in, do nothing else. Agents shop your site as guests. You get orders but lose cross-sell, retail media impressions and customer identity.

C. Own the door. A proper connector (for example on the Personal Agent Protocol), with shoppers linking their loyalty account through their agent. Costs setup and run budget. Keeps identity, which drives repeat purchase in year two.

Each choice carries a fraud rate and a yearly chance of a major security incident. Agent shoppers you cannot identify repeat less in year two because they get no points or personalisation.

![What each choice keeps](https://github.com/RajaMDM/agentic-commerce-sim/blob/main/charts/05_keep_vs_lose.png?raw=true)

## What the default assumptions show

- Blocking is the most expensive choice. Both other options beat it in year one in more than 90 percent of runs.
- Letting agents in with no other changes wins year one (no investment).
- Owning the door wins year two in every run, because it keeps about 85 percent of agent shoppers identified versus about 30 percent.
- A work agent for 40 head-office staff nets roughly 150 hours a week after review and rework time.

These follow from the assumptions. Yours will differ.

## Run it

Standard library only for the model. `shot-scraper` only if you want PNG charts.

```bash
python3 sim/simulate.py          # prints results, writes output/results.json
python3 sim/charts.py            # writes charts/*.html
shot-scraper "$PWD/charts/01_scenarios.html" -o "$PWD/charts/04_scenarios.png" --width 1200 --height 680
```

The model compares scenarios on paired runs: each of the 2,000 runs draws one market (order value, frequency, agent adoption, identity effect) and plays all three choices against it.

## Layout

```
sim/assumptions.json   every assumption, triangular ranges [low, likely, high]
sim/simulate.py        Monte Carlo model, 24 months
sim/charts.py          dark-theme charts
charts/                rendered PNGs
blog/                  the article this repo supports
research/              source ledger for the article
```

## Security checklist used in the model

Opening the door raises fraud and incident risk unless you add controls. The "own the door" scenario assumes these are in place:

1. Bot management that recognises verified agents
2. Agent orders tagged as a separate channel in the fraud model
3. Scoped OAuth through the loyalty login, revocable by the customer
4. Spending limits and approval steps for unusual baskets
5. A full action log: which agent, for whom, with what permission, what happened
6. Prompt injection testing on any agent you deploy yourself
7. A written liability policy for wrong agent purchases

## Licence

CC BY-NC-SA 4.0. © 2026 trykarkedekho.com. All rights reserved.
