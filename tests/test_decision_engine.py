from fdms.config import SystemConfig
from fdms.decision_engine import DecisionEngine, PersonObservation


def test_access_granted_when_mask_and_temperature_are_ok():
    engine = DecisionEngine(SystemConfig())
    decision = engine.evaluate(
        PersonObservation(mask_detected=True, temperature_celsius=36.8)
    )

    assert decision.access_granted is True
    assert decision.activate_sanitiser is True
    assert decision.status == "access_granted"


def test_access_denied_when_mask_is_missing():
    engine = DecisionEngine(SystemConfig())
    decision = engine.evaluate(
        PersonObservation(mask_detected=False, temperature_celsius=36.8)
    )

    assert decision.access_granted is False
    assert decision.activate_sanitiser is False
    assert decision.status == "access_denied"


def test_access_denied_when_temperature_is_high():
    engine = DecisionEngine(SystemConfig())
    decision = engine.evaluate(
        PersonObservation(mask_detected=True, temperature_celsius=38.2)
    )

    assert decision.access_granted is False
    assert decision.activate_sanitiser is False
    assert decision.status == "access_denied"


def test_idle_when_no_person_is_present():
    engine = DecisionEngine(SystemConfig())
    decision = engine.evaluate(
        PersonObservation(
            mask_detected=False,
            temperature_celsius=0.0,
            person_present=False,
        )
    )

    assert decision.status == "idle"
    assert decision.access_granted is False

