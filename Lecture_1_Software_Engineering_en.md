# ~~S~~ 

universite CentraleSupélec PARIS-SACLAY 

###### **Software engineering and technical debt** 

**Lecture 1 — Designing to control the cost of change** 

Bachelor AIDAMS 

###### **Windows: preserving backward compatibility** 

Decision: preserve the behavior expected by legacy applications 

###### Windows 3.1 

###### Windows 11 



<!-- Start of picture text -->
File Manager<br>File Disk Iree View Options Security Window Help<br>E:WINNT\SYSTEM32)*.*-<br>TEMP AMDNCDET.DLL<br>USERS CONFIG ANSI.SYS<br>WITWIN32 FileOptions Window HelpProgram Manager -WNT31\Administrator<br>Main<br>Accessories<br>器<br>Calculator Cardfile<br>E:19.5MB fre Media Player Notepad<br><!-- End of picture text -->





**Goal** 

Keep many older applications running. 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

3 

université CentraleSupélec PARIS-SACLAY 

###### **Windows: preserving backward compatibility** 

Decision: preserve the behavior expected by legacy applications 

###### Windows 3.1 

Windows 11 



<!-- Start of picture text -->
File Manager<br>File Disk Iree View Options Security Window Help<br>E:WINNT\SYSTEM32)*.*-<br>TEMP AMDNCDET.DLL<br>USERS CONFIG ANSI.SYS<br>WITWIN32 FileOptions Window HelpProgram Manager -WNT31\Administrator<br>Main<br>Accessories<br>器<br>Calculator Cardfile<br>E:19.5MB fre Media Player Notepad<br><!-- End of picture text -->





**Goal** 

Keep many older applications running. 

**Associated cost** 

Maintain inherited behavior and compatibility workarounds. 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

3 

université CentraleSupélec PARIS-SACLAY 

###### **Firefox: rewriting the CSS engine** 

###### Decision: replace a specific component with a Rust implementation 

###### Firefox 56 

###### Firefox 57, the Quantum generation 



<!-- Start of picture text -->
Options - Mozilla Firefox □ X<br>Options ×<br>Firefox about:preferences ☆ 三<br> Find in Options<br>General General<br>Search Startup<br>Always check if Firefox is your default browser<br>Privacy & Security<br>Firefox is not your default browser Make Default...<br>Firefox Account<br>When Firefox starts<br>Show your home page<br>Show a blank page<br>⑦ Firefox Support<br>Show your windows and tabs from last time<br><!-- End of picture text -->





<!-- Start of picture text -->
 Welcome to Firefox  gHacks Technology News New Tab X □<br> Search or enter address 三<br>Q Search the Web<br> Try Firefox with the bookmarks, history and passwords from another browser. No Thanks Import Now<br>I TOP SITES<br>a<br>youtube facebook wikipedia reddit amazon twitter<br>HHIHT<br><!-- End of picture text -->

###### **Goal** 

###### Speed up the CSS engine and improve memory safety. 



<!-- Start of picture text -->
université<br>CentraleSupélec PARIS-SACLAY<br><!-- End of picture text -->

5 

###### **Firefox: rewriting the CSS engine** 

###### Decision: replace a specific component with a Rust implementation 

###### Firefox 56 

###### Firefox 57, the Quantum generation 



<!-- Start of picture text -->
Options - Mozilla Firefox □ X<br>Options ×<br>Firefox about:preferences ☆ 三<br> Find in Options<br>General General<br>Search Startup<br>Always check if Firefox is your default browser<br>Privacy & Security<br>Firefox is not your default browser Make Default...<br>Firefox Account<br>When Firefox starts<br>Show your home page<br>Show a blank page<br>⑦ Firefox Support<br>Show your windows and tabs from last time<br><!-- End of picture text -->





<!-- Start of picture text -->
 Welcome to Firefox  gHacks Technology News New Tab X □<br> Search or enter address 三<br>Q Search the Web<br> Try Firefox with the bookmarks, history and passwords from another browser. No Thanks Import Now<br>I TOP SITES<br>a<br>youtube facebook wikipedia reddit amazon twitter<br>HHIHT<br><!-- End of picture text -->

###### **Goal** 

###### Speed up the CSS engine and improve memory safety. 

###### **Regression** 

Reintroduce a previously fixed flaw (history leak). 

5 

université CentraleSupélec PARIS-SACLAY 

###### **Mac OS: replacing the foundation** 

###### Decision: replace the classic foundation with UNIX 

###### Mac OS 9 (classic) 

###### Mac OS X 10.0.4 



<!-- Start of picture text -->
File Edit Help 8:01 PMKeychain Access<br>Web Sharing<br>Web Identity Mac 0S 9<br>My Address: Web Sharing not active<br>Browse the Interner<br>Web Folder: Mac OS 9:Web Pages: Select...<br>Home Page: None (Using Personal NetFinder) Select...<br>Mail<br>Jim Midnite<br>Keychain: "Jim Midnite" file on disk "Mac OS 9"This keychain is unlocked. Lock 000000 QuickTime Player<br>Name Kind<br>Regiater with Apple<br>Get Info Remove Sherlock 2<br>Trash<br><!-- End of picture text -->





<!-- Start of picture text -->
Finder File EditView Go Window Fri 6:15 PM<br>About This Mac<br>Get Mac OS X Software.<br>System Preferences<br>Location Turn Hiding On<br>Recent Items Dock Preferences.<br>Force Quit..<br>RestartSleep<br>Snu bn<br>Log Out.. OxQ<br>Welcome to Mac OS X<br>Highlight color Graphite<br>for selected text and lists<br>Click in the scroll bar to:⑨Jump to next page Scroll to here<br>UeQ口D客<br><!-- End of picture text -->

**Goal** 

###### Memory protection and preemptive multitasking. 

4 

université CentraleSupélec PARIS-SACLAY 

###### **Mac OS: replacing the foundation** 

###### Decision: replace the classic foundation with UNIX 

###### Mac OS 9 (classic) 

###### Mac OS X 10.0.4 



<!-- Start of picture text -->
File Edit Help 8:01 PMKeychain Access<br>Web Sharing<br>Web Identity Mac 0S 9<br>My Address: Web Sharing not active<br>Browse the Interner<br>Web Folder: Mac OS 9:Web Pages: Select...<br>Home Page: None (Using Personal NetFinder) Select...<br>Mail<br>Jim Midnite<br>Keychain: "Jim Midnite" file on disk "Mac OS 9"This keychain is unlocked. Lock 000000 QuickTime Player<br>Name Kind<br>Regiater with Apple<br>Get Info Remove Sherlock 2<br>Trash<br><!-- End of picture text -->





<!-- Start of picture text -->
Finder File EditView Go Window Fri 6:15 PM<br>About This Mac<br>Get Mac OS X Software.<br>System Preferences<br>Location Turn Hiding On<br>Recent Items Dock Preferences.<br>Force Quit..<br>RestartSleep<br>Snu bn<br>Log Out.. OxQ<br>Welcome to Mac OS X<br>Highlight color Graphite<br>for selected text and lists<br>Click in the scroll bar to:⑨Jump to next page Scroll to here<br><!-- End of picture text -->



<!-- Start of picture text -->
UeQ口D客<br><!-- End of picture text -->

###### **Goal** 

###### Memory protection and preemptive multitasking. 

###### **Trade-offs** 

- Rebuild the foundation and port native applications. 

- • Risk of losing support from some software vendors. 

4 

université CentraleSupélec PARIS-SACLAY 

###### **Technical debt** 

What is technical debt? 

###### **Design or implementation decisions:** 



<!-- Start of picture text -->
Short-term<br>convenience<br><!-- End of picture text -->



2 

###### **Technical debt** 

What is technical debt? 

###### **Design or implementation decisions:** 



<!-- Start of picture text -->
Short-term Legacy<br>convenience -V technical context<br><!-- End of picture text -->



