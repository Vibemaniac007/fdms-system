"""
Serial communication with an Arduino controller.

The Python side sends simple text commands. The Arduino sketch in this repo
shows how those commands can activate LEDs, buzzer, display messages, and
sanitiser relay outputs.
"""

from typing import Optional


class SerialGateway:
    """Small wrapper around pyserial with a dry-run fallback."""

    def __init__(self, port: Optional[str], baudrate: int = 9600) -> None:
        self.port = port
        self.baudrate = baudrate
        self.connection = None

    def connect(self) -> None:
        """Open the serial connection if a port is configured."""
        if self.port is None:
            return

        import serial

        self.connection = serial.Serial(self.port, self.baudrate, timeout=2)

    def send_command(self, command: str) -> None:
        """Send one command to Arduino, or print it in dry-run mode."""
        clean_command = command.strip().upper()

        if self.connection is None:
            print(f"[dry-run serial] {clean_command}")
            return

        self.connection.write(f"{clean_command}\n".encode("utf-8"))

    def close(self) -> None:
        """Close the serial connection if it is open."""
        if self.connection is not None:
            self.connection.close()
            self.connection = None

