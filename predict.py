import joblib

from preprocess import clean_text


# Load trained objects
vectorizer = joblib.load("tfidf_vectorizer.pkl")
model = joblib.load("linear_svm_model.pkl")


def predict_review(review):

    # 1. Preprocess
    review = clean_text(review)

    # 2. Vectorize
    review_vector = vectorizer.transform([review])

    # 3. Predict
    prediction = model.predict(review_vector)[0]

    # 4. Convert to text
    if prediction == "positive":
        return "Positive 😊"
    else:
        return "Negative 😟"