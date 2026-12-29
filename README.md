# Tosca Automation Testing Portfolio

## 👋 About This Portfolio

This repository showcases my approach to **software quality engineering and Tosca automation testing** using sample and fictional application scenarios.

The examples demonstrate test design, automation structure, reusable components, test data management and end-to-end testing practices.

> **Note:** All examples in this repository are created using sample/demo data and do not contain confidential client or company information.

---

## 🛠️ Skills Demonstrated

- Tricentis Tosca Automation
- Test Case Design
- Test Scenario Design
- Functional Testing
- Smoke Testing
- Regression Testing
- Integration Testing
- End-to-End Testing
- Test Data Management
- Defect Management
- Jira
- Agile / Scrum

---

## 🔄 Sample E2E Flow

The portfolio uses a fictional SAP Fiori-style business application to demonstrate an end-to-end testing approach.

```text
Login
  ↓
Create Business Transaction
  ↓
Validate Transaction Details
  ↓
Submit Transaction
  ↓
Verify Status
  ↓
Validate Downstream Result
  ↓
End-to-End Test Completion

---

## 📚 Portfolio Sections

| Area | Description |
|---|---|
| [E2E Test Scenarios](./test-scenarios/sample-e2e-scenarios.md) | Sample end-to-end testing scenarios |
| [Test Cases](./test-cases/sample-test-cases.md) | Functional, negative and regression test cases |
| [Test Data Management](./test-data/sample-test-data.md) | Test data design and management approach |
| [Tosca Automation Approach](./documentation/tosca-automation-approach.md) | Tosca modules, TestCases, Test Step Blocks and execution approach |
| [Defect Management](./defect-management/sample-defect-report.md) | Sample Jira-style defect reporting |
| [SAP Fiori Testing](./sap-fiori-testing/sample-fiori-test-approach.md) | SAP Fiori functional, E2E and automation testing |

---

## 🔧 Tools & Technologies

**Automation:** Tricentis Tosca  
**Testing:** Manual Testing, Functional, Regression, Smoke, Integration & E2E  
**Application:** SAP Fiori  
**Defect Tracking:** Jira  
**Methodology:** Agile / Scrum  
**Version Control:** Git / GitHub

---

## 🎓 Certifications

- ISTQB Foundation Level
- Tricentis Tosca AS1
- Tricentis Tosca AS2

---

## 📫 Connect With Me

- GitHub: [shanmugam-tosca](https://github.com/shanmugam-tosca)
- LinkedIn: **Add your LinkedIn profile here**

---

⭐ **Thank you for visiting my QA Automation portfolio!**


## Robot Framework practice

[Order total test suite](./robot-automation/order_totals.robot) demonstrates reusable keywords and assertions using synthetic order data.

With Python and Robot Framework installed, run from the repository root.

```bash
python -m pip install robotframework
robot --outputdir results robot-automation/order_totals.robot
```

The results directory contains the execution log and report.


## Python unit testing practice

[Order calculation tests](./python-examples/test_order_totals.py) demonstrate assertions, boundary cases and invalid input using Python's unittest module.

Run from the repository root with `python -m unittest discover -s python-examples`.
