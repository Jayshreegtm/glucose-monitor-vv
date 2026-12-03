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

### 5.1 REQ-001: Display value as a whole number in mg/dL

| TC-001 | REQ-001 | – | Verify a typical value received as a decimal number is shown as a whole number | 1. Set `glucose` to the input value. 2. Run the program. 3. Read the output. | 110.0 | `Glucose: 110 mg/dL` (no ".0") | | |

| TC-002 | REQ-001 | – | Verify a value received as a whole number is shown unchanged | 1. Set `glucose` to the input value. 2. Run the program. 3. Read the output. | 110 | `Glucose: 110 mg/dL` | | |

| TC-003 | REQ-001 | – | Verify the lowest measurable value (sensor lower limit) is shown as a whole number | 1. Set `glucose` to the input value. 2. Run the program. 3. Read the output. | 40.0 | `Glucose: 40 mg/dL` | | |

| TC-004 | REQ-001 | – | Verify the highest measurable value (sensor upper limit) is shown as a whole number | 1. Set `glucose` to the input value. 2. Run the program. 3. Read the output. | 400.0 | `Glucose: 400 mg/dL` | | |


### 5.2 REQ-002: The system shall let the user select mg/dL or mmol/L as the display unit, and shall always display the unit label next to the value.
| TC-005 | REQ-002 | – | Verify the value is shown with the mg/dL label when mg/dL is selected  | 1. Set the glucose value to `100` 2. Set the unit  to `mg/dL` 3. Run the program. 3. read the output. | 100, mg/dL | `100 mg/dL`| | |
| TC-006 | REQ-002 | – | Verify the value is shown with the mmol/L label when mmol/L is selected  | 1. Set the glucose value to `100` 2. Set the unit  to `mmol/L` 3. Run the program. 3. read the output. | 100, mmol/L | `5.5 mmol/L`| | |
| TC-007 | REQ-002 | – | Verify the value is updated when units are switched  | 1. Set the glucose value to `100` 2. Set the display unit  to `mg/dL` 3. Run the program. 3. read the output. 4. '100mg/dL is displayed'. 5. The display unit is now set to mmol/L. 6. Verify the value is updated to `5.5 mmol/L` 7. Now set the unit back to mg/dL`. 8. Verify the value is updated to `100mg/dL`.| 100 | `100 mg/dL`| | |
| TC-008| REQ-002 | – | Verify the unit label is displayed next to the value  | 1. Set the glucose value to `100` 2. Set the unit  to `mmol/L`(user's choice of unit) 3. Run the program. 4. Read the output. 5. Check that the unit label appears directly after the number, on the same line | 100 | `5.5 mmol/L`| | |
| TC-009 | REQ-002 | H-02 | Verify the mmol/L label is shown with the lowest measurable value | 1. Set the glucose value to `40`. 2. Set the unit to `mmol/L`. 3. Run the program. 4. Read the output. | 40, mmol/L | `2.2 mmol/L` | | |
| TC-010 | REQ-002 | H-02 | Verify the mmol/L label is shown with the highest measurable value | 1. Set the glucose value to `400`. 2. Set the unit to `mmol/L`. 3. Run the program. 4. Read the output. | 400, mmol/L | `22.2 mmol/L` | | |

### 5.2 REQ-003:| REQ-003 | The system shall convert mg/dL to mmol/L by dividing by 18.0182, and shall display the result rounded to one decimal place. 
| TC-0011 | REQ-003 | – | Verify 100 mg/dL is converted to mmol/L using the factor 18.0182. It should either round up or round down by checking second decimal digit. |1. Set the glucose value to `100` 2. Set the unit  to `mmol/L` 3. Run the program. 3. read the output. | 100, mmol/L | `5.5 mmol/L`| | |
| TC-0012 | REQ-003 | – | Verify the value converted to mmol/L should display the result rounded to one decimal place  |1. Set the glucose value to `70` 2. Set the unit  to `mmol/L` 3. Run the program. 3. read the output. | 70, mmol/L | `3.9 mmol/L`| | |
| TC-013 | REQ-003 | H-02 | Verify the converted value always shows one decimal place, even when it is .0 | 1. Set the glucose value to `180`. 2. Set the unit to `mmol/L`. 3. Run the program. 4. Read the output. | 180, mmol/L | `10.0 mmol/L` | | |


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
| Draft | 2026-12-01 | Initial draft with REQ-002 test cases TC-005 to TC-0010 | Jayshree |
| Draft | 2026-12-03 | Initial draft with REQ-003 test cases TC-011 to TC-013| Jayshree |