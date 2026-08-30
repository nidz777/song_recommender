from preprocessing import core_data,song_data
import pandas as pd
import numpy as np
def similarity(song):
    song=np.array(song)
    new_core=np.array(core_data)
    dict={}
    for i in range(len(new_core)):
        dot_product=np.dot(song,new_core[i])
        magA=np.linalg.norm(song)
        magB=np.linalg.norm(new_core[i])
        result=dot_product/(magA*magB)
        if result>0.8:
            dict[i]=result
            continue
    return(dict)
b = np.array([0.9,0.5,0.4,0.6,0.3,0.8,0.5])
similarity_score=similarity(b)

similarity_score=dict(sorted(similarity_score.items(),key=lambda item:item[1],reverse=True))
key=list(similarity_score.keys())
reccomend=[]
for row in key:
    reccomend.append(song_data.iloc[row])
filtered_reccomend=[]
for i in reccomend:
    if i['track_genre']=='acoustic':
        filtered_reccomend.append(i)
    if len(filtered_reccomend)==10:
        break
print(pd.DataFrame(filtered_reccomend))



