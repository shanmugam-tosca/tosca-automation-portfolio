# Tosca Automation Testing Portfolio

A collection of sample quality engineering documents and automation exercises using a fictional SAP Fiori-style business application. All examples use synthetic data and exclude confidential employer and client materials.

## Testing documents

| Document | Contents |
| --- | --- |
| [End-to-end scenarios](./test-scenarios/sample-e2e-scenarios.md) | Transaction submission, validation and search |
| [Test cases](./test-cases/sample-test-cases.md) | Functional and negative test cases |
| [Test data](./test-data/sample-test-data.md) | Sample data and parameterization |
| [Tosca automation approach](./documentation/tosca-automation-approach.md) | Modules, test design and execution approach |
| [Defect report](./defect-management/sample-defect-report.md) | Example defect reporting and lifecycle |
| [SAP Fiori testing](./sap-fiori-testing/sample-fiori-test-approach.md) | Functional and end-to-end testing approach |

## Automation practice

- [Robot Framework order tests](./robot-automation/order_totals.robot) demonstrate reusable keywords and assertions.
- [Python unit tests](./python-examples/test_order_totals.py) cover normal, empty and invalid order inputs.

### Run the examples

From the repository root, with Python installed:

```bash
python -m pip install robotframework
robot --outputdir results robot-automation/order_totals.robot
python -m unittest discover -s python-examples
```

Robot Framework writes its report and log to `results`.

## Connect

[GitHub profile](https://github.com/shanmugam-tosca) · [Portfolio website](https://shanmugam-tosca.github.io/) · [LinkedIn](https://www.linkedin.com/in/shanmugam-r-69900316b)
