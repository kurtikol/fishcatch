# === Stage 23: Топ записей ===
# Project: FishCatch
from collections import Counter


def top_n_expeditions(records, field, n):
    """
    Возвращает топ-N записей 'выезд' по выбранному показателю.

    records - список объектов с атрибутом field (или с ключом field в словаре).
    field   - имя поля, по которому выбираем лучший показатель.
    n       - сколько записей вернуть.

    Сортировка: по убыванию значения поля. При равенстве значений -
    по дате (ближайшие к текущему моменту впереди).
    """
    if not records:
        return []

    def extract(record):
        if isinstance(record, dict):
            return record.get(field)
        return getattr(record, field, None)

    def sort_key(record):
        value = extract(record)
        if value is None:
            return (-float("inf"), record.get("date") or "")
        try:
            numeric = float(value)
        except (TypeError, ValueError):
            numeric = 0.0
        return (-numeric, record.get("date") or "")

    return sorted(records, key=sort_key)[:n]


def top_n_values(records, field, n):
    """
    Возвращает топ-N значений поля (без привязки к записям).

    records - список объектов с атрибутом field (или с ключом field в словаре).
    field   - имя поля, по которому считаем.
    n       - сколько значений вернуть.

    Сортировка: по убыванию суммы значений. При равенстве сумм -
    по убыванию количества вхождений.
    """
    if not records:
        return []

    totals = {}
    counts = {}
    for record in records:
        value = extract(record)
        if value is None:
            continue
        try:
            numeric = float(value)
        except (TypeError, ValueError):
            numeric = 0.0
        totals[numeric] = totals.get(numeric, 0.0) + numeric
        counts[numeric] = counts.get(numeric, 0) + 1

    ranked = sorted(
        totals.items(),
        key=lambda item: (-item[1], -counts[item[0]]),
    )

    result = []
    for value, total in ranked[:n]:
        result.append(value)
    return result


def top_n_by_field(records, field, n):
    """
    Универсальная обёртка: если переданы записи и поле - топ-N записей,
    иначе - топ-N значений поля.
    """
    return top_n_expeditions(records, field, n)


class TopN:
    """
    Удобный интерфейс для получения топ-N.

    top_n(records, field, n) -> топ-N записей
    top_n_values(records, field, n) -> топ-N значений
    """

    @staticmethod
    def top_n(records, field, n):
        return top_n_expeditions(records, field, n)

    @staticmethod
    def top_n_values(records, field, n):
        return top_n_values(records, field, n)
