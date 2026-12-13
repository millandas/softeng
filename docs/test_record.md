# Test record

One section per test run, appended by `python -m tests.record_run`. Each case ID
links the test specification, the executable test and its verdict. Discrepancies
and decisions about them are written under the run they concern.

Each run names the version tested (v0, v1, ...). Versions are numbered in order, and
each one is a git tag on the exact commit tested in the project repository.

## Run 2026-12-11 12:55 UTC - version v0

- Selection: whole suite
- Environment: Python 3.12.10, Flask 3.1.3, Darwin 27.0.0
- Result: 61 run, 61 passed, 0 failed

| Case | Description | Verdict | Detail |
| --- | --- | --- | --- |
| HIS-01 | each reader sees only its orders, in reverse recording order (SF-08.4). | pass |  |
| HIS-02 | a user and a restaurant with no order both get [] (SF-08.5). | pass |  |
| HIS-03 (Loop 2 TC5) | ending a promotion and editing the menu change no history. | pass |  |
| HIS-04 | /orders without user_id gives 400. | pass |  |
| HIS-05 | user_id=abc gives 400. | pass |  |
| HIS-06 | user 99 gives 404. | pass |  |
| HIS-07 | restaurant 0 is not an identifier: 400. | pass |  |
| HIS-08 | restaurant 99 gives 404. | pass |  |
| MENU-01 | IF-01 returns the three seeded users. | pass |  |
| MENU-02 | IF-02 returns the two seeded restaurants. | pass |  |
| MENU-03 | IF-03 returns the restaurant's dishes; storage is unchanged (SF-02). | pass |  |
| MENU-04 | /restaurants/abc/menu gives 400 INVALID_REQUEST. | pass |  |
| MENU-05 | /restaurants/99/menu gives 404 NOT_FOUND. | pass |  |
| MENU-06 | new price and availability are reread; name and other dishes kept. | pass |  |
| MENU-07 | price 0 is the last accepted price (SF-03.4). | pass |  |
| MENU-08 | price -1 is the first rejected price. | pass |  |
| MENU-09 | price 12.5 is not whole cents. | pass |  |
| MENU-10 | price true is not an integer. | pass |  |
| MENU-11 | available "yes" is not a boolean. | pass |  |
| MENU-12 | price and availability must be sent together (SF-03.3). | pass |  |
| MENU-13 | dish 999 does not exist. | pass |  |
| MENU-14 | dish 201 belongs to restaurant 2, not 1 (SF-02.3). | pass |  |
| MENU-15 | restaurant 99 does not exist. | pass |  |
| MENU-16 | dish id abc gives 400 INVALID_REQUEST. | pass |  |
| MENU-17 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| ORD-01 (Loop 2 TC1) | one snapshot with names, prices, total and UTC time. | pass |  |
| ORD-02 (Loop 2 TC2) | 10% off dish 101 gives 1125 per bowl, total 2900, in both. | pass |  |
| ORD-03 | a price change after the menu was loaded applies (SF-06.1). | pass |  |
| ORD-04 | a total sent by the client does not set the price (SF-06.2). | pass |  |
| ORD-05 | quantity 1 is the lowest accepted quantity. | pass |  |
| ORD-06 | quantity 99 is the highest accepted quantity. | pass |  |
| ORD-07 | a server clock at 14:00+02:00 is recorded as 12:00:00Z (SF-06.7). | pass |  |
| ORD-08 | quantity 0 is the first rejected quantity below the range. | pass |  |
| ORD-09 | quantity 100 is the first rejected quantity above the range. | pass |  |
| ORD-10 | quantity true is not an integer (SF-05.2). | pass |  |
| ORD-11 | quantity 1.0 is not an integer. | pass |  |
| ORD-12 | an order with no line (SF-05.1). | pass |  |
| ORD-13 | dish 101 in two lines (SF-05.3). | pass |  |
| ORD-14 | user_id true is not an identifier (SF-05.8). | pass |  |
| ORD-15 | restaurant_id -1 is not an identifier (SF-05.8). | pass |  |
| ORD-16 | dish_id "101" is a string, not an integer (SF-05.9). | pass |  |
| ORD-17 | no items field (SF-05.9). | pass |  |
| ORD-18 | items is an object, not a list (SF-05.9). | pass |  |
| ORD-19 | the body is a JSON array, not an object. | pass |  |
| ORD-20 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| ORD-21 | an unparsable JSON body gives 400 INVALID_REQUEST. | pass |  |
| ORD-22 | user 99 does not exist (SF-05.5). | pass |  |
| ORD-23 | restaurant 99 does not exist (SF-05.6). | pass |  |
| ORD-24 | dish 999 is not on restaurant 1's menu (SF-05.4). | pass |  |
| ORD-25 | dish 201 belongs to restaurant 2, not 1 (SF-05.4). | pass |  |
| ORD-26 (Loop 2 TC3) | one unavailable line (103) rejects the order with 409. | pass |  |
| ORD-27 (Loop 2 TC6) | if the single write fails: 500, no details, nothing recorded. | pass |  |
| PRC-01 (Loop 2 TC4) | 10% off 1245 is 1120.5, charged 1121. | pass |  |
| PRC-02 | 10% off 1006 is 905.4, charged 905. | pass |  |
| PRC-03 | 12.5% off 1002 is 876.75, charged 877. | pass |  |
| PRC-04 | without a promotion the menu price is charged (baseline, SF-10.1). | pass |  |
| PRC-05 | a promotion on dish 101 of restaurant 1 affects no other dish (SF-02.3). | pass |  |
| PRC-06 | 100% off is the last accepted percentage; the dish costs 0. | pass |  |
| PRC-07 | 101% off is the first rejected percentage; no promotion is stored. | pass |  |
| PRC-08 | 0% off is the lowest accepted percentage; the menu price is charged. | pass |  |
| PRC-09 | -1% (a surcharge) is rejected; no promotion is stored. | pass |  |

## Run 2026-12-11 12:56 UTC - version v1

- Selection: whole suite
- Environment: Python 3.12.10, Flask 3.1.3, Darwin 27.0.0
- Result: 61 run, 61 passed, 0 failed

