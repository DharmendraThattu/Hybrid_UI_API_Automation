Hybrid UI + API Automation Framework

Python | Selenium | Requests | PyTest | Page Object Model

📌 Project Overview

This project is a Hybrid End-to-End Automation Framework that combines UI automation and API automation to validate complete user workflows more reliably and efficiently.

The framework follows a real-world QA strategy:

UI automation is used for user journey validation

API automation is used for backend data verification

This approach reduces flaky UI assertions and improves test stability — a practice commonly followed by SDET and Automation Engineers in product-based companies.

🎯 Project Objectives

Automate end-to-end user workflows using Selenium

Validate backend data using REST APIs

Demonstrate Hybrid UI + API testing strategy

Build a maintainable automation framework using PyTest

Generate professional HTML execution reports

🧰 Tech Stack

Language: Python

UI Automation: Selenium WebDriver

API Automation: Requests

Test Framework: PyTest

Design Pattern: Page Object Model (POM)

Reporting: pytest-html

Browser: Google Chrome


Hybrid_UI_API_Automation/
│
├── ui_pages/                 # Page Object Model classes
│   ├── login_page.py
│   ├── product_page.py
│   └── cart_page.py
│
├── api/                      # API layer
│   └── users_api.py
│
├── utils/                    # Utilities
│   ├── browser_setup.py
│   └── api_client.py
│
├── tests/                    # Hybrid test cases
│   └── test_end_to_end_flow.py
│
├── reports/                  # HTML reports
├── conftest.py               # PyTest fixtures
├── requirements.txt
└── README.md



2️⃣ Create & Activate Virtual Environment (Recommended)
python -m venv venv


Windows

venv\Scripts\activate


Mac / Linux

source venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt

▶️ Execute Tests
Run all tests
python -m pytest -v

Run tests with HTML Report
python -m pytest -v --html=reports/hybrid_report.html --self-contained-html


Open reports/hybrid_report.html in a browser to view the execution report.


👤 Author

Dharmendra
QA / Automation Test Engineer


⭐ Why This Project Matters

This project demonstrates advanced automation thinking by combining UI and API testing into a single framework — a highly valued skill for QA Automation Engineer, SDET, and Automation Tester roles.