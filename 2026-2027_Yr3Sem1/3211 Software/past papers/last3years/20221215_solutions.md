# COMP3211 Software Engineering — Model Answers
**Examination:** 2022/2023 Semester 1, 15 December 2022 (2 hours)

> Note: Section A (Questions 1–20) is not present in the provided scan of the paper
> ("Some pages may be intentionally omitted"). The answers below cover Section B,
> Questions 21–27.

---

## Question 21 — Software Process

**(1) Position:** I am **against** using an agile approach as the main approach for developing the smart traffic management system.

**(2) Three main reasons:**

1. **Large, multi-company project:** the system involves several companies working together over a period of years. Agile methods assume a small, co-located, self-organising team; large multi-organisation projects need clear contracts, defined interfaces and coordinated planning, which plan-driven processes handle better.
2. **Long development time:** with development spanning years, requirements must be analysed and documented up-front so that all parties can agree on scope and milestones. Agile relies on rapidly evolving, informal requirements, which is risky when the contract spans years.
3. **Safety- and reliability-critical system:** a smart traffic management system directly affects public safety. It requires rigorous requirements analysis, formal verification and regulatory approval, which are better supported by a plan-driven approach with thorough documentation and review.

---

## Question 22 — Requirements Engineering

**(1) The four common stages in requirements elicitation:**

1. **Requirements discovery** (elicitation) — gathering requirements from stakeholders.
2. **Requirements classification and organisation** — grouping and structuring the discovered requirements into coherent clusters.
3. **Requirements prioritisation and negotiation** — resolving conflicts between stakeholders and agreeing on requirement priorities.
4. **Requirements specification** — documenting the agreed requirements in a formal specification.

**(2) Purpose of each stage:**

- **Discovery:** to find out what the system must do by interacting with stakeholders (interviews, observation, workshops, etc.).
- **Classification and organisation:** to bring order to the raw requirements so that related requirements are grouped and the overall structure of the system becomes visible.
- **Prioritisation and negotiation:** to settle conflicting stakeholder needs and decide which requirements are essential, desirable or optional.
- **Specification:** to produce a clear, complete and unambiguous written description of the requirements that can be used as the basis for design and implementation.

**(3) One problem with each stage in Tom's process:**

- **Discovery:** Tom interviewed only randomly picked librarians and frequent users and asked preselected questions; he did not cover all relevant stakeholder groups (e.g., other staff, managers), and closed/preselected questions stop interviewees from raising issues that matter to them.
- **Classification and organisation:** Tom compiled "a long, flat list of requirements" without grouping or structuring them, so related requirements were not organised into a coherent model.
- **Prioritisation and negotiation:** no prioritisation or conflict resolution was carried out — the flat list was used directly for planning without deciding which requirements matter most.
- **Specification:** Tom waited until all interviews were finished before writing anything down, risking loss/forgetting of information; he also never produced a proper, unambiguous requirements specification document.

---

## Question 23 — Layered Architecture

**(1) Layers from top to bottom:**

1. **(b) User Interface** — the topmost layer, responsible for presenting information to users and handling user interaction.
2. **(c) Tool Services** — application-specific services that implement the user-facing tools, tutorials and exercises of HappyProgramming.
3. **(a) Utility Services** — generic, reusable services (e.g., logging, user-group management) that support the tool services above them.
4. **(d) Configuration Services** — the bottom layer, providing environment/platform-specific configuration used by all higher layers.

**Reason:** in a layered architecture each layer may only use the services of the layer directly beneath it. The user interface sits on top; tool services are the application-specific functionality offered to users; utility services are the common facilities on which the tools depend; and configuration services provide the lowest-level environment support.

**(2) Module-to-layer assignment:**

| Module | Layer |
|---|---|
| (e) Exercise Grading | Tool Services |
| (f) Logging | Utility Services |
| (g) Search | Tool Services |
| (h) User Group Management | Utility Services |
| (i) HappyProgramming App | User Interface |
| (j) Tool Management | Tool Services |

**(3) The Dependency Inversion (DI) principle:** instead of high-level modules depending directly on the concrete facilities of low-level modules, both high-level and low-level modules should depend on **abstractions** (interfaces or abstract classes). In other words, abstractions should not depend on details; details should depend on abstractions.

**Reason:** this inverts the dependency direction so that changing a low-level implementation no longer forces changes in high-level modules. It reduces coupling between layers, makes the system easier to extend and maintain, and improves testability (high-level modules can be tested against mocks/stubs of the abstraction).

---

## Question 24 — Class Diagram (Order Management System)

The design is described textually below; a UML class diagram should show these classes, attributes, operations and associations.

**Classes:**

- **Product** — attributes: `name`, `price`, `quantityInStock`; operations: `updatePrice()`, `updateQuantity()`, `getName()`, `getPrice()`, `getQuantityInStock()`.
- **Customer** (abstract) — attributes: `phoneNumber`, `address`; operation: `placeOrder()`. Two specialisations:
  - **Person** — attributes: `firstName`, `lastName`.
  - **Company** — attribute: `registrationNumber`.
