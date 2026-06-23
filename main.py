from dataclasses import dataclass
from typing import Dict, List

try:
    import streamlit as st
except ModuleNotFoundError:
    st = None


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


@dataclass
class Dish:
    name: str
    chinese_name: str
    region: str
    dish_type: str
    food_category: str
    ingredients: List[str]
    description: str
    beginner_friendly: int
    taste_profile: Dict[str, int]


DISHES = [
    Dish(
        "Mapo Tofu",
        "麻婆豆腐",
        "Sichuan",
        "Main Dish",
        "Tofu / Vegetarian",
        ["tofu", "chili bean paste", "sichuan peppercorn", "garlic"],
        "Soft tofu in a bold Sichuan sauce with chili heat and numbing peppercorn.",
        2,
        {"spicy": 5, "numbing": 5, "sweet": 0, "sour": 0, "savory": 5, "umami": 4, "aromatic": 4, "rich": 3, "light": 1, "crispy": 0, "chewy": 1},
    ),
    Dish(
        "Kung Pao Chicken",
        "宫保鸡丁",
        "Sichuan",
        "Main Dish",
        "Meat",
        ["chicken", "peanuts", "dried chili", "scallion"],
        "A famous stir-fry with chicken, peanuts, dried chiles, and sweet-savory sauce.",
        4,
        {"spicy": 3, "numbing": 1, "sweet": 2, "sour": 1, "savory": 5, "umami": 3, "aromatic": 4, "rich": 3, "light": 2, "crispy": 2, "chewy": 1},
    ),
    Dish(
        "Dan Dan Noodles",
        "担担面",
        "Sichuan",
        "Noodles",
        "Meat",
        ["noodles", "pork", "sesame paste", "chili oil"],
        "Noodles tossed with chili oil, minced pork, and nutty sesame flavor.",
        3,
        {"spicy": 4, "numbing": 3, "sweet": 1, "sour": 1, "savory": 5, "umami": 4, "aromatic": 4, "rich": 4, "light": 1, "crispy": 0, "chewy": 4},
    ),
    Dish(
        "Sichuan Hot Pot",
        "四川火锅",
        "Sichuan",
        "Main Dish",
        "Mixed",
        ["spicy broth", "beef", "lamb", "tofu", "mushroom", "greens"],
        "A shared meal where ingredients cook in a spicy, numbing broth.",
        2,
        {"spicy": 5, "numbing": 5, "sweet": 0, "sour": 0, "savory": 5, "umami": 5, "aromatic": 5, "rich": 5, "light": 0, "crispy": 0, "chewy": 3},
    ),
    Dish(
        "Fish-Fragrant Eggplant",
        "鱼香茄子",
        "Sichuan",
        "Main Dish",
        "Vegetarian",
        ["eggplant", "garlic", "ginger", "chili bean paste", "vinegar"],
        "Tender eggplant cooked in a garlic-heavy sweet, sour, and spicy sauce.",
        4,
        {"spicy": 3, "numbing": 0, "sweet": 3, "sour": 3, "savory": 5, "umami": 4, "aromatic": 5, "rich": 4, "light": 1, "crispy": 0, "chewy": 2},
    ),
    Dish(
        "Twice-Cooked Pork",
        "回锅肉",
        "Sichuan",
        "Main Dish",
        "Meat",
        ["pork belly", "leek", "chili bean paste", "soy sauce"],
        "Sliced pork belly stir-fried with leeks and savory chili bean paste.",
        3,
        {"spicy": 3, "numbing": 1, "sweet": 1, "sour": 0, "savory": 5, "umami": 4, "aromatic": 4, "rich": 5, "light": 0, "crispy": 1, "chewy": 2},
    ),
    Dish(
        "Sweet and Sour Pork",
        "糖醋里脊",
        "Cantonese",
        "Main Dish",
        "Meat",
        ["pork", "vinegar", "sugar", "pineapple", "bell pepper"],
        "Crispy pork pieces coated in a bright sweet-and-sour sauce.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 5, "sour": 4, "savory": 3, "umami": 2, "aromatic": 1, "rich": 3, "light": 1, "crispy": 4, "chewy": 1},
    ),
    Dish(
        "Char Siu",
        "叉烧",
        "Cantonese",
        "Main Dish",
        "Meat",
        ["pork", "honey", "soy sauce", "hoisin", "five spice"],
        "Cantonese roasted pork with a glossy sweet-savory glaze.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 4, "sour": 0, "savory": 5, "umami": 4, "aromatic": 3, "rich": 4, "light": 0, "crispy": 1, "chewy": 2},
    ),
    Dish(
        "Dim Sum",
        "点心",
        "Cantonese",
        "Snack",
        "Mixed",
        ["dumplings", "shrimp", "pork", "rice noodle", "tea"],
        "Small tea-house plates including dumplings, rolls, buns, and steamed bites.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 2, "sour": 0, "savory": 4, "umami": 4, "aromatic": 2, "rich": 2, "light": 3, "crispy": 2, "chewy": 4},
    ),
    Dish(
        "Wonton Noodle Soup",
        "云吞面",
        "Cantonese",
        "Soup",
        "Seafood",
        ["wonton", "noodles", "shrimp", "pork", "clear broth"],
        "Springy noodles and delicate wontons served in a clear savory broth.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 1, "sour": 0, "savory": 4, "umami": 5, "aromatic": 2, "rich": 1, "light": 5, "crispy": 0, "chewy": 4},
    ),
    Dish(
        "Peking Duck",
        "北京烤鸭",
        "Beijing",
        "Main Dish",
        "Meat",
        ["duck", "pancake", "scallion", "cucumber", "hoisin sauce"],
        "Crisp-skinned roast duck served with pancakes, scallions, cucumber, and sauce.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 2, "sour": 0, "savory": 5, "umami": 4, "aromatic": 3, "rich": 4, "light": 1, "crispy": 5, "chewy": 2},
    ),
    Dish(
        "Zhajiangmian",
        "炸酱面",
        "Beijing",
        "Noodles",
        "Meat",
        ["noodles", "pork", "fermented soybean paste", "cucumber"],
        "Wheat noodles topped with rich fermented soybean and pork sauce.",
        4,
        {"spicy": 0, "numbing": 0, "sweet": 1, "sour": 0, "savory": 5, "umami": 5, "aromatic": 2, "rich": 3, "light": 2, "crispy": 1, "chewy": 4},
    ),
    Dish(
        "Jianbing",
        "煎饼",
        "Shandong",
        "Snack",
        "Vegetarian",
        ["crepe", "egg", "scallion", "cilantro", "crispy cracker"],
        "A breakfast crepe folded around egg, herbs, sauce, and a crunchy cracker.",
        5,
        {"spicy": 1, "numbing": 0, "sweet": 1, "sour": 0, "savory": 4, "umami": 3, "aromatic": 3, "rich": 2, "light": 2, "crispy": 5, "chewy": 2},
    ),
    Dish(
        "Lanzhou Beef Noodles",
        "兰州牛肉面",
        "Gansu",
        "Noodles",
        "Meat",
        ["beef", "noodles", "radish", "cilantro", "chili oil"],
        "Hand-pulled noodles in a clear beef broth with herbs and optional chili oil.",
        5,
        {"spicy": 2, "numbing": 0, "sweet": 0, "sour": 0, "savory": 5, "umami": 5, "aromatic": 4, "rich": 2, "light": 3, "crispy": 0, "chewy": 5},
    ),
    Dish(
        "Biang Biang Noodles",
        "油泼扯面",
        "Shaanxi",
        "Noodles",
        "Vegetarian",
        ["wide noodles", "chili oil", "garlic", "vinegar", "greens"],
        "Wide hand-pulled noodles dressed with garlic, chili oil, vinegar, and greens.",
        4,
        {"spicy": 3, "numbing": 0, "sweet": 0, "sour": 2, "savory": 4, "umami": 3, "aromatic": 5, "rich": 3, "light": 2, "crispy": 0, "chewy": 5},
    ),
    Dish(
        "Roujiamo",
        "肉夹馍",
        "Shaanxi",
        "Snack",
        "Meat",
        ["flatbread", "pork", "cumin", "cilantro"],
        "A crisp flatbread filled with chopped spiced meat.",
        4,
        {"spicy": 1, "numbing": 0, "sweet": 0, "sour": 0, "savory": 5, "umami": 4, "aromatic": 4, "rich": 4, "light": 0, "crispy": 4, "chewy": 2},
    ),
    Dish(
        "Liangpi",
        "凉皮",
        "Shaanxi",
        "Snack",
        "Vegetarian",
        ["cold noodles", "cucumber", "chili oil", "vinegar", "sesame paste"],
        "Cool chewy noodles tossed with cucumber, chili oil, vinegar, and sesame.",
        4,
        {"spicy": 3, "numbing": 0, "sweet": 0, "sour": 4, "savory": 4, "umami": 2, "aromatic": 3, "rich": 2, "light": 4, "crispy": 1, "chewy": 5},
    ),
    Dish(
        "Soup Dumplings",
        "小笼包",
        "Shanghai",
        "Snack",
        "Meat",
        ["dumpling wrapper", "pork", "broth", "ginger", "vinegar"],
        "Delicate dumplings filled with pork and hot savory soup.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 1, "sour": 1, "savory": 5, "umami": 5, "aromatic": 2, "rich": 3, "light": 2, "crispy": 0, "chewy": 4},
    ),
    Dish(
        "Scallion Oil Noodles",
        "葱油拌面",
        "Shanghai",
        "Noodles",
        "Vegetarian",
        ["noodles", "scallion", "soy sauce", "sugar", "oil"],
        "Simple noodles tossed with fragrant scallion oil and lightly sweet soy sauce.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 2, "sour": 0, "savory": 4, "umami": 3, "aromatic": 5, "rich": 3, "light": 2, "crispy": 0, "chewy": 4},
    ),
    Dish(
        "Red-Braised Pork",
        "红烧肉",
        "Shanghai",
        "Main Dish",
        "Meat",
        ["pork belly", "soy sauce", "rock sugar", "shaoxing wine"],
        "Slow-braised pork belly with deep soy flavor and gentle sweetness.",
        4,
        {"spicy": 0, "numbing": 0, "sweet": 3, "sour": 0, "savory": 5, "umami": 5, "aromatic": 3, "rich": 5, "light": 0, "crispy": 0, "chewy": 2},
    ),
    Dish(
        "Dongpo Pork",
        "东坡肉",
        "Hangzhou",
        "Main Dish",
        "Meat",
        ["pork belly", "soy sauce", "shaoxing wine", "ginger"],
        "Tender braised pork belly with a glossy texture and deep savory sweetness.",
        4,
        {"spicy": 0, "numbing": 0, "sweet": 3, "sour": 0, "savory": 5, "umami": 5, "aromatic": 3, "rich": 5, "light": 0, "crispy": 0, "chewy": 2},
    ),
    Dish(
        "West Lake Fish",
        "西湖醋鱼",
        "Hangzhou",
        "Main Dish",
        "Seafood",
        ["fish", "vinegar", "sugar", "ginger", "scallion"],
        "Tender fish served with a glossy vinegar sauce balancing sweet and sour notes.",
        3,
        {"spicy": 0, "numbing": 0, "sweet": 3, "sour": 4, "savory": 3, "umami": 4, "aromatic": 2, "rich": 1, "light": 4, "crispy": 0, "chewy": 1},
    ),
    Dish(
        "Hainanese Chicken Rice",
        "海南鸡饭",
        "Hainan",
        "Rice",
        "Meat",
        ["chicken", "rice", "ginger", "scallion", "chili sauce"],
        "Poached chicken with fragrant rice and bright dipping sauces.",
        5,
        {"spicy": 1, "numbing": 0, "sweet": 0, "sour": 1, "savory": 4, "umami": 4, "aromatic": 4, "rich": 2, "light": 4, "crispy": 0, "chewy": 1},
    ),
    Dish(
        "Crossing-the-Bridge Noodles",
        "过桥米线",
        "Yunnan",
        "Noodles",
        "Mixed",
        ["rice noodles", "broth", "chicken", "ham", "mushroom", "greens"],
        "A Yunnan noodle soup assembled with hot broth and fresh toppings.",
        5,
        {"spicy": 1, "numbing": 0, "sweet": 0, "sour": 0, "savory": 4, "umami": 5, "aromatic": 3, "rich": 2, "light": 4, "crispy": 0, "chewy": 4},
    ),
    Dish(
        "Cumin Lamb",
        "孜然羊肉",
        "Xinjiang",
        "Main Dish",
        "Meat",
        ["lamb", "cumin", "chili", "onion", "cilantro"],
        "Tender lamb stir-fried with cumin, chiles, and onions.",
        3,
        {"spicy": 3, "numbing": 0, "sweet": 0, "sour": 0, "savory": 5, "umami": 4, "aromatic": 5, "rich": 4, "light": 0, "crispy": 1, "chewy": 2},
    ),
    Dish(
        "Hand-Pulled Noodles with Lamb",
        "新疆拌面",
        "Xinjiang",
        "Noodles",
        "Meat",
        ["noodles", "lamb", "tomato", "pepper", "onion", "cumin"],
        "Chewy noodles topped with a hearty lamb and vegetable sauce.",
        4,
        {"spicy": 2, "numbing": 0, "sweet": 1, "sour": 1, "savory": 5, "umami": 4, "aromatic": 4, "rich": 3, "light": 2, "crispy": 0, "chewy": 5},
    ),
    Dish(
        "Buddha's Delight",
        "罗汉斋",
        "Cantonese",
        "Main Dish",
        "Vegetarian",
        ["tofu", "mushroom", "bamboo shoot", "napa cabbage", "glass noodles"],
        "A plant-based braise of tofu, mushrooms, and vegetables with gentle umami.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 1, "sour": 0, "savory": 4, "umami": 5, "aromatic": 2, "rich": 2, "light": 4, "crispy": 0, "chewy": 3},
    ),
    Dish(
        "Tomato Egg Stir-Fry",
        "番茄炒蛋",
        "Home-style",
        "Main Dish",
        "Vegetarian",
        ["tomato", "egg", "scallion", "sugar"],
        "A comforting home-style dish of soft eggs cooked with juicy tomatoes.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 3, "sour": 2, "savory": 3, "umami": 2, "aromatic": 1, "rich": 2, "light": 4, "crispy": 0, "chewy": 1},
    ),
    Dish(
        "Congee",
        "粥",
        "Home-style",
        "Soup",
        "Rice",
        ["rice", "water", "ginger", "scallion"],
        "A soft rice porridge that can be plain, savory, or topped with meat and vegetables.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 0, "sour": 0, "savory": 2, "umami": 2, "aromatic": 1, "rich": 0, "light": 5, "crispy": 0, "chewy": 1},
    ),
    Dish(
        "Claypot Rice",
        "煲仔饭",
        "Cantonese",
        "Rice",
        "Meat",
        ["rice", "chinese sausage", "chicken", "soy sauce", "greens"],
        "Rice cooked in a clay pot with savory toppings and crispy browned edges.",
        4,
        {"spicy": 0, "numbing": 0, "sweet": 1, "sour": 0, "savory": 5, "umami": 4, "aromatic": 2, "rich": 3, "light": 2, "crispy": 4, "chewy": 2},
    ),
    Dish(
        "Guilin Rice Noodles",
        "桂林米粉",
        "Guangxi",
        "Noodles",
        "Meat",
        ["rice noodles", "pork", "pickled beans", "chili", "peanuts"],
        "Rice noodles with savory toppings, pickles, peanuts, and optional chili.",
        4,
        {"spicy": 2, "numbing": 0, "sweet": 0, "sour": 3, "savory": 5, "umami": 4, "aromatic": 3, "rich": 2, "light": 3, "crispy": 2, "chewy": 4},
    ),
    Dish(
        "Stinky Tofu",
        "臭豆腐",
        "Hunan",
        "Snack",
        "Vegetarian",
        ["fermented tofu", "chili sauce", "pickled vegetables"],
        "A crispy fermented tofu snack with a bold aroma and savory flavor.",
        1,
        {"spicy": 3, "numbing": 0, "sweet": 0, "sour": 2, "savory": 5, "umami": 5, "aromatic": 5, "rich": 3, "light": 1, "crispy": 5, "chewy": 2},
    ),
    Dish(
        "Dry-Fried Green Beans",
        "干煸四季豆",
        "Sichuan",
        "Side Dish",
        "Vegetarian",
        ["green beans", "garlic", "chili", "preserved vegetables"],
        "Wrinkled green beans stir-fried until savory, aromatic, and lightly spicy.",
        4,
        {"spicy": 2, "numbing": 0, "sweet": 0, "sour": 0, "savory": 5, "umami": 4, "aromatic": 4, "rich": 2, "light": 3, "crispy": 3, "chewy": 1},
    ),
    Dish(
        "Steamed Fish",
        "清蒸鱼",
        "Cantonese",
        "Main Dish",
        "Seafood",
        ["fish", "ginger", "scallion", "soy sauce"],
        "Fresh fish steamed with ginger, scallion, and light soy sauce.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 0, "sour": 0, "savory": 4, "umami": 5, "aromatic": 3, "rich": 1, "light": 5, "crispy": 0, "chewy": 1},
    ),
    Dish(
        "Lion's Head Meatballs",
        "狮子头",
        "Jiangsu",
        "Main Dish",
        "Meat",
        ["pork", "napa cabbage", "ginger", "soy sauce"],
        "Large tender pork meatballs braised with vegetables in a savory sauce.",
        4,
        {"spicy": 0, "numbing": 0, "sweet": 2, "sour": 0, "savory": 5, "umami": 4, "aromatic": 2, "rich": 4, "light": 1, "crispy": 0, "chewy": 2},
    ),
    Dish(
        "Spring Rolls",
        "春卷",
        "Cantonese",
        "Snack",
        "Vegetarian",
        ["wrapper", "cabbage", "carrot", "mushroom"],
        "Thin rolls filled with vegetables and fried until crisp.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 1, "sour": 0, "savory": 3, "umami": 2, "aromatic": 2, "rich": 2, "light": 2, "crispy": 5, "chewy": 1},
    ),
    Dish(
        "Tea Eggs",
        "茶叶蛋",
        "Home-style",
        "Snack",
        "Vegetarian",
        ["egg", "black tea", "soy sauce", "star anise"],
        "Eggs simmered in tea, soy sauce, and spices for a savory snack.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 0, "sour": 0, "savory": 4, "umami": 3, "aromatic": 4, "rich": 2, "light": 3, "crispy": 0, "chewy": 1},
    ),
    Dish(
        "Almond Tofu",
        "杏仁豆腐",
        "Cantonese",
        "Dessert",
        "Vegetarian",
        ["almond milk", "gelatin", "fruit", "syrup"],
        "A light chilled dessert with a soft jelly texture and gentle almond flavor.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 4, "sour": 1, "savory": 0, "umami": 0, "aromatic": 2, "rich": 1, "light": 5, "crispy": 0, "chewy": 2},
    ),
    Dish(
        "Tangyuan",
        "汤圆",
        "Home-style",
        "Dessert",
        "Vegetarian",
        ["glutinous rice", "black sesame", "sugar", "water"],
        "Chewy rice balls often filled with sweet black sesame paste.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 5, "sour": 0, "savory": 0, "umami": 0, "aromatic": 2, "rich": 3, "light": 2, "crispy": 0, "chewy": 5},
    ),
    Dish(
        "Bubble Tea",
        "珍珠奶茶",
        "Taiwan",
        "Drink",
        "Vegetarian",
        ["tea", "milk", "tapioca pearls", "sugar"],
        "A sweet milk tea drink with chewy tapioca pearls.",
        5,
        {"spicy": 0, "numbing": 0, "sweet": 5, "sour": 0, "savory": 0, "umami": 1, "aromatic": 2, "rich": 3, "light": 2, "crispy": 0, "chewy": 5},
    ),
    Dish(
        "Sour Plum Drink",
        "酸梅汤",
        "Beijing",
        "Drink",
        "Vegetarian",
        ["smoked plum", "hawthorn", "licorice", "sugar"],
        "A chilled sweet-sour drink that is refreshing with roasted plum flavor.",
        4,
        {"spicy": 0, "numbing": 0, "sweet": 4, "sour": 5, "savory": 0, "umami": 0, "aromatic": 3, "rich": 0, "light": 5, "crispy": 0, "chewy": 0},
    ),
]


