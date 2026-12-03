import random

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
df=pd.read_csv('winequality-red.csv',sep=',')
print(df.columns)
df=df.dropna(how='any')
y=df['quality']
X=df.drop('quality',axis=1)
train_X,test_X,train_y,test_y=train_test_split(X,y,stratify=y,
                                               test_size=0.4,random_state=42)
model=RandomForestClassifier(n_estimators=100)
model.fit(train_X,train_y)
prediction=model.predict(test_X)
prediction=(abs(prediction-test_y)<=1).mean()*100
print(model.score(train_X,train_y)*100)
print(model.score(test_X,test_y)*100)
print(prediction)