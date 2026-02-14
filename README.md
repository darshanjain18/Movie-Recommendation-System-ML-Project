🎬 Movie Recommendation System








A Hybrid Movie Recommendation System built using Machine Learning that suggests movies based on:

🎯 Content similarity (TF-IDF + Cosine Similarity)

🤝 Collaborative Filtering (User Rating Analysis)

The system includes a Flask web application for real-time recommendations and demonstrates how modern streaming platforms personalize content.

🚀 Features

🔎 Smart movie search

📊 TF-IDF based similarity matching

🤝 Collaborative filtering using ratings data

🌐 REST API using Flask

⚡ Fast recommendation generation

🌍 Public demo using Ngrok

🧠 Recommendation Approach
1️⃣ Content-Based Filtering

Cleans movie titles

Converts text into numerical vectors using TF-IDF

Uses cosine similarity to find similar movies

2️⃣ Collaborative Filtering

Identifies users with similar preferences

Recommends movies liked by similar users

Improves personalization using real rating patterns

🛠 Tech Stack

Language: Python

Libraries: Pandas, NumPy, Scikit-learn, Flask, SciPy, Flask-CORS

Concepts: TF-IDF, Cosine Similarity, Collaborative Filtering

📂 Project Structure
Movie-Recommendation-System/
│
├── app.py            # Flask backend API
├── movico.py         # Recommendation logic
├── movie_rec.ipynb   # Model development
├── movies.csv        # Movie dataset
├── ratings.csv       # Ratings dataset
└── README.md
