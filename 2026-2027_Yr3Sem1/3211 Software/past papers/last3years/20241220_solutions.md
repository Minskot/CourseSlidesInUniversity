# COMP3211 Software Engineering — Model Answers
**Examination:** 2024/2025 Semester 1, 20 December 2024 (2 hours)

> Note: Section A questions are not present in the provided scan of the paper
> ("Some pages may be intentionally omitted"). The answers below cover Section B,
> Questions 21–26.

---

## Question 21 — Software Process

**(1) Change anticipation, change tolerance, and why incremental delivery supports both:**

- **Change anticipation:** the software process tries to **predict** likely changes during requirements engineering and design, and builds the software so that those anticipated changes can be accommodated (e.g., generic components, configurable features).
- **Change tolerance:** the process **accepts** that changes are inevitable and designs the software so that changes are cheap and easy to make (e.g., modularity, separation of concerns, low coupling).
- **Why incremental delivery supports both:** with incremental delivery, each increment is delivered and used early, producing feedback that helps the team **anticipate** future changes; at the same time, changes can be incorporated into later increments without discarding completed work, so the process is **tolerant** of changes that were not predicted.

**(2) XP practices/principles and the agile principle each supports:**

| XP practice / principle | Agile method principle |
|---|---|
| (C) On-site customer | (a) Customer involvement |
| (A) Pair programming | (c) People not process |
| (B) Test-first development | (d) Embrace change |
| (D) Collective ownership | (c) People not process |
| (E) Simple design | (e) Maintain simplicity |

**(3) Refactoring and its necessity in extreme programming:**

**Refactoring** is the process of improving the internal structure of the code — making it simpler, cleaner and easier to understand — without changing its external behaviour.

Two reasons it is necessary in extreme programming:

1. To **maintain simplicity**: as features are added incrementally, the code naturally becomes more complex; regular refactoring keeps the design simple and prevents the code from deteriorating.
2. To **make future changes cheaper and safer**: clean, well-structured code is easier to understand and modify, and refactoring combined with automated tests allows the team to keep changing the system confidently as requirements evolve.

---

## Question 22 — Requirements Engineering

**(1) What Tom did wrong and how interviews should be conducted:**

Tom only used closed true/false questions, which prevent interviewees from describing their actual needs and problems. Interviews should be conducted with **open-ended questions** that let stakeholders explain their work and requirements in their own words, followed up with probes for detail, and they should be complemented by other elicitation techniques such as observation and document analysis.

**(2) Observation as an elicitation technique:**

- **How it works:** the requirements engineer observes users while they perform their real work in their normal environment, noting how tasks are actually carried out, what problems arise, and what support the users need. Observation may be passive (watching) or active (participating).
- **Advantage:** it reveals how work is genuinely done — real behaviour and context that users may not articulate in interviews.
- **Disadvantage:** it is time-consuming and expensive, and people may behave differently when they know they are being observed; also, it only shows current practices rather than future needs.

**(3) The four validation properties:**

- **(a) Consistency:** the requirements do not contradict one another; no two requirements demand conflicting system behaviour.
- **(b) Verifiability:** each requirement can be objectively checked (by inspection or testing) to determine whether the delivered system satisfies it.
- **(c) Realism:** the requirements can be implemented within the available technology, budget and schedule.
- **(d) Completeness:** the specification covers all the functionality and constraints the user actually needs — nothing essential is missing.

---

## Question 23 — Architectural Design

**(1) Layers from top to bottom:**

1. **(b) Presentation Layer** — presents the user interface to the user.
2. **(d) Application Layer** — implements the use cases / business logic of the application.
3. **(a) Domain Layer** — defines the business rules and domain objects of the system.
4. **(c) Persistence Layer** — stores and retrieves data from the database.

**(2) Can the model, view and controller be organised into three different layers?** **Yes.**

The MVC pattern and layered architecture are complementary. The view can be placed in the presentation layer, the controller in the application (control) layer, and the model in the domain layer (with persistence handled by a lower layer). MVC describes how the three components interact, while layers describe dependency structure, so a system can be both layered and MVC-based.

**(3) One advantage and one disadvantage of the layered architecture:**

- **Advantage:** separation of concerns — each layer can be developed, tested, maintained and replaced independently, and layers can be reused across systems; this improves maintainability and modifiability.
- **Disadvantage:** performance overhead — every request must pass through multiple layers of indirection; additionally, changes may need to propagate through several layers, and defining clean layer interfaces can be difficult.

---

## Question 24 — Class Diagram (Hospital Management System)

The design is described textually below; a UML class diagram should show these classes, attributes, operations and associations.

**Classes:**

- **Hospital** — attributes: `name`, `address`, `phoneNumber`; has a collection of departments.
- **Department** — attributes: `name` (and other department details); has a group of staff members.
- **Person** — attributes: `name`, `birthDate`, `gender`, `homeAddress`, `phoneNumber`.
  - **StaffMember** — attributes: `certifications`, `languages`; specialisations:
    - **Doctor**
    - **Nurse**
    - **TechnicalStaff**
    - **AdministrativeStaff**
  - **Patient** — attributes: `id`, `allergies` (a list).
- **Prescription** — attribute: `id` (unique); describes the `sickness` being treated and the required `medication`; is for a specific patient.
- **Medication** — attribute: `name` (and other details); prescribed in prescriptions.

**Associations:**

- **Hospital 1 — 1..\* Department** (each hospital has a collection of departments).
- **Department 1 — 1..\* StaffMember** (each department has a group of staff).
- **Person** is the superclass of **StaffMember** and **Patient** (generalisation).
- **Doctor \* — \* Patient** via **Prescription**: a doctor writes prescriptions to patients — **Doctor 1 — \* Prescription**, **Prescription \* — 1 Patient**.
- **Prescription \* — \* Medication** (a prescription prescribes the required medication).