def get_unique_values(field_name: str) -> List[str]:
    return sorted({getattr(dish, field_name) for dish in DISHES})


def calculate_match_score(dish: Dish, user_profile: Dict[str, int], beginner_mode: bool) -> float:
    score = 0.0

    for taste in TASTE_CATEGORIES:
        user_rating = user_profile[taste]
        dish_rating = dish.taste_profile[taste]
        difference = abs(user_rating - dish_rating)

        score += 5 - difference

        if user_rating == 0 and dish_rating >= 3:
            score -= 8
        elif user_rating <= 1 and dish_rating >= 4:
            score -= 5

        if user_rating >= 4 and dish_rating >= 4:
            score += 3

    if beginner_mode:
        score += dish.beginner_friendly * 1.5

    return round(score, 2)


def explain_match(dish: Dish, user_profile: Dict[str, int]) -> List[str]:
    reasons = []

    strong_matches = []
    for taste in TASTE_CATEGORIES:
        user_rating = user_profile[taste]
        dish_rating = dish.taste_profile[taste]
        if user_rating >= 4 and dish_rating >= 4:
            strong_matches.append(TASTE_LABELS[taste].lower())

    gentle_matches = []
    for taste in TASTE_CATEGORIES:
        user_rating = user_profile[taste]
        dish_rating = dish.taste_profile[taste]
        if user_rating <= 1 and dish_rating <= 1:
            gentle_matches.append(TASTE_LABELS[taste].lower())

    if strong_matches:
        reasons.append("Strong match for your favorite tastes: " + ", ".join(strong_matches[:4]) + ".")

    if gentle_matches:
        reasons.append("Avoids tastes you do not enjoy much: " + ", ".join(gentle_matches[:4]) + ".")

    top_dish_tastes = sorted(
        dish.taste_profile.items(),
        key=lambda item: item[1],
        reverse=True,
    )[:3]
    reasons.append(
        "Main taste profile: "
        + ", ".join(f"{TASTE_LABELS[taste].lower()} {rating}/5" for taste, rating in top_dish_tastes)
        + "."
    )

    return reasons


