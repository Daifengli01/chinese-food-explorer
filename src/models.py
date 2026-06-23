from __future__ import annotations

from dataclasses import dataclass


TASTE_CATEGORIES = [
    "spicy",
    "numbing",
    "sweet",
    "sour",
    "savory",
    "umami",
    "aromatic",
    "rich",
    "light",
    "crispy",
    "chewy",
]

TASTE_LABELS = {
    "spicy": "Spicy",
    "numbing": "Numbing",
    "sweet": "Sweet",
    "sour": "Sour",
    "savory": "Savory",
    "umami": "Umami",
    "aromatic": "Aromatic",
    "rich": "Rich",
    "light": "Light",
    "crispy": "Crispy",
    "chewy": "Chewy",
}


@dataclass(frozen=True)
class Dish:
    name: str
    chinese_name: str
    region: str
    dish_type: str
    food_category: str
    ingredients: list[str]
    description: str
    beginner_friendly: int
    taste_profile: dict[str, int]


@dataclass(frozen=True)
class Recommendation:
    label: str
    dish: Dish
    score: float
    reasons: list[str]
