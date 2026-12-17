# COMP3211 Past Papers (2022–2025) UML Diagrams — Mermaid Code Snippets

以下为 2022–2025 年期末真题中所有 Class Diagram 与 Sequence Diagram 的 Mermaid 源码，对应已生成的 PNG 图片均位于当前目录（`past papers/不用的答案/`）。

---

## 1. 2022/23 Sem 1 — Q24 Class Diagram (Order Management System)
图片：[2022_Q24_ClassDiagram.png](./2022_Q24_ClassDiagram.png)

```mermaid
classDiagram
    direction TB

    class Customer {
        <<abstract>>
        +phoneNumber: String
        +address: String
        +placeOrder() Order
    }

    class Person {
        +firstName: String
        +lastName: String
    }

    class Company {
        +registrationNumber: String
    }

    class Order {
        +date: Date
        +addOrderItem(product: Product, quantity: int) OrderItem
        +getTotal() double
    }

    class OrderItem {
        +quantity: int
        +priceAtCreation: double
        +OrderItem(order: Order, product: Product, quantity: int)
        +getSubtotal() double
    }

    class Product {
        +name: String
        +price: double
        +quantityInStock: int
        +updatePrice(price: double)
        +updateQuantity(quantity: int)
    }

    Customer <|-- Person
    Customer <|-- Company
    Customer "1" -- "0..*" Order : places
    Order "1" *-- "1..*" OrderItem : contains
    OrderItem "*" -- "1" Product : refers to

    style Customer fill:#fdf2fa,stroke:#e066d0,stroke-width:2px
    style Person fill:#fff5eb,stroke:#f59e42,stroke-width:2px
    style Company fill:#edf9ff,stroke:#38bdf8,stroke-width:2px
    style Order fill:#ebfbf7,stroke:#20c997,stroke-width:2px
    style OrderItem fill:#eefaf0,stroke:#34c759,stroke-width:2px
    style Product fill:#f3f0ff,stroke:#9775fa,stroke-width:2px
```

---

## 2. 2022/23 Sem 1 — Q25 Sequence Diagram (Flight Booking System)
图片：[2022_Q25_SequenceDiagram.png](./2022_Q25_SequenceDiagram.png)

```mermaid
sequenceDiagram
    actor Customer
    participant BS as :BookingSystem
    participant FDB as :FlightDatabase
    participant CDB as :CustomerDatabase
    participant RS as :ReservationSystem

    Customer->>+BS: searchFlights(criteria)
    BS->>+FDB: queryFlights(criteria)
    FDB-->>-BS: matchingFlights
    BS-->>-Customer: displayFlights(matchingFlights)

    Customer->>+BS: selectBundle(bundleID)
    BS-->>-Customer: bundleDetails

    opt customer is happy with the bundle
        Customer->>+BS: proceedWithBooking(bundleID)

        opt customer not logged in
            BS-->>Customer: promptForLogin()
            Customer->>BS: enterCredentials(username, password)
            BS->>+CDB: validateCredentials(username, password)
            CDB-->>-BS: validationResult
        end

        alt credentials valid
            BS-->>Customer: loginSuccessful()
            Customer->>BS: enterPassengerInfo(passengerInfo)
            Customer->>BS: selectSeats(seats)
            Customer->>BS: confirmBookingAndPay(paymentInfo)
            BS->>BS: processPayment(paymentInfo)
            BS->>+CDB: storePassengerInfo(passengerInfo)
            CDB-->>-BS: saved
            BS->>+RS: makeBooking(bundleID, passengerInfo, seats)
            RS-->>-BS: bookingConfirmation
            BS-->>Customer: confirmationMessage(bookingConfirmation)
        else credentials invalid
            BS-->>Customer: loginFailed("Invalid credentials")
        end
        deactivate BS
    end
```

---

## 3. 2023/24 Sem 1 — Q24 Class Diagram (Banking System)
图片：[2023_Q24_ClassDiagram.png](./2023_Q24_ClassDiagram.png)

