from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt
digits=datasets.load_digits()
X=digits.data
print(X)
y=digits.target
# for i in range(10):
#     plt.imshow(digits.images[i],cmap=plt.cm.grey_r)
#     plt.show()
X_train,X_test,y_train,y_test=train_test_split(X,y, test_size=0.2,
                                               stratify=y,random_state=42)
print(X_train.shape,X_test.shape)
mod=SVC().fit(X_train,y_train)
#model=RandomForestClassifier(n_estimators=100)
#model.fit(X_train,y_train)
#print(model.score(X_test,y_test)*100)
#print()
print(mod.score(X_train,y_train)*100)
print(mod.score(X_test,y_test)*100)
plt.show()