| Case | Description | Verdict | Detail |
| --- | --- | --- | --- |
| HIS-01 | each reader sees only its orders, in reverse recording order (SF-08.4). | pass |  |
| HIS-02 | a user and a restaurant with no order both get [] (SF-08.5). | pass |  |
| HIS-03 (Loop 2 TC5) | ending a promotion and editing the menu change no history. | pass |  |
| HIS-04 | /orders without user_id gives 400. | pass |  |
| HIS-05 | user_id=abc gives 400. | pass |  |
| HIS-06 | user 99 gives 404. | pass |  |
| HIS-07 | restaurant 0 is not an identifier: 400. | pass |  |
| HIS-08 | restaurant 99 gives 404. | pass |  |
| MENU-01 | IF-01 returns the three seeded users. | pass |  |
| MENU-02 | IF-02 returns the two seeded restaurants. | pass |  |
| MENU-03 | IF-03 returns the restaurant's dishes; storage is unchanged (SF-02). | pass |  |
| MENU-04 | /restaurants/abc/menu gives 400 INVALID_REQUEST. | pass |  |
| MENU-05 | /restaurants/99/menu gives 404 NOT_FOUND. | pass |  |
| MENU-06 | new price and availability are reread; name and other dishes kept. | pass |  |
| MENU-07 | price 0 is the last accepted price (SF-03.4). | pass |  |
| MENU-08 | price -1 is the first rejected price. | pass |  |
| MENU-09 | price 12.5 is not whole cents. | pass |  |
| MENU-10 | price true is not an integer. | pass |  |
| MENU-11 | available "yes" is not a boolean. | pass |  |
| MENU-12 | price and availability must be sent together (SF-03.3). | pass |  |
| MENU-13 | dish 999 does not exist. | pass |  |
| MENU-14 | dish 201 belongs to restaurant 2, not 1 (SF-02.3). | pass |  |
| MENU-15 | restaurant 99 does not exist. | pass |  |
| MENU-16 | dish id abc gives 400 INVALID_REQUEST. | pass |  |
| MENU-17 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| ORD-01 (Loop 2 TC1) | one snapshot with names, prices, total and UTC time. | pass |  |
| ORD-02 (Loop 2 TC2) | 10% off dish 101 gives 1125 per bowl, total 2900, in both. | pass |  |
| ORD-03 | a price change after the menu was loaded applies (SF-06.1). | pass |  |
| ORD-04 | a total sent by the client does not set the price (SF-06.2). | pass |  |
| ORD-05 | quantity 1 is the lowest accepted quantity. | pass |  |
| ORD-06 | quantity 99 is the highest accepted quantity. | pass |  |
| ORD-07 | a server clock at 14:00+02:00 is recorded as 12:00:00Z (SF-06.7). | pass |  |
| ORD-08 | quantity 0 is the first rejected quantity below the range. | pass |  |
| ORD-09 | quantity 100 is the first rejected quantity above the range. | pass |  |
| ORD-10 | quantity true is not an integer (SF-05.2). | pass |  |
| ORD-11 | quantity 1.0 is not an integer. | pass |  |
| ORD-12 | an order with no line (SF-05.1). | pass |  |
| ORD-13 | dish 101 in two lines (SF-05.3). | pass |  |
| ORD-14 | user_id true is not an identifier (SF-05.8). | pass |  |
| ORD-15 | restaurant_id -1 is not an identifier (SF-05.8). | pass |  |
| ORD-16 | dish_id "101" is a string, not an integer (SF-05.9). | pass |  |
| ORD-17 | no items field (SF-05.9). | pass |  |
| ORD-18 | items is an object, not a list (SF-05.9). | pass |  |
| ORD-19 | the body is a JSON array, not an object. | pass |  |
| ORD-20 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| ORD-21 | an unparsable JSON body gives 400 INVALID_REQUEST. | pass |  |
| ORD-22 | user 99 does not exist (SF-05.5). | pass |  |
| ORD-23 | restaurant 99 does not exist (SF-05.6). | pass |  |
| ORD-24 | dish 999 is not on restaurant 1's menu (SF-05.4). | pass |  |
| ORD-25 | dish 201 belongs to restaurant 2, not 1 (SF-05.4). | pass |  |
| ORD-26 (Loop 2 TC3) | one unavailable line (103) rejects the order with 409. | pass |  |
| ORD-27 (Loop 2 TC6) | if the single write fails: 500, no details, nothing recorded. | pass |  |
| PRC-01 (Loop 2 TC4) | 10% off 1245 is 1120.5, charged 1121. | pass |  |
| PRC-02 | 10% off 1006 is 905.4, charged 905. | pass |  |
| PRC-03 | 12.5% off 1002 is 876.75, charged 877. | pass |  |
| PRC-04 | without a promotion the menu price is charged (baseline, SF-10.1). | pass |  |
| PRC-05 | a promotion on dish 101 of restaurant 1 affects no other dish (SF-02.3). | pass |  |
| PRC-06 | 100% off is the last accepted percentage; the dish costs 0. | pass |  |
| PRC-07 | 101% off is the first rejected percentage; no promotion is stored. | pass |  |
| PRC-08 | 0% off is the lowest accepted percentage; the menu price is charged. | pass |  |
| PRC-09 | -1% (a surcharge) is rejected; no promotion is stored. | pass |  |

## Run 2026-12-13 08:25 UTC - version v2

- Selection: whole suite
- Environment: Python 3.14.4, Flask 3.1.3, Darwin 24.6.0
- Result: 75 run, 75 passed, 0 failed

