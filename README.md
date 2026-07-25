# Face Mask Detection and Sanitisation System

Standalone portfolio reconstruction of my bachelor's project: **Face Mask
Detection and Sanitisation System**, completed in 2021 as part of B.Tech.
Instrumentation and Control Engineering.

The original project combined computer vision, embedded control, user feedback,
and cloud/mobile monitoring to support safer entry into controlled spaces during
COVID-era access screening.

> Note: this repository is reconstructed from the final project report. It is
> intended to document the architecture and provide clean representative code,
> not to claim that these files are the exact original source code submitted in
> 2021.

## What The System Does

The system models an automated entry checkpoint:

1. A camera checks whether a person is wearing a face mask.
2. A temperature sensor records body-temperature status.
3. An embedded controller manages sanitiser activation and access feedback.
4. Optional Firebase logging stores events for monitoring.
5. A mobile-facing workflow can display system status and access history.

## Core Features

- Face-mask decision pipeline
- Temperature threshold checking
- Access decision logic
- Sanitiser actuation interface
- Arduino-compatible controller sketch
- Optional serial communication between Python and Arduino
- Optional Firebase REST logging
- Unit-tested decision engine

## Repository Structure

```text
src/fdms/
  app.py                  # command-line demo pipeline
  config.py               # central configuration values
  decision_engine.py      # mask + temperature + occupancy logic
  mask_detector.py        # camera/model interface
  firebase_client.py      # optional Firebase event logging
  serial_gateway.py       # optional Arduino serial communication

arduino/fdms_controller/
  fdms_controller.ino     # representative Arduino Uno controller sketch

docs/
  architecture.md         # system architecture and data flow
  report_summary.md       # project report summary for portfolio readers

tests/
  test_decision_engine.py # unit tests for the access logic
```

## Quick Start

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the demo decision pipeline:

```bash
python3 -m fdms.app --mask yes --temperature 36.7
```

Run tests:

```bash
pytest
```

## Example Decision

```text
Mask detected: yes
Temperature: 36.7 C
Decision: access_granted
Action: activate_sanitiser
```

## Technology Stack

- Python
- OpenCV
- Arduino Uno
- LCD/user feedback interface
- Relay/actuator control
- Firebase-style cloud logging
- Android/mobile monitoring concept

## Portfolio Interpretation

This project demonstrates early engineering experience across:

- embedded systems
- computer vision
- instrumentation thinking
- safety workflow design
- sensor-to-actuator integration
- cloud/mobile system architecture

## Original Report

The original report can be linked from the portfolio site as a PDF artifact.
Before publishing, confirm that all teammates are comfortable with the report
being public because the cover page includes names and registration numbers.

