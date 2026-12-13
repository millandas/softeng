# Integration report

This report checks our backend against the [HTTP interface contract](interface_contract_en.md)
v1.3, with the supplied client and restaurant pages left unchanged. We keep three kinds of
evidence apart, because a 200 or 201 alone does not show that anything was stored:

1. an **HTTP acknowledgment**, meaning the status code;
2. the **recorded result**, read back through the history endpoints or the data contract;
3. **browser behaviour**, observed in the pages themselves.

The automated evidence comes from the test suite (case IDs in
[test_specification.md](test_specification.md), verdicts in [test_record.md](test_record.md)).

## 1. Acceptance checklist (contract §7)

| # | Check | Endpoints | Evidence | Status |
|---|---|---|---|---|
| 1 | Identities, restaurants and a menu load; prices and availability render | IF-01–03 | API: MENU-01–03. Browser: B1 | pass |
| 2 | Cart changes make no HTTP call; switching identity or restaurant clears the cart | none | Browser: B2, B3 | pass |
| 3 | A submitted order is retrieved, identical, through both histories | IF-05–07 | ORD-01, ORD-02, HIS-01 compare the stored order read through IF-06 and IF-07, not just the 201 | pass |
| 4 | A menu update survives rereading in the running process | IF-04, IF-03 | MENU-06, MENU-07, MENU-18 reread the menu after the 200 | pass |
| 5 | Totals use current backend prices; snapshots survive later menu changes | IF-04–07 | ORD-03, ORD-04, HIS-03 | pass |
| 6 | Unknown references, unavailable dishes and malformed orders are refused without partial writes | IF-05 | ORD-08–32 compare every menu and history with the state before | pass |
| 7 | Cart kept after a refused submission; empty histories and API errors usable in the browser | IF-05–07 | API: error JSON shape asserted in every refusal case; HIS-02 for `[]`. Browser: B8, B9 | pass |

"Pass" refers to the automated cases of the latest run in
[test_record.md](test_record.md), and to the browser run in §2.

## 2. Browser checks

We ran these steps on 2026-12-13 against commit `f699746`, on a freshly started
application (seed data) with the supplied pages unchanged. The script
[`tests/browser_checks.mjs`](../tests/browser_checks.mjs) drives headless Chrome by
clicking the pages' own buttons and selectors, reading what they display and listing
every `/api` request the page sends, which is how B2 can show that editing the cart
makes no API call.

To rerun it, start the application, then run `node tests/browser_checks.mjs` (Node 22 or
newer, with Chrome installed). The raw observations and screenshots are in
[`docs/browser_checks/`](browser_checks/).

| Step | Page | Action | Expected | Observed |
|---|---|---|---|---|
| B1 | Client | Open `/`, pick Alex and Green Kitchen | Menu shows 101 Vegetable bowl €12.50, 102 Soup €6.50, 103 Fruit tart Unavailable (button disabled) | Users Alex, Sam, Taylor; restaurants Green Kitchen, Corner Cafe; menu "Vegetable bowl €12.50 Available", "Soup €6.50 Available", "Fruit tart €4.50 Unavailable" with its Add button disabled. **Pass** |
| B2 | Client | Add 101 twice and 102 once, change a quantity, remove a line | Cart updates; the terminal shows no `/api` call | Cart after adds: Vegetable bowl €25.00, Soup €6.50, indicative total €31.50; Soup set to 3: €19.50, total €44.50; Soup removed: total €25.00. No `/api` request sent during these edits. **Pass** |
| B3 | Client | Switch restaurant, then switch user | "cart cleared" message each time; cart empty | "Restaurant changed; cart cleared." then "User changed; cart cleared.", cart "Your cart is empty." both times. **Pass** |
| B4 | Client | Submit 2 × 101 + 1 × 102 | "Order #1 acknowledged"; history shows order 1, total €31.50 | "Order #1 acknowledged. Check the recorded orders to verify storage."; cart emptied; history: Order #1 — €31.50, 2 × Vegetable bowl at €12.50, 1 × Soup at €6.50. **Pass** |
| B5 | Restaurant | Open `/restaurant`, Green Kitchen, Refresh | Incoming order 1 with the same lines and total as B4 | Order #1 — €31.50, User 1, 2 × Vegetable bowl at €12.50, 1 × Soup at €6.50, same `created_at` as B4. **Pass** |
| B6 | Restaurant | Set 101 to 13.00 EUR and unavailable, save | "Update acknowledged"; reloaded menu shows 13.00, unavailable | "Update acknowledged. The reloaded menu shows the backend's current values."; reloaded row: 13.00, Available unchecked. **Pass** |
| B7 | Client | Refresh history | Order 1 still €12.50 each, total €31.50 | Order #1 — €31.50, still 2 × Vegetable bowl at €12.50. **Pass** |
| B8 | Client | Refresh menu, then (without refreshing) put 102 in the cart; in the restaurant page make 102 unavailable; submit | Error message naming Soup as unavailable; the cart still holds 102; no new order in either history | Red error message "Dish 102 (Soup) is unavailable."; cart still holds Soup €6.50; after Refresh, client history and restaurant inbox both still show only Order #1. **Pass** |
| B9 | Client | Pick Taylor (no orders) | History shows "No recorded orders." | "User changed; cart cleared."; history "No recorded orders." **Pass** |