| Case | Description | Verdict | Detail |
| --- | --- | --- | --- |
| API-01 | GET /api/nope gives 404 NOT_FOUND as JSON, not an HTML page. | pass |  |
| API-02 | PUT /api/orders gives 405 METHOD_NOT_ALLOWED as JSON; nothing recorded. | pass |  |
| API-03 | the two workspaces are still served as HTML at / and /restaurant. | pass |  |
| HIS-01 | each reader sees only its orders, in reverse recording order (SF-08.4). | pass |  |
| HIS-02 | a user and a restaurant with no order both get [] (SF-08.5). | pass |  |
| HIS-03 (Loop 2 TC5) | ending a promotion and editing the menu change no history. | pass |  |
| HIS-04 | /orders without user_id gives 400. | pass |  |
| HIS-05 | user_id=abc gives 400. | pass |  |
| HIS-06 | user 99 gives 404. | pass |  |
| HIS-07 | restaurant 0 is not an identifier: 400. | pass |  |
| HIS-08 | restaurant 99 gives 404. | pass |  |
| HIS-09 | user_id=0 is not an identifier: 400. | pass |  |
| HIS-10 | user_id=-1 is not an identifier: 400. | pass |  |
| HIS-11 | user_id=true is text, not an identifier: 400. | pass |  |
| MENU-01 | IF-01 returns the three seeded users. | pass |  |
| MENU-02 | IF-02 returns the two seeded restaurants. | pass |  |
| MENU-03 | IF-03 returns the restaurant's dishes; storage is unchanged (SF-02). | pass |  |
| MENU-04 | /restaurants/abc/menu gives 400 INVALID_REQUEST. | pass |  |
| MENU-05 | /restaurants/99/menu gives 404 NOT_FOUND. | pass |  |
| MENU-06 | new price and availability are reread; name and other dishes kept. | pass |  |
| MENU-07 | price 0 is the last accepted price (SF-03.4). | pass |  |
| MENU-08 | price -1 is the first rejected price. | pass |  |
| MENU-09 | price 12.5 is not whole cents. | pass |  |
| MENU-10 | price true is not an integer. | pass |  |
| MENU-11 | available "yes" is not a boolean. | pass |  |
| MENU-12 | price and availability must be sent together (SF-03.3). | pass |  |
| MENU-13 | dish 999 does not exist. | pass |  |
| MENU-14 | dish 201 belongs to restaurant 2, not 1 (SF-02.3). | pass |  |
| MENU-15 | restaurant 99 does not exist. | pass |  |
| MENU-16 | dish id abc gives 400 INVALID_REQUEST. | pass |  |
| MENU-17 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| MENU-18 | updating dish 201 of restaurant 2 leaves restaurant 1 unchanged (SF-03.6). | pass |  |
| MENU-19 | a JSON null body is not a MenuUpdate object. | pass |  |
| ORD-01 (Loop 2 TC1) | one snapshot with names, prices, total and UTC time. | pass |  |
| ORD-02 (Loop 2 TC2) | 10% off dish 101 gives 1125 per bowl, total 2900, in both. | pass |  |
| ORD-03 | a price change after the menu was loaded applies (SF-06.1). | pass |  |
| ORD-04 | a total sent by the client does not set the price (SF-06.2). | pass |  |
| ORD-05 | quantity 1 is the lowest accepted quantity. | pass |  |
| ORD-06 | quantity 99 is the highest accepted quantity. | pass |  |
| ORD-07 | a server clock at 14:00+02:00 is recorded as 12:00:00Z (SF-06.7). | pass |  |
| ORD-08 | quantity 0 is the first rejected quantity below the range. | pass |  |
| ORD-09 | quantity 100 is the first rejected quantity above the range. | pass |  |
| ORD-10 | quantity true is not an integer (SF-05.2). | pass |  |
| ORD-11 | quantity 1.0 is not an integer. | pass |  |
| ORD-12 | an order with no line (SF-05.1). | pass |  |
| ORD-13 | dish 101 in two lines (SF-05.3). | pass |  |
| ORD-14 | user_id true is not an identifier (SF-05.8). | pass |  |
| ORD-15 | restaurant_id -1 is not an identifier (SF-05.8). | pass |  |
| ORD-16 | dish_id "101" is a string, not an integer (SF-05.9). | pass |  |
| ORD-17 | no items field (SF-05.9). | pass |  |
| ORD-18 | items is an object, not a list (SF-05.9). | pass |  |
| ORD-19 | the body is a JSON array, not an object. | pass |  |
| ORD-20 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| ORD-21 | an unparsable JSON body gives 400 INVALID_REQUEST. | pass |  |
| ORD-22 | user 99 does not exist (SF-05.5). | pass |  |
| ORD-23 | restaurant 99 does not exist (SF-05.6). | pass |  |
| ORD-24 | dish 999 is not on restaurant 1's menu (SF-05.4). | pass |  |
| ORD-25 | dish 201 belongs to restaurant 2, not 1 (SF-05.4). | pass |  |
| ORD-26 (Loop 2 TC3) | one unavailable line (103) rejects the order with 409. | pass |  |
| ORD-27 (Loop 2 TC6) | if the single write fails: 500, no details, nothing recorded. | pass |  |
| ORD-28 | a line that is a number, not an object (SF-05.9). | pass |  |
| ORD-29 | a line with no quantity field (SF-05.9). | pass |  |
| ORD-30 | a JSON null body is valid JSON but not an order object. | pass |  |
| ORD-31 | unknown user plus quantity 0 gives 400: form is checked before references. | pass |  |
| ORD-32 | unknown user plus unavailable dish 103 gives 404: the user is checked first. | pass |  |
| ORD-33 | 3 x (10% off 1245) is 3 x 1121 = 3363, not round(3361.5) = 3362. | pass |  |
| PRC-01 (Loop 2 TC4) | 10% off 1245 is 1120.5, charged 1121. | pass |  |
| PRC-02 | 10% off 1006 is 905.4, charged 905. | pass |  |
| PRC-03 | 12.5% off 1002 is 876.75, charged 877. | pass |  |
| PRC-04 | without a promotion the menu price is charged (baseline, SF-10.1). | pass |  |
| PRC-05 | a promotion on dish 101 of restaurant 1 affects no other dish (SF-02.3). | pass |  |
| PRC-06 | 100% off is the last accepted percentage; the dish costs 0. | pass |  |
| PRC-07 | 101% off is the first rejected percentage; no promotion is stored. | pass |  |
| PRC-08 | 0% off is the lowest accepted percentage; the menu price is charged. | pass |  |
| PRC-09 | -1% (a surcharge) is rejected; no promotion is stored. | pass |  |

## Run 2026-12-13 18:13 UTC - version v3

- Selection: whole suite
- Environment: Python 3.14.4, Flask 3.1.3, Darwin 24.6.0
- Result: 75 run, 75 passed, 0 failed