---

## Question 25 — Software Testing

**(1) Major activities in test-driven development (TDD) and how they are organised:**

TDD develops the system in small increments, test first. For each increment of functionality the developer: (1) **writes a test** that specifies the new functionality (the test fails because the functionality does not exist yet); (2) **runs the test** to confirm it fails; (3) **writes or changes the code** to make the test pass; (4) **runs all the tests** to confirm the new and existing tests pass (no regressions); and (5) **refactors** the code to keep it clean, then reruns the tests. These activities are organised in a rapid write-test → fail → implement → pass → refactor cycle, repeated for each new requirement; the tests act as an executable specification and a safety net for change.

**(2) Partition testing of `nextDate`:**

The method (reconstructed from the paper):

```java
String nextDate(int day, int month, int year) {
    if (month < 1 || month > 12) return null;                       // C2
    int daysInMonth;
    if (month == 1 || month == 3 || month == 5 || month == 7 || month == 8
        || month == 10 || month == 12)                              // C4
        daysInMonth = 31;
    else if (month == 4 || month == 6 || month == 9 || month == 11) // C6
        daysInMonth = 30;
    else // month == 2
        if ((year % 4 == 0 && year % 100 != 0) || year % 400 == 0)  // C9
            daysInMonth = 29;
        else
            daysInMonth = 28;
    if (day < 1 || day > daysInMonth) return null;                  // C12
    if (day == 31 && month == 12)                                   // C13
        return "1" + "/" + "1" + "/" + (year + 1);
    if (day == daysInMonth)                                         // C14
        return "1" + "/" + (month + 1) + "/" + year;
    return (day + 1) + "/" + month + "/" + year;
}
```

The branch columns are the if-conditions on lines 2, 4, 6, 9, 12, 13 and 14. A complete partition set T (14 tests) is:

| day | month | year | Expected result | Branches covered |
|---|---|---|---|---|
| 1 | 13 | 2024 | `null` | C2: true |
| 32 | 1 | 2024 | `null` | C2: false, C4: true, C12: true |
| 31 | 12 | 2024 | `1/1/2025` | C2: false, C4: true, C12: false, C13: true |
| 31 | 1 | 2024 | `1/2/2024` | C2: false, C4: true, C12: false, C13: false, C14: true |
| 15 | 3 | 2024 | `16/3/2024` | C2: false, C4: true, C12: false, C13: false, C14: false |
| 31 | 4 | 2024 | `null` | C2: false, C4: false, C6: true, C12: true |
| 30 | 4 | 2024 | `1/5/2024` | C2: false, C4: false, C6: true, C12: false, C13: false, C14: true |
| 15 | 4 | 2024 | `16/4/2024` | C2: false, C4: false, C6: true, C12: false, C13: false, C14: false |
| 30 | 2 | 2024 | `null` | C2: false, C4: false, C6: false, C9: true, C12: true |
| 29 | 2 | 2024 | `1/3/2024` | C2: false, C4: false, C6: false, C9: true, C12: false, C13: false, C14: true |
| 15 | 2 | 2024 | `16/2/2024` | C2: false, C4: false, C6: false, C9: true, C12: false, C13: false, C14: false |
| 29 | 2 | 2023 | `null` | C2: false, C4: false, C6: false, C9: false, C12: true |
| 28 | 2 | 2023 | `1/3/2023` | C2: false, C4: false, C6: false, C9: false, C12: false, C13: false, C14: true |
| 15 | 2 | 2023 | `16/2/2023` | C2: false, C4: false, C6: false, C9: false, C12: false, C13: false, C14: false |

These 14 tests cover every distinct combination of (i) which if-statements are exercised and (ii) the value each exercised condition evaluates to: invalid month; each month class (31-day, 30-day, February) with invalid day, last day of month, and ordinary day; and February in both leap and non-leap years.

**(3) Alpha vs beta testing:**

1. **Most important difference:** alpha testing is carried out by the development team (and sometimes internal testers) at the developer's site before release, using controlled test environments; beta testing is carried out by real users/customers in their own operating environments on a release candidate, outside the developer's control.
2. **Why beta testing is indispensable:** it exercises the software under real usage patterns, platforms and conditions that the development team cannot fully reproduce, and it provides valuable feedback on usability, performance and compatibility before general release — giving final confidence in the product.

---

## Question 26 — Software Evolution

**(1) Change-management process (positions A)–F)):**

| Position | Activity |
|---|---|
| A) | (d) Register CR |
| B) | (e) Cost/impact analysis |
| C) | (a) Implementation analysis |
| D) | (h) Modify software |
| E) | (c) Test software |
| F) | (f) Assess CRs |

The overall process: a stakeholder submits a change request; the change control board (CCB) selects and assesses change requests (F); customer support checks each CR and closes invalid ones; valid CRs are registered (A); then development performs cost/impact analysis (B), implementation analysis (C), modifies the software (D) and tests it (E); if the tests pass the CR is closed, and if they fail the software is modified again.

**(2) Two advantages of distributed version control over centralized version control:**

1. **Backup and recovery:** every developer's clone is a complete copy of the repository, so if the central/master repository is lost or corrupted it can be restored from any clone — there is no single point of failure.
2. **Independent parallel development:** developers can commit and work on their own local repositories, even offline, and later merge changes with others; this supports many developers working on the same system simultaneously without a central bottleneck, which is essential for open-source development.

---

*End of answers.*