2 

###### **Technical debt** 

What is technical debt? 

###### **Design or implementation decisions:** 



<!-- Start of picture text -->
Short-term Legacy More costly<br>convenience -V technical context -V future changes<br><!-- End of picture text -->



2 

###### **Technical debt** 

What is technical debt? 

###### **Design or implementation decisions:** 



<!-- Start of picture text -->
Short-term<br>convenience<br><!-- End of picture text -->



<!-- Start of picture text -->
Legacy More costly<br>-V technical context -V future changes<br><!-- End of picture text -->

_Every change has a cost. Past decisions can add to it._ 



2 

###### **Technical debt** 

What is technical debt? 

###### **Design or implementation decisions:** 



<!-- Start of picture text -->
Short-term Legacy More costly<br>convenience -V technical context -V future changes<br><!-- End of picture text -->

_Every change has a cost. Past decisions can add to it._ **Technical debt: design or implementation decisions that add costs to maintenance and change** 



2 

###### **Design decisions** 

What are they based on? 

**Required functionality** Services, data, interactions 

**Quality requirements** Modifiability, testability, performance… 

**Project constraints** Existing system, resources, fixed choices 



7 

###### **Design decisions** 

What are they based on? 

**Required functionality** Services, data, interactions 

**Quality requirements** Modifiability, testability, performance… 

**Project constraints** Existing system, resources, fixed choices 



**Organize responsibilities and exchanges** 



7 

###### **Design decisions** 

What are they based on? 

**Required functionality** Services, data, interactions 

**Quality requirements** Modifiability, testability, performance… 

**Project constraints** Existing system, resources, fixed choices 

V 

**Organize responsibilities and exchanges** 

_Design choices suited to expected changes limit technical debt._ 



7 

###### **MOA and MOE** 

Who defines the need, and who builds the software? 



8 

###### **MOA and MOE** 

Who defines the need, and who builds the software? 

**MOA (French) Customer side** Maîtrise d’ouvrage 

**MOE (French) Supplier / contractor** Maîtrise d’œuvre 



8 

###### **MOA and MOE** 

Who defines the need, and who builds the software? 

**MOA (French) Customer side** Maîtrise d’ouvrage Express the needs Set business rules Accept the result 

**MOE (French) Supplier / contractor** Maîtrise d’œuvre 

Clarify requirements Design and develop Verify compliance 



8 

###### **MOA and MOE** 

Who defines the need, and who builds the software? 

**MOA (French) Customer side** Maîtrise d’ouvrage Express the needs Set business rules Accept the result 



<!-- Start of picture text -->
Dialogue<br><!-- End of picture text -->



**MOE (French) Supplier / contractor** Maîtrise d’œuvre Clarify requirements Design and develop Verify compliance 



8 

###### **MOA and MOE** 

Who defines the need, and who builds the software? 

**MOA (French) Customer side** Maîtrise d’ouvrage Express the needs Set business rules Accept the result 



<!-- Start of picture text -->
Dialogue<br><!-- End of picture text -->



**MOE (French) Supplier / contractor** Maîtrise d’œuvre Clarify requirements Design and develop Verify compliance 

_MOA defines the need. MOE builds and verifies the software._ 



8 

###### **From needs to business rules** 

What do functional and design specifications describe? 



9 

###### **From needs to business rules** 

What do functional and design specifications describe? 

**Requirements specification** Needs, scope, constraints 



9 

###### **From needs to business rules** 

What do functional and design specifications describe? 

**Requirements specification** Needs, scope, constraints 

**Functional spec.** Detailed functional specification Expected behavior, business rules 



9 

###### **From needs to business rules** 

What do functional and design specifications describe? 

**Requirements specification** Needs, scope, constraints 

**Functional spec.** Detailed functional specification Expected behavior, business rules 

**Design specification** Structure and means of implementation **Software Design Description (SDD)** 



9 

###### **From needs to business rules** 

What do functional and design specifications describe? **MOA** 

**Requirements Functional spec. specification** Detailed functional Needs, scope, specification constraints Expected behavior, business rules 

###### **MOE** 

**Design specification** Structure and means of implementation **Software Design Description (SDD)** 



9 

###### **From needs to business rules** 

What do functional and design specifications describe? **MOA** 

**MOA MOE Requirements Functional spec. Design specification specification** Detailed functional Structure and means Needs, scope, specification of implementation constraints Expected behavior, **Software Design** business rules **Description (SDD)** 

**Business rule: what the domain requires, permits or prohibits.** 



9 

###### **From needs to business rules** 

What do functional and design specifications describe? **MOA** 

###### **MOE** 

**Requirements Functional spec. Design specification specification** Detailed functional Structure and means Needs, scope, specification of implementation constraints Expected behavior, **Software Design** business rules **Description (SDD)** 

**Business rule: what the domain requires, permits or prohibits. Cinema booking** 

5 seats available 



9 

###### **From needs to business rules** 

What do functional and design specifications describe? **MOA** 

**MOE** 

**Requirements Functional spec. specification** Detailed functional Needs, scope, specification constraints Expected behavior, business rules 

**Design specification** Structure and means of implementation **Software Design Description (SDD)** 

**Business rule: what the domain requires, permits or prohibits. Cinema booking** 

3 requested Accepted: 2 seats left 

5 seats available 



9 

###### **From needs to business rules** 

What do functional and design specifications describe? **MOA** 

###### **MOE** 

**Requirements specification** Needs, scope, constraints 

**Functional spec.** Detailed functional specification Expected behavior, business rules 

**Design specification** Structure and means of implementation **Software Design Description (SDD)** 

**Business rule: what the domain requires, permits or prohibits. Cinema booking** 

5 seats available 

3 requested _ 6 requested 

Accepted: 2 seats left 

Declined: 5 seats unchanged 

S 

9 

CentraleSup 

###### **From needs to business rules** 

What do functional and design specifications describe? **MOA** 

###### **MOE** 

**Requirements Functional spec. specification** Detailed functional Needs, scope, specification constraints Expected behavior, business rules 

**Design specification** Structure and means of implementation **Software Design Description (SDD)** 

**Business rule: what the domain requires, permits or prohibits. Cinema booking** 

Accepted: 2 seats left 

3 requested Accepted: 2 seats left 5 seats available _ 6 requested Declined: 5 seats unchanged 

_Functional specifications describe behavior; design specifications describe how._ S 

9 

CentraleSup 

###### **The Software Design Description (SDD)** 

Record decisions, their representations and rationale 

**Needs and business rules** Requirements + functional spec. 

**Existing framework** Existing technical choices 



10 

###### **The Software Design Description (SDD)** 

Record decisions, their representations and rationale 

###### **Needs and business rules** 

Requirements + functional spec. 

**Existing framework** Existing technical choices 



###### **Recorded decisions** 

- Components and responsibilities 

- • Interfaces and contracts 

- Collaborations and rationale 



10 

###### **The Software Design Description (SDD)** 

Record decisions, their representations and rationale 

###### **Needs and business rules** 



Requirements + functional spec. 

**Existing framework** Existing technical choices 

_This symbol identifies what to record in the SDD._ 



###### **Recorded decisions** 

- Components and responsibilities 

- • Interfaces and contracts 

- Collaborations and rationale 

> <sup>日</sup> **SDD** 

10 

###### **The module** 

18 hours over three Mondays, working in pairs 

###### **How can we prepare for change from the start?** 



6 

###### **The module** 

18 hours over three Mondays, working in pairs 

###### **How can we prepare for change from the start?** 

**Phase 1** 

- Assign responsibilities 

- Control dependencies 

- Make contracts explicit 



6 

###### **The module** 

18 hours over three Mondays, working in pairs 

###### **How can we prepare for change from the start?** 

**Phase 1** 

- Assign responsibilities 

- • Control dependencies 

- Make contracts explicit 



