# Meal ordering project: backend reconstruction

This repository holds our finalized backend for the meal-ordering platform, which covers
menu consultation and updates, order validation and recording, the customer and restaurant
order histories, and the Cycle 2 percentage promotion. The two supplied browser pages and
their HTTP contract are unchanged.

## Submission contents

| Deliverable | File |
|---|---|
| Software design description (SDD): UML, internal contracts, prototype comparison, future changes | [docs/software_design_description.md](docs/software_design_description.md) |
| Test specification (one entry per case ID) | [docs/test_specification.md](docs/test_specification.md) |
| Test results (recorded runs, with the version tested) | [docs/test_record.md](docs/test_record.md) |
| Integration report (contract checklist, browser checks, discrepancies) | [docs/integration_report.md](docs/integration_report.md) |
| Application code | `app.py`, `business.py`, `orders.py`, `pricing.py`, `results.py`, `data_access.py`, `static/` |
| Integration and unit tests | `tests/` |

The supplied reference documents (customer requirements, functional specification,
technical choices, HTTP and data-access contracts, previous design note) are in `docs/`,
in English and French.

## Code organization

| File | Layer | Responsibility |
|---|---|---|
| `app.py` | HTTP | Reads requests, calls one business operation and translates its result to the HTTP contract. |
| `business.py` | Business (MenuService) | Users, restaurants, menu consultation and dish updates. |
| `orders.py` | Business (OrderService) | The only component that creates orders: validates, prices, takes the snapshot and records it, then serves both histories. |
| `pricing.py` | Business (PricingService) | The only component that decides the price of one portion (promotion and rounding). |
| `results.py` | Business (shared) | CT-05 result convention (`ok` / `refused`) and JSON type checks. |
| `data_access.py` | Data access | Supplied in-memory provider, used only through its public contract. |
| `static/` | Frontend | Supplied client and restaurant pages, unchanged. |

## Install and start the application

You need Python 3.10 or newer, and a terminal open in this folder (the one containing
`app.py`).

1. Create a virtual environment and install Flask:

   ```sh
   python3 -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   ```

   On Windows PowerShell, use `py -3 -m venv .venv` and replace `.venv/bin/python` with
   `.venv\Scripts\python.exe`, here and in every command below.

2. Start the server with `.venv/bin/python app.py`.
3. Open http://127.0.0.1:8000 for the client and http://127.0.0.1:8000/restaurant for
   the restaurant.

The pages do not poll the backend, so after an action in one page you have to press
Refresh in the other. Data is kept in memory, meaning that a restart (Ctrl+C, then the
same command) restores the seed menus and clears the orders (SF-10.3).

The default port is 8000 rather than Flask's usual 5000, because on macOS the AirPlay
Receiver already listens on port 5000 and answers 403. If port 8000 is busy, start the
server with another one, for example `PORT=8080 .venv/bin/python app.py` (in PowerShell,
`$env:PORT=8080` first). The browser checks then need the same address, through
`BASE_URL=http://127.0.0.1:8080`.

No promotion is active by default (SF-10.1), and there is no screen to configure one.
To try one, set it from Python, in the brief notebook or a test for example:
`pricing.set_promotion(1, 101, 10)` gives 10% off dish 101 of restaurant 1.

## Run the tests

The `-b` flag hides the API-call log that the server prints, which otherwise gets mixed
with the test output.

| Goal | Command |
|---|---|
| Whole suite | `.venv/bin/python -m unittest discover -s tests -t . -b` |
| One file (one area) | `.venv/bin/python -m unittest -b tests.test_orders` |
| One case, by its ID | `.venv/bin/python -m unittest -b -k ord_26` |
| Several cases | `.venv/bin/python -m unittest -b -k ord_02 -k his_03` |
| Run and append the results to `docs/test_record.md` | `.venv/bin/python -m tests.record_run` (or `-k ord_26` for a selection) |
| Browser checks B1–B9 on the real pages (Node 22+, Chrome, app freshly started) | `node tests/browser_checks.mjs` |

Case IDs map to test names, so ORD-26 is `test_ord_26_...` and `-k ord_26` selects it.
`tests.record_run` refuses to run on uncommitted changes, or on a commit without a
version tag (v0, v1, ...), which means each recorded run names the exact version tested.
Tag the commit first, for example `git tag v8`, and the script suggests the next number
if you forget. It therefore needs the project's git repository, and from an extracted
archive without `.git` you should use the `unittest` commands above instead.

| Test file | Area | Prefix |
|---|---|---|
| `tests/test_menu.py` | Reference data, menu consultation and updates (IF-01 to IF-04) | MENU |
| `tests/test_orders.py` | Order submission, pricing and rejection (IF-05) | ORD |
| `tests/test_histories.py` | Customer and restaurant histories (IF-06, IF-07) | HIS |
| `tests/test_pricing.py` | Promotion and rounding, unit tests without HTTP | PRC |
| `tests/test_api.py` | Errors outside the seven endpoints | API |
| `tests/browser_checks.mjs` | Both pages in headless Chrome, results in the integration report | B1–B9 |

Every test starts from the seed data, with no promotion and a fixed clock, and restores
that state afterwards (`tests/support.py`), so it gives the same verdict alone, in the
suite or in any order.

### Rerun one case from its specification

1. Pick a case in [docs/test_specification.md](docs/test_specification.md), for example
   **ORD-26**, where an order containing the unavailable dish 103 is refused with 409
   `DISH_UNAVAILABLE` and no menu or history changes.
2. Run it alone with `.venv/bin/python -m unittest -b -k ord_26 -v`.
3. Compare the verdict with the expected result in the specification and with the last
   recorded run in [docs/test_record.md](docs/test_record.md).

## Scope

We implemented SF-01 to SF-09 through IF-01 to IF-07, and the Cycle 2 promotion (a
percentage off one dish of one restaurant, rounded half up per portion). As in the
brief, authentication, payment, SQL or persistent storage, a promotion configuration
screen, frontend changes and restaurant fulfillment are out of scope. The SDD still
sketches a design for two of them, persistent storage and restaurant fulfillment.