## 3. Discrepancies and resolutions

| # | Endpoint | Expected | Observed | Reproduction | Resolution |
|---|---|---|---|---|---|
| D1 | IF-05–07 (starter) | Order recorded and shown in both histories | Starter always acknowledged order 1; histories stayed empty | Submit any order, refresh both histories | Implemented `orders.py` (OrderService). Covered by ORD-01, HIS-01. Closed. |
| D2 | IF-04 (starter) | Update visible on reread | Starter acknowledged, menu reloaded original values | Save a price, refresh the menu | Implemented `business.update_dish`. Covered by MENU-06. Closed. |
| D3 | Any unknown `/api` path or wrong method | JSON error (contract §2: "All API responses are JSON") | Flask returned its HTML 404/405 page; the client page reports "The backend returned a non-JSON response" | `GET /api/nope`, `PUT /api/orders` | `app.py` error handler now returns the contract's error JSON on `/api` paths: 404 `NOT_FOUND`, 405 `METHOD_NOT_ALLOWED`. Covered by API-01, API-02. Closed. |
| D4 | IF-04, IF-05 | A `null` body refused as not an object | Refused with 400, but with the message "The body is not valid JSON" (it is valid JSON) | POST `null` with `application/json` | `app.py` now only refuses unparsable bodies itself; `null` reaches the service, which answers "must be a JSON object". Covered by ORD-30, MENU-19. Closed. |
| D5 | IF-04, IF-05 | Every amount the API returns is shown exactly by the pages | A price of 10^26 cents was accepted and stored, and an order of 99 at that price was recorded. Browsers hold integers exactly only up to 2^53 - 1, so the pages would show rounded amounts, and the restaurant page's own "Price is too large" guard was bypassed by calling the API directly | `POST /api/restaurants/2/menu/202` `{"price_cents": 100000000000000000000000000, "available": true}`, then order 202 × 99 | Prices and order totals above 9007199254740991 cents are now refused with 400 `INVALID_REQUEST`, before any write. Covered by MENU-20, MENU-21, ORD-34, ORD-35. Closed (see the deviation below). |
| D6 | IF-03, IF-06, IF-07 | Identifiers are positive integers (contract §2) | Python's `int()` accepted ` 1`, `+1`, `1_0` (read as 10) and the Arabic-Indic digit `١`, so those URLs returned real data | `GET /api/restaurants/%201/menu`, `GET /api/orders?user_id=%2B1` | `app.parse_id` now only converts plain ASCII digits; anything else reaches the service as text and is refused with 400. Covered by API-05. Closed. |
| D7 | `/api` itself | JSON error (contract §2) | `GET /api`, without a trailing slash, returned Flask's HTML 404, because only paths starting with `/api/` were treated as API paths | `GET /api` | `app.is_api_path` also covers `/api`. Covered by API-04. Closed. |
| D8 | IF-04, IF-05 | Calls to the data component are sequential (CT-02, data contract §2) | Flask's server runs requests in parallel threads, so a menu update could run between an order's availability check and its recording, and the order was stored with a dish that had just become unavailable. Not seen in 3,000 concurrent orders against the running server, but reproduced deterministically by API-06 | API-06 pauses an order while it is priced and sends a menu update from a second thread | `app.py` now runs each request alone, whatever server hosts the app. Covered by API-06. Closed. |
| D9 | Pages (README) | `http://localhost:5000` opens the application | On macOS the AirPlay Receiver listens on port 5000 on every address and answered 403 with an empty body, both on `localhost` (IPv6) and whenever the app was not running. Flask started without any error, so the README's "if port 5000 is busy" hint never applied | Start the app on macOS, open `http://localhost:5000` | The default port is now 8000, and the `PORT` environment variable overrides it. Closed. |

### Interface deviations and compatibility adjustments

**`METHOD_NOT_ALLOWED` (405)** is not in the contract's code table (§5), which only lists
the codes for the seven endpoints when they are used correctly. The response still uses
the contract's error shape, and the supplied pages never send a wrong method, so they are
not affected. To remove this deviation, the code would have to be added to the contract
table at the next revision, agreed with the frontend owner (§8).

**Upper limit on amounts (D5).** The contract only says that money is a nonnegative
integer number of cents. We also refuse prices and order totals above 9007199254740991
cents (JavaScript's `Number.MAX_SAFE_INTEGER`), with the existing 400 `INVALID_REQUEST`,
because the supplied pages cannot show larger amounts exactly. No realistic price comes
near this limit, so the pages are not affected. To remove the deviation, the limit would
have to be added to contract §2 at the next revision, agreed with the frontend owner (§8).

No temporary compatibility adjustment was needed, as the frontend and the fields, URLs
and status codes of the seven endpoints are unchanged.

## 4. Remaining open points

- Promotions can only be configured from Python, since the brief leaves out a route or a
  screen for them. Showing one in the browser therefore needs a Python call while the
  server runs, which is a bit awkward for a demo, so ORD-02, ORD-33 and HIS-03 cover them
  through the API instead.
- The browser run used headless Chrome on macOS only. We have not tried other browsers.