| Case | Description | Verdict | Detail |
| --- | --- | --- | --- |
| API-01 | GET /api/nope gives 404 NOT_FOUND as JSON, not an HTML page. | pass |  |
| API-02 | PUT /api/orders gives 405 METHOD_NOT_ALLOWED as JSON; nothing recorded. | pass |  |
| API-03 | the two workspaces are still served as HTML at / and /restaurant. | pass |  |
| HIS-01 | each reader sees only its orders, in reverse recording order (SF-08.4). | pass |  |
| HIS-02 | a user and a restaurant with no order both get [] (SF-08.5). | pass |  |
| HIS-03 (Loop 2 TC5) | ending a promotion and editing the menu change no history. | pass |  |
| HIS-04 | /orders without user_id gives 400. | pass |  |
| HIS-05 | user_id=abc gives 400. | pass |  |
| HIS-06 | user 99 gives 404. | pass |  |
| HIS-07 | restaurant 0 is not an identifier: 400. | pass |  |
| HIS-08 | restaurant 99 gives 404. | pass |  |
| HIS-09 | user_id=0 is not an identifier: 400. | pass |  |
| HIS-10 | user_id=-1 is not an identifier: 400. | pass |  |
| HIS-11 | user_id=true is text, not an identifier: 400. | pass |  |
| MENU-01 | IF-01 returns the three seeded users. | pass |  |
| MENU-02 | IF-02 returns the two seeded restaurants. | pass |  |
| MENU-03 | IF-03 returns the restaurant's dishes; storage is unchanged (SF-02). | pass |  |
| MENU-04 | /restaurants/abc/menu gives 400 INVALID_REQUEST. | pass |  |
| MENU-05 | /restaurants/99/menu gives 404 NOT_FOUND. | pass |  |
| MENU-06 | new price and availability are reread; name and other dishes kept. | pass |  |
| MENU-07 | price 0 is the last accepted price (SF-03.4). | pass |  |
| MENU-08 | price -1 is the first rejected price. | pass |  |
| MENU-09 | price 12.5 is not whole cents. | pass |  |
| MENU-10 | price true is not an integer. | pass |  |
| MENU-11 | available "yes" is not a boolean. | pass |  |
| MENU-12 | price and availability must be sent together (SF-03.3). | pass |  |
| MENU-13 | dish 999 does not exist. | pass |  |
| MENU-14 | dish 201 belongs to restaurant 2, not 1 (SF-02.3). | pass |  |
| MENU-15 | restaurant 99 does not exist. | pass |  |
| MENU-16 | dish id abc gives 400 INVALID_REQUEST. | pass |  |
| MENU-17 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| MENU-18 | updating dish 201 of restaurant 2 leaves restaurant 1 unchanged (SF-03.6). | pass |  |
| MENU-19 | a JSON null body is not a MenuUpdate object. | pass |  |
| ORD-01 (Loop 2 TC1) | one snapshot with names, prices, total and UTC time. | pass |  |
| ORD-02 (Loop 2 TC2) | 10% off dish 101 gives 1125 per bowl, total 2900, in both. | pass |  |
| ORD-03 | a price change after the menu was loaded applies (SF-06.1). | pass |  |
| ORD-04 | a total sent by the client does not set the price (SF-06.2). | pass |  |
| ORD-05 | quantity 1 is the lowest accepted quantity. | pass |  |
| ORD-06 | quantity 99 is the highest accepted quantity. | pass |  |
| ORD-07 | a server clock at 14:00+02:00 is recorded as 12:00:00Z (SF-06.7). | pass |  |
| ORD-08 | quantity 0 is the first rejected quantity below the range. | pass |  |
| ORD-09 | quantity 100 is the first rejected quantity above the range. | pass |  |
| ORD-10 | quantity true is not an integer (SF-05.2). | pass |  |
| ORD-11 | quantity 1.0 is not an integer. | pass |  |
| ORD-12 | an order with no line (SF-05.1). | pass |  |
| ORD-13 | dish 101 in two lines (SF-05.3). | pass |  |
| ORD-14 | user_id true is not an identifier (SF-05.8). | pass |  |
| ORD-15 | restaurant_id -1 is not an identifier (SF-05.8). | pass |  |
| ORD-16 | dish_id "101" is a string, not an integer (SF-05.9). | pass |  |
| ORD-17 | no items field (SF-05.9). | pass |  |
| ORD-18 | items is an object, not a list (SF-05.9). | pass |  |
| ORD-19 | the body is a JSON array, not an object. | pass |  |
| ORD-20 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| ORD-21 | an unparsable JSON body gives 400 INVALID_REQUEST. | pass |  |
| ORD-22 | user 99 does not exist (SF-05.5). | pass |  |
| ORD-23 | restaurant 99 does not exist (SF-05.6). | pass |  |
| ORD-24 | dish 999 is not on restaurant 1's menu (SF-05.4). | pass |  |
| ORD-25 | dish 201 belongs to restaurant 2, not 1 (SF-05.4). | pass |  |
| ORD-26 (Loop 2 TC3) | one unavailable line (103) rejects the order with 409. | pass |  |
| ORD-27 (Loop 2 TC6) | if the single write fails: 500, no details, nothing recorded. | pass |  |
| ORD-28 | a line that is a number, not an object (SF-05.9). | pass |  |
| ORD-29 | a line with no quantity field (SF-05.9). | pass |  |
| ORD-30 | a JSON null body is valid JSON but not an order object. | pass |  |
| ORD-31 | unknown user plus quantity 0 gives 400: form is checked before references. | pass |  |
| ORD-32 | unknown user plus unavailable dish 103 gives 404: the user is checked first. | pass |  |
| ORD-33 | 3 x (10% off 1245) is 3 x 1121 = 3363, not round(3361.5) = 3362. | pass |  |
| PRC-01 (Loop 2 TC4) | 10% off 1245 is 1120.5, charged 1121. | pass |  |
| PRC-02 | 10% off 1006 is 905.4, charged 905. | pass |  |
| PRC-03 | 12.5% off 1002 is 876.75, charged 877. | pass |  |
| PRC-04 | without a promotion the menu price is charged (baseline, SF-10.1). | pass |  |
| PRC-05 | a promotion on dish 101 of restaurant 1 affects no other dish (SF-02.3). | pass |  |
| PRC-06 | 100% off is the last accepted percentage; the dish costs 0. | pass |  |
| PRC-07 | 101% off is the first rejected percentage; no promotion is stored. | pass |  |
| PRC-08 | 0% off is the lowest accepted percentage; the menu price is charged. | pass |  |
| PRC-09 | -1% (a surcharge) is rejected; no promotion is stored. | pass |  |

## Run 2026-12-13 18:14 UTC - version v4

- Selection: whole suite
- Environment: Python 3.14.4, Flask 3.1.3, Darwin 24.6.0
- Result: 75 run, 75 passed, 0 failed

