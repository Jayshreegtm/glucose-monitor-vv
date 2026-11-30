# Software Requirements Specification (SRS)

| Field | Value |
|---|---|
| Document ID | GMS-SRS-001 |
| Product | Glucose Monitor Simulator (GMS) |
| Software version | 0.1.0 (in development) |
| Revision | Draft |
| Author | Jayshree Gautam |
| Status | Draft |

> **Simulation notice.** GMS is a portfolio project that simulates the display
> and alarm software of a continuous glucose monitor (CGM). It is not a medical
> device and must not be used for clinical decisions.

## 1. Purpose and scope

This document defines the software requirements for GMS. GMS receives glucose
readings from a simulated sensor, displays the current value, trend and history,
and alerts the user to low, high and missing glucose data.

**Out of scope:** insulin dosing, sharing data with caregivers, cloud storage,
sensor calibration and sensor hardware.

## 2. Intended use (simulated)

GMS displays glucose readings to an adult with diabetes who has been trained to
use a CGM, and alerts them when their glucose may need action. Treatment
decisions are not made from GMS alone.

## 3. Definitions

| Term | Meaning |
|---|---|
| Reading | One glucose value from the sensor, with a timestamp. Sent every 5 minutes. |
| mg/dL | Milligrams per decilitre. Glucose unit used mainly in the US. |
| mmol/L | Millimoles per litre. Glucose unit used in many other countries. |
| Shall | A mandatory requirement that must be verified. |

## 4. Requirements

**Hazard** lists the hazards (H-xx) from the risk management file that the
requirement helps control. Hazard IDs are provisional until the risk analysis
is written.
**Method:** T = Test, I = Inspection, A = Analysis.

| ID | Requirement | Hazard | Method |
|---|---|---|---|
| REQ-001 | The system shall display the current glucose value in mg/dL as a whole number. | – | T |
| REQ-002 | The system shall let the user select mg/dL or mmol/L as the display unit, and shall always display the unit label next to the value. | H-02 | T |
| REQ-003 | The system shall convert mg/dL to mmol/L by dividing by 18.0182, and shall display the result rounded to one decimal place. | H-02 | T |

## 5. Assumptions and design notes

- The sensor sends one reading every 5 minutes.
- Classification thresholds are realistic but are for simulation only.

## 6. Revision history

| Rev | Date | Description | Author |
|---|---|---|---|
| Draft | 2026-11-30 | Initial draft: purpose, scope and REQ-001 to REQ-003 | Your name |