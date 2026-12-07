
# Import the libraries required for data handling, numerical operations,
# loading the saved model and calculating similarity.
import pandas as pd
import numpy as np
import joblib

from sklearn.metrics.pairwise import cosine_similarity
from pathlib import Path


# Get the directory where this Python file is stored.
# This ensures the model can be located regardless of the terminal's current directory.
BASE_DIR = Path(__file__).resolve().parent


# Load the previously saved recommendation model.
loaded_model = joblib.load(
    BASE_DIR / "movi_recommendation_model_recovered.joblib"
)


# Retrieve the saved dataset and other components needed for recommendations.
df = loaded_model["movies"]
feature_matrix = loaded_model["feature_matrix"]
description_matrix = loaded_model["description_matrix"]
combined_matrix = loaded_model["combined_matrix"]
vectorizer = loaded_model["vectorizer"]
tfidf = loaded_model["tfidf"]


# Confirm that the recommendation engine has loaded successfully.
print("movi recommendation engine loaded successfully!")


# Define a function that recommends similar movies or TV shows.
# The function accepts a title, an optional content type and the number of recommendations.
def recommend(title, content_type=None, n=5):

    # Remove unnecessary spaces and make the title case-insensitive.
    title = title.strip().casefold()

    # Find the dataset records that match the entered title.
    matches = df[
        df["title"].str.casefold() == title
    ]

    # If a content type is provided, filter the results by Movie or TV Show.
    if content_type:
        matches = matches[
            matches["type"].str.casefold() == content_type.casefold()
        ]

    # Check whether the entered title exists in the dataset.
    if matches.empty:
        return "Title not found in the dataset."

    # If multiple records have the same title, return them for clarification.
    if len(matches) > 1:
        return matches[
            ["title", "type", "release_year"]
        ].reset_index(drop=True)

    # Get the dataset index of the selected movie or TV show.
    selected_index = matches.index[0]

    # Calculate cosine similarity between the selected title
    # and all other titles using their combined feature vectors.
    similarity_scores = cosine_similarity(
        combined_matrix[selected_index],
        combined_matrix
    ).flatten()

    # Identify other titles that belong to the same content category.
    same_type_indices = df[
        df["type"] == df.loc[selected_index, "type"]
    ].index

    # Exclude the selected title so it is not recommended to itself.
    same_type_indices = [
        i for i in same_type_indices
        if i != selected_index
    ]

    # Sort titles according to their cosine similarity scores,
    # placing the most similar titles first.
    ranked_indices = sorted(
        same_type_indices,
        key=lambda i: similarity_scores[i],
        reverse=True
    )

    # Select the required number of highest-ranked recommendations.
    top_indices = ranked_indices[:n]

    # Retrieve the details of the recommended titles from the dataset.
    recommendations = df.loc[
        top_indices,
        [
            "title",
            "type",
            "release_year",
            "listed_in",
            "description"
        ]
    ].copy()

    # Add the cosine similarity score for each recommended title.
    # Scores are rounded to three decimal places for readability.
    recommendations["similarity_score"] = [
        round(float(similarity_scores[i]), 3)
        for i in top_indices
    ]

    # Return the recommendations as a clean DataFrame.
    return recommendations.reset_index(drop=True)


# Run this section only when the Python file is executed directly.
# It performs a test recommendation using the title "Sankofa".
if __name__ == "__main__":

    results = recommend("Sankofa")

    # Display the recommendation results in the terminal.
    print("\nRECOMMENDATIONS FOR: Sankofa")
    print("-" * 60)

    print(results.to_string(index=False))