def recommend_dishes(
    user_profile: Dict[str, int],
    selected_types: List[str],
    avoided_ingredients: List[str],
    beginner_mode: bool,
) -> List[Dict[str, object]]:
    results = []

    for dish in DISHES:
        if selected_types and dish.dish_type not in selected_types:
            continue
        if any(ingredient in dish.ingredients for ingredient in avoided_ingredients):
            continue

        results.append(
            {
                "dish": dish,
                "score": calculate_match_score(dish, user_profile, beginner_mode),
                "reasons": explain_match(dish, user_profile),
            }
        )

    results.sort(key=lambda item: item["score"], reverse=True)
    return choose_balanced_top_three(results)


def choose_balanced_top_three(results: List[Dict[str, object]]) -> List[Dict[str, object]]:
    selected = []
    used_regions = set()
    used_types = set()

    for item in results:
        dish = item["dish"]
        if dish.region not in used_regions or dish.dish_type not in used_types:
            selected.append(item)
            used_regions.add(dish.region)
            used_types.add(dish.dish_type)

        if len(selected) == 3:
            return selected

    for item in results:
        if item not in selected:
            selected.append(item)
        if len(selected) == 3:
            break

    return selected


def render_dish_card(rank: int, item: Dict[str, object]) -> None:
    dish = item["dish"]
    score = item["score"]
    reasons = item["reasons"]

    with st.container():
        top_left, top_right = st.columns([4, 1])

        with top_left:
            st.subheader(f"{rank}. {dish.name} ({dish.chinese_name})")
            st.caption(f"{dish.region} | {dish.dish_type} | {dish.food_category}")

        with top_right:
            st.metric("Match", f"{score}")

        st.write(dish.description)
        st.write("**Main ingredients:** " + ", ".join(dish.ingredients))

        st.write("**Why this matches you:**")
        for reason in reasons:
            st.write("- " + reason)

        taste_text = ", ".join(
            f"{TASTE_LABELS[taste]} {dish.taste_profile[taste]}/5"
            for taste in TASTE_CATEGORIES
            if dish.taste_profile[taste] >= 3
        )
        st.write("**Noticeable tastes:** " + taste_text)
        st.divider()


