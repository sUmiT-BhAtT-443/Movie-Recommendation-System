import pickle
import streamlit as st
import requests
import time

st.set_page_config(page_title="Movie Recommender", layout="wide")

# CSS 
st.markdown("""
<style>
.main-title{
text-align:center;
font-size:48px;
font-weight:bold;
color:white;
}
.subtitle{
text-align:center;
font-size:20px;
color:gray;
margin-bottom:40px;
}
.movie-card{
text-align:center;
color:white;
font-weight:bold;
font-size:18px;
margin-top:10px;
}
.year{
text-align:center;
color:#bbbbbb;
font-size:15px;
}
.overview{
font-size:14px;
color:#dddddd;
text-align:center;
margin-top:8px;
}
.stButton>button{
width:100%;
background:linear-gradient(90deg,#E50914,#B81D24);
color:white;
height:55px;
font-size:20px;
border-radius:12px;
border:none;
}
img{
border-radius:12px;
transition:0.3s;
}
img:hover{
transform:scale(1.05);
}
</style>
""", unsafe_allow_html=True)


# FETCH MOVIE DATA
@st.cache_data(show_spinner=False)
def fetch_movie(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=ecc6c0e3d8c54d30e1a2bfee58de0b63" #API fRoM TMDB
        data = requests.get(url, timeout=10).json()

        poster = data.get("poster_path")
        year = data.get("release_date", "NA")[:4]
        overview = data.get("overview", "No description available.")

        if poster:
            poster_url = "https://image.tmdb.org/t/p/w500/" + poster
        else:
            poster_url = None

        return poster_url, year, overview

    except:
        return None, "NA", "Data not available."


def recommender(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    results = []

    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id
        title = movies.iloc[i[0]].title
        poster, year, overview = fetch_movie(movie_id)

        results.append((title, poster, year, overview))
        time.sleep(0.3)

    return results



movies = pickle.load(open('models/movies.pkl', 'rb'))
similarity = pickle.load(open('models/similarity.pkl', 'rb'))



st.markdown("<div class='main-title'>🎬 Movie Recommender</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Discover similar movies instantly</div>", unsafe_allow_html=True)


selected_movie = st.selectbox("Select a movie:", movies['title'].values)



if st.button("🔥 Show Recommendations"):

    with st.spinner("Finding best movies for you..."):
        results = recommender(selected_movie)

    st.markdown("## 🎯 Recommended Movies")

    cols = st.columns(5)

    for i in range(5):
        title, poster, year, overview = results[i]

        with cols[i]:
            if poster:
                st.image(poster, use_column_width=True)
            else:
                st.warning("Poster Not Available")

            st.markdown(f"<div class='movie-card'>{title}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='year'>📅 {year}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='overview'>{overview[:120]}...</div>", unsafe_allow_html=True)