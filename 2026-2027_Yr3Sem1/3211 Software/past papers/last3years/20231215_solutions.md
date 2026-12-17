# COMP3211 Software Engineering — Model Answers
**Examination:** 2023/2024 Semester 1, 15 December 2023 (2 hours)

> Note: The statements of Section A, Questions 1–20 (True/False), are not present in
> the provided scan of the paper ("Some pages may be intentionally omitted"); only the
> answer sheet for them is included. The answers below therefore cover Section B,
> Questions 21–26.

---

## Question 21 — Software Process (CMMI)

**(1) The three concepts:**

- **(a) Software process performance:** the actual results achieved by following a software process, described by process measures such as defect rates, cost, effort and cycle time in a specific project.
- **(b) Software process capability:** the expected results that can be achieved by applying a software process, i.e., the range of outcomes the process is capable of producing.
- **(c) Software process maturity:** the extent to which a software process is explicitly defined, managed, measured and controlled; it indicates how well the process is institutionalised and how effectively it can be improved over time.

**(2) Key characteristics of each stage:**

- **(a) Defined:** the process is documented and standardised; an organisation-wide standard process exists, and projects tailor it to their needs. Processes are consistently applied and understood across the organisation.
- **(b) Quantitatively Managed:** the process is measured and controlled using statistical and other quantitative techniques; quality and process performance are understood quantitatively and managed with metrics.
- **(c) Managed:** the process is planned, performed, monitored and controlled at the project level; resources are provided, responsibilities are assigned, and work products are managed and reviewed.

**(3) Order of increasing process maturity:** **Managed → Defined → Quantitatively Managed** (CMMI maturity levels 2 → 3 → 4).

**(4) Difference between staged and continuous representation:**

The **staged representation** organises process areas into maturity levels (1–5); an organisation improves by achieving all the goals of one level before moving to the next, giving a single maturity rating. The **continuous representation** organises process areas by category and assigns each selected process area a capability level (0–3) independently, so an organisation can focus on improving specific process areas that best support its business objectives.

---

## Question 22 — Requirements Engineering

**(1) Example of the unclear functional/non-functional distinction:**

Consider the requirement "the system must authenticate users before allowing access to their data". This can be classified as a **functional** requirement because it describes a specific system service (authentication), but it can equally be seen as a **non-functional** security requirement because it constrains who may use the system. In general, non-functional requirements often generate functional requirements (e.g., the usability requirement "must be easy to use" leads to the functional requirement "must provide a help facility"), so the boundary between the two types is not clear-cut.

**(2) Why high performance and high maintainability conflict:**

High performance usually requires code that is optimised, tightly coupled and specialised (e.g., hard-coded algorithms, minimal indirection, data structures chosen for speed), whereas high maintainability requires a modular, loosely coupled, well-documented design in which components can be changed independently and easily. These design goals pull in opposite directions: improving performance tends to make the system harder to maintain, and improving maintainability tends to add overhead that reduces performance.

**(3) Two verifiable requirements for a desktop word-processing application:**

- **Verifiable by inspection:** "The application shall provide a File menu containing the menu items New, Open, Save, Save As and Exit." This can be checked statically by inspecting the user-interface design or code.
- **Verifiable by testing:** "When the user presses Ctrl+S, the current document is saved to the disk and the save operation completes without any error." This can be checked dynamically by executing the system and observing the result.

---

## Question 23 — Architectural Design (MVC)

**(1) Placement of the descriptions (A)–(L) at positions 1–12:**

| Position | Label | Description |
|---|---|---|
| 1 | (H) | Maps user actions to model updates |
| 2 | (A) | Selects view |
| 3 | (C) | Renders model |
| 4 | (E) | Requests model updates |
| 5 | (B) | Sends user events to controller |
| 6 | (G) | Encapsulates application state |
| 7 | (D) | Notifies view of state change |
| 8 | (F) | View selection |
| 9 | (J) | User events |
| 10 | (K) | State change |
| 11 | (L) | Change notification |
| 12 | (I) | State query |

**(2) One advantage and one disadvantage of the MVC pattern:**

- **Advantage:** separation of concerns — the view (presentation), controller (interaction handling) and model (data and business logic) can be developed, changed and tested independently, and several views can present the same model data.
- **Disadvantage:** increased complexity — the pattern introduces many components and interactions, which is extra overhead for simple systems and can make the design more complicated to implement and maintain.

**(3) Is the `printTask` method in the model proper?** **No.**

Printing a task's basic information to the command-line console is presentation/output behaviour. The model should only encapsulate application data/state and business logic; output to the user belongs in the **view**. Placing `printTask` in the model mixes presentation concerns with the data model, breaking the separation of concerns that MVC is designed to achieve, and it makes the model harder to reuse and test.

---

## Question 24 — Class Diagram (Banking System)

The design is described textually below; a UML class diagram should show these classes, attributes, operations and associations.