**Phase 2** 

- Verify behavior 

- • Automate tests 

- Prevent regressions 



6 

###### **The module** 

18 hours over three Mondays, working in pairs 

**How can we prepare for change from the start?** 

**Phase 1** 

- Assign responsibilities 

- • Control dependencies 

- Make contracts explicit 



**Phase 2** 

- Verify behavior 

- • Automate tests 

- Prevent regressions 

_Justified design decisions, then verified changes._ 



6 

###### **PART 1** 

###### **Component-based design** 

How can we decompose an application to limit the impact of change? 

Make design decisions and record them in the SDD 



11 

###### **Component-based design** 

What can a component be responsible for? 



12 

###### **Component-based design** 

What can a component be responsible for? 

###### **A component takes on a cohesive set of responsibilities.** 



<!-- Start of picture text -->
Component<br>Responsibilities<br>Internal implementation<br><!-- End of picture text -->



12 

###### **Component-based design** 

What can a component be responsible for? 

###### **A component takes on a cohesive set of responsibilities.** 

- A complete functional area 

- A cohesive set of rules or operations 

- A single business rule 

- A technical service 

**Component** Responsibilities Internal implementation 



12 

###### **Component-based design** 

What can a component be responsible for? 

###### **A component takes on a cohesive set of responsibilities.** 

- A complete functional area 

- A cohesive set of rules or operations 

- A single business rule 

- A technical service 

**Component** Responsibilities Internal implementation 

_Appropriate scope, cohesive responsibilities._ 



12 

###### **Example: a Web browser** 

Access to internal details or the public interface 

###### **A — Access to internal details** 



<!-- Start of picture text -->
Rendering<br>Layout Drawing<br><!-- End of picture text -->



13 

###### **Example: a Web browser** 

Access to internal details or the public interface 

**A — Access to internal details** 

**Navigation** 

Direct access 



<!-- Start of picture text -->
Rendering<br>Layout Drawing<br><!-- End of picture text -->

Navigation depends on layout 



13 

###### **Example: a Web browser** 

Access to internal details or the public interface 

**A — Access to internal details** 

###### **B — Public interface** 

**Navigation** 

Direct access 



<!-- Start of picture text -->
Rendering<br>Layout Drawing<br><!-- End of picture text -->

**Rendering** 

Navigation depends on layout 



13 

###### **Example: a Web browser** 

Access to internal details or the public interface 

**A — Access to internal details** 

**Navigation** 

Direct access 



<!-- Start of picture text -->
Rendering<br>V<br>Layout Drawing<br><!-- End of picture text -->

Navigation depends on layout 

**B — Public interface** 

**Navigation** 

Qcharger(page)traiter_action(action) 

**Rendering** 

Navigation uses Rendering’s services 

S 

13 

CentraleSupélec 

###### **Components and interfaces** 

How can we use a component without knowing its implementation? 



15 

###### **Components and interfaces** 

How can we use a component without knowing its implementation? 



<!-- Start of picture text -->
Component B<br>Implements the service<br><!-- End of picture text -->



15 

###### **Components and interfaces** 

How can we use a component without knowing its implementation? 

**“Read” interface** Provided by B 



<!-- Start of picture text -->
Component B<br>Implements the service<br><!-- End of picture text -->

**An interface describes services without exposing their implementation.** 



15 

###### **Components and interfaces** 

How can we use a component without knowing its implementation? 



<!-- Start of picture text -->
Component A “Read” interface Component B<br>Uses a service Implements the service<br>Provided by B<br><!-- End of picture text -->

###### **An interface describes services without exposing their implementation.** 



15 

###### **Components and interfaces** 

How can we use a component without knowing its implementation? 



<!-- Start of picture text -->
Component A “Read” interface Component B<br>Uses a service Implements the service<br>Required by A Provided by B<br><!-- End of picture text -->

###### **An interface describes services without exposing their implementation.** 

15 

CentraleSup 

###### **Components and interfaces** 

How can we use a component without knowing its implementation? 



<!-- Start of picture text -->
Component A “Read” interface Component B<br>Uses a service Implements the service<br>Required by A Provided by B<br><!-- End of picture text -->

**An interface describes services without exposing their implementation.** 

_Depend on guarantees, not internal details._ 

15 

CentraleSup 

###### **Components and interfaces** 

How can we use a component without knowing its implementation? 



<!-- Start of picture text -->
Component A “Read” interface Component B<br>Uses a service Implements the service<br>Required by A Provided by B<br><!-- End of picture text -->

**An interface describes services without exposing their implementation.** 

_Depend on guarantees, not internal details._ 



<!-- Start of picture text -->
B SDD<br><!-- End of picture text -->

S université CentraleSupélec 

15 

###### **Example: timetable alerts** 

Notify students of a timetable change 



14 

###### **Example: timetable alerts** 

Notify students of a timetable change 

**Alert rules** Timetable change: notify students enrolled in the course 

**Notify** ~~C~~ 



14 

###### **Example: timetable alerts** 

Notify students of a timetable change 

**Alert rules** 

**Notify** 



<!-- Start of picture text -->
Email<br><!-- End of picture text -->

Timetable change: notify students enrolled in the course 

###### **Mobile notification** 

S université CentraleSupélec 

14 

###### **Example: timetable alerts** 

Notify students of a timetable change 

**Alert rules** Timetable change: notify students enrolled in the course 

**Notify** 



<!-- Start of picture text -->
Email<br><!-- End of picture text -->

**Mobile notification** 

S universite CentraleSupélec PARS-SCLAY 

14 

###### **Example: timetable alerts** 

Notify students of a timetable change 

###### **Alert rules** 

Timetable change: notify students enrolled in the course 

**Notify** 



<!-- Start of picture text -->
Email<br><!-- End of picture text -->

Channel-specific delivery 

**Mobile notification** 

S universite CentraleSupélec PARS-SCLAY 

14 

###### **Example: timetable alerts** 

Notify students of a timetable change 

**Alert rules** Timetable change: notify students enrolled in the course 

**Notify** 



<!-- Start of picture text -->
Email<br><!-- End of picture text -->



<!-- Start of picture text -->
Channel-specific delivery<br><!-- End of picture text -->

**Mobile notification** 

Shared selection for both channels. 

S universite CentraleSupélec PARS-SCLAY 

14 

###### **Defining components** 

Which responsibilities belong together? 



16 

###### **Defining components** 

Which responsibilities belong together? 

**1** 

###### **Shared knowledge** 

One rule: one authoritative definition 



16 

###### **Defining components** 

Which responsibilities belong together? 

**1** 

**2** 

###### **Shared knowledge** 

**Shared knowledge Related changes** One rule: What must remain one authoritative consistent definition 



16 

###### **Defining components** 

Which responsibilities belong together? 

**1** 

###### **Shared knowledge** 

One rule: one authoritative definition 

**2** 

**Related changes** What must remain consistent 

**3** 

**Dependencies** What can evolve independently 



16 

###### **Defining components** 

Which responsibilities belong together? 

**1** 

###### **Shared knowledge** 

One rule: one authoritative definition 

**2** 

**Related changes** What must remain consistent 

**3** 

**Dependencies** What can evolve independently 

_Cohesive responsibilities, controlled dependencies._ 



16 

###### **The cost of separation** 

Should we keep adding components? 



17 

###### **The cost of separation** 

Should we keep adding components? 

**Rework avoided** 

###### **Additional work** 



17 

###### **The cost of separation** 

Should we keep adding components? 

**Rework avoided** 

###### **Additional work** 

Change the rendering Change the alert channel Test the rule in isolation 



17 

###### **The cost of separation** 

Should we keep adding components? 

###### **Rework avoided** 

Change the rendering Change the alert channel Test the rule in isolation 

###### **Additional work** 

Define interfaces Maintain adapters Verify interactions 



17 

###### **The cost of separation** 

