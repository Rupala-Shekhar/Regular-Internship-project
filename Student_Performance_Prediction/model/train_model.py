import pickle
from sklearn.linear_model import LogisticRegression
from utils.preprocess import preprocess_data

X_train, X_test, y_train, y_test = preprocess_data("../dataset/student_data.csv")

model = LogisticRegression()
model.fit(X_train, y_train)

with open("student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model trained and saved successfully")