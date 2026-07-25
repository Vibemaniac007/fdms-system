"""
Command-line demo for the Face Mask Detection and Sanitisation System.

This demo accepts mask and temperature values from the terminal. In a full
deployment, those values would come from a camera model and temperature sensor.
"""

import argparse
from datetime import datetime, timezone

from .config import SystemConfig
from .decision_engine import DecisionEngine, PersonObservation
from .firebase_client import FirebaseClient
from .serial_gateway import SerialGateway


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for a simulated screening event."""
    parser = argparse.ArgumentParser(description="Run an FDMS screening demo.")
    parser.add_argument(
        "--mask",
        choices=["yes", "no"],
        required=True,
        help="Whether a face mask was detected.",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        required=True,
        help="Measured temperature in Celsius.",
    )
    parser.add_argument(
        "--serial-port",
        default=None,
        help="Optional Arduino serial port, for example /dev/tty.usbmodem101.",
    )
    parser.add_argument(
        "--firebase-url",
        default=None,
        help="Optional Firebase Realtime Database URL.",
    )
    return parser.parse_args()


def main() -> None:
    """Run one simulated screening decision."""
    args = parse_args()
    config = SystemConfig(
        serial_port=args.serial_port,
        firebase_database_url=args.firebase_url,
    )

    observation = PersonObservation(
        mask_detected=args.mask == "yes",
        temperature_celsius=args.temperature,
    )

    engine = DecisionEngine(config)
    decision = engine.evaluate(observation)

    gateway = SerialGateway(config.serial_port, config.serial_baudrate)
    gateway.connect()
    gateway.send_command("GRANT" if decision.access_granted else "DENY")
    if decision.activate_sanitiser:
        gateway.send_command("SANITISE")
    gateway.close()

    event = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "mask_detected": observation.mask_detected,
        "temperature_celsius": observation.temperature_celsius,
        "status": decision.status,
        "access_granted": decision.access_granted,
        "reason": decision.reason,
    }
    FirebaseClient(config.firebase_database_url).log_event(event)

    print("FDMS screening result")
    print(f"- Mask detected: {observation.mask_detected}")
    print(f"- Temperature: {observation.temperature_celsius:.1f} C")
    print(f"- Decision: {decision.status}")
    print(f"- Sanitiser: {decision.activate_sanitiser}")
    print(f"- Reason: {decision.reason}")


if __name__ == "__main__":
    main()