def is_running_in_streamlit() -> bool:
    if st is None:
        return False

    try:
        from streamlit.runtime.scriptrunner import get_script_run_ctx

        return get_script_run_ctx() is not None
    except Exception:
        return False


def ask_rating(taste: str) -> int:
    while True:
        try:
            answer = input(f"{TASTE_LABELS[taste]} (0-5, default 3): ").strip()
        except EOFError:
            return 3

        if answer == "":
            return 3

        if answer.isdigit() and 0 <= int(answer) <= 5:
            return int(answer)

        print("Please enter a number from 0 to 5.")


def ask_multiple_choice(title: str, options: List[str]) -> List[str]:
    print(f"\n{title}")
    print("Press Enter for no preference.")

    for index, option in enumerate(options, start=1):
        print(f"{index}. {option}")

    try:
        answer = input("Choose numbers separated by commas: ").strip()
    except EOFError:
        return []

    if answer == "":
        return []

    selected = []
    for part in answer.split(","):
        part = part.strip()
        if part.isdigit():
            index = int(part)
            if 1 <= index <= len(options):
                selected.append(options[index - 1])

    return selected


def ask_avoided_ingredients() -> List[str]:
    all_ingredients = sorted({ingredient for dish in DISHES for ingredient in dish.ingredients})

    print("\nIngredients to avoid")
    print("Type ingredient names separated by commas, or press Enter for none.")
    print("Examples: pork, shrimp, peanuts")

    try:
        answer = input("Avoid: ").strip().lower()
    except EOFError:
        return []

    if answer == "":
        return []

    avoided = [ingredient.strip() for ingredient in answer.split(",") if ingredient.strip()]
    return [ingredient for ingredient in avoided if ingredient in all_ingredients]


