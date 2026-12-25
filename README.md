# Netflix_Recommendation_System
Netflix Content Recommendation System using Python, TF-IDF, Cosine Similarity and Streamlit.
# 🎬 Netflix Content Recommendation System

A content-based movie and TV show recommendation system built using Python, Machine Learning, and Streamlit.

Discover movies and TV shows similar to your favorite Netflix titles!

## 📌 Project Overview

The Netflix Content Recommendation System recommends similar movies and TV shows based on the content entered by the user.

It uses **TF-IDF Vectorization** to convert textual information into numerical features and **Cosine Similarity** to calculate how similar two titles are.

The project also includes an interactive web application developed using Streamlit, allowing users to easily explore recommendations.

## ✨ Features

- Search for a movie or TV show by title.
- Generate recommendations based on content similarity.
- Select the number of recommendations.
- Display title information, including:
  - Content type
  - Release year
  - Rating
  - Genre
- Display similarity scores for recommended titles.
- Interactive and user-friendly Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Cosine Similarity | Similarity calculation |
| Streamlit | Web application |

## ⚙️ How It Works

1. **Dataset Loading:** Load the Netflix dataset using Pandas.
2. **Data Preprocessing:** Clean the data and handle missing values.
3. **Feature Extraction:** Use TF-IDF Vectorization to convert textual features into numerical vectors.
4. **Similarity Calculation:** Apply Cosine Similarity to calculate similarity between titles.
5. **Recommendation Generation:** Identify the most similar titles.
6. **Web Application:** Display recommendations through a Streamlit interface.

## 📸 Project Demo

The application allows users to enter a title and select how many recommendations they want.

Example:

**Input:** Kota Factory

**Recommendations include:**
- Let's Eat
- I Need Romance
- College Romance
- Little Things
- Taj Mahal 1989
- Mismatched
- Bhaag Beanie Bhaag
- Mad for Each Other
- Generation 56k
- Feels Like Ishq

The application also displays similarity scores for each recommendation.

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Netflix-Recommendation-System.git
```

### 2. Navigate to the project folder

```bash
cd Netflix-Recommendation-System
```

### 3. Install dependencies

```bash
pip install pandas numpy scikit-learn streamlit
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

### 5. Open the application

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

**Note:** Ensure that the dataset and application files are placed in the correct project directories before running the application.

## 📂 Project Structure

```text
Netflix-Recommendation-System/
│
├── app.py
├── netflix_titles.csv
├── README.md
└── requirements.txt
```

*Update the file structure according to your actual GitHub repository.*

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming.
- Data preprocessing and manipulation.
- Natural Language Processing fundamentals.
- TF-IDF Vectorization.
- Cosine Similarity.
- Content-based recommendation systems.
- Building interactive applications using Streamlit.

## 🔮 Future Improvements

- Add Netflix movie and TV show posters.
- Improve recommendation accuracy.
- Add filters based on genre, year, and rating.
- Deploy the application online.
- Improve the user interface and user experience.

## 👩‍💻 Author

**Dhanashri Wakudkar**

Third-Year Engineering Student  
Artificial Intelligence and Machine Learning

Interested in Artificial Intelligence, Machine Learning, Python, and Data Science.

---

⭐ If you like this project, consider giving this repository a star!