- **Order** — attributes: `date`, `customer`; operations: `addOrderItem(product, quantity)`, `getCustomer()`, `getDate()`.
- **OrderItem** — attributes: `product`, `quantity`, `price` (the product price at creation time).

**Associations:**

- **Customer 1 — 0..\* Order** (a customer can place many orders; every order belongs to one customer).
- **Order 1 — 1..\* OrderItem** (composition: an order item belongs to exactly one order and is created automatically when added — "order items may not be removed from an order" supports strong whole-part ownership).
- **OrderItem \* — 1 Product** (each order item refers to one product).
- **Person / Company** inherit from **Customer** (generalisation).

---

## Question 25 — Sequence Diagram (Flight Booking)

**Actors/objects:** `Customer`, `:BookingSystem`, `:FlightDatabase`, `:CustomerDatabase`, `:ReservationSystem`.

**Message sequence:**

1. Customer → BookingSystem: `searchFlights(criteria)`
2. BookingSystem → FlightDatabase: `queryFlights(criteria)`
3. FlightDatabase → BookingSystem: `matchingFlights`
4. BookingSystem → Customer: `displayFlightList`
5. Customer → BookingSystem: `selectBundle(bundle)` / `viewDetails`
6. BookingSystem → Customer: `bundleDetails`
7. Customer → BookingSystem: `proceedWithBooking(bundle)`
8. BookingSystem → Customer: `promptForLogin`
9. Customer → BookingSystem: `credentials`
10. BookingSystem → CustomerDatabase: `validateCredentials(credentials)`
11. CustomerDatabase → BookingSystem: `valid`
12. BookingSystem → Customer: `loginSuccessful`
13. Customer → BookingSystem: `passengerInformation`, `seatSelection`
14. Customer → BookingSystem: `confirmBooking`, `payment`
15. BookingSystem → CustomerDatabase: `storePassengerInformation`
16. BookingSystem → ReservationSystem: `makeBooking`
17. BookingSystem → Customer: `confirmationMessage`

---

## Question 26 — Software Testing (removeLDLetters)

The method (reconstructed from the paper):

```java
public static String removeLDLetters(String str) {
    int i = 0;
    while (i < str.length()) {                    // line 3
        char curCh = str.charAt(i);
        boolean isLD = false;
        for (int j = i + 1; j < str.length(); j++) {  // line 6
            char ch = str.charAt(j);
            if (curCh == ch) {                    // line 8
                isLD = true;
                break;
            }
        }
        if (isLD) {                               // line 13
            i++;
        } else {
            break;
        }
    }
    return str.substring(i);
}
```

**Branch-coverage classes and a minimal partition set T** (one test per row; `--` = condition not evaluated; `T,F` = the condition evaluates to both values during the run):

| Input | Expected return | c3 (line 3) | c6 (line 6) | c8 (line 8) | c13 (line 13) |
|---|---|---|---|---|---|
| `""` | `""` | F | -- | -- | -- |
| `"a"` | `"a"` | T | F | -- | F |
| `"ab"` | `"ab"` | T | T,F | F | F |
| `"aa"` | `"a"` | T | T,F | T | T,F |
| `"aab"` | `"ab"` | T | T,F | F,T | T,F |

These five tests cover every distinct combination of exercised branches and branch outcomes that any input string can produce:

1. empty string: the while condition is never true;
2. single character: the inner loop is never entered;
3. first character never recurs: a match is never found, and the method returns immediately;
4. a leading duplicate is removed and the final character is reached (`c8` only ever true, `c13` true then false);
5. a leading duplicate is removed and a later non-match is encountered (`c8` true and false, `c13` true then false).

---

## Question 27 — Version Control

**(1) Two advantages of distributed version control over centralized version control:**

1. **Backup of the repository:** every developer's local clone is a complete copy of the repository. If the central/master repository is lost or corrupted, any clone can be used to restore it, so there is no single point of failure.
2. **Support for several projects that share components:** distributed systems let repositories be cloned, forked and merged across projects, so shared components can be developed and integrated by default without a central coordinator controlling every change.

**(2) How distributed version control supports open-source development without central coordination:**

In a distributed version control system, every developer works on their own full clone of the repository and can commit changes locally without contacting a central server. Developers therefore work simultaneously and independently on the same system: each one edits, commits and tests on their local copy, and there is no bottleneck or single point of control. When work is ready to be shared, developers "push" their changes or submit "pull requests", and other developers "pull" and merge those changes into their own repositories. Merging is supported by the system, and conflicts are resolved locally by the people involved rather than by a central authority. Because no central coordination is required, contributors can join at any time, work offline, experiment on branches, and integrate their work when it is complete — which is exactly how large open-source projects with many independent contributors operate.

---

*End of answers.*