def run_cli_app() -> None:
    print("\nChinese Food Explorer")
    print("=" * 23)
    print("This terminal version works with plain Python.")
    print("Rate each taste from 0 to 5. 0 = cannot take it, 5 = favorite.\n")

    user_profile = {}
    for taste in TASTE_CATEGORIES:
        user_profile[taste] = ask_rating(taste)

    selected_types = ask_multiple_choice("Dish type", get_unique_values("dish_type"))
    avoided_ingredients = ask_avoided_ingredients()

    try:
        beginner_answer = input("\nBeginner-friendly mode? (Y/n): ").strip().lower()
    except EOFError:
        beginner_answer = ""
    beginner_mode = beginner_answer != "n"

    recommendations = recommend_dishes(
        user_profile=user_profile,
        selected_types=selected_types,
        avoided_ingredients=avoided_ingredients,
        beginner_mode=beginner_mode,
    )

    print("\nYour Recommendations")
    print("=" * 20)

    if not recommendations:
        print("No dishes matched these filters. Try removing a filter or avoided ingredient.")
        return

    for rank, item in enumerate(recommendations, start=1):
        dish = item["dish"]
        print(f"\n{rank}. {dish.name} ({dish.chinese_name})")
        print(f"   Match score: {item['score']}")
        print(f"   Region: {dish.region}")
        print(f"   Type: {dish.dish_type}")
        print(f"   Category: {dish.food_category}")
        print(f"   Description: {dish.description}")
        print("   Main ingredients: " + ", ".join(dish.ingredients))
        print("   Why this matches:")
        for reason in item["reasons"]:
            print(f"   - {reason}")

    print("\nFor the web app version, install Streamlit and run:")
    print("pip install -r requirements.txt")
    print("streamlit run main.py")


