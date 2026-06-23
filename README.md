# Chinese Food Explorer

Chinese Food Explorer is a Python + Streamlit recommendation app that helps people discover Chinese dishes based on their personal taste profile.

## What It Does

Users rate tastes from 0 to 5:

- Spicy
- Numbing
- Sweet
- Sour
- Savory
- Umami
- Aromatic
- Rich
- Light
- Crispy
- Chewy

The app compares those ratings with a dish dataset and recommends three types of dishes:

- **Best Match**: closest overall match
- **Safe Pick**: beginner-friendly and easy to enjoy
- **Explorer Pick**: a more adventurous option that still fits the user

## Project Structure

```text
.
├── app.py
├── data/
│   └── dishes.json
├── src/
│   ├── data_loader.py
│   ├── models.py
│   └── recommender.py
├── tests/
│   └── test_recommender.py
├── requirements.txt
└── README.md
```

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

Run tests:

```bash
python -m unittest
```

## Why This Project Matters

This project is more than a simple if-else recommender. It uses structured dish data, taste-profile matching, explainable scoring, and different recommendation modes. It is designed as a foundation for a future conversational AI menu assistant.
