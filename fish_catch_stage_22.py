# === Stage 22: Серии по дням ===
# Project: FishCatch
from collections import defaultdict


def group_trips_by_date(trips):
    grouped = defaultdict(list)
    for trip in sorted(trips, key=lambda t: t.get("date", "")):
        grouped[trip["date"]].append(trip)
    return grouped


def find_streaks(trips):
    grouped = group_trips_by_date(trips)
    dates = sorted(grouped.keys())
    streaks = []
    current = []
    prev = None
    for date in dates:
        if prev is None or date == _add_days(prev, 1):
            current.append(date)
        else:
            if current:
                streaks.append(current)
            current = [date]
        prev = date
    if current:
        streaks.append(current)
    return streaks


def _add_days(date, days):
    try:
        date_obj = datetime.strptime(date, "%Y-%m-%d")
    except (ValueError, TypeError):
        return date
    return (date_obj + timedelta(days=days)).strftime("%Y-%m-%d")


def count_days_in_streaks(trips):
    return sum(len(streak) for streak in find_streaks(trips))


def longest_streak(trips):
    return max((streak for streak in find_streaks(trips)), key=len, default=[])


def longest_streak_length(trips):
    return len(longest_streak(trips))


def streaks_with_actions(trips):
    return [streak for streak in find_streaks(trips) if streak]
