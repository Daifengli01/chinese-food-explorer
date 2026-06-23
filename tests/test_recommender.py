import unittest

from src.data_loader import load_dishes
from src.models import TASTE_CATEGORIES
from src.recommender import recommend_dishes


class RecommenderTests(unittest.TestCase):
    def setUp(self):
        self.dishes = load_dishes()
        self.neutral_profile = {taste: 3 for taste in TASTE_CATEGORIES}

    def test_loads_dataset(self):
        self.assertGreaterEqual(len(self.dishes), 35)

    def test_recommends_three_named_modes(self):
        recommendations = recommend_dishes(
            dishes=self.dishes,
            user_profile=self.neutral_profile,
        )

        self.assertEqual(
            [item.label for item in recommendations],
            ["Best Match", "Safe Pick", "Explorer Pick"],
        )

    def test_dish_type_filter_is_respected(self):
        recommendations = recommend_dishes(
            dishes=self.dishes,
            user_profile=self.neutral_profile,
            selected_types=["Dessert"],
        )

        for item in recommendations:
            self.assertEqual(item.dish.dish_type, "Dessert")

    def test_avoid_ingredients_removes_matches(self):
        recommendations = recommend_dishes(
            dishes=self.dishes,
            user_profile=self.neutral_profile,
            avoided_ingredients=["pork"],
        )

        for item in recommendations:
            self.assertNotIn("pork", item.dish.ingredients)


if __name__ == "__main__":
    unittest.main()
