filepath="C:/Users/Remia Sawant/Desktop/NIDHI PROJECTS/spotify-tracks-dataset-detailed.csv"
import pandas as pd
data=pd.read_csv(filepath)


print(data.shape)

data=data.dropna()

print(f"After removal of missing values {data.shape}")



print(data['explicit'].value_counts())

print(data['key'].value_counts())

print(data['mode'].value_counts())

data['duration_min']=(data['duration_ms']/60000).round(2)

data['duration_min']

data.info()

core_data=data[['danceability','energy','valence','loudness','speechiness','acousticness','tempo']]

print(core_data)

song_data=data[['artists','album_name','track_name','track_genre']]
print(song_data)

#Scalling the data
from sklearn.preprocessing import MinMaxScaler
scaler=MinMaxScaler()
core_data=scaler.fit_transform(core_data)