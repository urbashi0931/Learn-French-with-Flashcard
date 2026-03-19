# backend.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import random
import os

# Initialize FastAPI
app = FastAPI(title="Flashcard API")

excel_path = r"C:\Users\Admin\Downloads\Vocabulary.xlsx"
df = pd.read_excel(excel_path)
# Load Excel safely
try:
    df = pd.read_excel(excel_path)
except FileNotFoundError:
    raise FileNotFoundError(f"Excel file not found at {excel_path}")

# Clean column names (remove spaces, uppercase)
df.columns = df.columns.str.strip().str.upper()

# Convert all rows to a list of dictionaries
cards = df.to_dict(orient="records")

# -----------------------
# API Endpoints
# -----------------------

@app.get("/flashcard/random")
def get_random_card():
    """Return a single random flashcard"""
    card = random.choice(cards)
    return {
        "french": card.get("FRENCH", ""),
        "english": card.get("ENGLISH", ""),
        "sentence": card.get("FRENCH SENTENCE", ""),
        "noun": card.get("NOUN", "")
    }

@app.get("/flashcards/all")
def get_all_cards():
    """Return all flashcards"""
    return [
        {
            "french": c.get("FRENCH", ""),
            "english": c.get("ENGLISH", ""),
            "sentence": c.get("FRENCH SENTENCE", ""),
            "noun": c.get("NOUN", "")
        }
        for c in cards
    ]

if __name__ == "__main__":
    # Call the function
    card = get_random_card()
    
    # Print the random card nicely
    print("------ Random Flashcard ------")
    print("French:", card["french"])
    print("English:", card["english"])
    print("Sentence:", card["sentence"])
