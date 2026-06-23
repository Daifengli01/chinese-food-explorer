from __future__ import annotations

from typing import Optional

from src.models import Dish, Recommendation, TASTE_CATEGORIES, TASTE_LABELS


def get_filter_options(dishes: list[Dish]) -> dict[str, list[str]]:
    return {
        "dish_types": sorted({dish.dish_type for dish in dishes}),
        "ingredients": sorted({ingredient for dish in dishes for ingredient in dish.ingredients}),
    }


def score_dish(dish: Dish, user_profile: dict[str, int]) -> float:
    score = 0.0

    for taste in TASTE_CATEGORIES:
        user_rating = user_profile[taste]
        dish_rating = dish.taste_profile[taste]
        difference = abs(user_rating - dish_rating)

        score += 5 - difference

        if user_rating == 0 and dish_rating >= 3:
            score -= 10
        elif user_rating <= 1 and dish_rating >= 4:
            score -= 6

        if user_rating >= 4 and dish_rating >= 4:
            score += 3

    return round(score, 2)


def explain_match(dish: Dish, user_profile: dict[str, int]) -> list[str]:
    reasons = []
    favorite_matches = []
    avoided_matches = []

    for taste in TASTE_CATEGORIES:
        user_rating = user_profile[taste]
        dish_rating = dish.taste_profile[taste]

        if user_rating >= 4 and dish_rating >= 4:
            favorite_matches.append(TASTE_LABELS[taste].lower())

        if user_rating <= 1 and dish_rating <= 1:
            avoided_matches.append(TASTE_LABELS[taste].lower())

    if favorite_matches:
        reasons.append("matches your favorite tastes: " + ", ".join(favorite_matches[:4]))

    if avoided_matches:
        reasons.append("stays low in tastes you do not enjoy: " + ", ".join(avoided_matches[:4]))

    strongest_tastes = sorted(
        dish.taste_profile.items(),
        key=lambda item: item[1],
        reverse=True,
    )[:3]
    reasons.append(
        "main flavor profile is "
        + ", ".join(
            f"{TASTE_LABELS[taste].lower()} {rating}/5"
            for taste, rating in strongest_tastes
        )
    )

    return reasons


def recommend_dishes(
    dishes: list[Dish],
    user_profile: dict[str, int],
    selected_types: list[str] | None = None,
    avoided_ingredients: list[str] | None = None,
) -> list[Recommendation]:
    selected_types = selected_types or []
    avoided_ingredients = [item.lower() for item in (avoided_ingredients or [])]

    candidates = _score_candidates(
        dishes=dishes,
        user_profile=user_profile,
        selected_types=selected_types,
        avoided_ingredients=avoided_ingredients,
    )

    if not candidates:
        return []

    best_match = _pick_best_match(candidates)
    safe_pick = _pick_safe_pick(candidates, used={best_match.dish.name})
    explorer_pick = _pick_explorer_pick(
        candidates,
        user_profile=user_profile,
        used={best_match.dish.name, safe_pick.dish.name} if safe_pick else {best_match.dish.name},
    )

    recommendations = [
        Recommendation("Best Match", best_match.dish, best_match.score, best_match.reasons),
    ]

    if safe_pick:
        recommendations.append(
            Recommendation("Safe Pick", safe_pick.dish, safe_pick.score, safe_pick.reasons)
        )

    if explorer_pick:
        recommendations.append(
            Recommendation("Explorer Pick", explorer_pick.dish, explorer_pick.score, explorer_pick.reasons)
        )

    return recommendations


def _score_candidates(
    dishes: list[Dish],
    user_profile: dict[str, int],
    selected_types: list[str],
    avoided_ingredients: list[str],
) -> list[Recommendation]:
    candidates = []

    for dish in dishes:
        if selected_types and dish.dish_type not in selected_types:
            continue

        dish_ingredients = [ingredient.lower() for ingredient in dish.ingredients]
        if any(avoid in dish_ingredients for avoid in avoided_ingredients):
            continue

        candidates.append(
            Recommendation(
                label="Candidate",
                dish=dish,
                score=score_dish(dish, user_profile),
                reasons=explain_match(dish, user_profile),
            )
        )

    return sorted(candidates, key=lambda item: item.score, reverse=True)


def _pick_best_match(candidates: list[Recommendation]) -> Recommendation:
    return candidates[0]


def _pick_safe_pick(candidates: list[Recommendation], used: set[str]) -> Optional[Recommendation]:
    available = [item for item in candidates if item.dish.name not in used]
    if not available:
        return None

    return max(
        available,
        key=lambda item: (
            item.score + item.dish.beginner_friendly * 2 - _intensity_score(item.dish),
            item.score,
        ),
    )


def _pick_explorer_pick(
    candidates: list[Recommendation],
    user_profile: dict[str, int],
    used: set[str],
) -> Optional[Recommendation]:
    available = [
        item
        for item in candidates
        if item.dish.name not in used and not _violates_hard_dislikes(item.dish, user_profile)
    ]

    if not available:
        return None

    return max(
        available,
        key=lambda item: (
            item.score + _intensity_score(item.dish) * 0.7 - item.dish.beginner_friendly,
            item.score,
        ),
    )


def _intensity_score(dish: Dish) -> int:
    return (
        dish.taste_profile["spicy"]
        + dish.taste_profile["numbing"]
        + dish.taste_profile["sour"]
        + dish.taste_profile["aromatic"]
        + dish.taste_profile["rich"]
    )


def _violates_hard_dislikes(dish: Dish, user_profile: dict[str, int]) -> bool:
    for taste in TASTE_CATEGORIES:
        if user_profile[taste] == 0 and dish.taste_profile[taste] >= 4:
            return True

    return False