Should we keep adding components? 

###### **Rework avoided** 

Change the rendering Change the alert channel Test the rule in isolation 

###### **Additional work** 

Define interfaces Maintain adapters Verify interactions 

_Each separation must justify its cost._ 



17 

###### **PART 2** 

###### **Interface contracts** 

Under what conditions can a service be called, and what does it guarantee? 



18 

###### **An operation’s contract** 

When can we use a service, and what can we expect? 

**Caller** 

Meet the preconditions 

**Provider** 

Honor the stated guarantees 



19 

###### **An operation’s contract** 

When can we use a service, and what can we expect? 

**Caller** 

Meet the preconditions 

operation + data ~~V~~ 



<!-- Start of picture text -->
Provider<br><!-- End of picture text -->

Honor the stated guarantees 



19 

###### **An operation’s contract** 

When can we use a service, and what can we expect? 



<!-- Start of picture text -->
Caller Provider<br>operation + data<br>Meet the Honor the<br>V<br>preconditions stated guarantees<br>Response State changes Expected errors<br><!-- End of picture text -->



19 

###### **An operation’s contract** 

When can we use a service, and what can we expect? 



<!-- Start of picture text -->
Caller Provider<br>operation + data<br>Meet the Honor the<br>V<br>preconditions stated guarantees<br>Response State changes Expected errors<br>State before Operation State after<br><!-- End of picture text -->



19 

###### **An operation’s contract** 

When can we use a service, and what can we expect? 



<!-- Start of picture text -->
Caller Provider<br>operation + data<br>Meet the Honor the<br>V<br>preconditions stated guarantees<br>Response State changes Expected errors<br>State before Operation State after<br><!-- End of picture text -->

_The contract defines the preconditions and the service’s guarantees._ 



19 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 



20 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 

###### **Guarantees** 



20 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 

###### **Guarantees** 

###### **Acceptance** 

- 𝑛 seats reserved 

𝑛 fewer seats available 



20 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 

###### **Guarantees** 

Before **Acceptance** 𝑛 seats reserved **5** 

𝑛 seats reserved 𝑛 fewer seats available 



20 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 

###### **Guarantees** 



<!-- Start of picture text -->
Acceptance<br>𝑛 seats reserved<br>𝑛 fewer seats available<br><!-- End of picture text -->



<!-- Start of picture text -->
Before Response<br>reserver(3)<br>5 Accepted<br><!-- End of picture text -->



20 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 

###### **Guarantees** 



<!-- Start of picture text -->
Acceptance<br>𝑛 seats reserved<br>𝑛 fewer seats available<br><!-- End of picture text -->



<!-- Start of picture text -->
Before Response After<br>reserver(3)<br>5 V Accepted 2<br><!-- End of picture text -->



20 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 

###### **Guarantees** 

###### **Acceptance** 

- 𝑛 seats reserved 𝑛 fewer seats available 



<!-- Start of picture text -->
Before Response After<br>reserver(3)<br>5 Accepted 2<br><!-- End of picture text -->

**Expected rejection** Not enough seats No state change 



20 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 

###### **Guarantees** 

###### **Acceptance** 

- 𝑛 seats reserved 𝑛 fewer seats available 



<!-- Start of picture text -->
Before Response After<br>reserver(3)<br>5 Accepted 2<br><!-- End of picture text -->

**Expected rejection** Not enough seats No state change 

**5** 



20 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 

###### **Guarantees** 

- **Acceptance** 𝑛 seats reserved 𝑛 fewer seats available 



<!-- Start of picture text -->
Before Response After<br>reserver(3)<br>5 Accepted 2<br><!-- End of picture text -->

**Expected rejection** Not enough seats No state change 



<!-- Start of picture text -->
reserver(6)<br>5 Declined<br><!-- End of picture text -->

S 

20 

CentraleSup 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 

###### **Guarantees** 



<!-- Start of picture text -->
Acceptance<br>𝑛 seats reserved<br>𝑛 fewer seats available<br><!-- End of picture text -->



<!-- Start of picture text -->
Expected rejection<br>Not enough seats<br>No state change<br><!-- End of picture text -->



<!-- Start of picture text -->
Before Response After<br>reserver(3)<br>5 Accepted 2<br>reserver(6)<br>5 Declined V 5<br><!-- End of picture text -->

S 

20 

###### **Example: a booking contract** 

reserver(nombre_places) · Expected acceptance and rejection 

**Preconditions** 

A given screening · 𝑛 is a strictly positive integer 

###### **Guarantees** 

- **Acceptance** 𝑛 seats reserved 𝑛 fewer seats available 

Before Response After reserver(3) **5 Accepted 2** 

**Expected rejection** Not enough seats No state change 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

reserver(6) **5 Declined 5** 



<!-- Start of picture text -->
SDD<br><!-- End of picture text -->

20 

université CentraleSupélec 

###### **Interactions: sequence diagrams** 

Which interactions between components should we describe? 



21 

###### **Interactions: sequence diagrams** 

Which interactions between components should we describe? 

###### **Structure** 



<!-- Start of picture text -->
A B<br>C<br><!-- End of picture text -->

###### Dependencies between components 

S CentraleSupélec 

21 

###### **Interactions: sequence diagrams** 

Which interactions between components should we describe? 

###### **Structure** 

###### **Scenarios** 



<!-- Start of picture text -->
A B<br>K<br>C<br><!-- End of picture text -->

Dependencies between components 



<!-- Start of picture text -->
A B C<br>><br>V<br>K<br><!-- End of picture text -->



<!-- Start of picture text -->
S universite<br>CentraleSupélec PARIS-SACLAY<br><!-- End of picture text -->

21 

###### **Interactions: sequence diagrams** 

Which interactions between components should we describe? 

###### **Structure** 

###### **Scenarios** 



<!-- Start of picture text -->
A B<br>K<br>C<br><!-- End of picture text -->



<!-- Start of picture text -->
Dependencies between components<br><!-- End of picture text -->



<!-- Start of picture text -->
A B C<br>><br>V<br>K<br><!-- End of picture text -->

###### _Sequence diagrams for important scenarios and their alternatives._ 

S 

21 

universite CentraleSupélec PARIS-SACLAY 

###### **Example: an accepted booking** 

Screening: 5 seats available · Request: 3 seats 

**Caller** 

**Booking** 

S universite CentraleSupélec 

22 

###### **Example: an accepted booking** 

Screening: 5 seats available · Request: 3 seats 

**Caller Booking** 

reserver(3) ~~N~~ 

S universite CentraleSupélec 

22 

###### **Example: an accepted booking** 

Screening: 5 seats available · Request: 3 seats 



<!-- Start of picture text -->
Caller Booking<br>reserver(3)<br>Accepted<br><!-- End of picture text -->

S universite CentraleSupélec<sup>PARIS-SACLAY</sup> 

22 

###### **Example: an accepted booking** 

Screening: 5 seats available · Request: 3 seats 



<!-- Start of picture text -->
Caller Booking<br>reserver(3)<br>Accepted<br>places_disponibles()<br><!-- End of picture text -->

S universite CentraleSupélec PARS-SSLAY 

22 

###### **Example: an accepted booking** 

Screening: 5 seats available · Request: 3 seats 



<!-- Start of picture text -->
Caller Booking<br>reserver(3)<br>Accepted<br>places_disponibles()<br>2 seats available<br><!-- End of picture text -->

S universite CentraleSupélec PARIS-SACLAY 

22 

###### **Example: a declined booking** 

Screening: 5 seats available · Request: 6 seats 

**Caller** 

**Booking** 

S universite CentraleSupélec 

23 

###### **Example: a declined booking** 

Screening: 5 seats available · Request: 6 seats 

**Caller Booking** reserver(6) ~~N~~ 

S universite CentraleSupélec 

23 

###### **Example: a declined booking** 

Screening: 5 seats available · Request: 6 seats 



