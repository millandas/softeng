# Test specification

This document lists every test case of the backend with its expected result. Each case
has an identifier that is also the name of its executable test, for example **ORD-26** is
`test_ord_26_...` in `tests/test_orders.py` and runs alone with
`python -m unittest -b -k ord_26`. The actual results, with the version tested, are kept
separately in [test_record.md](test_record.md), and the commands are in the
[README](../README.md#run-the-tests).

We wrote the expected results from the [functional specification](functional_specification_en.md)
(SF), the [HTTP contract](interface_contract_en.md) (IF) and the promotion rule agreed in
Cycle 2, before running the code against them.

## 1. Approach

| Level | Files | What it observes | Cases |
|---|---|---|---|
| Unit | `test_pricing.py` | PricingService alone: no HTTP, no storage | PRC-01 to PRC-09 |
| Integration / end-to-end (API) | `test_menu.py`, `test_orders.py`, `test_histories.py`, `test_api.py` | A real HTTP request through all three layers to the in-memory store, then both histories and the menus read back through the API or the data contract | MENU, ORD, HIS, API |

The browser pages are checked separately by `tests/browser_checks.mjs`, which drives
both pages in headless Chrome through steps B1–B9 (cart, messages, cart kept after a
refusal). Those steps, with their expected and observed results, are in §2 of the
[integration report](integration_report.md).

### 1.1 Isolation and repeatability

Every API case starts from the same state and restores it afterwards, even when it fails
(`ApiTestCase` in `tests/support.py`). Each case therefore gives the same verdict alone,
in the suite or in any order. In practice this takes three things:

* `data_access.reset()` restores the seed data before and after each case;
* `pricing.clear_promotions()` runs before and after, so there is no promotion unless the case sets one;
* the clock is fixed at `2026-10-07T12:00:00Z`, which means `created_at` can be checked exactly.

### 1.2 Fixtures

**S (seed state).** No orders, no promotion, fixed clock.

| Restaurant | Dish | Name | price_cents | available |
|---|---|---|---|---|
| 1 Green Kitchen | 101 | Vegetable bowl | 1250 | true |
| 1 Green Kitchen | 102 | Soup | 650 | true |
| 1 Green Kitchen | 103 | Fruit tart | 450 | **false** |
| 2 Corner Cafe | 201 | Sandwich | 800 | true |
| 2 Corner Cafe | 202 | Salad | 950 | true |

Users: 1 Alex, 2 Sam, 3 Taylor.

**S+E (seed plus an earlier order).** S, then order 1 recorded through DA-05 (user 1,
restaurant 1, `created_at 2026-10-01T09:00:00Z`, 1 × Soup (102) at 650, total 650).
Every menu and the history of every user and restaurant are then saved as the
*reference state*. Every rejection case starts from S+E, because an empty history could
not show that an existing order was left alone (SF-07.3).

**B (default order body).** `{"user_id": 1, "restaurant_id": 1, "items": [{"dish_id": 101, "quantity": 2}, {"dish_id": 102, "quantity": 1}]}`.

**"Unchanged"** in an expected result means: after the action, every menu and every
customer and restaurant history equals the reference state (no order, no partial order,
no menu change).

**"Error JSON"** means: body `{"error": {"code": CODE, "message": non-empty}}` with the
given status (contract §5).

## 2. Menu and reference data (MENU — SF-02, SF-03; IF-01 to IF-04)

| ID | Guarantee | Initial state | Input and action | Expected result |
|---|---|---|---|---|
| MENU-01 | IF-01 lists the selectable users | S | `GET /api/users` | 200, the three users of the data component, in seed order |
| MENU-02 | IF-02 lists the restaurants | S | `GET /api/restaurants` | 200, the two restaurants, in seed order |
| MENU-03 | Menu shows each dish, reading changes nothing (SF-02.1–2) | S | `GET /api/restaurants/2/menu` | 200, `[201 Sandwich 800 true, 202 Salad 950 true]`; menus and histories identical before and after |
| MENU-04 | Malformed restaurant id refused | S | `GET /api/restaurants/abc/menu` | 400 error JSON `INVALID_REQUEST` |
| MENU-05 | Unknown restaurant refused | S | `GET /api/restaurants/99/menu` | 404 error JSON `NOT_FOUND` |
| MENU-06 | Accepted update is visible and changes only that dish; name fixed (SF-03.1–2, 6–7) | S | `POST /api/restaurants/1/menu/101` `{"price_cents": 1300, "available": false, "name": "Hacked"}` | 200 `{"ok": true}`; reread: 101 is `Vegetable bowl, 1300, false`; 102, 103 and restaurant 2 unchanged |
| MENU-07 | Lowest valid price 0 accepted (SF-03.4, boundary) | S | update 101 with `{"price_cents": 0, "available": true}` | 200; reread price of 101 is 0 |
| MENU-18 | An update in restaurant 2 changes only that dish (SF-03.6) | S | update restaurant 2 dish 201 with `{"price_cents": 850, "available": false}` | 200; 201 is `Sandwich, 850, false`; restaurant 1 menu unchanged |
| MENU-20 | Highest valid price accepted (boundary) | S | update 101 with `{"price_cents": 9007199254740991, "available": true}` | 200; reread price of 101 is exactly 9007199254740991 |
| MENU-08 | Price −1 refused (boundary below 0) (SF-03.4, 3.9) | S+E | update 101 `{"price_cents": -1, "available": true}` | 400 `INVALID_REQUEST`; unchanged |
| MENU-09 | Price must be whole cents | S+E | `price_cents: 12.5` | 400 `INVALID_REQUEST`; unchanged |
| MENU-10 | Boolean is not a price | S+E | `price_cents: true` | 400 `INVALID_REQUEST`; unchanged |
| MENU-11 | Availability must be a boolean (SF-03.5) | S+E | `available: "yes"` | 400 `INVALID_REQUEST`; unchanged |
| MENU-12 | Price and availability sent together (SF-03.3) | S+E | `{"price_cents": 100}` | 400 `INVALID_REQUEST`; unchanged |
| MENU-13 | Unknown dish refused (SF-03.10) | S+E | update dish 999 of restaurant 1 | 404 `NOT_FOUND`; unchanged |
| MENU-14 | A dish is identified within its restaurant (SF-02.3) | S+E | update dish 201 under restaurant 1 | 404 `NOT_FOUND`; unchanged (201 in restaurant 2 keeps its values) |
| MENU-15 | Unknown restaurant refused (SF-03.10) | S+E | update restaurant 99 dish 101 | 404 `NOT_FOUND`; unchanged |
| MENU-16 | Malformed dish id refused | S+E | `POST /api/restaurants/1/menu/abc` | 400 `INVALID_REQUEST`; unchanged |
| MENU-17 | Mutation body must be JSON (contract §5) | S+E | body `x` with `Content-Type: text/plain` | 415 `UNSUPPORTED_MEDIA_TYPE`; unchanged |
| MENU-19 | `null` is not a MenuUpdate | S+E | body `null`, `application/json` | 400 `INVALID_REQUEST`; unchanged |
| MENU-21 | Price above what the pages show exactly refused (boundary, integration report D5) | S+E | update 101 `{"price_cents": 9007199254740992, "available": true}` | 400 `INVALID_REQUEST`; unchanged |

## 3. Order submission (ORD — SF-05, SF-06, SF-07; IF-05)

### 3.1 Accepted orders

For each accepted order, the expected result includes the data effect: exactly one new
order, identical in the customer history (IF-06) and the restaurant history (IF-07).

| ID | Guarantee | Initial state | Input and action | Expected result |
|---|---|---|---|---|
| ORD-01 (Loop 2 TC1) | One complete snapshot, same in both histories (SF-06, SF-08.3) | S | `POST /api/orders` B | 201 `{"order_id": n}`; both histories contain exactly `{"id": n, "user_id": 1, "restaurant_id": 1, "created_at": "2026-10-07T12:00:00Z", "items": [{101, "Vegetable bowl", 2, 1250}, {102, "Soup", 1, 650}], "total_cents": 3150}` |
| ORD-02 (Loop 2 TC2) | Promotion charged identically in both histories (H1) | S + 10 % off dish 101 of restaurant 1 | B | 201; both histories equal; unit prices `[1125, 650]`; total 2 × 1125 + 650 = 2900 |
| ORD-03 | Price at submission applies, not the one loaded (SF-06.1) | S; client reads menu 1, then 101 is updated to 1300 | B | total 2 × 1300 + 650 = 3250 |
| ORD-04 | A client total does not set the price (SF-06.2) | S | B plus `"total_cents": 1` | recorded total 3150 |
| ORD-05 | Quantity 1 accepted (lowest boundary) (SF-05.2) | S | one line 101 × 1 | 201; recorded quantity 1 |
| ORD-06 | Quantity 99 accepted (highest boundary) | S | one line 101 × 99 | 201; total 99 × 1250 = 123750 |
| ORD-07 | `created_at` recorded in UTC (SF-06.7) | S; server clock 2026-10-07 14:00 +02:00 | B | `created_at` = `2026-10-07T12:00:00Z` |
| ORD-33 | Rounding per portion, then multiplied (Loop 2 H2) | S; 101 updated to 1245; 10 % off 101 | one line 101 × 3 | 201; unit price 1121 (1120.5 rounded up); total 3 × 1121 = **3363**, not round(3 × 1120.5) = 3362; both histories equal |
| ORD-34 | Highest total accepted (boundary, integration report D5) | S; 101 updated to 9007199254740991 | one line 101 × 1 | 201; recorded total 9007199254740991 |

### 3.2 Malformed requests (all start from S+E; all expect "unchanged")

| ID | Guarantee | Input (changes to B) | Expected result |
|---|---|---|---|
| ORD-08 | Quantity 0 refused (below range) (SF-05.2) | line 101 × 0 | 400 `INVALID_REQUEST`; message names dish 101 |
| ORD-09 | Quantity 100 refused (above range) | line 101 × 100 | 400 `INVALID_REQUEST` |
| ORD-10 | Boolean quantity refused | quantity `true` | 400 `INVALID_REQUEST` |
| ORD-11 | Non-integer quantity refused | quantity `1.0` | 400 `INVALID_REQUEST` |
| ORD-12 | Empty order refused (SF-05.1) | `"items": []` | 400 `INVALID_REQUEST` |
| ORD-13 | Duplicate dish refused (SF-05.3) | lines 101 × 1 and 101 × 2 | 400 `INVALID_REQUEST`; message names 101 |
| ORD-14 | Boolean identifier refused (SF-05.8) | `"user_id": true` | 400 `INVALID_REQUEST` |
| ORD-15 | Negative identifier refused (SF-05.8) | `"restaurant_id": -1` | 400 `INVALID_REQUEST` |
| ORD-16 | String dish id refused (SF-05.9) | `"dish_id": "101"` | 400 `INVALID_REQUEST` |
| ORD-17 | Missing items refused (SF-05.9) | no `items` field | 400 `INVALID_REQUEST` |
| ORD-18 | Items must be a list | `"items": {"dish_id": 101, "quantity": 1}` | 400 `INVALID_REQUEST` |
| ORD-19 | Body must be an object | body is `[B]` | 400 `INVALID_REQUEST` |
| ORD-20 | Body must be JSON (contract §5) | body `x`, `text/plain` | 415 `UNSUPPORTED_MEDIA_TYPE` |
| ORD-21 | Unparsable JSON refused | body `{bad`, `application/json` | 400 `INVALID_REQUEST` |
| ORD-28 | Each line must be an object (SF-05.9) | `"items": [5]` | 400 `INVALID_REQUEST` |
| ORD-29 | Quantity is required (SF-05.9) | `"items": [{"dish_id": 101}]` | 400 `INVALID_REQUEST` |
| ORD-30 | `null` is not an order | body `null`, `application/json` | 400 `INVALID_REQUEST`; message says an object is expected |
| ORD-31 | Several faults: form is reported first (our choice; SF-05 imposes none) | `user_id` 99 and line 101 × 0 | 400 `INVALID_REQUEST` (not 404) |

### 3.3 Refused by current data, or failing storage (all start from S+E; all expect "unchanged")

| ID | Guarantee | Input and action | Expected result |
|---|---|---|---|
| ORD-22 | Unknown customer refused (SF-05.5) | B with `user_id` 99 | 404 `NOT_FOUND` |
| ORD-23 | Unknown restaurant refused (SF-05.6) | B with `restaurant_id` 99 | 404 `NOT_FOUND` |
| ORD-24 | Unknown dish refused (SF-05.4) | line 999 × 1 | 404 `NOT_FOUND` |
| ORD-25 | Dish of another restaurant refused (SF-05.4, SF-02.3) | line 201 × 1 at restaurant 1 | 404 `NOT_FOUND` |
| ORD-26 (Loop 2 TC3) | One unavailable dish refuses the whole order (SF-05.7, SF-07) | lines 101 × 1, 103 × 1 | 409 `DISH_UNAVAILABLE`; message names 103; dish 101 is not recorded either |
| ORD-27 (Loop 2 TC6) | A failing write records nothing and leaks no detail (H3) | B, with `data_access.insert_order` made to raise `RuntimeError("disk")` | 500 `INTERNAL_ERROR`; response does not contain "disk"; error logged; unchanged |
| ORD-32 | Several faults: unknown user is reported before availability (our choice) | B with `user_id` 99 and line 103 × 1 | 404 `NOT_FOUND`; message about the user |
| ORD-35 | Total above what the pages show exactly refused (integration report D5) | 101 updated to 9007199254740991 (the reference state is taken after this update), then line 101 × 2 | 400 `INVALID_REQUEST`; message mentions the total; unchanged |

## 4. Histories (HIS — SF-08, SF-09; IF-06, IF-07)

| ID | Guarantee | Initial state | Input and action | Expected result |
|---|---|---|---|---|
| HIS-01 | Each reader sees only its orders, newest first (SF-08.1–2, 8.4) | S | record: (1) B; (2) user 2, 102 × 1 at restaurant 1; (3) user 1, 201 × 1 at restaurant 2 | user 1 → ids `[3, 1]`; restaurant 1 → `[2, 1]`; restaurant 2 → `[3]` |
| HIS-02 | Empty history is `[]` (SF-08.5) | S | `GET /api/orders?user_id=3`, `GET /api/restaurants/2/orders` | both 200 `[]` |
| HIS-03 (Loop 2 TC5) | Recorded order survives promotion end and menu edit (SF-09, H4) | S + 10 % off 101 | B; read user history; remove promotion; update 101 to `9999, false`; reread both | both histories equal the first reading; 101 still at 1125 |
| HIS-04 | `user_id` is required | S | `GET /api/orders` | 400 `INVALID_REQUEST` |
| HIS-05 | Non-numeric user refused | S | `user_id=abc` | 400 `INVALID_REQUEST` |
| HIS-06 | Unknown user refused, not shown as empty | S | `user_id=99` | 404 `NOT_FOUND` |
| HIS-07 | Restaurant 0 is not an identifier | S | `GET /api/restaurants/0/orders` | 400 `INVALID_REQUEST` |
| HIS-08 | Unknown restaurant refused | S | `GET /api/restaurants/99/orders` | 404 `NOT_FOUND` |
| HIS-09 | User 0 is not an identifier (boundary) | S | `user_id=0` | 400 `INVALID_REQUEST` |
| HIS-10 | Negative user refused | S | `user_id=-1` | 400 `INVALID_REQUEST` |
| HIS-11 | `true` is not an identifier | S | `user_id=true` | 400 `INVALID_REQUEST` |

## 5. Pricing unit tests (PRC — Cycle 2 promotion rule)

Rule: `unit price = round_half_up(menu price × (100 − percent) / 100)`, per portion.
Initial state for every case: no promotion. Action: set the promotion if any, then call
`pricing.unit_price_cents(restaurant_id, {"id": dish_id, "price_cents": price})`;
default restaurant 1, dish 101.

| ID | Guarantee | Promotion | Menu price | Expected |
|---|---|---|---|---|
| PRC-01 (Loop 2 TC4) | Exact half cent rounds **up**, not to even | 10 % | 1245 (→ 1120.5) | 1121 |
| PRC-02 | Below half rounds down | 10 % | 1006 (→ 905.4) | 905 |
| PRC-03 | Above half rounds up; decimal percentage exact | 12.5 % | 1002 (→ 876.75) | 877 |
| PRC-04 | No promotion: menu price (SF-10.1) | none | 1250 | 1250 |
| PRC-05 | Promotion is scoped to one restaurant and dish (SF-02.3) | 50 % on (1, 101) | 1000 for (2, 101) and (1, 102) | 1000 and 1000 |
| PRC-06 | 100 % accepted (highest boundary) | 100 % | 1250 | 0 |
| PRC-07 | 101 % refused; nothing stored | 101 % | 1250 | `ValueError`; then 1250 |
| PRC-08 | 0 % accepted (lowest boundary) | 0 % | 1250 | 1250 |
| PRC-09 | −1 % (surcharge) refused; nothing stored | −1 % | 1250 | `ValueError`; then 1250 |

## 6. API-wide responses (API — contract §2, §5)

| ID | Guarantee | Initial state | Input and action | Expected result |
|---|---|---|---|---|
| API-01 | Every `/api` response is JSON, even for an unknown route | S+E | `GET /api/nope` | 404 error JSON `NOT_FOUND`, `application/json`; unchanged |
| API-02 | Wrong method gives a JSON error and no effect | S+E | `PUT /api/orders` | 405 error JSON `METHOD_NOT_ALLOWED`, `application/json`; unchanged |
| API-03 | The two workspaces are still served | S | `GET /` and `GET /restaurant` | 200 HTML for each |
| API-04 | `/api` itself also answers in JSON (integration report D7) | S+E | `GET /api` | 404 error JSON `NOT_FOUND`, `application/json`; unchanged |
| API-05 | Path and query ids must be plain ASCII digits (contract §2, integration report D6) | S+E | `GET` on `/api/restaurants/{id}/menu` with ` 1`, `+1`, `1_0`, `١`; `/api/restaurants/%201/orders`; `/api/orders?user_id=` with `+1` and `1 `; update of dish 101 under restaurant ` 1` | 400 `INVALID_REQUEST` for each; unchanged |
| API-06 | Requests run one at a time (CT-02, integration report D8) | S | B with one line 102 × 1; while it is being priced, a second thread sends `POST /api/restaurants/1/menu/102` `{"price_cents": 650, "available": false}` and waits up to 0.5 s | the update has not run while the order is in progress; then order 201 and update 200; 102 is unavailable on reread |

## 7. Traceability

### 7.1 Loop 2 test cases and hypotheses

| Loop 2 | Case here | Hypothesis | Level |
|---|---|---|---|
| TC1 normal order | ORD-01 | — | API end-to-end |
| TC2 order with promotion | ORD-02 | H1 asymmetric promotion | API end-to-end |
| TC3 invalid basket | ORD-26 | — | API end-to-end |
| TC4 half-cent value | PRC-01 (and ORD-33 for the total) | H2 rounding stage | unit (API) |
| TC5 promotion withdrawal | HIS-03 | H1, H4 recalculation | API end-to-end |
| TC6 failed write | ORD-27 | H3 two writes | API with injected failure |

In Loop 2, TC4 used 3.335 € (a half-cent menu price). Menu prices are whole cents
(SF-03.4), so a half cent can only come from a promotion, and PRC-01 (1245 at 10 %)
tests the same rule that way.

### 7.2 Functional requirements

| Requirement | Cases |
|---|---|
| SF-02 consult a menu | MENU-01–05, MENU-14 |
| SF-03 update a menu | MENU-06–21 |
| SF-05 check a submission | ORD-08–19, ORD-22–26, ORD-28–32 |
| SF-06 price and record | ORD-01–07, ORD-02, ORD-33–35 |
| SF-07 no partial recording | every case in §3.2 and §3.3 ("unchanged"), ORD-27 |
| SF-08 histories | HIS-01–11, ORD-01, ORD-02 |
| SF-09 preserved information | HIS-03 |
| CT-02 sequential calls | API-06 |
| SF-10.1 no promotion baseline | PRC-04, and every case without a promotion |
| SF-01, SF-04, SF-07.5 (browser) | B1–B9 in the integration report (`tests/browser_checks.mjs`) |

## 8. Which tests to rerun

The baseline is the application without a promotion. Every case except ORD-02, ORD-33,
HIS-03 and PRC-01–03, 05–09 runs with no promotion, and those cases were written for the
Cycle 1 behaviour, which means they must give the same result after the promotion was
added. They are therefore the **regression set** for the promotion change, and a failure
there would mean the evolution changed baseline behaviour, which SF-10.1 forbids.

| After a change to… | Rerun at least | Why |
|---|---|---|
| `pricing.py` (promotion, rounding) | PRC, ORD-01–07, ORD-02, ORD-33, HIS-03 | Prices charged and recorded snapshots |
| `orders.py` (validation, snapshot, total) | ORD, HIS | Order acceptance, refusal and histories |
| `business.py` (menu) | MENU, ORD-03, ORD-24–26, HIS-03 | Orders read the current menu |
| `app.py` (HTTP mapping) | the whole suite | Every case goes through it |
| `data_access.py` (e.g. persistent storage) | the whole suite | Every case reads or writes storage |

Practically, the whole suite runs in under a second, so we rerun all of it before every
commit and record full runs. The table is for the cases where a run has to be selective,
or where a failure needs explaining.

## 9. What these tests leave open

- **Browser behaviour** (SF-01, SF-04, SF-07.5) is covered by the scripted B1–B9 run,
  which is not part of the `unittest` suite or of `tests.record_run`. It needs Chrome and
  a freshly started server, and we only ran it in headless Chrome.
- **Concurrency.** The app runs one request at a time (CT-02), and API-06 checks that a
  menu update waits for an order in progress. Throughput under load is not tested.
- **Restart.** Volatile data is accepted (SF-10.3), and no test restarts the server.
- **Promotion configuration** has no HTTP route, so only the Python calls are tested.
- **Real storage failures.** ORD-27 injects one exception into the single write, which
  cannot prove atomicity for a future storage that writes in several steps.
- **Every combination of faults.** Only two precedence cases (ORD-31, ORD-32) fix our
  reporting order, and other combinations report the first failing check described in the SDD.
- **Large inputs.** Amounts at and above the 2^53 - 1 limit are tested (MENU-20, MENU-21,
  ORD-34, ORD-35), but very long item lists and huge identifiers are not.

## 10. Recording results

`python -m tests.record_run` runs the suite, or a `-k` selection, and appends a
section to [test_record.md](test_record.md) with:

- the date;
- the version tested, a git tag such as v7 (it refuses to run on uncommitted or untagged code);
- the environment;
- the counts;
- one row per case: ID, description, verdict, and the first line of any failure.

Discrepancies, and the decisions taken about them, are written under the run they
concern. After a fix we rerun the relevant cases and add a new section, and earlier
sections are never edited, so the record keeps every run as it happened.