**Classes:**

- **Customer** — attributes: `name`, `id` (unique), `mailingAddress`; association: owns 1..\* accounts.
- **Account** (abstract) — attributes: `accountId` (unique), `balance`; operations: `deposit(amount)`, `withdraw(amount)`, `checkBalance()`.
  - **SavingsAccount** — specialisation of Account.
  - **CurrencyAccount** — specialisation of Account.
- **DebitCard** — attribute: `cardNumber` (unique); provides access to all accounts owned by its customer.
- **Transaction** — attributes: `type`, `amount`, `date` (and any related details); each transaction is associated with the corresponding account.

**Associations:**

- **Customer 1 — 1..\* Account** (each customer owns at least one account). For shared accounts, the association is many-to-many: **Customer \* — \* Account** (an account is usually owned by one customer but may be shared by two).
- **Customer 1 — 1 DebitCard** (each customer exclusively owns one debit card).
- **DebitCard \* — \* Account** (the card provides access to all the customer's accounts).
- **Account 1 — \* Transaction** (all deposit/withdraw/balance-check operations are recorded as transactions associated with the account).

---

## Question 25 — Software Testing

**(1) Two advantages and two disadvantages of testing over inspection:**

- **Advantages:**
  1. Testing executes the system and can reveal errors in actual runtime behaviour (including integration, timing and environment-dependent faults) that inspection cannot detect.
  2. Tests can be automated and rerun cheaply and consistently, supporting regression testing as the system evolves.
- **Disadvantages:**
  1. Testing can only demonstrate the **presence** of errors, not their absence — it cannot prove that the software is correct.
  2. Testing requires an executable system, so it can only be carried out late in the development process, whereas inspection can be applied to specifications and designs much earlier.

**(2) Test inputs for `canFormTriangle`:**

```java
boolean canFormTriangle(double x, double y, double z) {
    boolean result = false;
    if (x > 0 && y > 0 && z > 0)
        if (x + y > z && x + z > y && y + z > x)
            result = true;
    return result;
}
```

- **100% statement coverage:** `(3, 4, 5)` — a valid triangle, so every statement (including `result = true;`) is executed.
- **100% branch coverage:** three inputs are needed so that each condition evaluates to both true and false:
  - `(3, 4, 5)` → true (valid triangle; both if-conditions true),
  - `(1, 1, 3)` → false (all sides positive, but 1 + 1 > 3 fails; second condition false),
  - `(0, 4, 5)` (or any input with a non-positive side, e.g., `(-1, 4, 5)`) → false (first condition false).

**(3)**

- **(i) Essential difference:** black-box testing derives test cases from the system's specification/requirements without any knowledge of its internal structure; white-box testing derives test cases from the internal structure of the code (statements, branches, paths).
- **(ii) Can the development team black-box test the system?** Yes. Black-box testing does not require a separate testing organisation — the development team can treat the system as a black box and test it against the specification; independent testers are often preferred for objectivity, but the development team is capable of doing it.
- **(iii) Can code coverage be used during black-box testing?** No. Code coverage measures which internal statements/branches are executed, which requires knowledge of the code's internal structure — it is inherently a white-box technique and cannot be used in pure black-box testing.

---

## Question 26 — Software Reuse

**(1) Components vs services:**

- **(i) Specification of interfaces:** a component has an explicit, often language-specific interface (e.g., provided/required interfaces with precise operation signatures in Java or C#); a service has a standardised, language-independent interface (e.g., WSDL/XML) that describes operations and message formats, allowing it to be used by any platform.
- **(ii) Communication:** components communicate through direct method calls, usually in-process (and possibly through middleware when distributed); services communicate by exchanging messages over standardised protocols (e.g., SOAP over HTTP), which supports loose coupling and remote, cross-platform communication.
- **(iii) Support for developing multiple systems:** components are designed for reuse and can be embedded in different systems, but they are normally deployed as part of a single system's execution; services are standalone entities that can be composed into many different systems and evolved independently, supporting reuse across organisational boundaries.

**(2) Two services that component containers usually implement:**

- **Security management** (authentication and authorisation): components need to be protected from unauthorised access, and implementing security separately in every component would be duplicated and inconsistent.
- **Transaction management:** components often need atomic, consistent updates; the container provides transaction support so components do not have to implement complex transaction handling themselves.

(Other acceptable examples: resource/persistence management, naming services, lifecycle management.) These services are necessary because they provide the common, generic facilities every component needs, so components can focus on their own functionality while running in a managed, consistent execution environment.

**(3) Figure 2 — activities at locations A)–D):**

| Location | Activity |
|---|---|
| A) | (b) Requirements specification |
| B) | (d) Software discovery |
| C) | (c) Software evaluation |
| D) | (a) Requirements refinement |

The cycle is: specify requirements → discover candidate software → evaluate it → refine the requirements in the light of what is available, then loop back to specification.

---

*End of answers.*
