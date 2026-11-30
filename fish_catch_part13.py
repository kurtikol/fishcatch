# === Stage 13: Группировка ===
# Project: FishCatch
from collections import defaultdict


def group_trips_by_pond(trips):
    grouped = defaultdict(list)
    for trip in trips:
        grouped[trip["pond"]].append(trip)
    return grouped


def count_trips_by_pond(trips):
    counts = defaultdict(int)
    for trip in trips:
        counts[trip["pond"]] += 1
    return dict(counts)


def print_trip_groups(trips):
    grouped = group_trips_by_pond(trips)
    for pond, group in sorted(grouped.items()):
        print(f"Водоём: {pond}")
        print(f"  Количество выездов: {len(group)}")
        for trip in group:
            print(f"  Дата: {trip['date']}, Снасть: {trip['gear']}, Погода: {trip['weather']}")
        print()


if __name__ == "__main__":
    sample_trips = [
        {"date": "2024-06-01", "pond": "Озеро Песочное", "gear": "Поплавок", "weather": "Солнечно"},
        {"date": "2024-06-03", "pond": "Озеро Песочное", "gear": "Фидер", "weather": "Облачно"},
        {"date": "2024-06-05", "pond": "Река Мста", "gear": "Донка", "weather": "Дождь"},
        {"date": "2024-06-07", "pond": "Река Мста", "gear": "Поплавок", "weather": "Солнечно"},
        {"date": "2024-06-10", "pond": "Пруд у деревни", "gear": "Спиннинг", "weather": "Туман"},
    ]

    print_trip_groups(sample_trips)
    print("Статистика по количеству выездов:")
    for pond, count in sorted(count_trips_by_pond(sample_trips).items()):
        print(f"  {pond}: {count}")