| Case | Description | Verdict | Detail |
| --- | --- | --- | --- |
| API-01 | GET /api/nope gives 404 NOT_FOUND as JSON, not an HTML page. | pass |  |
| API-02 | PUT /api/orders gives 405 METHOD_NOT_ALLOWED as JSON; nothing recorded. | pass |  |
| API-03 | the two workspaces are still served as HTML at / and /restaurant. | pass |  |
| HIS-01 | each reader sees only its orders, in reverse recording order (SF-08.4). | pass |  |
| HIS-02 | a user and a restaurant with no order both get [] (SF-08.5). | pass |  |
| HIS-03 (Loop 2 TC5) | ending a promotion and editing the menu change no history. | pass |  |
| HIS-04 | /orders without user_id gives 400. | pass |  |
| HIS-05 | user_id=abc gives 400. | pass |  |
| HIS-06 | user 99 gives 404. | pass |  |
| HIS-07 | restaurant 0 is not an identifier: 400. | pass |  |
| HIS-08 | restaurant 99 gives 404. | pass |  |
| HIS-09 | user_id=0 is not an identifier: 400. | pass |  |
| HIS-10 | user_id=-1 is not an identifier: 400. | pass |  |
| HIS-11 | user_id=true is text, not an identifier: 400. | pass |  |
| MENU-01 | IF-01 returns the three seeded users. | pass |  |
| MENU-02 | IF-02 returns the two seeded restaurants. | pass |  |
| MENU-03 | IF-03 returns the restaurant's dishes; storage is unchanged (SF-02). | pass |  |
| MENU-04 | /restaurants/abc/menu gives 400 INVALID_REQUEST. | pass |  |
| MENU-05 | /restaurants/99/menu gives 404 NOT_FOUND. | pass |  |
| MENU-06 | new price and availability are reread; name and other dishes kept. | pass |  |
| MENU-07 | price 0 is the last accepted price (SF-03.4). | pass |  |
| MENU-08 | price -1 is the first rejected price. | pass |  |
| MENU-09 | price 12.5 is not whole cents. | pass |  |
| MENU-10 | price true is not an integer. | pass |  |
| MENU-11 | available "yes" is not a boolean. | pass |  |
| MENU-12 | price and availability must be sent together (SF-03.3). | pass |  |
| MENU-13 | dish 999 does not exist. | pass |  |
| MENU-14 | dish 201 belongs to restaurant 2, not 1 (SF-02.3). | pass |  |
| MENU-15 | restaurant 99 does not exist. | pass |  |
| MENU-16 | dish id abc gives 400 INVALID_REQUEST. | pass |  |
| MENU-17 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| MENU-18 | updating dish 201 of restaurant 2 leaves restaurant 1 unchanged (SF-03.6). | pass |  |
| MENU-19 | a JSON null body is not a MenuUpdate object. | pass |  |
| ORD-01 (Loop 2 TC1) | one snapshot with names, prices, total and UTC time. | pass |  |
| ORD-02 (Loop 2 TC2) | 10% off dish 101 gives 1125 per bowl, total 2900, in both. | pass |  |
| ORD-03 | a price change after the menu was loaded applies (SF-06.1). | pass |  |
| ORD-04 | a total sent by the client does not set the price (SF-06.2). | pass |  |
| ORD-05 | quantity 1 is the lowest accepted quantity. | pass |  |
| ORD-06 | quantity 99 is the highest accepted quantity. | pass |  |
| ORD-07 | a server clock at 14:00+02:00 is recorded as 12:00:00Z (SF-06.7). | pass |  |
| ORD-08 | quantity 0 is the first rejected quantity below the range. | pass |  |
| ORD-09 | quantity 100 is the first rejected quantity above the range. | pass |  |
| ORD-10 | quantity true is not an integer (SF-05.2). | pass |  |
| ORD-11 | quantity 1.0 is not an integer. | pass |  |
| ORD-12 | an order with no line (SF-05.1). | pass |  |
| ORD-13 | dish 101 in two lines (SF-05.3). | pass |  |
| ORD-14 | user_id true is not an identifier (SF-05.8). | pass |  |
| ORD-15 | restaurant_id -1 is not an identifier (SF-05.8). | pass |  |
| ORD-16 | dish_id "101" is a string, not an integer (SF-05.9). | pass |  |
| ORD-17 | no items field (SF-05.9). | pass |  |
| ORD-18 | items is an object, not a list (SF-05.9). | pass |  |
| ORD-19 | the body is a JSON array, not an object. | pass |  |
| ORD-20 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| ORD-21 | an unparsable JSON body gives 400 INVALID_REQUEST. | pass |  |
| ORD-22 | user 99 does not exist (SF-05.5). | pass |  |
| ORD-23 | restaurant 99 does not exist (SF-05.6). | pass |  |
| ORD-24 | dish 999 is not on restaurant 1's menu (SF-05.4). | pass |  |
| ORD-25 | dish 201 belongs to restaurant 2, not 1 (SF-05.4). | pass |  |
| ORD-26 (Loop 2 TC3) | one unavailable line (103) rejects the order with 409. | pass |  |
| ORD-27 (Loop 2 TC6) | if the single write fails: 500, no details, nothing recorded. | pass |  |
| ORD-28 | a line that is a number, not an object (SF-05.9). | pass |  |
| ORD-29 | a line with no quantity field (SF-05.9). | pass |  |
| ORD-30 | a JSON null body is valid JSON but not an order object. | pass |  |
| ORD-31 | unknown user plus quantity 0 gives 400: form is checked before references. | pass |  |
| ORD-32 | unknown user plus unavailable dish 103 gives 404: the user is checked first. | pass |  |
| ORD-33 | 3 x (10% off 1245) is 3 x 1121 = 3363, not round(3361.5) = 3362. | pass |  |
| PRC-01 (Loop 2 TC4) | 10% off 1245 is 1120.5, charged 1121. | pass |  |
| PRC-02 | 10% off 1006 is 905.4, charged 905. | pass |  |
| PRC-03 | 12.5% off 1002 is 876.75, charged 877. | pass |  |
| PRC-04 | without a promotion the menu price is charged (baseline, SF-10.1). | pass |  |
| PRC-05 | a promotion on dish 101 of restaurant 1 affects no other dish (SF-02.3). | pass |  |
| PRC-06 | 100% off is the last accepted percentage; the dish costs 0. | pass |  |
| PRC-07 | 101% off is the first rejected percentage; no promotion is stored. | pass |  |
| PRC-08 | 0% off is the lowest accepted percentage; the menu price is charged. | pass |  |
| PRC-09 | -1% (a surcharge) is rejected; no promotion is stored. | pass |  |

## Run 2026-12-13 21:00 UTC - version v5

- Selection: whole suite
- Environment: Python 3.14.4, Flask 3.1.3, Darwin 24.6.0
- Result: 75 run, 75 passed, 0 failed