<!-- Start of picture text -->
Caller Booking<br>reserver(6)<br>Declined<br><!-- End of picture text -->

S universite CentraleSupélec<sup>PARIS-SACLAY</sup> 

23 

###### **Example: a declined booking** 

Screening: 5 seats available · Request: 6 seats 



<!-- Start of picture text -->
Caller Booking<br>reserver(6)<br>Declined<br>places_disponibles()<br><!-- End of picture text -->

S universite CentraleSupélec PARS-SSLAY 

23 

###### **Example: a declined booking** 

Screening: 5 seats available · Request: 6 seats 



<!-- Start of picture text -->
Caller Booking<br>reserver(6)<br>Declined<br>places_disponibles()<br>5 seats available<br><!-- End of picture text -->

S universite CentraleSupélec PARIS-SACLAY 

23 

###### **Example: a declined booking** 

Screening: 5 seats available · Request: 6 seats 



<!-- Start of picture text -->
Caller Booking<br>reserver(6)<br>Declined<br>places_disponibles()<br>5 seats available<br>universite<br><!-- End of picture text -->

S universite CentraleSupélec PARIS-SACLAY 

23 

**SDD** 

###### **Developing against a shared contract** 

How can both sides of an interaction be developed in parallel? 



<!-- Start of picture text -->
Jointly agreed contract<br><!-- End of picture text -->



24 

###### **Developing against a shared contract** 

How can both sides of an interaction be developed in parallel? 

**Jointly agreed contract** 

V 

Develop the caller Prepare calls and usage 



<!-- Start of picture text -->
Develop the provider<br>Implement the guarantees<br><!-- End of picture text -->



24 

###### **Developing against a shared contract** 

How can both sides of an interaction be developed in parallel? 



<!-- Start of picture text -->
Jointly agreed contract<br>Develop the caller Develop the provider<br>Prepare calls and usage Implement the guarantees<br>V<br><!-- End of picture text -->



24 

###### **Developing against a shared contract** 

How can both sides of an interaction be developed in parallel? 



<!-- Start of picture text -->
Jointly agreed contract<br>Develop the caller Develop the provider<br>Prepare calls and usage Implement the guarantees<br><!-- End of picture text -->

V 

_Develop against the same contract, then integrate and verify interactions._ 



24 

###### **Interface compatibility** 

How can we preserve existing usage while interfaces evolve? **Consumer Stable interface** Same operation Same guarantees ~~日~~ 

_Keep a useful contract; plan the retirement of a replaced contract._ 



25 

###### **Interface compatibility** 

How can we preserve existing usage while interfaces evolve? 

**Consumer** 

###### **Stable interface** 



<!-- Start of picture text -->
Implementation<br><!-- End of picture text -->



<!-- Start of picture text -->
巴<br><!-- End of picture text -->



<!-- Start of picture text -->
V Version 1<br>Same operation<br>Same guarantees<br>Version 2<br><!-- End of picture text -->

_Keep a useful contract; plan the retirement of a replaced contract._ S 

25 

###### **Interface compatibility** 

How can we preserve existing usage while interfaces evolve? 



<!-- Start of picture text -->
Stable interface Implementation<br>V Version 1<br>Same operation<br>Same guarantees<br>Version 2<br><!-- End of picture text -->

**Consumer** 



<!-- Start of picture text -->
巴<br><!-- End of picture text -->

**If the contract changes: places_disponibles() → places_libres()** 

_Keep a useful contract; plan the retirement of a replaced contract._ S 

25 

###### **Interface compatibility** 

How can we preserve existing usage while interfaces evolve? 



<!-- Start of picture text -->
Consumer Stable interface<br>Same operation<br>Same guarantees<br>日<br><!-- End of picture text -->



<!-- Start of picture text -->
Implementation<br>Version 1<br>V Version 2<br><!-- End of picture text -->

**If the contract changes: places_disponibles() → places_libres()** 

**New contract Old contract introduced deprecated** 

_Keep a useful contract; plan the retirement of a replaced contract._ S 

25 

###### **Interface compatibility** 

How can we preserve existing usage while interfaces evolve? 



<!-- Start of picture text -->
Implementation<br>Version 1<br>Version 2<br><!-- End of picture text -->

**Consumer Stable interface** 



<!-- Start of picture text -->
Same operation<br>Same guarantees<br><!-- End of picture text -->



<!-- Start of picture text -->
日<br><!-- End of picture text -->

**If the contract changes: places_disponibles() → places_libres()** 

**New contract Old contract Consumers Old contract introduced deprecated migrated removed** 

_Keep a useful contract; plan the retirement of a replaced contract._ S 

25 

CentraleSupélec 

###### **Interface compatibility** 

How can we preserve existing usage while interfaces evolve? 

**Consumer** 



###### **Stable interface** 

Same operation Same guarantees 

**Implementation** Version 1 Version 2 

**If the contract changes: places_disponibles() → places_libres()** 

**New contract Old contract Consumers introduced deprecated migrated** 

**Old contract removed** 

_Keep a useful contract; plan the retirement of a replaced contract._ 



**SDD** 

S 

25 

université CentraleSupélec PARIS-SACLAY 

###### **Designing and implementing a service** 

How do we turn responsibilities into code? 



27 

###### **Designing and implementing a service** 

How do we turn responsibilities into code? 

**An initial allocation of responsibilities** Refine and revisit it as implementation progresses 



27 

###### **Designing and implementing a service** 

How do we turn responsibilities into code? 

**An initial allocation of responsibilities** Refine and revisit it as implementation progresses 

###### **Sequence diagram** 

Scenarios Calls and returns 



27 

###### **Designing and implementing a service** 

How do we turn responsibilities into code? 

**An initial allocation of responsibilities** Refine and revisit it as implementation progresses 

4 

**Sequence diagram** Scenarios Calls and returns 

###### **Interface contract** 

Preconditions Guaranteed responses and effects 

S universite CentraleSupélec PARIS-SACLAY 

27 

###### **Designing and implementing a service** 

How do we turn responsibilities into code? 

**An initial allocation of responsibilities** Refine and revisit it as implementation progresses 

**Sequence diagram** Scenarios Calls and returns 

**Interface contract** Preconditions Guaranteed responses and effects 

~~4~~ 

**Implementation** Service code Examples to check 

S universite CentraleSupélec PARS-SSLAY 

27 

###### **Designing and implementing a service** 

How do we turn responsibilities into code? 

**An initial allocation of responsibilities** Refine and revisit it as implementation progresses 

###### **Sequence diagram** 

Scenarios Calls and returns 

**Interface contract** Preconditions Guaranteed responses and effects 

~~4~~ 

**Implementation** Service code Examples to check 

Changing the grouping: rerun examples with expected results 

S universite CentraleSupélec PARS-SSLAY 

27 

###### **Designing and implementing a service** 

How do we turn responsibilities into code? 

**An initial allocation of responsibilities** Refine and revisit it as implementation progresses 

**Sequence diagram Interface contract** Preconditions Scenarios ~~4~~ Guaranteed responses Calls and returns and effects 

**Sequence diagram** 

**Implementation** Service code Examples to check 

Changing the grouping: rerun examples with expected results 

_Keep code, contracts and diagrams in step as they evolve._ 

S 

27 

universite CentraleSupélec PARS-SSLAY 

###### **Contents of the SDD** 

An outline for recording design decisions and rationale 

   - Retained framework and constraints 

   - Components: responsibilities and dependencies 

   - Interfaces: operations and guarantees 

   - Collaborations: scenarios and alternatives 

   - Justified choices: trade-offs and change 

- _A useful document for implementing, testing and evolving the software._ 



45 

###### **Contents of the SDD** 

An outline for recording design decisions and rationale 

- Retained framework and constraints 

- Components: responsibilities and dependencies 

- Interfaces: operations and guarantees 

