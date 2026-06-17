Python Playwright Automation Framework
Overview

This project automates the Zen Class application using Playwright, Python, and Pytest.

Features
Login Validation
Successful Login
Unsuccessful Login
Logout Functionality
Page Object Model (POM)
Screenshot Capture
HTML Reports
Project Structure
PythonPlaywright/
│
├── pages/
├── tests_location/
├── screenshots/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
Installation
pip install -r requirements.txt
playwright install
Run Tests

Run all tests:

pytest

Generate HTML report:

pytest --html=reports/report.html --self-contained-html
