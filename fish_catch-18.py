# === Stage 18: История изменений ===
# Project: FishCatch
from datetime import datetime


class Change:
    def __init__(self, what, when):
        if not isinstance(what, str) or not what.strip():
            raise ValueError("what должен быть непустой строкой")
        if when is None:
            when = datetime.now()
        self.what = what.strip()
        self.when = when


class History:
    def __init__(self):
        self.changes = []

    def record(self, what, when=None):
        change = Change(what, when)
        self.changes.append(change)
        return change

    def add(self, changes):
        if not isinstance(changes, list):
            raise TypeError("changes должен быть списком")
        for c in changes:
            self.record(c.what, c.when)

    def clear(self):
        self.changes.clear()

    def last(self):
        return self.changes[-1] if self.changes else None

    def since(self, when):
        return [c for c in self.changes if c.when >= when]

    def summary(self):
        return "\n".join(
            f"{c.when:%Y-%m-%d %H:%M} {c.what}" for c in self.changes
        )
