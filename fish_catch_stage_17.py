# === Stage 17: Смена статуса ===
# Project: FishCatch
from datetime import datetime


class FishingTrip:
    def __init__(self, date, water_body, gear, weather):
        self.date = date
        self.water_body = water_body
        self.gear = gear
        self.weather = weather
        self.status = "planned"
        self.status_reason = None

    def _valid_transitions(self):
        return {
            "planned": {"planned", "in_progress", "completed", "cancelled"},
            "in_progress": {"completed", "cancelled"},
            "completed": set(),
            "cancelled": set(),
        }

    def set_status(self, new_status, reason=None):
        if new_status not in self._valid_transitions().get(self.status, set()):
            raise ValueError(
                f"Недопустимый переход из статуса '{self.status}' в '{new_status}'"
            )
        self.status = new_status
        self.status_reason = reason
        return self.status
