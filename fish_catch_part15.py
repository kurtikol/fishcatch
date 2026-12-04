# === Stage 15: Поиск дубликатов ===
# Project: FishCatch
import datetime
from typing import List, Dict, Any


def normalize_date(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, datetime.datetime):
        return value.strftime("%Y-%m-%d")
    if isinstance(value, datetime.date):
        return value.strftime("%Y-%m-%d")
    text = str(value).strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%Y/%m/%d", "%m.%d.%Y"):
        try:
            return datetime.datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return text


def normalize_pond(value: Any) -> str:
    if value is None:
        return ""
    return " ".join(str(value).strip().lower().split())


def normalize_gear(value: Any) -> str:
    if value is None:
        return ""
    return " ".join(str(value).strip().lower().split())


def normalize_weather(value: Any) -> str:
    if value is None:
        return ""
    return " ".join(str(value).strip().lower().split())


def normalize_выезд(record: Dict[str, Any]) -> Dict[str, str]:
    return {
        "date": normalize_date(record.get("date")),
        "pond": normalize_pond(record.get("pond")),
        "gear": normalize_gear(record.get("gear")),
        "weather": normalize_weather(record.get("weather")),
    }


def find_duplicates(records: List[Dict[str, Any]]) -> List[List[int]]:
    normalized: Dict[str, List[int]] = {}
    for index, record in enumerate(records):
        key = normalize_выезд(record)
        normalized.setdefault(key, []).append(index)
    duplicates = []
    for indices in normalized.values():
        if len(indices) > 1:
            duplicates.append(sorted(indices))
    duplicates.sort(key=lambda group: group[0])
    return duplicates
