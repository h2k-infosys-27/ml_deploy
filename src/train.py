import joblib 
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import confusion_matrix,precision_score,recall_score,f1_score,accuracy_score

from preprocess import load_data,preprocess_data

df=load_data("data/lab2.csv")

X,y=preprocess_data(df)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,random_state=42)

model=Pipeline([("scaler",MinMaxScaler()),("classfier",LogisticRegression())])

model.fit(X_train,y_train)

y_pred=model.predict(X_test)

accuracy=accuracy_score(y_test,y_pred)

precision=precision_score(y_test,y_pred)

recall=recall_score(y_test,y_pred)

f1=f1_score(y_test,y_pred)


print("Precsion is ",precision)
print("recall is ",recall)
print("f1 is ", f1)
print("Accuracy is ",accuracy)


joblib.dump(model,"models/deploy_model.pkl")

print("Model saved succfully")



