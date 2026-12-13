# Software design description (SDD) — meal ordering backend

This document describes the design of our reconstructed backend as finalized in
December 2026, meaning the code in `app.py`, `business.py`, `orders.py`, `pricing.py` and
`results.py`, used with the supplied `data_access.py` and pages.

References: [functional specification](functional_specification_en.md) (SF-xx),
[HTTP interface contract](interface_contract_en.md) (IF-xx),
[data-access contract](data_access_contract_en.md) (DA-xx),
[technical choices](technical_choices_en.md) (CT-xx),
[previous design note](previous_design_en.md).

The diagrams are written in Mermaid with UML notation, which GitHub and most Markdown
viewers render.

## 1. Problem and design goals

The prototype split its backend into a Client module and a Restaurant module, matching
the two pages, in which each function mixed HTTP, checks and data manipulation, both
modules wrote to a shared store, and each history prepared its own descriptions and
amounts. When promotions were added, historical amounts started to change and the two
histories disagreed about the same order.

Our Loop 2 analysis gave four hypotheses for these symptoms.

| ID | Hypothesis | Design answer |
|---|---|---|
| H1 | Promotions applied differently by each side | One PricingService decides the price charged; nobody else applies a promotion. |
| H2 | Rounding per portion on one side, on the total on the other | One rounding rule, in PricingService: round each portion, then total = Σ quantity × rounded unit price. |
| H3 | Two writes, one per history | One `insert_order` per accepted order; both histories read that single record. |
| H4 | History recalculated from the current menu | The order stores a snapshot (names, unit prices, total); histories never read the menu. |

From these, we set four design goals, in this order of priority:

1. one owner per business rule;
2. an order is recorded completely or not at all;
3. both histories show the same stored data, forever;
4. the promotion, and later changes, stay local to one component.

## 2. Structure

### 2.1 Components and dependencies

```mermaid
classDiagram
    direction TB
    class app_py {
        <<component HTTP layer>>
        +users() IF-01
        +restaurants() IF-02
        +menu(restaurant_id) IF-03
        +update_menu(restaurant_id, dish_id) IF-04
        +create_order() IF-05
        +user_orders() IF-06
        +restaurant_orders(restaurant_id) IF-07
        -respond(result) CT-05 to HTTP
    }
    class MenuService {
        <<component business.py>>
        +users() Result
        +restaurants() Result
        +menu(restaurant_id) Result
        +update_dish(restaurant_id, dish_id, menu_update) Result
    }
    class OrderService {
        <<component orders.py>>
        +place_order(order_request) Result
        +orders_for_user(user_id) Result
        +orders_for_restaurant(restaurant_id) Result
        +clock() datetime
    }
    class PricingService {
        <<component pricing.py>>
        +unit_price_cents(restaurant_id, dish) int
        +set_promotion(restaurant_id, dish_id, percent_off)
        +remove_promotion(restaurant_id, dish_id)
        +clear_promotions()
    }
    class results_py {
        <<library>>
        +ok(data) Result
        +refused(reason, message) Result
        +is_int(value) bool
        +is_id(value) bool
        +MAX_EXACT_CENTS int
    }
    class data_access {
        <<component supplied>>
        +list_users() DA-01
        +list_restaurants() DA-02
        +read_menu(restaurant_id) DA-03
        +replace_dish(restaurant_id, dish) DA-04
        +insert_order(order) DA-05
        +list_orders(user_id or restaurant_id) DA-06
        +reset() DA-07
    }
    app_py ..> MenuService : IF-01 to IF-04
    app_py ..> OrderService : IF-05 to IF-07
    OrderService ..> MenuService : current menu, restaurant existence
    OrderService ..> PricingService : price of one portion
    OrderService ..> data_access : users, insert_order, list_orders
    MenuService ..> data_access : reference data, read_menu, replace_dish
    MenuService ..> results_py
    OrderService ..> results_py
```

Dependencies only point downwards, and there is no cycle. PricingService depends on
nothing, as it receives the dish and returns a number, which is why the PRC tests can
check it without HTTP or storage.