```mermaid
classDiagram
    direction TB

    class Customer {
        +name: String
        +customerID: String
        +mailingAddress: String
        +getAccounts() List~Account~
    }

    class DebitCard {
        +cardNumber: String
        +access(account: Account)
    }

    class Account {
        <<abstract>>
        +accountID: String
        +balance: double
        +deposit(amount: double)
        +withdraw(amount: double)
        +checkBalance() double
    }

    class SavingsAccount {
        +interestRate: double
        +addInterest()
    }

    class CurrencyAccount {
        +currency: String
        +exchangeRate: double
        +convert()
    }

    class Transaction {
        +transactionID: String
        +type: String
        +amount: double
        +date: String
        +getDetails() String
    }

    Customer "1..2" -- "1..*" Account : owns
    Customer "1" -- "1" DebitCard : owns
    DebitCard "1..2" -- "1..*" Account : accesses
    Account "1" -- "0..*" Transaction : records
    Account <|-- SavingsAccount
    Account <|-- CurrencyAccount

    style Customer fill:#fdf2fa,stroke:#e066d0,stroke-width:2px
    style DebitCard fill:#eefaf0,stroke:#34c759,stroke-width:2px
    style Account fill:#ebfbf7,stroke:#20c997,stroke-width:2px
    style SavingsAccount fill:#fff5eb,stroke:#f59e42,stroke-width:2px
    style CurrencyAccount fill:#edf9ff,stroke:#38bdf8,stroke-width:2px
    style Transaction fill:#f3f0ff,stroke:#9775fa,stroke-width:2px
```

---

## 4. 2024/25 Sem 1 — Q24 Class Diagram (Hospital Management System)
图片：[2024_Q24_ClassDiagram.png](./2024_Q24_ClassDiagram.png)

```mermaid
classDiagram
    direction TB

    class Hospital {
        +name: String
        +address: String
        +phoneNumber: String
        +addDepartment(dept: Department)
    }

    class Department {
        +name: String
        +addStaff(staff: StaffMember)
    }

    class Person {
        <<abstract>>
        +name: String
        +birthDate: Date
        +gender: String
        +homeAddress: String
        +phoneNumber: String
    }

    class Patient {
        +patientID: String
        +allergies: String[*]
        +getAllergies() String[*]
    }

    class StaffMember {
        <<abstract>>
        +certifications: String[*]
        +languages: String[*]
        +getCertifications() String[*]
    }

    class Doctor {
        +writePrescription(p: Patient, sickness: String) Prescription
    }

    class Nurse {
    }

    class TechnicalStaff {
    }

    class AdministrativeStaff {
    }

    class Prescription {
        +prescriptionID: String
        +sickness: String
        +getMedication() Medication[*]
    }

    class Medication {
        +name: String
    }

    Hospital "1" *-- "1..*" Department : has
    Department "1" o-- "1..*" StaffMember : employs
    Person <|-- Patient
    Person <|-- StaffMember
    StaffMember <|-- Doctor
    StaffMember <|-- Nurse
    StaffMember <|-- TechnicalStaff
    StaffMember <|-- AdministrativeStaff
    Doctor "1" -- "0..*" Prescription : writes
    Prescription "0..*" -- "1" Patient : is for
    Prescription "0..*" -- "1..*" Medication : prescribes

    style Hospital fill:#fdf2fa,stroke:#e066d0,stroke-width:2px
    style Department fill:#fff5eb,stroke:#f59e42,stroke-width:2px
    style Person fill:#ebfbf7,stroke:#20c997,stroke-width:2px
    style Patient fill:#f3f0ff,stroke:#9775fa,stroke-width:2px
    style StaffMember fill:#edf9ff,stroke:#38bdf8,stroke-width:2px
    style Doctor fill:#eefaf0,stroke:#34c759,stroke-width:2px
    style Nurse fill:#eefaf0,stroke:#34c759,stroke-width:2px
    style TechnicalStaff fill:#eefaf0,stroke:#34c759,stroke-width:2px
    style AdministrativeStaff fill:#eefaf0,stroke:#34c759,stroke-width:2px
    style Prescription fill:#fff5eb,stroke:#f59e42,stroke-width:2px
    style Medication fill:#fdf2fa,stroke:#e066d0,stroke-width:2px
```

