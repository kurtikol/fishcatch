# === Stage 16: Статусы записей ===
# Project: FishCatch
from datetime import date


class FishingTripStatus:
    DRAFT = "draft"
    PLANNED = "planned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


TRIP_TRANSITIONS = {
    FishingTripStatus.DRAFT: [
        FishingTripStatus.PLANNED,
        FishingTripStatus.CANCELLED,
    ],
    FishingTripStatus.PLANNED: [
        FishingTripStatus.IN_PROGRESS,
        FishingTripStatus.CANCELLED,
    ],
    FishingTripStatus.IN_PROGRESS: [
        FishingTripStatus.COMPLETED,
        FishingTripStatus.CANCELLED,
    ],
    FishingTripStatus.COMPLETED: [],
    FishingTripStatus.CANCELLED: [],
}

ALL_STATUSES = [
    FishingTripStatus.DRAFT,
    FishingTripStatus.PLANNED,
    FishingTripStatus.IN_PROGRESS,
    FishingTripStatus.COMPLETED,
    FishingTripStatus.CANCELLED,
]


def can_transition(current_status, target_status):
    return target_status in TRIP_TRANSITIONS.get(current_status, [])


def is_terminal(status):
    return status in (FishingTripStatus.COMPLETED, FishingTripStatus.CANCELLED)


def next_possible_statuses(status):
    return TRIP_TRANSITIONS.get(status, [])


class FishingTrip:
    def __init__(self, date=None, water_body="", gear="", weather="", status=None):
        self.date = date
        self.water_body = water_body
        self.gear = gear
        self.weather = weather
        self.status = status if status is not None else FishingTripStatus.DRAFT
        self.catches = []

    def set_status(self, new_status):
        if not can_transition(self.status, new_status):
            raise ValueError(
                f"Недопустимый переход из '{self.status}' в '{new_status}'. "
                f"Допустимые: {TRIP_TRANSITIONS.get(self.status, [])}"
            )
        self.status = new_status

    def get_status(self):
        return self.status

    def get_possible_statuses(self):
        return next_possible_statuses(self.status)