### 2.2 Responsibilities

| Component | Owns | Never does |
|---|---|---|
| HTTP layer | Reading paths, query strings and JSON bodies; `415` for a non-JSON mutation; `400` for unparsable JSON; mapping CT-05 results to the status table; JSON errors for unknown `/api` routes; a `500` without details for unexpected failures; running each request alone (CT-02). | Business checks, prices, storage calls. |
| MenuService | Reference data and the menu: validating a MenuUpdate, rejecting unknown restaurants and dishes, replacing exactly one dish. | Orders or prices charged. |
| OrderService | Everything about an order: request validation (SF-05), the snapshot (SF-06.8), the total (SF-06.3), the UTC timestamp (SF-06.7), the single write, and both histories (SF-08). | Deciding a unit price; changing a menu. |
| PricingService | The price charged for one portion: promotions and the rounding rule. | Totals, storage, HTTP. |
| data_access | Storing and returning detached copies. | Any business decision (CT-04). |

Each business rule has one owner, so changing a rule touches one module. The promotion,
for example, only changed `pricing.py`, and OrderService calls `unit_price_cents` the same
way with or without a promotion. The HTTP layer depends on service results rather than on
storage, which is why the endpoints did not change when we implemented the backend.

A page or a URL is not a component. The restaurant inbox (IF-07) and the customer history
(IF-06) are two readers of OrderService, not two modules, and keeping them in one place is
what removes H3 and H4.

## 3. Shared convention: business results (CT-05)

Every business operation that a route calls returns one of:

```python
{"status": "ok", "data": ...}                                  # success
{"status": "refused", "reason": CODE, "message": "readable"}   # expected refusal, no data
```

| Reason | HTTP status | Used for |
|---|---|---|
| `INVALID_REQUEST` | 400 | Malformed identifier, body, field type, quantity, duplicate or empty order |
| `NOT_FOUND` | 404 | Unknown user, restaurant or dish |
| `DISH_UNAVAILABLE` | 409 | A requested dish is unavailable |

`UNSUPPORTED_MEDIA_TYPE` (415), `METHOD_NOT_ALLOWED` (405) and the unknown-route
`NOT_FOUND` (404) are decided by the HTTP layer before any business call. Unexpected
exceptions are not refusals. They reach `app.unexpected_error`, which logs them and
answers `500 INTERNAL_ERROR` with a generic message.

Identifiers, quantities and prices must be JSON integers, booleans excluded (`is_int`,
`is_id`), because Python treats `True` as `1` and would otherwise accept it as an id.

## 4. Internal contracts

Each contract gives the operation, its data, its conditions, its result, its refusals
and its effect on stored data. "No effect" means every menu and every recorded order is
unchanged.

### 4.1 MenuService (`business.py`)

| Operation | Pre-conditions | Success data | Refusals | Effect |
|---|---|---|---|---|
| `users()` | none | list of `{"id", "name"}`, seed order | none | none |
| `restaurants()` | none | list of `{"id", "name"}`, seed order | none | none |
| `menu(restaurant_id)` | none: any value is accepted | detached list of Dish `{"id","name","price_cents","available"}` | `INVALID_REQUEST` if not a positive int; `NOT_FOUND` if unknown | none (SF-02.2) |
| `update_dish(restaurant_id, dish_id, menu_update)` | none | the updated Dish | `INVALID_REQUEST`: bad ids, body not an object, `price_cents` not an int from 0 to `MAX_EXACT_CENTS` (2^53 - 1, the largest integer the pages show exactly), `available` not a bool, either field missing. `NOT_FOUND`: unknown restaurant, or dish not in that restaurant | on success, exactly that dish's price and availability are replaced (SF-03.6); its name is kept and extra keys are ignored (SF-03.2). On refusal, no effect (SF-03.9–10) |

Example:

