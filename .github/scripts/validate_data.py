"""Проверка airlines.json (и cars.json): структура и типы полей. Код выхода 1 — ошибка."""
import json
import sys

def dims(v, name, where):
    if v is None:
        return
    if not (isinstance(v, list) and len(v) == 3 and all(isinstance(x, (int, float)) and x > 0 for x in v)):
        raise ValueError(f"{where}: {name} должен быть [Д, Ш, Г] > 0 или null")

def num(v, name, where):
    if v is not None and not (isinstance(v, (int, float)) and v > 0):
        raise ValueError(f"{where}: {name} должен быть числом > 0 или null")

def text(v, name, where):
    if v is not None and not isinstance(v, str):
        raise ValueError(f"{where}: {name} должен быть строкой или null")

def check_airlines(path):
    d = json.load(open(path, encoding="utf-8"))
    al = d.get("airlines")
    if not isinstance(al, list) or not al:
        raise ValueError("airlines: пустой список")
    ids = set()
    for a in al:
        where = a.get("id", "?")
        for k in ("id", "name", "checked_date"):
            if not isinstance(a.get(k), str) or not a[k]:
                raise ValueError(f"{where}: нет поля {k}")
        if a["id"] in ids:
            raise ValueError(f"{where}: повтор id")
        ids.add(a["id"])
        dims(a.get("personal_item"), "personal_item", where)
        dims(a.get("cabin"), "cabin", where)
        dims(a.get("checked_max"), "checked_max", where)
        num(a.get("cabin_kg"), "cabin_kg", where)
        num(a.get("checked_linear_cm"), "checked_linear_cm", where)
        if a.get("checked_linear_cm") is not None and a.get("checked_max") is not None:
            raise ValueError(f"{where}: нужно checked_linear_cm ИЛИ checked_max")
        for k in ("personal_note", "cabin_note", "tariff_note", "checked_note", "source_url"):
            text(a.get(k), k, where)
    return len(al)

def check_cars(path):
    d = json.load(open(path, encoding="utf-8"))
    for c in d["cars"]:
        where = c.get("model", "?")
        if not isinstance(c.get("class"), str):
            raise ValueError(f"{where}: нет class")
        num(c.get("trunk_l"), "trunk_l", where)
        dims(c.get("trunk_dims"), "trunk_dims", where)
    return len(d["cars"])

if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "app/src/main/assets"
    try:
        n = check_airlines(f"{base}/airlines.json")
        m = check_cars(f"{base}/cars.json")
    except Exception as e:  # noqa: BLE001
        print(f"INVALID: {e}")
        sys.exit(1)
    print(f"OK: airlines={n}, cars={m}")
