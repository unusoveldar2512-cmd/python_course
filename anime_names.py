import  pandas as pd
anime=pd.read_csv('anime-dataset-2023.csv',na_values='UNKNOWN')
anime= anime[['Name',"Score"]].dropna()
anime['Score']=anime['Score'].astype(float)
anime['Name']=anime['Name'].str.split(' ')
anime=anime.explode('Name')
anime=anime.groupby('Name')['Score'].mean().sort_values(ascending=False)
print(anime)