def run_streamlit_app() -> None:
    st.set_page_config(
        page_title="Chinese Food Explorer",
        page_icon="🍜",
        layout="wide",
    )

    st.title("Chinese Food Explorer 🍜")
    st.write(
        "Rate your taste preferences from 0 to 5. "
        "The app compares your taste profile with 30+ Chinese dishes and recommends three dishes to explore."
    )

    with st.sidebar:
        st.header("Your Taste Profile")
        st.caption("0 = cannot take it, 5 = favorite")

        user_profile = {}
        for taste in TASTE_CATEGORIES:
            user_profile[taste] = st.slider(
                TASTE_LABELS[taste],
                min_value=0,
                max_value=5,
                value=3,
            )

        st.header("Food Filters")
        selected_types = st.multiselect(
            "Dish type",
            get_unique_values("dish_type"),
        )

        all_ingredients = sorted({ingredient for dish in DISHES for ingredient in dish.ingredients})
        avoided_ingredients = st.multiselect(
            "Ingredients to avoid",
            all_ingredients,
        )

        beginner_mode = st.checkbox("Beginner-friendly mode", value=True)

    st.markdown("### Your Recommendations")

    recommendations = recommend_dishes(
        user_profile=user_profile,
        selected_types=selected_types,
        avoided_ingredients=avoided_ingredients,
        beginner_mode=beginner_mode,
    )

    if not recommendations:
        st.warning("No dishes matched these filters. Try removing a filter or avoided ingredient.")
        return

    for rank, item in enumerate(recommendations, start=1):
        render_dish_card(rank, item)

    with st.expander("How the recommendation works"):
        st.write(
            "Each dish has a taste profile from 0 to 5. "
            "The app compares your ratings with each dish's profile, rewards close matches, "
            "penalizes dishes that are strong in tastes you cannot tolerate, "
            "and adds a small boost for beginner-friendly dishes when that mode is on."
        )
        st.write(
            "The final three results are also balanced so you do not always get three dishes "
            "from the exact same style of Chinese food."
        )


def main() -> None:
    if is_running_in_streamlit():
        run_streamlit_app()
    else:
        run_cli_app()


if __name__ == "__main__":
    main()
