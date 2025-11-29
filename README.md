# Ezra Portal BDD Automation (Playwright + Behave)

This project contains automated UI tests for the Ezra Portal using **Python + Playwright + Behave**, structured using a scalable **Page Object Model (POM)**.

The suite includes BDD scenarios for:

- **Reports page**
- **Invoices page**
- **Home page**

The goal is to demonstrate clean architecture, POM design, and production-level coding decisions.

## 1. Setup & Installation

### Prerequisites
- Python **3.10+**
- Google Chrome or Chromium browser

### Install dependencies
```
pip install -r requirements.txt
playwright install
```

### Run tests
```
behave
```

The browser runs in **headed mode** (`headless=False`) and **slow motion mode** for easier visual debugging.

## 2. Project Structure (POM Architecture)

```
project/
│── config.py
│── pages.py
│── README.md
│── requirements.txt
│── features/
│     ├── environment.py
│     ├── dashboard_reports_invoices_home.feature
│     └── steps/
│           └── steps.py
```

### `config.py`
Stores base URL and login credentials for the test user.

### `pages.py`
Implements the **DashboardPage** class with all page actions:
- login()
- go_to_reports() / verify_reports()
- go_to_invoices() / verify_invoices()
- go_to_home() / verify_home()

### `environment.py`
Creates browser/page instances and shares them across scenarios.

### Feature file
Defines plain‑English BDD scenarios.

### Step definitions
Contain thin steps that delegate all logic to the Page Object.

## 3. Test Case Notes

### Reports
Validated by:
```
Each section displays the highest risk score.
```

### Invoices
Validated by:
```
My Invoices (0)
```

### Home
Validated by:
```
My Tasks
```

These pages cover authentication, navigation, dashboard content, and user-specific flows.

## 4. Assumptions & Decisions

### Authentication
Uses a single test user stored in `config.py`.  
Future improvement: move credentials to environment variables.

### Navigation
Tests open pages directly by URL for stability.

### Loading
SPA performs continuous requests; therefore explicit waits are used instead of `networkidle`.

## 5. Scalability & Future Improvements

- Add BasePage class  
- Add Allure reports  
- Add CI/CD (GitHub Actions)  
- Add screenshot/video capture  
- Expand test suite  

## 6. Summary

This project demonstrates:
- Scalable POM structure
- Stable BDD scenarios
- Proper architecture & design decisions
- Reusable login and navigation logic