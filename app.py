
import streamlit as st
import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity

# Load saved files
df = pd.read_csv("netflix_cleaned_dataset.csv")

with open("tfidf_vectorizer.pkl", "rb") as file:
    tfidf = pickle.load(file)

with open("tfidf_matrix.pkl", "rb") as file:
    tfidf_matrix = pickle.load(file)


# Page configuration
st.set_page_config(
    page_title="Netflix Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# Application heading
st.title("🎬 Netflix Content Recommendation System")
st.write("Discover movies and TV shows similar to your favorites!")

st.divider()

# User input
selected_title = st.text_input(
    "Enter a movie or TV show name:",
    placeholder="Example: Stranger Things"
)

top_n = st.slider(
    "Number of recommendations",
    min_value=5,
    max_value=20,
    value=10
)


# Recommendation function
def recommend_movies(title, top_n=10):

    matches = df[
        df["title"].str.lower() == title.strip().lower()
    ]

    if matches.empty:
        return None

    movie_index = matches.index[0]

    scores = cosine_similarity(
        tfidf_matrix[movie_index],
        tfidf_matrix
    ).flatten()

    indices = scores.argsort()[::-1]

    indices = [
        i for i in indices if i != movie_index
    ][:top_n]

    results = df.iloc[indices][
        ["title", "type", "release_year", "rating", "listed_in"]
    ].copy()

    results["similarity_score"] = scores[indices]

    return results


# Recommendation button
if st.button("Get Recommendations", type="primary"):

    if not selected_title.strip():
        st.warning("Please enter a movie or TV show name.")

    else:
        results = recommend_movies(selected_title, top_n)

        if results is None:
            st.error("Title not found in Netflix dataset!")

        else:
            st.success(
                f"Recommendations for: {selected_title}"
            )

            for _, row in results.iterrows():

                st.subheader("🎥 " + row["title"])

                st.write("Type:", row["type"])
                st.write("Release Year:", row["release_year"])
                st.write("Rating:", row["rating"])
                st.write("Genre:", row["listed_in"])

                st.progress(
                    min(float(row["similarity_score"]), 1.0)
                )

                st.caption(
                    f"Similarity Score: {row['similarity_score']:.3f}"
                )

                st.divider()

st.caption("Built using Python, Pandas, TF-IDF and Cosine Similarity.")