| Case | Description | Verdict | Detail |
| --- | --- | --- | --- |
| API-01 | GET /api/nope gives 404 NOT_FOUND as JSON, not an HTML page. | pass |  |
| API-02 | PUT /api/orders gives 405 METHOD_NOT_ALLOWED as JSON; nothing recorded. | pass |  |
| API-03 | the two workspaces are still served as HTML at / and /restaurant. | pass |  |
| HIS-01 | each reader sees only its orders, in reverse recording order (SF-08.4). | pass |  |
| HIS-02 | a user and a restaurant with no order both get [] (SF-08.5). | pass |  |
| HIS-03 (Loop 2 TC5) | ending a promotion and editing the menu change no history. | pass |  |
| HIS-04 | /orders without user_id gives 400. | pass |  |
| HIS-05 | user_id=abc gives 400. | pass |  |
| HIS-06 | user 99 gives 404. | pass |  |
| HIS-07 | restaurant 0 is not an identifier: 400. | pass |  |
| HIS-08 | restaurant 99 gives 404. | pass |  |
| HIS-09 | user_id=0 is not an identifier: 400. | pass |  |
| HIS-10 | user_id=-1 is not an identifier: 400. | pass |  |
| HIS-11 | user_id=true is text, not an identifier: 400. | pass |  |
| MENU-01 | IF-01 returns the three seeded users. | pass |  |
| MENU-02 | IF-02 returns the two seeded restaurants. | pass |  |
| MENU-03 | IF-03 returns the restaurant's dishes; storage is unchanged (SF-02). | pass |  |
| MENU-04 | /restaurants/abc/menu gives 400 INVALID_REQUEST. | pass |  |
| MENU-05 | /restaurants/99/menu gives 404 NOT_FOUND. | pass |  |
| MENU-06 | new price and availability are reread; name and other dishes kept. | pass |  |
| MENU-07 | price 0 is the last accepted price (SF-03.4). | pass |  |
| MENU-08 | price -1 is the first rejected price. | pass |  |
| MENU-09 | price 12.5 is not whole cents. | pass |  |
| MENU-10 | price true is not an integer. | pass |  |
| MENU-11 | available "yes" is not a boolean. | pass |  |
| MENU-12 | price and availability must be sent together (SF-03.3). | pass |  |
| MENU-13 | dish 999 does not exist. | pass |  |
| MENU-14 | dish 201 belongs to restaurant 2, not 1 (SF-02.3). | pass |  |
| MENU-15 | restaurant 99 does not exist. | pass |  |
| MENU-16 | dish id abc gives 400 INVALID_REQUEST. | pass |  |
| MENU-17 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| MENU-18 | updating dish 201 of restaurant 2 leaves restaurant 1 unchanged (SF-03.6). | pass |  |
| MENU-19 | a JSON null body is not a MenuUpdate object. | pass |  |
| ORD-01 (Loop 2 TC1) | one snapshot with names, prices, total and UTC time. | pass |  |
| ORD-02 (Loop 2 TC2) | 10% off dish 101 gives 1125 per bowl, total 2900, in both. | pass |  |
| ORD-03 | a price change after the menu was loaded applies (SF-06.1). | pass |  |
| ORD-04 | a total sent by the client does not set the price (SF-06.2). | pass |  |
| ORD-05 | quantity 1 is the lowest accepted quantity. | pass |  |
| ORD-06 | quantity 99 is the highest accepted quantity. | pass |  |
| ORD-07 | a server clock at 14:00+02:00 is recorded as 12:00:00Z (SF-06.7). | pass |  |
| ORD-08 | quantity 0 is the first rejected quantity below the range. | pass |  |
| ORD-09 | quantity 100 is the first rejected quantity above the range. | pass |  |
| ORD-10 | quantity true is not an integer (SF-05.2). | pass |  |
| ORD-11 | quantity 1.0 is not an integer. | pass |  |
| ORD-12 | an order with no line (SF-05.1). | pass |  |
| ORD-13 | dish 101 in two lines (SF-05.3). | pass |  |
| ORD-14 | user_id true is not an identifier (SF-05.8). | pass |  |
| ORD-15 | restaurant_id -1 is not an identifier (SF-05.8). | pass |  |
| ORD-16 | dish_id "101" is a string, not an integer (SF-05.9). | pass |  |
| ORD-17 | no items field (SF-05.9). | pass |  |
| ORD-18 | items is an object, not a list (SF-05.9). | pass |  |
| ORD-19 | the body is a JSON array, not an object. | pass |  |
| ORD-20 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| ORD-21 | an unparsable JSON body gives 400 INVALID_REQUEST. | pass |  |
| ORD-22 | user 99 does not exist (SF-05.5). | pass |  |
| ORD-23 | restaurant 99 does not exist (SF-05.6). | pass |  |
| ORD-24 | dish 999 is not on restaurant 1's menu (SF-05.4). | pass |  |
| ORD-25 | dish 201 belongs to restaurant 2, not 1 (SF-05.4). | pass |  |
| ORD-26 (Loop 2 TC3) | one unavailable line (103) rejects the order with 409. | pass |  |
| ORD-27 (Loop 2 TC6) | if the single write fails: 500, no details, nothing recorded. | pass |  |
| ORD-28 | a line that is a number, not an object (SF-05.9). | pass |  |
| ORD-29 | a line with no quantity field (SF-05.9). | pass |  |
| ORD-30 | a JSON null body is valid JSON but not an order object. | pass |  |
| ORD-31 | unknown user plus quantity 0 gives 400: form is checked before references. | pass |  |
| ORD-32 | unknown user plus unavailable dish 103 gives 404: the user is checked first. | pass |  |
| ORD-33 | 3 x (10% off 1245) is 3 x 1121 = 3363, not round(3361.5) = 3362. | pass |  |
| PRC-01 (Loop 2 TC4) | 10% off 1245 is 1120.5, charged 1121. | pass |  |
| PRC-02 | 10% off 1006 is 905.4, charged 905. | pass |  |
| PRC-03 | 12.5% off 1002 is 876.75, charged 877. | pass |  |
| PRC-04 | without a promotion the menu price is charged (baseline, SF-10.1). | pass |  |
| PRC-05 | a promotion on dish 101 of restaurant 1 affects no other dish (SF-02.3). | pass |  |
| PRC-06 | 100% off is the last accepted percentage; the dish costs 0. | pass |  |
| PRC-07 | 101% off is the first rejected percentage; no promotion is stored. | pass |  |
| PRC-08 | 0% off is the lowest accepted percentage; the menu price is charged. | pass |  |
| PRC-09 | -1% (a surcharge) is rejected; no promotion is stored. | pass |  |

## Run 2026-12-13 23:11 UTC - version v6

- Selection: whole suite
- Environment: Python 3.12.10, Flask 3.1.3, Darwin 27.0.0
- Result: 82 run, 82 passed, 0 failed

