# === Stage 24: Прогноз сроков ===
# Project: FishCatch
from datetime import datetime, timedelta
from statistics import median


def parse_date(value):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(value, fmt).date()
        except (ValueError, TypeError):
            continue
    return None


def extract_intervals(rows):
    intervals = []
    for row in rows:
        start = parse_date(row.get("start_date", row.get("date")))
        end = parse_date(row.get("end_date", row.get("date2")))
        if not start:
            continue
        if end:
            current = start
            while current <= end:
                intervals.append(current)
                current += timedelta(days=1)
        else:
            intervals.append(start)
    return intervals


def forecast_next_dates(history, count=3):
    intervals = extract_intervals(history)
    if not intervals:
        return []
    last_date = max(intervals)
    return [last_date + timedelta(days=i) for i in range(1, count + 1)]


if __name__ == "__main__":
    sample_history = [
        {"start_date": "2024-05-01", "end_date": "2024-05-02"},
        {"start_date": "2024-05-05", "end_date": "2024-05-05"},
        {"start_date": "2024-05-07"},
    ]
    print(forecast_next_dates(sample_history, count=3))
