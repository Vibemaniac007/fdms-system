"""
Optional Firebase-style event logging.

This simple REST client is intentionally lightweight. It can be replaced later
with the official Firebase Admin SDK if the deployment needs stronger auth and
server-side controls.
"""

from typing import Any, Dict, Optional

import requests


class FirebaseClient:
    """Send screening events to a Firebase Realtime Database endpoint."""

    def __init__(self, database_url: Optional[str]) -> None:
        self.database_url = database_url.rstrip("/") if database_url else None

    def is_enabled(self) -> bool:
        """Return True when a database URL has been configured."""
        return self.database_url is not None

    def log_event(self, event: Dict[str, Any]) -> None:
        """Write one event to Firebase if logging is configured."""
        if not self.is_enabled():
            return

        response = requests.post(
            f"{self.database_url}/screening_events.json",
            json=event,
            timeout=10,
        )
        response.raise_for_status()