| Case | Description | Verdict | Detail |
| --- | --- | --- | --- |
| API-01 | GET /api/nope gives 404 NOT_FOUND as JSON, not an HTML page. | pass |  |
| API-02 | PUT /api/orders gives 405 METHOD_NOT_ALLOWED as JSON; nothing recorded. | pass |  |
| API-03 | the two workspaces are still served as HTML at / and /restaurant. | pass |  |
| API-04 | GET /api, without a trailing slash, gives 404 NOT_FOUND as JSON. | pass |  |
| API-05 | ids with a space, sign, underscore or non-ASCII digit give 400. | pass |  |
| API-06 | a menu update sent during an order runs only once it is recorded. | pass |  |
| HIS-01 | each reader sees only its orders, in reverse recording order (SF-08.4). | pass |  |
| HIS-02 | a user and a restaurant with no order both get [] (SF-08.5). | pass |  |
| HIS-03 (Loop 2 TC5) | ending a promotion and editing the menu change no history. | pass |  |
| HIS-04 | /orders without user_id gives 400. | pass |  |
| HIS-05 | user_id=abc gives 400. | pass |  |
| HIS-06 | user 99 gives 404. | pass |  |
| HIS-07 | restaurant 0 is not an identifier: 400. | pass |  |
| HIS-08 | restaurant 99 gives 404. | pass |  |
| HIS-09 | user_id=0 is not an identifier: 400. | pass |  |
| HIS-10 | user_id=-1 is not an identifier: 400. | pass |  |
| HIS-11 | user_id=true is text, not an identifier: 400. | pass |  |
| MENU-01 | IF-01 returns the three seeded users. | pass |  |
| MENU-02 | IF-02 returns the two seeded restaurants. | pass |  |
| MENU-03 | IF-03 returns the restaurant's dishes; storage is unchanged (SF-02). | pass |  |
| MENU-04 | /restaurants/abc/menu gives 400 INVALID_REQUEST. | pass |  |
| MENU-05 | /restaurants/99/menu gives 404 NOT_FOUND. | pass |  |
| MENU-06 | new price and availability are reread; name and other dishes kept. | pass |  |
| MENU-07 | price 0 is the last accepted price (SF-03.4). | pass |  |
| MENU-08 | price -1 is the first rejected price. | pass |  |
| MENU-09 | price 12.5 is not whole cents. | pass |  |
| MENU-10 | price true is not an integer. | pass |  |
| MENU-11 | available "yes" is not a boolean. | pass |  |
| MENU-12 | price and availability must be sent together (SF-03.3). | pass |  |
| MENU-13 | dish 999 does not exist. | pass |  |
| MENU-14 | dish 201 belongs to restaurant 2, not 1 (SF-02.3). | pass |  |
| MENU-15 | restaurant 99 does not exist. | pass |  |
| MENU-16 | dish id abc gives 400 INVALID_REQUEST. | pass |  |
| MENU-17 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| MENU-18 | updating dish 201 of restaurant 2 leaves restaurant 1 unchanged (SF-03.6). | pass |  |
| MENU-19 | a JSON null body is not a MenuUpdate object. | pass |  |
| MENU-20 | price 9007199254740991 is the last accepted price, reread exactly. | pass |  |
| MENU-21 | price 9007199254740992 is the first rejected price (the pages lose cents). | pass |  |
| ORD-01 (Loop 2 TC1) | one snapshot with names, prices, total and UTC time. | pass |  |
| ORD-02 (Loop 2 TC2) | 10% off dish 101 gives 1125 per bowl, total 2900, in both. | pass |  |
| ORD-03 | a price change after the menu was loaded applies (SF-06.1). | pass |  |
| ORD-04 | a total sent by the client does not set the price (SF-06.2). | pass |  |
| ORD-05 | quantity 1 is the lowest accepted quantity. | pass |  |
| ORD-06 | quantity 99 is the highest accepted quantity. | pass |  |
| ORD-07 | a server clock at 14:00+02:00 is recorded as 12:00:00Z (SF-06.7). | pass |  |
| ORD-08 | quantity 0 is the first rejected quantity below the range. | pass |  |
| ORD-09 | quantity 100 is the first rejected quantity above the range. | pass |  |
| ORD-10 | quantity true is not an integer (SF-05.2). | pass |  |
| ORD-11 | quantity 1.0 is not an integer. | pass |  |
| ORD-12 | an order with no line (SF-05.1). | pass |  |
| ORD-13 | dish 101 in two lines (SF-05.3). | pass |  |
| ORD-14 | user_id true is not an identifier (SF-05.8). | pass |  |
| ORD-15 | restaurant_id -1 is not an identifier (SF-05.8). | pass |  |
| ORD-16 | dish_id "101" is a string, not an integer (SF-05.9). | pass |  |
| ORD-17 | no items field (SF-05.9). | pass |  |
| ORD-18 | items is an object, not a list (SF-05.9). | pass |  |
| ORD-19 | the body is a JSON array, not an object. | pass |  |
| ORD-20 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| ORD-21 | an unparsable JSON body gives 400 INVALID_REQUEST. | pass |  |
| ORD-22 | user 99 does not exist (SF-05.5). | pass |  |
| ORD-23 | restaurant 99 does not exist (SF-05.6). | pass |  |
| ORD-24 | dish 999 is not on restaurant 1's menu (SF-05.4). | pass |  |
| ORD-25 | dish 201 belongs to restaurant 2, not 1 (SF-05.4). | pass |  |
| ORD-26 (Loop 2 TC3) | one unavailable line (103) rejects the order with 409. | pass |  |
| ORD-27 (Loop 2 TC6) | if the single write fails: 500, no details, nothing recorded. | pass |  |
| ORD-28 | a line that is a number, not an object (SF-05.9). | pass |  |
| ORD-29 | a line with no quantity field (SF-05.9). | pass |  |
| ORD-30 | a JSON null body is valid JSON but not an order object. | pass |  |
| ORD-31 | unknown user plus quantity 0 gives 400: form is checked before references. | pass |  |
| ORD-32 | unknown user plus unavailable dish 103 gives 404: the user is checked first. | pass |  |
| ORD-33 | 3 x (10% off 1245) is 3 x 1121 = 3363, not round(3361.5) = 3362. | pass |  |
| ORD-34 | 1 x 101 at price 9007199254740991 is the highest accepted total. | pass |  |
| ORD-35 | 2 x 101 at price 9007199254740991 is refused: the total is too large. | pass |  |
| PRC-01 (Loop 2 TC4) | 10% off 1245 is 1120.5, charged 1121. | pass |  |
| PRC-02 | 10% off 1006 is 905.4, charged 905. | pass |  |
| PRC-03 | 12.5% off 1002 is 876.75, charged 877. | pass |  |
| PRC-04 | without a promotion the menu price is charged (baseline, SF-10.1). | pass |  |
| PRC-05 | a promotion on dish 101 of restaurant 1 affects no other dish (SF-02.3). | pass |  |
| PRC-06 | 100% off is the last accepted percentage; the dish costs 0. | pass |  |
| PRC-07 | 101% off is the first rejected percentage; no promotion is stored. | pass |  |
| PRC-08 | 0% off is the lowest accepted percentage; the menu price is charged. | pass |  |
| PRC-09 | -1% (a surcharge) is rejected; no promotion is stored. | pass |  |

## Run 2026-12-13 23:18 UTC - version v7

- Selection: whole suite
- Environment: Python 3.12.10, Flask 3.1.3, Darwin 27.0.0
- Result: 82 run, 82 passed, 0 failed