```python
>>> business.update_dish(1, 101, {"price_cents": 1300, "available": False, "name": "x"})
{"status": "ok", "data": {"id": 101, "name": "Vegetable bowl", "price_cents": 1300, "available": False}}
>>> business.update_dish(1, 201, {"price_cents": 100, "available": True})
{"status": "refused", "reason": "NOT_FOUND", "message": "Dish not found in this restaurant."}
```

### 4.2 PricingService (`pricing.py`)

The rule agreed for Cycle 2 is that a promotion takes a percentage off one dish of one
restaurant, and the charged unit price is

`unit_price = round_half_up(menu_price × (100 − percent) / 100)`, in whole cents.

We compute it with `Decimal` rather than floats, because a half cent has to round up
every time, while in floats 165 × (1 − 0.30) gives 115.49999999999999 and rounds down.

| Operation | Pre-conditions | Result | Errors | Effect |
|---|---|---|---|---|
| `unit_price_cents(restaurant_id, dish)` | `dish` is a menu Dish read for this restaurant (`id`, `price_cents` int ≥ 0) | price of one portion in cents, int ≥ 0; the menu price when no promotion applies (SF-10.1) | none | none |
| `set_promotion(restaurant_id, dish_id, percent_off)` | ids of an existing dish (not checked: configuration is not exposed over HTTP) | `None` | `ValueError` if percent is outside 0–100; nothing stored | replaces any promotion on that dish for **future** orders only |
| `remove_promotion(restaurant_id, dish_id)` | none | `None` | none | future orders pay the menu price; recorded orders keep theirs |
| `clear_promotions()` | none | `None` | none | baseline without promotion (used by tests) |

`set_promotion` raises instead of returning a refusal, because it is a configuration
call with no HTTP route and no end user, which makes an out-of-range percentage a misuse
(CT-05) rather than an expected business outcome.

Examples, from menu price to charged unit price:

