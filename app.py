import streamlit as st
import numpy as np
from preprocessing import song_data,core_data
from reccomender import similarity

st.title("FIND SONGS ACCORDING TO YOUR MOOD")

danceability=st.slider("WANNA DANCE?",0.0,1.0,0.5)
energy=st.slider("NEED SOME ENERGY?",0.0,1.0,0.5)
valence=st.slider("SAD or HAPPY?",0.0,1.0,0.5)
loudness=st.slider("QUIET OR LOUD?",0.0,1.0,0.5)
speechiness=st.slider("NO LYRICS OR LYRICS?",0.0,1.0,0.5)
acousticness=st.slider("ORGANIC OR ELECTRIC MUSIC?",0.0,1.0,0.5)
tempo=st.slider("SLOW RHYTHM OR FAST RHYTHM?",0.0,1.0,0.5)
genre=st.selectbox("SELECT THE GENRE",song_data['track_genre'].unique())

if st.button("SUBMIT"):
    b = np.array([danceability,energy,valence,loudness,speechiness,acousticness,tempo])
    similarity_score=similarity(b)
    
    similarity_score=dict(sorted(similarity_score.items(),key=lambda item:item[1],reverse=True))
    key=list(similarity_score.keys())
    reccomend=[]
    for row in key:
        reccomend.append(song_data.iloc[row])
    filtered_reccomend=[]
    for i in reccomend:
        if i['track_genre']==genre:
            filtered_reccomend.append(i)
        if len(filtered_reccomend)==10:
            break
    st.subheader("HERE YOU GO!")
    st.dataframe(filtered_reccomend)