- Collaborations: scenarios and alternatives 

- • Justified choices: trade-offs and change 



###### **SDD** 

- _A useful document for implementing, testing and evolving the software._ 

S 

45 

###### **BONUS** 

###### **Software architectural patterns** 

Which reusable structures, for which needs? 



28 

###### **Architectural patterns** 

What do we reuse with an architectural pattern? 

**Context** 

Needs and constraints in context 

**Problem** 

A recurring design problem 



29 

###### **Architectural patterns** 

What do we reuse with an architectural pattern? 

**Context** 

Needs and constraints in context 

###### **Problem** 

A recurring design problem 

**Solution** 

Elements, their roles and relationships 

**Consequences** 

Benefits and limits or costs to accept 



29 

###### **Architectural patterns** 

What do we reuse with an architectural pattern? 

**Context** 

Needs and constraints in context 

###### **Problem** 

A recurring design problem 

###### **Solution** 

Elements, their roles and relationships 

**Consequences** 

Benefits and limits or costs to accept 

_A pattern offers a reusable structure to adapt to the context._ 



29 

###### **Layered architecture** 

How can we avoid everything depending on everything else? 

###### **Example: read a file without knowing the disk model.** 



Application 

Request a file read 



Storage hardware 

Perform reads and writes 

S CentraleSupélec 

30 

###### **Layered architecture** 

How can we avoid everything depending on everything else? 

###### **Example: read a file without knowing the disk model.** 



<!-- Start of picture text -->
Qo<br><!-- End of picture text -->

Application 

Request a file read 





<!-- Start of picture text -->
Operating system<br><!-- End of picture text -->

Manage access to files and storage 

OS 



Storage hardware 

Perform reads and writes 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

30 

universite CentraleSupélec 

###### **Layered architecture** 

How can we avoid everything depending on everything else? **Example: read a file without knowing the disk model.** 







<!-- Start of picture text -->
Application<br>uses<br><!-- End of picture text -->



<!-- Start of picture text -->
Operating system<br><!-- End of picture text -->

Request a file read 

Manage access to files and storage 



<!-- Start of picture text -->
OS<br><!-- End of picture text -->



<!-- Start of picture text -->
uses<br><!-- End of picture text -->





<!-- Start of picture text -->
Storage hardware<br><!-- End of picture text -->

Perform reads and writes 



<!-- Start of picture text -->
S universite<br>CentraleSupélec PAR-SLAY<br><!-- End of picture text -->

30 

###### **Layered architecture** 

How can we avoid everything depending on everything else? **Example: read a file without knowing the disk model.** 



<!-- Start of picture text -->
Application<br>uses<br>Operating system<br>OS uses<br>Storage hardware<br><!-- End of picture text -->

Request a file read 

Manage access to files and storage 

Perform reads and writes 

_Organize responsibilities by level of abstraction._ S universite 

30 

universite CentraleSupélec PAR-SLAY 

###### **Example: an OS storage stack** 

From file system to storage driver 

###### **OS file management** 



<!-- Start of picture text -->
V<br>File system<br>uses<br>★<br>Block layer<br>uses<br>OS<br>Storage driver<br>4<br><!-- End of picture text -->

Organize files and their contents 

Handle read/write requests 

Translate into commands for the specific device 



<!-- Start of picture text -->
S universite<br>CentraleSupélec<br><!-- End of picture text -->

31 

###### **Online cinema booking** 

Two customers book the same screening 

###### **Online cinema ticket booking** 



32 

###### **Online cinema booking** 

Two customers book the same screening 

###### **Online cinema ticket booking** 



<!-- Start of picture text -->
A 5 seats left<br><!-- End of picture text -->

32 

CentraleSup 

###### **Online cinema booking** 

Two customers book the same screening 

###### **Online cinema ticket booking** 

~~0~~ 

4 seats AVENGERS 

5 seats left 

S CentraleSupélec 

32 

###### **Online cinema booking** 

Two customers book the same screening 

###### **Online cinema ticket booking** 

~~0~~ 



<!-- Start of picture text -->
4 seats<br>AVENGERSMARVEL STUDIOS<br>DOSWODD<br><!-- End of picture text -->

3 seats 0 X 

5 seats left 

S universite CentraleSupélec PARIS-SACLAY 

32 

###### **Client–server: two tiers** 

How can we share a service? 

###### **A service: data and business rules** 



<!-- Start of picture text -->
Client<br>UI + business logic<br>V Data server<br>Client<br>UI + business logic<br>Request<br>Network<br>Response<br><!-- End of picture text -->

_2 tiers: centralize the data_ 

S CentraleSup 

33 

###### **Two and three tiers** 

How can we evolve a shared service? 

**3 tiers** 



<!-- Start of picture text -->
Client<br>Presentation<br><!-- End of picture text -->



<!-- Start of picture text -->
Application server Data<br>server<br>Business logic<br><!-- End of picture text -->





<!-- Start of picture text -->
Request Request<br>Network<br>Response Response<br><!-- End of picture text -->



_Business logic and storage: two distinct services_ S universite CentraleSupélec PARIS-SACLAY 

35 

###### **FOR THE REST OF THE MODULE** 

**PBL:** Problem-Based Learning 

Problem solving drives learning 



46 



<!-- Start of picture text -->
Restaurant<br>Menu management<br>Update prices and availability of existing dishes. Names are fixed.<br>Refresh menu<br>Vegetable bowl 12.50 EURAvailable<br>Save<br><!-- End of picture text -->

###### **The module’s ongoing project** 

###### A meal-ordering application 



<!-- Start of picture text -->
Customer<br><!-- End of picture text -->



<!-- Start of picture text -->
Cart<br>Vegetable bowl 1 €12.50 Remove<br>Indicative total: €12.50<br>Place order<br>Prices are confirmed by the backend at submission.<br><!-- End of picture text -->

Browse menus, prepare a cart, place and retrieve orders. 

Change prices and availability, retrieve incoming orders. 

_A prototype already costly and fragile to change, even before deployment._ 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

47 

université CentraleSupélec PARIS-SACLAY 

###### **Project documents** 

What is our role in the project? 

**MOA — customer side** 

- Requirements specification 

- Functional spec. 

**MOE — delivery team** 

**You are part of the delivery team.** Supplier / contractor side 

**All customer-side documents are provided.** 



48 

###### **Problem-Based Learning (PBL)** 

Principle, origins and use around the world 



<!-- Start of picture text -->
Situation<br><!-- End of picture text -->



<!-- Start of picture text -->
Problem<br><!-- End of picture text -->



<!-- Start of picture text -->
V Problem solving<br><!-- End of picture text -->

S CentraleSup 

49 

###### **Problem-Based Learning (PBL)** 

Principle, origins and use around the world 



<!-- Start of picture text -->
Situation Problem Problem solving<br>Learning<br><!-- End of picture text -->



49 

###### **Problem-Based Learning (PBL)** 

Principle, origins and use around the world 

**Situation** 

**Problem Learning** 

**Problem solving** 

McMaster University UCLouvain W **McMaster Maastricht UCLouvain** 1969 · Canada 1976 · Netherlands Engineering 

UCLouvain 

mif **MIT** Courses (2009) 

THE UNIVERSITY OF NEWCASTLE AUSTRALIA 

**Newcastle MIT** Medicine Courses (2009) 

UCL **UCL · London** Medicine 

49 

université CentraleSupélec PARIS-SACLAY 

###### **Our PBL organization** 

The approach used in this module 

**A Louvain PBL cycle adapted to this module, one week** 



50 

###### **Our PBL organization** 

The approach used in this module 

**A Louvain PBL cycle adapted to this module, one week** 



###### **Problem Analysis Session** 

Groups of about 15 

- Analyze the situation 

- Build an approach 

50 

CentraleSupé 

###### **Our PBL organization** 

The approach used in this module 

