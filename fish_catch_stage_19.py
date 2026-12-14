# === Stage 19: Просмотр истории ===
# Project: FishCatch
def format_fishing_trip(trip):
    """Формирует компактное представление записи «выезд»."""
    if trip is None:
        return "—";
    date = trip.get("date", "дата");
    water_body = trip.get("water_body", "водоём");
    gear = trip.get("gear", "снасть");
    weather = trip.get("weather", "погода");
    return f"{date} · {water_body} · {gear} · {weather}";


def render_trip_history(trips):
    """Рендерит список выездов в виде компактной истории."""
    if not trips:
        return "История пуста";
    lines = [];
    for index, trip in enumerate(trips, start=1):
        line = f"{index}. {format_fishing_trip(trip)}";
        lines.append(line);
    return "\n".join(lines);


def preview_trip(trip, width=80):
    """Сжимает строку истории, если она не помещается в заданную ширину."""
    text = format_fishing_trip(trip);
    if len(text) <= width:
        return text;
    compressed = " ".join(text.split());
    if len(compressed) <= width:
        return compressed;
    collapsed = "…".join(part for part in compressed.split() if part);
    while len(collapsed) > width and len(collapsed.split()) > 1:
        collapsed = "…".join(part for part in collapsed.split() if part);
    return collapsed;
