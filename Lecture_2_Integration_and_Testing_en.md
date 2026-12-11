# ~~S~~ 

universite CentraleSupélec PARIS-SACLAY 

### **Software engineering and technical debt** 

**Lecture 2 — Integration and regression testing** 

Bachelor AIDAMS 

#### **Managing technical debt** 

How can we limit rework after each change? 

Check the behavior that must survive each change. 

Call through an interface **Component A** Interface contract 

**Component B** 

**Test specification** Selected cases · Expected response and effects 



2 

#### **Expected rejection or defect?** 

Cinema · Accept a request if it does not exceed the available seats. **Start each test with 5 seats available** 

##### **Request 5 seats** 

##### **Request 6 seats** 

- •Expected · Accepted 

- •Expected · Rejected 



3 

#### **Expected rejection or defect?** 

Cinema · Accept a request if it does not exceed the available seats. **Start each test with 5 seats available** 

##### **Request 5 seats** 

##### **Request 6 seats** 

- •Expected · Accepted 

- •Expected · Rejected 

**Observed · Rejected** Contract violated Test fails 

**Observed · Rejected** Contract satisfied Test passes 



3 

## **Testing against the contract** 



4 

#### **Checking a route before returning it** 

###### Delivery route planning software 

IItinéraire «component» **GPS** ~~(-ivo~~ `trajet(A,C)` 

«component» 

**Route Planner** 

**1. Fastest-route rule** Minimize total travel time. 

**2. Check before returning** `For each street u in trajet if u is traversed the wrong way Erreur(u)` 

```
return trajet
```



<!-- Start of picture text -->
2 min 3 min<br>B<br>A C<br>4 min 11 min<br>3 min<br>D E<br>8 min<br><!-- End of picture text -->

**Computed route · A → C** 11 min 

IRéseau 

VO `lire_reseau()` 



<!-- Start of picture text -->
«component»<br>Road Network<br>Map and traffic<br><!-- End of picture text -->

S CentraleSupélec 

5 

#### **Checking a route before returning it** 

The change factors traffic into travel times. 

IItinéraire «component» **GPS** ~~(-ivo~~ `trajet(A,C)` 

«component» **Route Planner** 

**1. Fastest-route rule** Minimize total travel time. 

###### **2. Check before returning** 

```
For each street u in trajet
    if u is traversed the wrong way
        Erreur(u)
return trajet
```



<!-- Start of picture text -->
IRéseau<br>VO lire_reseau()<br>«component»<br>Road Network<br>Map and traffic<br><!-- End of picture text -->



<!-- Start of picture text -->
2 min 3 min<br>B<br>A C<br>4 min 11 min<br>3 min<br>D E<br><!-- End of picture text -->

**Computed route · A → B → C** 5 min · B → C is prohibited **Route rejected before return** 

S 

6 

#### **A diagnostic assertion** 

Route Planner · After computing the route, before returning it 

```
assert sens_autorise(trajet, carte), "Wrong way"
return trajet
```

```
python trajet.py
```

```
python -O trajet.py
```

- True → continue 

   - All assert statements are disabled 

- False → AssertionError 

- The condition is never evaluated 

_Similar mechanisms · Java enables assertions with -ea · C disables assert with NDEBUG_ 

_Mandatory check · Use if and explicit error handling The check verifies street directions. Is the route the fastest?_ 



7 

## **Running tests outside normal operation** 



8 

#### **Testing optimality on a chosen case** 

Deriving an independent expected result on every request may be too expensive. 

##### **One small map, one request** 

**Two calls, one interface** 

###### **Single case · trajet(A, C)** 



<!-- Start of picture text -->
A C<br>4 min 11 min<br>3 min<br>D X E<br>8 min<br><!-- End of picture text -->

Expected · A → C in 11 min Another legal route · 4 + 8 + 3 = 15 min _Expensive check on a large map_ 

**Normal use · GPS calls the service** 



<!-- Start of picture text -->
trajet(départ, arrivée) Route Planner<br>GPS<br>Computes route<br>Checks direction<br>On demand · Test calls the service<br>Test  Test code trajet(A, C)<br>harness Checks result<br><!-- End of picture text -->

_The test calls the service with a prepared case. Its verdict applies to that case._ S université CentraleSupélec 

9 

#### **From isolated tests to integration testing** 

The same harness can run isolated tests and integration tests. 

##### **Two isolated tests** 

##### **One integration test** 



<!-- Start of picture text -->
Test 1 Component A<br>Test 2 Component B<br>Each verdict concerns one component.<br><!-- End of picture text -->



<!-- Start of picture text -->
Test Component A Component B<br><!-- End of picture text -->

The checked result depends on the interaction. 

_Running the two isolated tests together still leaves the A–B interaction untested._ S 

10 

#### **Example · GPS and Route Planner** 

Contract · Route Planner returns seconds. GPS displays minutes. 

**Route calculation in isolation** Request A → C on a supplied map Returned: 660 s · Expected: 660 s **Test passes** 

**GPS display in isolation** Give the display 11 minutes directly Displayed: “11 min” · Expected: “11 min” **Test passes** 



11 

#### **Example · GPS and Route Planner** 

Contract · Route Planner returns seconds. GPS displays minutes. 

**Route calculation in isolation** 

Request A → C on a supplied map Returned: 660 s · Expected: 660 s **Test passes** 

**GPS display in isolation** Give the display 11 minutes directly Displayed: “11 min” · Expected: “11 min” **Test passes** 

###### **Integration test · Failure** 

**Test code** Run by the harness Expects “11 min” 

Route A → C 

**GPS** Displays “660 min” 

trajet(A, C) 

**Route Planner** Returns 660 s 

_Missing conversion in the GPS · 660 seconds are treated as 660 minutes._ 



11 

#### **Mars Climate Orbiter (1999)** 

A unit mismatch in ground software contributed to the loss of the orbiter. 

Small Forces file 

**Ground software** Writes impulse in lbf·s 

**Navigation software** Reads impulse as N·s 

**Example test input  ·  1 lbf·s of impulse** Expected: about 4.45 N·s.   Navigation uses 1 N·s. 

_Test the producer’s file against a known impulse at the receiving end._ 



12 

<u>NASA · Mars Climate Orbiter Mishap Investigation Board, Phase I report, pp. 16, 23</u> 

#### **Organizing regression tests** 

The suite contains the cases. The harness runs them and reports the verdicts. 

**Select cases** Typical case Boundary values 

**Set the scope** Components exercised Observable guarantees 

**Build the test** Initial state and call Expected response and effects 

_Before the change · Establish the baseline    After · Rerun all tests or a selection_ 



13 

#### **Typical cases and boundary values** 

Selecting cases · Which values lie on either side of the threshold? 

##### **Typical case** 

##### **Boundary values** 

- •Typical value 

   - •Two adjacent integers 

- •Usual response and effects 

- •Last accepted, first rejected 

**Cinema · Book seats for a screening with 5 seats available** Typical case · Request 3 → accepted, 2 seats left Just below the threshold · 4 accepted, 1 seat left Boundary · 5 accepted, 0 left · 6 rejected, 5 left 

_Baseline · Keep the results of all four tests before the change_ 



14 

#### **Choosing the test scope** 

Setting the scope · Which components must work together? 

**Targeted integration** Booking service and storage Book, then read back availability 

**End-to-end flow** Screen, service and storage Book online and check the ticket 

Cinema · The booking is accepted but the seats remain available The targeted test can detect this discrepancy 

_Choose a scope where the guarantee is observable._ 



15 

#### **Testing an operation that changes state** 

Building the test · Booking seats at a screening 

##### **Before the call** 

##### **After the call** 

- •Set up the initial state 

- •Establish the expected response and state 

- •Compare the response and state with expectations 

- •Restore state even after failure 

**Cinema · Accept any request that fits the available capacity** Set up · Screening with 5 seats available Call · Request 5 seats Check · Accepted, then 0 available when read back 

_After change · Unexpected rejection at equality (≥ instead of >) After fix · Confirm with 5, then rerun the adjacent cases, 4 and 6_ 



16 

#### **Ariane 5 Flight 501 (1996)** 

A calculation inherited from Ariane 4 overflowed. The launcher lost guidance. 

###### **Before launch** 

###### **After the loss** 

The system simulator supplied the inertial unit’s outputs. 

The alignment calculation never ran in that simulation. 

Investigators ran the inertial software with recorded Flight 501 trajectory data. The same overflow occurred. 

Ariane 5’s horizontal speed exceeded the range assumed for Ariane 4. 

_Test the reused component with inputs from its new operating range._ 



17 

<u>ESA / CNES · Ariane 501 Inquiry Board, findings r–t and recommendation R2</u> 

## **Preparing for a change** 



18 

#### **Example · Introducing seat holds** 

Cinema · Hold seats until the booking is confirmed 

##### **Ordinary booking** 

##### **With an active hold** 

- •5 available · 4 requested 

   - •2 of 5 seats on hold 

- •Request accepted 

- •3 available · Request for 4 rejected 

Confirmation · Held seats become booked Expiration · Held seats become available again 

_Before changing the calculation · Record baseline verdicts_ 



19 

#### **Two tests on the same screening** 

Before seat holds · Baseline results for ordinary bookings 



<!-- Start of picture text -->
Initial state Test A Test B<br>Screening with 5 seats Request 2 seats Request 4 seats<br>5 seats available Accepted · 3 left Rejected · 3 left<br><!-- End of picture text -->

_Run A then B · Both pass_ 



20 

#### **Preparatory refactoring** 

Prepare for seat holds while preserving existing guarantees 

**Refactor before adding the feature** Cinema · Holds will change how available seats are calculated 

**Before · Duplicated calculation** 

**After · Shared calculation** 

**Display** Seat availability 

**Book** Seat availability 



<!-- Start of picture text -->
Display Book<br>Seat availability<br><!-- End of picture text -->

**Same tests before and after · Same response and availability** 

_Technical debt · One rule to update when introducing holds_ 



21 

#### **Analyzing the impact of seat holds** 

Which guarantees could the new calculation affect? 

##### **Trace the change** 

##### **Identify the checks** 

- •Locate the changed calculation 

   - •New guarantee · Add a case 

- •Identify its callers 

   - •Affected guarantee · Rerun a case 

- •Trace the effects on guarantees 

- •Uncertain impact · Rerun more tests 

**Cinema · The shared calculation now includes seats on hold** Five available seats · Hold seats until confirmation or expiration 

**Availability** · Subtract seats on hold **Booking** · Accept if enough seats are available 

**Add** · Reject 4 when 2 of 5 are on hold **Rerun** · B, rejection without a hold 



22 

#### **First rerun after introducing holds** 

The harness selects B for the first rerun 

**Changed calculation · Exclude held seats from availability** 

##### **Testing a hold** 

##### **Targeted rerun** 

- •2 of 5 seats on hold 

   - •Run only test B 

- •Request 4 · Expect rejection 

- •Expected initial state · 3 seats available 

_What happens if B runs alone?_ 



23 

#### **Why does B fail on its own?** 

Ordinary booking · Request 4 seats · Expect rejection 

##### **Run A then B** 

##### **Run B alone** 

- •A books 2 seats 

   - •A has not run 

- •B finds 3 seats available 

   - •B finds 5 seats available 

- •Request 4 → rejected 

- •Request 4 → accepted 

**B passes** 

**B fails** 

_B depends on the booking made by A._ 



24 

## **Technical debt in the tests** 



25 

#### **The cost of a test that depends on another** 

Cinema · B relies on the two seats booked by A 

##### **Shortcut during setup** 

##### **Extra work on reruns** 

- •Prepare just one screening 

   - •Find and rerun A before B 

- •B reuses the state left by A 

- •Investigate spurious failures 

_Tests can prevent rework. Their design can also create it._ 



26 

#### **B sets up its own screening** 

Cinema · Same rejection to check: 4 requested, 3 available 

**Set up Call** Screening with 5 seats Request 4 seats 2 already booked Check rejection 



<!-- Start of picture text -->
Read back state<br>Check 3 seats available<br>Then clean up<br><!-- End of picture text -->

_Same verdict · B passes alone or after A_ 



27 

#### **Test independence** 

Cinema · However it is run, B sets up its own three available seats. 

##### **Set up a clean state** 

##### **Make reruns reliable** 

- •Create the test data 

   - •Restore state even after failure 

- •Reuse the setup code 

- •Run the test alone and in the suite 

_An independent test gives the same verdict alone and in the suite._ 



28 

#### **Eclipse SWT (2003)** 

The same display tests reported 49 failures after another test ran first. 

**SWT’s graphical toolkit allowed one active Display in this setup.** 

**Run order State at entry Create a new Display** Display tests first No display open Succeeds Other test runs first Display left open Fails in 49 tests 

_Each test must release the display it creates, even if an assertion fails._ 



29 

<u>Zhang et al. · Empirically Revisiting the Test Independence Assumption, §2.2.2</u> 

#### **Designing for testability** 

How can we test hold expiration without waiting? 

##### **Controllability** 

##### **Observability** 

- •Control a variable input 

   - •Observe an effect of the operation 

- •The harness sets the service clock 

- •The service exposes seat availability 

**Cinema · Hold 2 of 5 seats** Seats released at expiration, 14:30 

- 14:29 · Active hold · 3 seats available 

14:30 · Hold expired · 5 seats available 

_Repeatable test · Same screening, times and expected results_ 



30 

#### **Microsoft Zune (2008)** 

On 31 December, the 30 GB music player froze during startup. 

**Three clock settings for a regression test** 

**30 Dec 2008 31 Dec 2008 1 Jan 2009** ~~<u><mark>_</mark></u>~~ Day 365 **Day 366** Day 1 

At exactly 366 days, the loop kept running without reducing the day count. 

_Set the clock. Check that startup finishes and the player reports the date you set._ 



31 

<u>Ed Felten · Debugging the Zune Blackout, Princeton CITP (2009)</u> 

#### **Recording test runs and decisions** 

What have we checked? What still needs checking? 



<!-- Start of picture text -->
Test specification<br>Case ID, input,<br>state and expected<br>result<br><!-- End of picture text -->



<!-- Start of picture text -->
Test run Decision<br>Version, selected  Discrepancies to<br>cases, investigate<br>verdict for each case Known limitations<br><!-- End of picture text -->

_Case ID · Links the specification, the harness and the report_ 



32 

#### **Knight Capital (2012)** 

A software update changed what a flag on incoming stock orders meant. 

**7 servers Updated build** 

The flag activated the new trading code. 

### **1 server** 

**Previous build** The same flag activated obsolete trading code. 

212 customer orders led to over 4 million trades in about 45 minutes. 

_Record the software version tested and check it on every server before trading._ 



33 

<u>U.S. Securities and Exchange Commission · Knight Capital order, §§15–17</u> 

#### **Managing debt as software evolves** 

Conclusion 

**Start from the Plan the rerun Maintain the tests contract** Full suite or Independent, targeted selection repeatable tests Select cases and expected results <mark>__</mark> 



_Reliable tests save the team from repeating each check by hand._ 

34 