| Menu price | Promotion | Exact | Charged | Case |
|---|---|---|---|---|
| 1250 | 10% | 1125 | 1125 | ORD-02 |
| 1245 | 10% | 1120.5 | **1121** (half up; banker's rounding would give 1120) | PRC-01 |
| 1006 | 10% | 905.4 | 905 | PRC-02 |
| 1002 | 12.5% | 876.75 | 877 | PRC-03 |
| 1250 | 100% | 0 | 0 | PRC-06 |

### 4.3 OrderService (`orders.py`)

**`place_order(order_request) -> Result`** (IF-05; SF-05, SF-06, SF-07)

- Input: `{"user_id": int, "restaurant_id": int, "items": [{"dish_id": int, "quantity": int}, ...]}`.
  Extra keys (for example a client-side total) are ignored (SF-06.2).
- Pre-conditions: none; any value is accepted and checked.
- Checking order: (1) the form, meaning an object, positive ids, a non-empty list of
  line objects, quantities 1–99 and no repeated dish, else `INVALID_REQUEST`; (2) the user
  exists, the restaurant exists and each dish is in this restaurant's current menu, else
  `NOT_FOUND`; (3) each dish is available, else `DISH_UNAVAILABLE`; (4) once priced, the
  total is at most `MAX_EXACT_CENTS`, else `INVALID_REQUEST` (ORD-35). Only the first failing
  check is reported, with a message naming the dish concerned. SF-05 does not impose an
  order, so ours is our own choice, fixed by ORD-31 and ORD-32.
- Success data: `{"order_id": int}`, the identifier allocated by DA-05.
- Effect on success: exactly one call to `data_access.insert_order` with the snapshot

  ```json
  {"user_id": 1, "restaurant_id": 1, "created_at": "2026-10-07T12:00:00Z",
   "items": [{"dish_id": 101, "name": "Vegetable bowl", "quantity": 2, "unit_price_cents": 1125},
             {"dish_id": 102, "name": "Soup", "quantity": 1, "unit_price_cents": 650}],
   "total_cents": 2900}
  ```

  where names come from the menu **at submission**, `unit_price_cents` comes from
  PricingService **at submission** (SF-06.1), `total_cents = Σ quantity × unit_price_cents`
  (SF-06.3), and `created_at` is `clock()` converted to UTC with a `Z` suffix (SF-06.7).
- Effect on refusal: none. All checks finish before the only write, so no partial
  order can exist (SF-07.2–4).
- Errors: if the write itself raises, the exception propagates and the HTTP layer
  returns 500. Because there was only one write, nothing is recorded (ORD-27).

Example (no promotion, dish 103 unavailable in the seed data):

```python
>>> orders.place_order({"user_id": 1, "restaurant_id": 1,
...                     "items": [{"dish_id": 101, "quantity": 1}, {"dish_id": 103, "quantity": 1}]})
{"status": "refused", "reason": "DISH_UNAVAILABLE", "message": "Dish 103 (Fruit tart) is unavailable."}
```

**`orders_for_user(user_id)` / `orders_for_restaurant(restaurant_id)`** (IF-06, IF-07; SF-08, SF-09)

- Success data: list of stored Orders (`id` added by storage), newest first, `[]` if none.
- Refusals: `INVALID_REQUEST` for a non-positive or non-integer id, `NOT_FOUND` for an
  unknown user or restaurant. DA-06 alone would return `[]` for an unknown id, so the
  service checks existence first, otherwise a typo would look like an empty history.
- Effect: none. Both read the same stored record through DA-06 and never consult the
  menu or PricingService, which means they agree (SF-08.3) and do not change after menu
  or promotion changes (SF-09).

**`clock`** is a module-level function returning an aware `datetime`. The tests replace
it to check `created_at` exactly, and in normal use it reads the system clock in UTC.

### 4.4 HTTP layer (`app.py`)

| Situation | Response |
|---|---|
| Result `ok` | 200 with `data` (IF-04 returns `{"ok": true}`; IF-05 returns 201) |
| Result `refused` | `{"error": {"code": reason, "message": message}}` with the status in §3 |
| Mutation without `Content-Type: application/json` | 415 `UNSUPPORTED_MEDIA_TYPE` |
| Body is not valid JSON | 400 `INVALID_REQUEST` |
| Valid JSON that is not an object (`null`, array) | passed to the service, which refuses it: 400 |
| Unknown `/api` route (including `/api` itself) / wrong method | 404 `NOT_FOUND` / 405 `METHOD_NOT_ALLOWED`, JSON |
| Unexpected exception | 500 `INTERNAL_ERROR`, generic message, details only in the server log |

A path or query id is converted to an int only when it is made of plain ASCII digits.
Anything else (`abc`, but also ` 1`, `+1`, `1_0` or `١`, which Python's `int()` would
accept) is passed on as text, and the service refuses it with `INVALID_REQUEST`, so the
validation rule lives in one place only.

Requests run one at a time. CT-02 and the data contract (§2) assume sequential calls, but
Flask serves requests in parallel threads, so `app.py` wraps the WSGI application in a
lock. Without it, a menu update could run between an order's availability check and its
recording (API-06). The lock sits around the whole request rather than in the services,
because it is a property of how the app is hosted, and it then holds for any server.

## 5. Interactions

### 5.1 Accepted and refused order (IF-05)

```mermaid
sequenceDiagram
    autonumber
    actor C as Client page
    participant H as HTTP layer
    participant O as OrderService
    participant M as MenuService
    participant P as PricingService
    participant D as data_access

    C->>H: POST /api/orders {user_id, restaurant_id, items}
    alt body not JSON / not parsable
        H-->>C: 415 or 400 error JSON
    else JSON body
        H->>O: place_order(order_request)
        O->>O: check form (SF-05.1-3, 8-9)
        alt malformed
            O-->>H: refused INVALID_REQUEST
        else well formed
            O->>D: list_users()
            O->>M: menu(restaurant_id)
            M->>D: read_menu(restaurant_id)
            D-->>M: current dishes (copy)
            M-->>O: ok(dishes)
            alt unknown user, restaurant or dish
                O-->>H: refused NOT_FOUND
            else a dish is unavailable
                O-->>H: refused DISH_UNAVAILABLE
            else all checks pass
                loop each line
                    O->>P: unit_price_cents(restaurant_id, dish)
                    P-->>O: price of one portion
                end
                O->>O: snapshot, total = Σ qty × unit price, created_at = clock() in UTC
                O->>D: insert_order(snapshot)
                D-->>O: order_id
                O-->>H: ok({order_id})
            end
        end
        H-->>C: 201 {order_id} or 400/404/409 error JSON
    end
    Note over O,D: Refused paths never reach insert_order: nothing is recorded (SF-07)
```

### 5.2 Reading the histories (IF-06, IF-07)

```mermaid
sequenceDiagram
    actor C as Client page
    actor R as Restaurant page
    participant H as HTTP layer
    participant O as OrderService
    participant D as data_access
    C->>H: GET /api/orders?user_id=1
    H->>O: orders_for_user(1)
    O->>D: list_orders(user_id=1)
    D-->>O: stored snapshots, newest first
    O-->>H: ok(orders)
    H-->>C: 200 [Order...]
    R->>H: GET /api/restaurants/1/orders
    H->>O: orders_for_restaurant(1)
    O->>D: list_orders(restaurant_id=1)
    D-->>O: the same stored snapshots
    O-->>H: ok(orders)
    H-->>R: 200 [Order...]
    Note over O,D: No menu or pricing call: histories show what was recorded (SF-08.3, SF-09)
```

### 5.3 Menu update (IF-04)

The HTTP layer checks the content type and parses the body, then calls
`MenuService.update_dish`. The service validates the body, reads the menu, finds the
dish and calls `replace_dish` once with the full dish. Recorded orders are not
touched, because they hold their own copies (HIS-03).

## 6. What we kept and changed from the prototype

| Prototype (documented) | Reconstruction | Why |
|---|---|---|
| Two modules, Client and Restaurant, matching the pages | Components by business responsibility: Menu, Order, Pricing | The page split made two owners for the same order; one owner removes H1–H4. |
| Functions mixed HTTP, checks and data | Three layers: HTTP → business → data access (CT-03) | Business rules testable without HTTP; storage replaceable. |
| Each history prepared descriptions and amounts | Amounts fixed once, stored as a snapshot; histories only read | Same values in both histories, unchanged by later edits (SF-08.3, SF-09). |
| Both modules wrote a common store | Only OrderService writes orders, only MenuService writes dishes | One writer per kind of data. |
| No direct call between modules | OrderService calls MenuService and PricingService through documented contracts | Reuse instead of a second copy of the menu and pricing rules. |
| Kept | The pages, URLs, JSON shapes and error codes (IF-01–IF-07), the supplied menu operation and its signature, the data component | Fixed by the customer and supplier (CT-01, CT-04). |

Not everything in the PoC diagnosis has the same standing. The module split, the mixing
of concerns, the shared store and the separate preparation of amounts are stated in the
previous design note. H1–H4 (asymmetric promotions, rounding stage, two writes,
recalculation) are only our hypotheses, as the PoC source was never supplied.
Nevertheless, the design removes every one of them, and a test checks each (ORD-02,
ORD-33/PRC-01, ORD-27, HIS-03).

## 7. Changes since Cycle 1

| Cycle 1 design | Final | Reason |
|---|---|---|
| Two HTTP components, CustomerRoutes and RestaurantRoutes | One `app.py` | The routes only translate; splitting them by page brought nothing and echoed the PoC split. |
| PricingService valued the whole order | PricingService prices one portion; OrderService computes the total | Fixes the rounding stage in one place (Loop 2 H2): round per portion, then multiply. A dedicated test (ORD-33) tells the two stages apart. |
| An extra error type carrying the faulty order item | CT-05 refusal whose message names the dish | The HTTP error shape is fixed (contract §5); the browser shows the message. |
| `update_dish` required a positive price | Price ≥ 0 | SF-03.4 allows a free dish (MENU-07). |
| Promotions excluded | Cycle 2 promotion added in `pricing.py` only | Confirms the design goal: the evolution touched one component, and no history test changed. |
| Rejection after the availability check only | Three stages: form, references, availability | Matches SF-05; the order of reports is our choice (ORD-31, ORD-32). |
| `clock` not specified | Injectable clock | Makes `created_at` testable exactly (ORD-01, ORD-07). |

## 8. Future changes (design only)

### 8.1 Persistent storage

What changes:

- `data_access.py` is replaced by a provider with the same seven operations (DA-01–DA-07),
  backed by a database. `insert_order` becomes one transaction writing the order and its
  lines together, so a failure still leaves nothing (as ORD-27 checks today).
- Today one lock in `app.py` makes requests sequential, which only works inside one
  process. With a database shared by several processes, two requests could read a dish
  as available just before a restaurant disables it. SF-06.1 accepts this (the price and availability
  at processing time apply), but if a strict guarantee is needed, `place_order` should
  read the menu and insert inside one transaction, or recheck availability in the insert.
  We would favour consistency here, as refusing an order is better than showing two
  different values.
- Order identifiers come from the database, and `reset()` is only for test databases.
- Promotions, which live in memory in `pricing.py` today, would also need storing,
  behind a storage call owned by PricingService.

What stays is the HTTP layer, the CT-05 results, and the MenuService, OrderService and
PricingService contracts. The snapshot design already suits a database, because an order
row never references the live menu price, and the tests would run unchanged against a
test database since they only use the public contract and `reset()`.

### 8.2 Restaurant fulfillment (accept/refuse, preparation, delivery, confirmation)

What changes:

- Order gains a `status` and a status history:
  `RECORDED → ACCEPTED → IN_PREPARATION → OUT_FOR_DELIVERY → DELIVERED`, or
  `RECORDED → REFUSED_BY_RESTAURANT`.
- A new FulfillmentService (or new OrderService operations) owns the transitions
  `accept(restaurant_id, order_id)`, `refuse(restaurant_id, order_id, reason)`,
  `start_preparation`, `dispatch` and `confirm_delivery(user_id, order_id)`. Each one
  checks that the caller is the order's restaurant (or its customer, for confirmation)
  and that the transition is allowed from the current status, and refuses with
  `INVALID_TRANSITION` (409) or `NOT_FOUND` otherwise.
- This refusal is different from SF-07, because the order is already recorded, so
  refusing it changes its status but never deletes it or its amounts.
- Data access needs a new operation, for example `update_order_status(order_id,
  status, at)`, which would be the only write after insertion. Snapshot fields stay
  read-only.
- New HTTP endpoints, for example `POST /api/restaurants/{id}/orders/{order_id}/status`,
  and new page controls would need a new version of the interface contract, agreed with
  the frontend owner (contract §8).

The restaurant page would call the transitions on its inbox, and the client page would
confirm delivery. Both histories show the same status, because it is stored once, in the
order.

What stays is `place_order`, MenuService, PricingService and the snapshot. IF-06 and
IF-07 keep their shape, since responses may already carry extra fields (contract §4).

```mermaid
stateDiagram-v2
    [*] --> RECORDED : place_order accepted
    RECORDED --> ACCEPTED : restaurant accepts
    RECORDED --> REFUSED_BY_RESTAURANT : restaurant refuses
    ACCEPTED --> IN_PREPARATION : start preparation
    IN_PREPARATION --> OUT_FOR_DELIVERY : dispatch
    OUT_FOR_DELIVERY --> DELIVERED : customer confirms
    REFUSED_BY_RESTAURANT --> [*]
    DELIVERED --> [*]
```

## 9. Known limits

- Promotions have no HTTP route or screen, as the brief excludes them. They are set from
  Python and are lost on restart.
- `orders_for_restaurant` checks that the restaurant exists by reading its menu through
  `MenuService.menu`. That's cheap in memory and keeps a single definition of "unknown
  restaurant", but with a database a dedicated existence check would be better.
- There is no detection of a submission sent twice, which SF-06 does not require.