**A Louvain PBL cycle adapted to this module, one week** 



#### 中 

**Problem Analysis Session** Groups of about 15 

- Analyze the situation 

###### **Self-study** 

Self-directed learning 

   - Acquire and understand 

   - Apply knowledge 

- Build an approach 

S 

50 

universite CentraleSupélec PARIS-SACLAY 

###### **Our PBL organization** 

The approach used in this module 

**A Louvain PBL cycle adapted to this module, one week** 





**Problem Analysis Session** Groups of about 15 

- Analyze the situation 

###### **Self-study** 

Self-directed learning 

   - Acquire and understand 

   - Apply knowledge 

- Build an approach 

Lecture 

Workshop (WS) 

Whole cohort 

S universite CentraleSupélec PARS-SSLAY 

50 

###### **Our PBL organization** 

The approach used in this module 

**A Louvain PBL cycle adapted to this module, one week** 



**Problem Analysis Session** 

Groups of about 15 

- Analyze the situation 

- Build an approach 

#### 中 

###### **Self-study** 

Self-directed learning 

- Acquire and understand 

- • Apply knowledge 

Workshop (WS) 

Lecture 



**Problem Synthesis Session** 

Groups of about 15 

- Compare and challenge reasoning 

- • Consolidate learning 

Whole cohort 

S 

50 

universite CentraleSupélec<sup>PARIS-SACLAY</sup> 

###### **Problem Analysis Session: outputs** 

A shared record: problem statement and action plan 

### **Problem statement** ~~2~~ 



###### **Action plan** 

###### **The problem to solve** 

###### **The approach to address it** 

- Scope and constraints 

- Questions to clarify 

- Knowledge to acquire 

- • Investigations and actions 

- • Responsibilities and deadlines 

###### _What? How?_ 

S 

52 

universite CentraleSupélec PARS-SCLAY 

###### **Steps in the Problem Analysis Session** 

Our working framework, with generalization at the end 



53 

###### **Steps in the Problem Analysis Session** 

Our working framework, with generalization at the end 

**1** 



Read the text 

Facts of the situation 

53 

CentraleSup 

**Steps in the Problem Analysis Session** Our working framework, with generalization at the end 

**1** B 

Read the text 

**2** 0 List key terms 

Facts of the situation Terms to define 

S universite CentraleSupélec PARIS-SACLAY 

53 

###### **Steps in the Problem Analysis Session** 

Our working framework, with generalization at the end 

**1** Read the text 

**2** List key terms 

**3** 

Describe the context 

Facts of the situation 

Terms to define 

Actors, current system 

S 

53 

universite CentraleSupélec<sup>PARIS-SACLAY</sup> 

###### **Steps in the Problem Analysis Session** 

Our working framework, with generalization at the end 

**1 2** 10 Read List the text key terms Facts of the situation Terms to define 

Facts of the situation 

**3** Describe the context Actors, current system 

**4** ~~?~~ **Describe the problem** ~~<mark>_</mark> V~~ Case question 

S 

53 

universite CentraleSupélec<sup>PARIS-SACLAY</sup> 

###### **Steps in the Problem Analysis Session** 

Our working framework, with generalization at the end 

**1 2** 10 **3** Read List Describe the text key terms the context Facts of the situation Terms to define Actors, current system 

**4** ~~V ?~~ **Describe the problem** 

~~<mark>_</mark>~~ Case question 

**5** List needs and constraints Expectations and limits 

S 

53 

universite CentraleSupélec PARIS-SACLAY 

###### **Steps in the Problem Analysis Session** 

Our working framework, with generalization at the end 

> **1** 中 **2** Read List the text key terms Facts of the situation Terms to define 

**3** ~~7~~ Describe the context Actors, current system 

**4 Describe the problem** 

~~<mark>_</mark>~~ Case question V 

**6 5** Formulate List needs hypotheses and constraints Claims to investigate Expectations and limits 

53 

université CentraleSupélec PARIS-SACLAY 

###### **Steps in the Problem Analysis Session** 

Our working framework, with generalization at the end 

**2 3** List Describe key terms the context 

**1 2** B Read List the text key terms Facts of the situation Terms to define **7** ~~V 目~~ **Write the action plan** Actions and outcomes 

Actors, current system 

**6** 

Formulate hypotheses Claims to investigate 



<!-- Start of picture text -->
4<br>V<br><!-- End of picture text -->



**Describe the problem** Case question V 

**5** 





<!-- Start of picture text -->
List needs<br>and constraints<br>Expectations and limits<br><!-- End of picture text -->

53 

universite CentraleSupélec PARIS-SACLAY 

###### **Steps in the Problem Analysis Session** 

Our working framework, with generalization at the end 

**1 2 3** B Read List Describe the text key terms the context Facts of the situation Terms to define Actors, current system **8 7 6** RA ~~V~~ ＫV ~~自~~ Generalize **Write** Formulate the problem **the action plan** hypotheses A transferable question Actions and outcomes Claims to investigate 



<!-- Start of picture text -->
Formulate<br>hypotheses<br>Claims to investigate<br><!-- End of picture text -->



<!-- Start of picture text -->
4<br>V<br>Describe<br>the problem<br>Case question<br>V<br>5<br><!-- End of picture text -->



<!-- Start of picture text -->
List needs<br>and constraints<br>Expectations and limits<br><!-- End of picture text -->

53 

universite CentraleSupélec PARIS-SACLAY 

###### **The problem statement** 

Describe what you need to solve, not how to solve it 

###### **Problem + constraints and need + (deliverable)** 



54 

###### **The problem statement** 

Describe what you need to solve, not how to solve it 

**Problem + constraints and need + (deliverable)** 

A problem does not describe its solution “Define components to solve…” 

**“Solve…”** 

54 

CentraleSup 

###### **The problem statement** 

Describe what you need to solve, not how to solve it 

**Problem + constraints and need + (deliverable)** 

A problem does not describe its solution “Define components to solve…” 

**“Solve…”** 

A deliverable specifies the form of the answer, not its content “An interface contract that guarantees…” ~~7~~ **“A software architecture that…”** 

S universite CentraleSupélec PARIS-SACLAY 

54 

###### **The problem statement** 

Describe what you need to solve, not how to solve it 

**Problem + constraints and need + (deliverable)** 

A problem does not describe its solution “Define components to solve…” 

**“Solve…”** 

A deliverable specifies the form of the answer, not its content “An interface contract that guarantees…” ~~7~~ **“A software architecture that…”** 

_The need and the solution are different things_ 

S 

54 

universite CentraleSupélec PARIS-SACLAY 

###### **The action plan** 

Each entry states what you want to establish 



55 

###### **The action plan** 

Each entry states what you want to establish 

###### **Action verb + precise object + expected outcome** 



55 

###### **The action plan** 

Each entry states what you want to establish 

**Action verb + precise object + expected outcome** 

“Study the resources” 

**Distinguish interface from implementation using two examples.** 

Outcome: explain the distinguishing criteria. 

55 

CentraleSup 

###### **The action plan** 

Each entry states what you want to establish 

**Action verb + precise object + expected outcome** 

“Study the resources” 

**Distinguish interface from implementation using two examples.** 

Outcome: explain the distinguishing criteria. 

“Understand coupling” 

**Compare two decompositions when** ~~7~~ **the storage mechanism changes.** 

Outcome: affected dependencies and a justified choice. 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

55 

universite CentraleSupélec PARIS-SACLAY 

###### **The action plan** 

Each entry states what you want to establish 

**Action verb + precise object + expected outcome** 

“Study the resources” 

**Distinguish interface from implementation using two examples.** 

Outcome: explain the distinguishing criteria. 

“Understand coupling” 

**Compare two decompositions when** ~~7~~ **the storage mechanism changes.** 

Outcome: affected dependencies and a justified choice. 

_A successful action plan leads towards the deliverable_ 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

55 

