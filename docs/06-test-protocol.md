# Manual Test Protocol

| Field | Value |
|---|---|
| Document ID | GMS-MTP-001 |
| Product | Glucose Monitor Simulator (GMS) |
| Related SRS | GMS-SRS-001 |
| Revision | Draft |
| Author | Jayshree |
| Status | Draft |

## 1. Purpose

This protocol defines the manual test cases used to verify the GMS software
requirements that need a person to observe the display.

## 2. Scope

Covers display-related requirements. This revision covers REQ-001.
Logic requirements are verified by automated tests in the `tests/` folder.

## 3. Test environment

| Item | Value |
|---|---|
| Operating system | Windows 11 |
| Python version | Recorded at execution (`python --version`) |
| Software under test | `day1_display.py` |
| Software version | Recorded at execution (Git commit ID) |

## 4. Prerequisites

- Python is installed and VS Code can run `.py` files with the Run button.
- The tester has read GMS-SRS-001, REQ-001.

## 5. Test cases

| TC ID | Requirement | Hazard | Objective | Steps | Input | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|---|---|---|

| TC-001 | REQ-001 | – | Verify a typical value received as a decimal number is shown as a whole number | 1. Set `glucose` to the input value. 2. Run the program. 3. Read the output. | 110.0 | `Glucose: 110 mg/dL` (no ".0") | | |

| TC-002 | REQ-001 | – | Verify a value received as a whole number is shown unchanged | 1. Set `glucose` to the input value. 2. Run the program. 3. Read the output. | 110 | `Glucose: 110 mg/dL` | | |

| TC-003 | REQ-001 | – | Verify the lowest measurable value (sensor lower limit) is shown as a whole number | 1. Set `glucose` to the input value. 2. Run the program. 3. Read the output. | 40.0 | `Glucose: 40 mg/dL` | | |

| TC-004 | REQ-001 | – | Verify the highest measurable value (sensor upper limit) is shown as a whole number | 1. Set `glucose` to the input value. 2. Run the program. 3. Read the output. | 400.0 | `Glucose: 400 mg/dL` | | |

### Open issues found during test design

| ID | Description | Action |
|---|---|---|
| OI-001 | REQ-001 does not say what to display if a reading has a real fraction (e.g. 99.6). It could be shown as 99 or 100. | Clarify in the SRS. Proposed: sensor readings must be whole numbers, and fractional readings are rejected as invalid data (to be added as a requirement for data validation). |

## 6. Execution record

| Executed by | Date | Software version | Overall result |
|---|---|---|---|
| | | | |

## 7. Deviations and anomalies

| ID | TC ID | Description | Severity |
|---|---|---|---|
| | | | |

## 8. Approval

| Role | Name | Signature | Date |
|---|---|---|---|
| Author | Jayshree | | |
| Reviewer | | | |

## 9. Revision history

| Rev | Date | Description | Author |
|---|---|---|---|
| Draft | 2026-11-30 | Initial draft with REQ-001 test cases TC-001 to TC-004 | Jayshree |