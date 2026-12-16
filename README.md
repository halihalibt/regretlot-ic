# RegretLot

Choose among fixed order sizes when several teams provide hard demand bounds but no trustworthy probability distribution. RegretLot records every candidate's maximum avoidable loss, including the demand and hindsight action that explain it.

## Interface

Deploy [contract.py](contract.py) without arguments. Call `quote(round_id, reports, lots, shortage, surplus)` using the argument array in [examples.json](examples.json). Each example pairs an expected state with arguments. Read `decision(owner, round_id)` for JSON or an empty string if absent. Each sender can fill a round once (0–1,000,000). A revised forecast needs a new round.

Use 1–6 reports of at most 180 characters about the same period, unit and product. Supply 2–12 distinct ascending lots in 0–100,000 and positive integer unit penalties up to 10,000. All monetary quantities use one common minor unit.

## Consensus and optimization

Validators independently extract the ordered inclusive integer bounds from the reports. They must reproduce every interval and every abstention, even when a different set would yield the same order. The model never selects a lot.

The largest lower endpoint and smallest upper endpoint define the intersection. If they cross, CONFLICT identifies the two incompatible reports by zero-based index. A known contradiction survives other missing reports. Otherwise any unresolved report produces REVIEW. Neither state recommends a lot.

For SOLVED, the loss of ordering q at demand d is shortage times max(d−q,0) plus surplus times max(q−d,0). Regret subtracts the smallest loss among the same allowed lots at d. Between lot sizes each pairwise difference is affine. Their maximum is convex on each segment, so an endpoint attains the worst regret. Checking the interval endpoints and interior lots is exact even for large integer ranges. Work is cubic in the number of lots or better.

Each frontier row is [lot, maximum regret, [demand, hindsight lot]]. All minimizers are returned. Equal witnesses use the first demand and smallest hindsight lot. A nonzero minimum means hindsight could improve the choice.

## Verification and limits

Run `python3 test.py` with Python 3.10+ from this directory to compare the optimization against every demand in 4,725 small problems and check invalid and conflicting bounds. These offline checks do not exercise consensus. See [network evidence](EVIDENCE.md).

Inputs are public and unverified. Correlated model errors or adversarial wording can distort bounds. Out-of-domain extracted ranges can abort a call. The calculation excludes fixed fees, lead times, probability forecasts and multi-period inventory. It places no orders.
