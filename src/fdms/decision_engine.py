"""
Access decision logic for the Face Mask Detection and Sanitisation System.

This module is intentionally hardware-independent. That makes it easy to test:
we can verify the decision rules without needing a camera, Arduino, or Firebase.
"""

from dataclasses import dataclass

from .config import SystemConfig


@dataclass(frozen=True)
class PersonObservation:
    """One screening observation for a person at the entry point."""

    mask_detected: bool
    temperature_celsius: float
    person_present: bool = True


@dataclass(frozen=True)
class AccessDecision:
    """Decision returned by the screening system."""

    status: str
    access_granted: bool
    activate_sanitiser: bool
    reason: str


class DecisionEngine:
    """Convert sensor/model observations into a clear access-control decision."""

    def __init__(self, config: SystemConfig) -> None:
        self.config = config

    def evaluate(self, observation: PersonObservation) -> AccessDecision:
        """Evaluate one person observation."""
        if not observation.person_present:
            return AccessDecision(
                status="idle",
                access_granted=False,
                activate_sanitiser=False,
                reason="No person detected at the checkpoint.",
            )

        if self.config.require_mask and not observation.mask_detected:
            return AccessDecision(
                status="access_denied",
                access_granted=False,
                activate_sanitiser=False,
                reason="Face mask was not detected.",
            )

        temperature_too_high = (
            observation.temperature_celsius >= self.config.fever_temperature_celsius
        )
        if self.config.require_temperature_ok and temperature_too_high:
            return AccessDecision(
                status="access_denied",
                access_granted=False,
                activate_sanitiser=False,
                reason=(
                    "Measured temperature is above the configured safety "
                    "threshold."
                ),
            )

        return AccessDecision(
            status="access_granted",
            access_granted=True,
            activate_sanitiser=True,
            reason="Mask and temperature checks passed.",
        )

