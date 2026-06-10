import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import KNeighborsClassifier

data = pd.read_csv("dataset/faq.csv")

X = data["question"]
y = data["answer"]

vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

model = KNeighborsClassifier(n_neighbors=1)
model.fit(X_vec, y)

joblib.dump(model, "chatbot_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("Chatbot model trained successfully!")