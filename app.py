import streamlit as st
import pandas as pd
import pickle
import requests
import os

reviews_file = "reviews.csv"
if not os.path.exists(reviews_file):
    with open(reviews_file, "w", encoding="utf-8") as f:
        f.write("movie,review\n")

def fetch_poster(movie_id):
    response = requests.get("https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id))
    data = response.json()
    return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
 


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    recommended_movies = []
    recommended_movie_posters = []
    for i in movie_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movie_posters.append(fetch_poster(movie_id))
    
    return recommended_movies, recommended_movie_posters

   

movies_list= pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_list)
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title("Movie Recommendation System")
selected_movie_name = st.selectbox(
'Choose a movie:',
movies['title'].values)

if st.button('Recommend'):
    names,posters= recommend(selected_movie_name)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(names[0])
        st.image(posters[0])
    with col2:
        st.text(names[1])
        st.image(posters[1])
    with col3:
        st.text(names[2])
        st.image(posters[2])
    with col4:
        st.text(names[3])
        st.image(posters[3])
    with col5:
        st.text(names[4])
        st.image(posters[4])        
st.subheader(f"Write a Review for '{selected_movie_name}'")
review_text = st.text_area("Your Review")

if st.button("Submit Review"):
    if review_text.strip() != "":
        with open(reviews_file, "a", encoding="utf-8") as f:
            f.write(f"{selected_movie_name},{review_text.strip()}\n")
        st.success("Thank you! Your review has been submitted.")
    else:
        st.warning("Review cannot be empty.")           