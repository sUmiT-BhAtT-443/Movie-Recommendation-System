# 🎬 Movie Recommendation System

### 🔗 Live App
👉 https://sumit-bhatt-443-movie-recommendation-system-app-iiykan.streamlit.app/

---

## 📌 Project Overview

This project is a **Content-Based Movie Recommendation System** that suggests similar movies based on textual features such as:

- Overview  
- Genres  
- Keywords  
- Cast  
- Director  

The system analyzes movie metadata using **Natural Language Processing (NLP)** techniques and computes similarity using **Cosine Similarity**.

---

## 🚀 Features

✔ Recommend Top-5 similar movies  
✔ Movie posters fetched via TMDB API  
✔ Displays release year + overview  
✔ Fast recommendations using similarity matrix  
✔ Interactive web interface (Streamlit)  
✔ Clean UI with responsive layout  

---

## ⚙️ How It Works

### Pipeline

```
Dataset → Preprocessing → Feature Engineering → Vectorization → Similarity → Recommendation
```

### Steps

1. Merge movie + credits dataset  
2. Extract important features  
3. Combine text features → tags  
4. Apply stemming + cleaning  
5. Convert text → vectors  
6. Compute cosine similarity  
7. Recommend most similar movies  

---

## 🧠 Recommendation Logic

When user selects a movie:

1. Find movie index  
2. Get similarity scores  
3. Sort scores descending  
4. Pick Top-5 similar movies  
5. Fetch posters from TMDB API  

---

## 🛠 Tech Stack

| Category | Technology |
|--------|-------------|
Language | Python |
Data | Pandas |
ML | Scikit-Learn |
NLP | NLTK |
UI | Streamlit |
API | TMDB |

---

## 📂 Project Structure

```
Movie-Recommendation-System
│
├── app.py
├── Movie_Recommender.ipynb
│
├── models/
│   ├── movies.pkl
│   └── similarity.pkl
│
├── dataset/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
│
└── README.md
```

---

## 💻 Run Locally

### 1️⃣ Clone Repository
```bash
git clone https://github.com/yourusername/movie-recommender.git
cd movie-recommender
```

### 2️⃣ Install Requirements
```bash
pip install -r requirements.txt
```

### 3️⃣ Run App
```bash
streamlit run app.py
```

---

## 🔑 API Used

This project uses:

**TMDB API**  
to fetch movie posters and metadata dynamically.

---

## 📊 Model Type

Content-Based Filtering  

---

## 📐 Similarity Metric

Cosine Similarity  

---

## 📸 Preview

*(Add screenshot here if you want)*

---

## 🎯 Use Cases

- Movie recommendation platforms  
- Streaming apps  
- OTT platforms  
- Personalized content systems  

---

## 🔮 Future Improvements

- Collaborative filtering integration  
- User login system  
- Watch history recommendations  
- Cloud deployment with database  
- Rating-based suggestions  

---

## 🏆 Key Learning Outcomes

- NLP preprocessing  
- Feature engineering  
- Vectorization techniques  
- Similarity algorithms  
- API integration  
- Web app deployment  

---

## 👨‍💻 Author

**Sumit Bhatt**

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
