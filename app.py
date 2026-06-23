import streamlit as st

from src.data_loader import load_dishes
from src.models import TASTE_CATEGORIES, TASTE_LABELS, Recommendation
from src.recommender import get_filter_options, recommend_dishes


st.set_page_config(
    page_title="Chinese Food Explorer",
    page_icon="🍜",
    layout="wide",
)


@st.cache_data
def cached_dishes():
    return load_dishes()


def render_recommendation(item: Recommendation) -> None:
    dish = item.dish

    with st.container():
        header_left, header_right = st.columns([4, 1])

        with header_left:
            st.markdown(f"### {item.label}: {dish.name} ({dish.chinese_name})")
            st.caption(f"{dish.dish_type} | {dish.food_category} | {dish.region}")

        with header_right:
            st.metric("Match", item.score)

        st.write(dish.description)
        st.markdown("**Main ingredients:** " + ", ".join(dish.ingredients))
        st.markdown("**Why this works:**")

        for reason in item.reasons:
            st.write("- " + reason)

        noticeable_tastes = [
            f"{TASTE_LABELS[taste]} {dish.taste_profile[taste]}/5"
            for taste in TASTE_CATEGORIES
            if dish.taste_profile[taste] >= 3
        ]

        if noticeable_tastes:
            st.markdown("**Noticeable tastes:** " + ", ".join(noticeable_tastes))

        st.divider()


dishes = cached_dishes()
options = get_filter_options(dishes)

st.title("Chinese Food Explorer 🍜")
st.caption("Discover Chinese dishes based on your personal taste profile.")

with st.sidebar:
    st.header("Taste Profile")
    st.caption("0 = cannot take it, 5 = favorite")

    user_profile = {}
    for taste in TASTE_CATEGORIES:
        user_profile[taste] = st.slider(
            TASTE_LABELS[taste],
            min_value=0,
            max_value=5,
            value=3,
        )

    st.header("Simple Filters")
    selected_types = st.multiselect(
        "What kind of food do you want?",
        options=options["dish_types"],
    )

    avoided_ingredients = st.multiselect(
        "Ingredients to avoid",
        options=options["ingredients"],
    )

recommendations = recommend_dishes(
    dishes=dishes,
    user_profile=user_profile,
    selected_types=selected_types,
    avoided_ingredients=avoided_ingredients,
)

st.subheader("Your Three Picks")

if not recommendations:
    st.warning("No dishes matched those filters. Try removing an avoided ingredient or dish type.")
else:
    for recommendation in recommendations:
        render_recommendation(recommendation)

with st.expander("How the recommendation works"):
    st.write(
        "Each dish has a taste profile from 0 to 5. The app compares your taste ratings "
        "with every dish, rewards close matches, and strongly penalizes dishes that are high "
        "in tastes you rated 0."
    )
    st.write(
        "The app then gives three different recommendation styles: Best Match, Safe Pick, "
        "and Explorer Pick."
    )
