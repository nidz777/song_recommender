# Song Recommender

A **content-based song recommendation system** built with Python and Streamlit. It recommends songs based on user-selected preferences such as **danceability, energy, valence, acousticness, and genre**.

## How It Works

1. The music dataset obtained from kaggle is cleaned and preprocessed.
2. Relevant features are selected and scaled(tempo & loudness).
3. User preferences are taken through the Streamlit interface.
4. **Cosine similarity** is used to compare user preferences for a song with the songs in the dataset.
5. The most similar songs(having 80 percent similarity) are displayed as recommendations.

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Git & GitHub

## Features Used

* Danceability
* Energy
* Valence
* Acousticness
* Instrumentalness
* Loudness
* Speechiness
* Tempo
* Genre

## Run Locally

Clone the repository:

```bash
git clone https://github.com/nidz777/song_recommender.git
cd song_recommender
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Future Improvements

* Make UI more Aesthetic
* Improve recommendation accuracy
* Allow users to enter a song for similar recommendations
* Add an API(so users can listen the recommended songs in apps like spodify)

## Author
**Nidhi**
BSc Data Science Student
