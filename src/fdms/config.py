"""
Configuration values for the FDMS demo.

Keeping thresholds and ports in one file makes the system easier to adjust
without editing logic spread across many modules.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class SystemConfig:
    """Central configuration for access-control decisions and hardware links."""

    fever_temperature_celsius: float = 37.5
    require_mask: bool = True
    require_temperature_ok: bool = True
    serial_port: Optional[str] = None
    serial_baudrate: int = 9600
    firebase_database_url: Optional[str] = None