universite CentraleSupélec PARIS-SACLAY 

###### **The PBL group** 

Four rotating roles supporting everyone’s participation 





S CentraleSupélec 

51 

###### **The PBL group** 

Four rotating roles supporting everyone’s participation 



###### **Chair** 

- Keep to the steps 

- Give everyone a turn 





S universite CentraleSupélec PARIS-SACLAY 

51 

###### **The PBL group** 

Four rotating roles supporting everyone’s participation 



###### **Chair** 

- Keep to the steps 

- Give everyone a turn 



###### **Scribe** • 只 

- Make ideas visible in the shared workspace 



S universite CentraleSupélec PARIS-SACLAY 

51 

###### **The PBL group** 

Four rotating roles supporting everyone’s participation 



###### **Chair** 

- Keep to the steps 

- Give everyone a turn 



###### 只 



**Scribe** 

- Make ideas visible in the shared workspace 



###### **Secretary** 

- Write the summary and share it at the end 

- • <u>Template provided</u> 

S 

51 

universite CentraleSupélec<sup>PARIS-SACLAY</sup> 

###### **The PBL group** 

Four rotating roles supporting everyone’s participation 





###### **Chair** 

- Keep to the steps 

- Give everyone a turn 



###### **Timekeeper** 

- Manage time for each step 

- • Check materials 

###### 只 



**Scribe** 

- Make ideas visible in the shared workspace 



###### **Secretary** 

- Write the summary and share it at the end 

- • <u>Template provided</u> 

S universite CentraleSupélec<sup>PARIS-SACLAY</sup> 

51 

###### **The PBL group** 

Four rotating roles supporting everyone’s participation 





###### **Chair** 

- Keep to the steps 

- • Give everyone a turn 



**Timekeeper** 

• Manage time for each step • Check materials 



**Other members** 

Ask, explain, challenge ideas 

###### 只 



**Scribe** 

• Make ideas visible in the shared workspace 

## 1 

**Secretary** 

- Write the summary and share it at the end 

- • <u>Template provided</u> 

S 

51 

université CentraleSupélec<sup>PARIS-SACLAY</sup> 

###### **The PBL group** 

Four rotating roles supporting everyone’s participation 





###### **Chair** 

- Keep to the steps 

- • Give everyone a turn 



**Timekeeper** 

• Manage time for each step • Check materials 



**Other members** 

Ask, explain, challenge ideas 

###### 只 



**Scribe** 

• Make ideas visible in the shared workspace 

## 1 

###### **Secretary** 

- Write the summary and share it at the end 

- • <u>Template provided</u> 

**Everyone participates, including those holding a role.** 

S 

51 

université CentraleSupélec<sup>PARIS-SACLAY</sup> 

###### **The PBL group** 

Four rotating roles supporting everyone’s participation 





###### **Chair** 

- Keep to the steps 

- • Give everyone a turn 



**Timekeeper** 

- Manage time for each step 

- • Check materials 

##### O) 

**Other members** 

Ask, explain, challenge ideas 





###### **Scribe** 

- Make ideas visible in the shared workspace 1 

**Secretary** 

- Write the summary and share it at the end 

- • <u>Template provided</u> 

**Everyone participates, including those holding a role.** 

**Tutor** 

Supervises 

S 

51 

université CentraleSupélec<sup>PARIS-SACLAY</sup> 

###### **Self-directed learning** 

Acquire knowledge and prepare to discuss it critically 



**Secretary:** share the Problem Analysis Session report ~~88~~ 



###### **Find and study** 

**Apply knowledge** 

**Synthesize** 

- Reliable sources 

- Reading and experiments 

- Workshop 

- Compare and design 

- Justify decisions 

- Record decisions 

- Record the rationale 

- <u>Template provided</u> 

4 

_Activity report: the deliverable agreed in the Problem Analysis Session_ 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

56 

université CentraleSupélec PARIS-SACLAY 

###### **Problem Synthesis Session** 

Presenting the solution, explaining and challenging it 





###### KA κV 



###### **Describe Revisit the solution initial analysis** 

###### **Validate the generalization** 

###### **Take stock** 

• • • Explain concepts Problem and plan Scope and limits Each person’s • • as you describe it Hypotheses and Put it to the test learning • choices Next steps 

_Every member should be able to explain the concepts and justify the choices._ 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

57 

université CentraleSupélec PARIS-SACLAY 

###### **Problem Synthesis Session report** 

A justified answer and a review in the shared record 

**Justified answer Review and outlook** 5 88 

- Decisions supported by reasons 

- • Hypotheses revisited 

- Corrections incorporated 

- Learning made explicit 

- • Justified generalization 

- • Topics to explore further 

- • Adjustments to the approach 

_Every member should be able to explain and reuse the reasoning._ S universite CentraleSupélec PARIS-SACLAY 

58 

###### **The module’s two PBL cycles** 

Prepare for change from the start of development 



60 

###### **The module’s two PBL cycles** 

Prepare for change from the start of development 

**23 November 2026 30 November 2026** 

_ _ 

###### **Cycle 1: architecture & contracts** _ 

_ _ 

_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

S universite CentraleSupélec<sup>PARIS-SACLAY</sup> 

60 

###### **The module’s two PBL cycles** 

Prepare for change from the start of development 

**23 November 2026 30 November 2026** 

_ _ **Cycle 1: architecture & contracts** _ _ _ 

###### **Cycle 1: architecture & contracts** _ 

Analysis Synthesis Session Session 

_ _ _ _ _ _ _ _ _ _ _ 

S 

60 

universite CentraleSupélec PARIS-SACLAY 

###### **The module’s two PBL cycles** 

Prepare for change from the start of development 

**23 November 2026 30 November 2026** 

_ _ 

**Cycle 1: architecture & contracts** _ 

Self-study Analysis Synthesis Session Session 

Lecture Workshop 

_ _ 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

60 

université CentraleSupélec PARIS-SACLAY 

###### **The module’s two PBL cycles** 

Prepare for change from the start of development 

**23 November 2026 30 November 2026** 



<!-- Start of picture text -->
_<br>_ Cycle 1: architecture & contracts _<br>_ _<br>Self-study<br>Analysis Synthesis<br>Session Session<br>Lecture Workshop<br>Analysis Synthesis<br>Session Session<br><!-- End of picture text -->

S 

60 

universite CentraleSupélec PARIS-SACLAY 

###### **The module’s two PBL cycles** 

Prepare for change from the start of development 

**23 November 2026 30 November 2026** 

**7 December 2026** 

_ _ _ Synthesis Session 

**Cycle 1: architecture & contracts** _ 

Self-study 

Analysis Session 

~~A~~ 

_ _ 

_ _ _ 

Lecture Workshop 

**Cycle 2 – Testing and regression prevention** 

Analysis Session 

Self-study ~~A~~ 

Synthesis Session 

Lecture Workshop 

université CentraleSupélec PARIS-SACLAY 

S 

60 

###### **Starting cycle 1** 

The first Monday’s sequence 

A 



<!-- Start of picture text -->
O)<br><!-- End of picture text -->



Problem Analysis WS 1.1 Session 

Lecture 

Design Client/server foundations communication using HTTP and Flask 

Problem statement and action plan 



<!-- Start of picture text -->
A<br><!-- End of picture text -->



<!-- Start of picture text -->
WS 1.2<br><!-- End of picture text -->

Provided contract, service to define 



<!-- Start of picture text -->
S<br><!-- End of picture text -->

61 

universite CentraleSupélec PARIS-SACLAY 

###### **Module assessment** 

|**What**|How many|Weight|When|
|---|---|---|---|
|**Activity reports**|One per cycle, per<br>pair|1 per report|Before the Problem<br>Synthesis Session|
|**Project**|One per pair|3|14 Dec 2026|



- **Submit on Edunao** 

- **Submission areas close automatically** 

- **No late submissions** 



62 

