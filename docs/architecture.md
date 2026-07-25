# System Architecture

The Face Mask Detection and Sanitisation System is organized as a checkpoint
workflow.

```text
Camera
  -> face/mask detection
  -> mask_detected

Temperature sensor
  -> temperature_celsius

Decision engine
  -> access_granted / access_denied
  -> sanitiser command
  -> event log

Arduino controller
  -> LCD message
  -> LEDs and buzzer
  -> sanitiser relay

Firebase / mobile interface
  -> event history
  -> system monitoring
```

## Design Choice

The reconstructed repository separates the system into modules:

- `mask_detector.py` handles camera/model interaction.
- `decision_engine.py` handles the rules.
- `serial_gateway.py` sends commands to Arduino.
- `firebase_client.py` handles optional cloud logging.
- `fdms_controller.ino` handles local hardware outputs.

This separation keeps the safety logic testable even when hardware is not
connected.

## Access Logic

Access is granted only when:

- a person is present
- a mask is detected
- temperature is below the configured threshold

When access is granted, the sanitiser relay can be activated. When access is
denied, the system can display a warning and activate the buzzer.

