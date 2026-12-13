# Meal ordering project — backend reconstruction

Finalized backend for the meal-ordering platform: menu consultation and updates,
order validation and recording, customer and restaurant order histories, and the
Cycle 2 percentage promotion. The two supplied browser pages and their HTTP contract
are unchanged.

## Submission contents

| Deliverable | File |
|---|---|
| Software design description (SDD): UML, internal contracts, prototype comparison, future changes | [docs/software_design_description.md](docs/software_design_description.md) |
| Test specification (one entry per case ID) | [docs/test_specification.md](docs/test_specification.md) |
| Test results (recorded runs, with the version tested) | [docs/test_record.md](docs/test_record.md) |
| Integration report (contract checklist, discrepancies) | [docs/integration_report.md](docs/integration_report.md) |
| Application code | `app.py`, `business.py`, `orders.py`, `pricing.py`, `results.py`, `data_access.py`, `static/` |
| Integration and unit tests | `tests/` |

Supplied reference documents (customer requirements, functional specification,
technical choices, HTTP and data-access contracts, previous design note) are in
`docs/`, in English and French.

## Code organization

| File | Layer | Responsibility |
|---|---|---|
| `app.py` | HTTP | Parse requests, call one business operation, translate its result to the HTTP contract. |
| `business.py` | Business — MenuService | Users, restaurants, menu consultation and dish updates. |
| `orders.py` | Business — OrderService | Sole owner of orders: validates, prices, snapshots and records; serves both histories. |
| `pricing.py` | Business — PricingService | Sole owner of the price charged for one portion (promotion and rounding). |
| `results.py` | Business (shared) | CT-05 result convention (`ok` / `refused`) and JSON type checks. |
| `data_access.py` | Data access | Supplied in-memory provider, used only through its public contract. |
| `static/` | Frontend | Supplied client and restaurant pages, unchanged. |

## Install and start the application

Prerequisite: Python 3.10 or newer. Open a terminal in this folder (the one
containing `app.py`).

macOS / Linux:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Windows PowerShell:

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000 for the client and http://127.0.0.1:5000/restaurant for
the restaurant. The pages do not poll: after an action in one page, use Refresh in
the other. Stop the server with Ctrl+C. Data is in memory, so a restart restores the
seed menus and clears orders (SF-10.3). If port 5000 is busy, change the port on the
last line of `app.py`.

No promotion is active by default (SF-10.1), and there is no screen to configure one.
To try one, set it from Python, for example in the brief notebook or a test:
`pricing.set_promotion(1, 101, 10)` gives 10% off dish 101 of restaurant 1.

## Run the tests

Commands below use the macOS/Linux virtual environment; on Windows replace
`.venv/bin/python` with `.venv\Scripts\python.exe`. `-b` hides the API-call log
printed by the server.

| Goal | Command |
|---|---|
| Whole suite | `.venv/bin/python -m unittest discover -s tests -t . -b` |
| One file (one area) | `.venv/bin/python -m unittest -b tests.test_orders` |
| One case, by its ID | `.venv/bin/python -m unittest -b -k ord_26` |
| Several cases | `.venv/bin/python -m unittest -b -k ord_02 -k his_03` |
| Run and append the results to `docs/test_record.md` | `.venv/bin/python -m tests.record_run` (or `-k ord_26` for a selection) |
| Browser checks B1–B9 on the real pages (Node 22+, Chrome; start the app freshly first) | `node tests/browser_checks.mjs` |

Case IDs map to test names: ORD-26 is `test_ord_26_...`, so `-k ord_26` selects it.
`tests.record_run` refuses to run on uncommitted changes, so each recorded run names
the exact commit tested. It needs the project's git repository; from an extracted
archive without `.git`, use the `unittest` commands above.

| Test file | Area | Prefix |
|---|---|---|
| `tests/test_menu.py` | Reference data, menu consultation and updates (IF-01 to IF-04) | MENU |
| `tests/test_orders.py` | Order submission, pricing and rejection (IF-05) | ORD |
| `tests/test_histories.py` | Customer and restaurant histories (IF-06, IF-07) | HIS |
| `tests/test_pricing.py` | Promotion and rounding, unit tests without HTTP | PRC |
| `tests/test_api.py` | Errors outside the seven endpoints | API |
| `tests/browser_checks.mjs` | Both pages in headless Chrome; results in the integration report | B1–B9 |

Every test starts from the seed data, with no promotion and a fixed clock, and
restores that state afterwards (`tests/support.py`), so it gives the same verdict
alone, in the suite or in any order.

### Rerun one case from its specification

1. Pick a case in [docs/test_specification.md](docs/test_specification.md), for example
   **ORD-26**: an order containing the unavailable dish 103 is refused with 409
   `DISH_UNAVAILABLE`, and no menu or history changes.
2. Run it alone: `.venv/bin/python -m unittest -b -k ord_26 -v`.
3. Compare the verdict with the expected result in the specification and the last
   recorded run in [docs/test_record.md](docs/test_record.md).

## Scope

Implemented: SF-01 to SF-09 through IF-01 to IF-07, and the Cycle 2 promotion
(percentage off one dish of one restaurant, half-up rounding per portion). Out of
scope, as in the brief: authentication, payment, SQL or persistent storage, a
promotion configuration screen, frontend changes and restaurant fulfillment. The
last two design studies (persistence and fulfillment) are in the SDD.
