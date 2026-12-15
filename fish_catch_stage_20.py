# === Stage 20: Недельный отчёт ===
# Project: FishCatch
def generate_week_report(trips, catches):
    """Формирует текстовый недельный отчёт по выездам и уловам."""

    WEEK_DAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    date_index = {name: i for i, name in enumerate(WEEK_DAYS)}

    if not trips:
        return "За отчётную неделю выездов не зафиксировано."

    total_fish = 0
    total_weight = 0.0
    water_bodies = set()
    rigs = set()
    weather = set()

    for trip in trips:
        index = date_index.get(trip.get("day", "Вс"), 6)
        water_bodies.add(trip.get("water", "?"))
        rigs.add(trip.get("rig", "?"))
        weather.add(trip.get("weather", "?"))
        total_fish += len(trip.get("catches", []))

    lines = []
    lines.append("Недельный отчёт по рыбалке")
    lines.append("=" * 50)
    lines.append(f"Выездов за неделю: {len(trips)}")
    lines.append(f"Водоёмы: {', '.join(sorted(water_bodies)) or '—'}")
    lines.append(f"Снасти: {', '.join(sorted(rigs)) or '—'}")
    lines.append(f"Погода: {', '.join(sorted(weather)) or '—'}")
    lines.append("-" * 50)

    lines.append(f"{'День':<5} {'Дата':<12} {'Место':<18} "
                 f"{'Снасть':<12} {'Погода':<10} {'Рыб':<5} {'кг':<6}")

    for trip in sorted(trips, key=lambda t: date_index.get(t.get("day", "Вс"), 6)):
        day = trip.get("day", "Вс")
        date = trip.get("date", "?")
        place = trip.get("water", "?")
        rig = trip.get("rig", "?")
        weather = trip.get("weather", "?")
        catch_list = trip.get("catches", [])
        fish_count = len(catch_list)
        weight = sum(fish.get("weight", 0.0) for fish in catch_list)
        total_fish += fish_count
        total_weight += weight
        lines.append(f"{day:<5} {date:<12} {place:<18} {rig:<12} "
                     f"{weather:<10} {fish_count:<5} {weight:<6.2f}")

    lines.append("-" * 50)
    lines.append(f"Итого за неделю: {total_fish} рыб, {total_weight:.2f} кг")
    return "\n".join(lines)


if __name__ == "__main__":
    demo_trips = [
        {
            "date": "01.06.2025",
            "day": "Пн",
            "water": "Прудовое",
            "rig": "Поплавок",
            "weather": "Ясно",
            "catches": [
                {"species": "Плотва", "weight": 0.4},
                {"species": "Окунь", "weight": 0.5},
            ],
        },
        {
            "date": "02.06.2025",
            "day": "Вт",
            "water": "Прудовое",
            "rig": "Фидер",
            "weather": "Облачно",
            "catches": [
                {"species": "Карась", "weight": 1.2},
            ],
        },
    ]
    report = generate_week_report(demo_trips, [])
    print(report)