---

## 5. 2025/26 Sem 1 — Q24 Class Diagram (Library Management System)
图片：[2025_Q24_ClassDiagram.png](./2025_Q24_ClassDiagram.png)

```mermaid
classDiagram
    direction TB

    class Category {
        +name: String
        +addItem(item: LibraryItem)
        +searchItems(keyword: String) LibraryItem[*]
    }

    class LibraryItem {
        <<abstract>>
        +itemID: String
        +title: String
        +isAvailable: boolean
        +checkOut()
        +checkIn()
    }

    class Book {
        +isbn: String
        +authors: String[*]
    }

    class DVD {
        +director: String
        +runtimeInSeconds: int
    }

    class LibraryUser {
        +userID: String
        +name: String
        +borrowItem(item: LibraryItem)
        +returnItem(item: LibraryItem)
    }

    class Loan {
        +loanID: String
        +dueDate: Date
        +fine: double
        +calculateFine() double
    }

    Category "1" -- "0..*" LibraryItem : organizes
    LibraryItem <|-- Book
    LibraryItem <|-- DVD
    LibraryUser "1" -- "0..*" Loan : borrows
    Loan "0..*" -- "1" LibraryItem : records

    style Category fill:#fdf2fa,stroke:#e066d0,stroke-width:2px
    style LibraryItem fill:#ebfbf7,stroke:#20c997,stroke-width:2px
    style Book fill:#fff5eb,stroke:#f59e42,stroke-width:2px
    style DVD fill:#edf9ff,stroke:#38bdf8,stroke-width:2px
    style LibraryUser fill:#eefaf0,stroke:#34c759,stroke-width:2px
    style Loan fill:#f3f0ff,stroke:#9775fa,stroke-width:2px
```

---

## 6. 2025/26 Sem 1 — Q25 Sequence Diagram (Library Checkout)
图片：[2025_Q25_SequenceDiagram.png](./2025_Q25_SequenceDiagram.png)

```mermaid
sequenceDiagram
    actor LibraryUser
    actor Librarian
    participant LMS as :LMS
    participant UDB as :UserDatabase
    participant BDB as :BookDatabase
    participant LDB as :LoanDatabase

    LibraryUser->>Librarian: presentIDAndBooks(userID, books)
    Librarian->>+LMS: enterUserID(userID)
    LMS->>+UDB: getUserInfo(userID)
    UDB-->>-LMS: userInfo, loanQuota
    LMS->>LMS: checkEligibility(userInfo, loanQuota)

    alt user found and loanQuota > 0
        LMS->>+LDB: createLoan(userID, dueDate)
        LDB-->>-LMS: loanID

        loop for each requested book
            LMS->>+BDB: checkAvailability(bookID)
            BDB-->>-LMS: isAvailable
            alt book is available
                LMS->>+LDB: addItem(loanID, bookID)
                LDB-->>-LMS: ok
                LMS->>+BDB: setStatus(bookID, "unavailable")
                BDB-->>-LMS: updated
            else book not available
                LMS-->>Librarian: notifyUnavailable(bookID)
            end
        end

        LMS->>+LDB: saveLoan(loanID)
        LDB-->>-LMS: saved
        LMS-->>Librarian: checkoutConfirmed(loanID, dueDate)
        Librarian-->>LibraryUser: books, loanID, dueDate
    else user not found or loanQuota <= 0
        LMS-->>Librarian: checkoutRejected("Not eligible")
        Librarian-->>LibraryUser: informIneligible()
    end
    deactivate LMS
```
