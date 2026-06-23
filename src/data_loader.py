from __future__ import annotations

from pathlib import Path
import json

from src.models import Dish, TASTE_CATEGORIES


DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "dishes.json"


def load_dishes(path: Path = DATA_PATH) -> list[Dish]:
    with path.open(encoding="utf-8") as file:
        rows = json.load(file)

    return [_dish_from_row(row) for row in rows]


def _dish_from_row(row: dict) -> Dish:
    taste_profile = {
        taste: int(row["taste_profile"].get(taste, 0))
        for taste in TASTE_CATEGORIES
    }

    return Dish(
        name=row["name"],
        chinese_name=row["chinese_name"],
        region=row["region"],
        dish_type=row["dish_type"],
        food_category=row["food_category"],
        ingredients=row["ingredients"],
        description=row["description"],
        beginner_friendly=int(row["beginner_friendly"]),
        taste_profile=taste_profile,
    )