| Case | Description | Verdict | Detail |
| --- | --- | --- | --- |
| API-01 | GET /api/nope gives 404 NOT_FOUND as JSON, not an HTML page. | pass |  |
| API-02 | PUT /api/orders gives 405 METHOD_NOT_ALLOWED as JSON; nothing recorded. | pass |  |
| API-03 | the two workspaces are still served as HTML at / and /restaurant. | pass |  |
| API-04 | GET /api, without a trailing slash, gives 404 NOT_FOUND as JSON. | pass |  |
| API-05 | ids with a space, sign, underscore or non-ASCII digit give 400. | pass |  |
| API-06 | a menu update sent during an order runs only once it is recorded. | pass |  |
| HIS-01 | each reader sees only its orders, in reverse recording order (SF-08.4). | pass |  |
| HIS-02 | a user and a restaurant with no order both get [] (SF-08.5). | pass |  |
| HIS-03 (Loop 2 TC5) | ending a promotion and editing the menu change no history. | pass |  |
| HIS-04 | /orders without user_id gives 400. | pass |  |
| HIS-05 | user_id=abc gives 400. | pass |  |
| HIS-06 | user 99 gives 404. | pass |  |
| HIS-07 | restaurant 0 is not an identifier: 400. | pass |  |
| HIS-08 | restaurant 99 gives 404. | pass |  |
| HIS-09 | user_id=0 is not an identifier: 400. | pass |  |
| HIS-10 | user_id=-1 is not an identifier: 400. | pass |  |
| HIS-11 | user_id=true is text, not an identifier: 400. | pass |  |
| MENU-01 | IF-01 returns the three seeded users. | pass |  |
| MENU-02 | IF-02 returns the two seeded restaurants. | pass |  |
| MENU-03 | IF-03 returns the restaurant's dishes; storage is unchanged (SF-02). | pass |  |
| MENU-04 | /restaurants/abc/menu gives 400 INVALID_REQUEST. | pass |  |
| MENU-05 | /restaurants/99/menu gives 404 NOT_FOUND. | pass |  |
| MENU-06 | new price and availability are reread; name and other dishes kept. | pass |  |
| MENU-07 | price 0 is the last accepted price (SF-03.4). | pass |  |
| MENU-08 | price -1 is the first rejected price. | pass |  |
| MENU-09 | price 12.5 is not whole cents. | pass |  |
| MENU-10 | price true is not an integer. | pass |  |
| MENU-11 | available "yes" is not a boolean. | pass |  |
| MENU-12 | price and availability must be sent together (SF-03.3). | pass |  |
| MENU-13 | dish 999 does not exist. | pass |  |
| MENU-14 | dish 201 belongs to restaurant 2, not 1 (SF-02.3). | pass |  |
| MENU-15 | restaurant 99 does not exist. | pass |  |
| MENU-16 | dish id abc gives 400 INVALID_REQUEST. | pass |  |
| MENU-17 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| MENU-18 | updating dish 201 of restaurant 2 leaves restaurant 1 unchanged (SF-03.6). | pass |  |
| MENU-19 | a JSON null body is not a MenuUpdate object. | pass |  |
| MENU-20 | price 9007199254740991 is the last accepted price, reread exactly. | pass |  |
| MENU-21 | price 9007199254740992 is the first rejected price (the pages lose cents). | pass |  |
| ORD-01 (Loop 2 TC1) | one snapshot with names, prices, total and UTC time. | pass |  |
| ORD-02 (Loop 2 TC2) | 10% off dish 101 gives 1125 per bowl, total 2900, in both. | pass |  |
| ORD-03 | a price change after the menu was loaded applies (SF-06.1). | pass |  |
| ORD-04 | a total sent by the client does not set the price (SF-06.2). | pass |  |
| ORD-05 | quantity 1 is the lowest accepted quantity. | pass |  |
| ORD-06 | quantity 99 is the highest accepted quantity. | pass |  |
| ORD-07 | a server clock at 14:00+02:00 is recorded as 12:00:00Z (SF-06.7). | pass |  |
| ORD-08 | quantity 0 is the first rejected quantity below the range. | pass |  |
| ORD-09 | quantity 100 is the first rejected quantity above the range. | pass |  |
| ORD-10 | quantity true is not an integer (SF-05.2). | pass |  |
| ORD-11 | quantity 1.0 is not an integer. | pass |  |
| ORD-12 | an order with no line (SF-05.1). | pass |  |
| ORD-13 | dish 101 in two lines (SF-05.3). | pass |  |
| ORD-14 | user_id true is not an identifier (SF-05.8). | pass |  |
| ORD-15 | restaurant_id -1 is not an identifier (SF-05.8). | pass |  |
| ORD-16 | dish_id "101" is a string, not an integer (SF-05.9). | pass |  |
| ORD-17 | no items field (SF-05.9). | pass |  |
| ORD-18 | items is an object, not a list (SF-05.9). | pass |  |
| ORD-19 | the body is a JSON array, not an object. | pass |  |
| ORD-20 | a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE. | pass |  |
| ORD-21 | an unparsable JSON body gives 400 INVALID_REQUEST. | pass |  |
| ORD-22 | user 99 does not exist (SF-05.5). | pass |  |
| ORD-23 | restaurant 99 does not exist (SF-05.6). | pass |  |
| ORD-24 | dish 999 is not on restaurant 1's menu (SF-05.4). | pass |  |
| ORD-25 | dish 201 belongs to restaurant 2, not 1 (SF-05.4). | pass |  |
| ORD-26 (Loop 2 TC3) | one unavailable line (103) rejects the order with 409. | pass |  |
| ORD-27 (Loop 2 TC6) | if the single write fails: 500, no details, nothing recorded. | pass |  |
| ORD-28 | a line that is a number, not an object (SF-05.9). | pass |  |
| ORD-29 | a line with no quantity field (SF-05.9). | pass |  |
| ORD-30 | a JSON null body is valid JSON but not an order object. | pass |  |
| ORD-31 | unknown user plus quantity 0 gives 400: form is checked before references. | pass |  |
| ORD-32 | unknown user plus unavailable dish 103 gives 404: the user is checked first. | pass |  |
| ORD-33 | 3 x (10% off 1245) is 3 x 1121 = 3363, not round(3361.5) = 3362. | pass |  |
| ORD-34 | 1 x 101 at price 9007199254740991 is the highest accepted total. | pass |  |
| ORD-35 | 2 x 101 at price 9007199254740991 is refused: the total is too large. | pass |  |
| PRC-01 (Loop 2 TC4) | 10% off 1245 is 1120.5, charged 1121. | pass |  |
| PRC-02 | 10% off 1006 is 905.4, charged 905. | pass |  |
| PRC-03 | 12.5% off 1002 is 876.75, charged 877. | pass |  |
| PRC-04 | without a promotion the menu price is charged (baseline, SF-10.1). | pass |  |
| PRC-05 | a promotion on dish 101 of restaurant 1 affects no other dish (SF-02.3). | pass |  |
| PRC-06 | 100% off is the last accepted percentage; the dish costs 0. | pass |  |
| PRC-07 | 101% off is the first rejected percentage; no promotion is stored. | pass |  |
| PRC-08 | 0% off is the lowest accepted percentage; the menu price is charged. | pass |  |
| PRC-09 | -1% (a surcharge) is rejected; no promotion is stored. | pass |  |
