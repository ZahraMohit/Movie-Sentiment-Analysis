# 🎬 Movie Sentiment Analysis using Machine Learning

A complete end-to-end Natural Language Processing (NLP) project that predicts whether a movie review is **Positive** or **Negative** using a **Linear Support Vector Machine (Linear SVM)** and **TF-IDF** feature extraction.

The project includes data preprocessing, model training, evaluation, serialization, and deployment through a **Streamlit** web application.

---

## 🚀 Demo

<p align="center">
  <img src="screenshots/app.png" width="900">
</p>

---

## 📌 Features

- ✅ Text preprocessing
- ✅ HTML tag removal
- ✅ URL removal
- ✅ Punctuation removal
- ✅ Stopword removal
- ✅ Lemmatization
- ✅ TF-IDF Vectorization
- ✅ Linear SVM Classification
- ✅ Interactive Streamlit Web App
- ✅ Ready for Deployment

---

## 📂 Dataset

**IMDb Movie Reviews Dataset**

- Around **50,000** movie reviews
- Binary Sentiment Classification
- Balanced Dataset

Classes:

- Positive 😊
- Negative 😟

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- NLTK
- Scikit-Learn
- Joblib
- Streamlit

---

## 📖 Project Pipeline

```text
Movie Review
      │
      ▼
Text Cleaning
      │
      ▼
Stopwords Removal
      │
      ▼
Lemmatization
      │
      ▼
TF-IDF Vectorizer
      │
      ▼
Linear SVM
      │
      ▼
Prediction
```

---

## 🧹 Text Preprocessing

The preprocessing pipeline includes:

- Convert text to lowercase
- Remove HTML tags
- Remove URLs
- Remove punctuation
- Remove stopwords
- Lemmatization

Example

**Input**

```text
This movie was AMAZING!!!
```

↓

**Processed**

```text
movie amazing
```

---

## 🤖 Machine Learning Models

Several models were implemented and compared.

| Model | Accuracy |
|--------|----------|
| Logistic Regression | **89.4%** |
| Linear SVM | **89.6%** |
| LSTM | ~85% |

**Final Model:** ✅ Linear SVM

---

## 📊 Model Performance

Accuracy

```text
89.6%
```

Classification Report

```text
Precision: 0.90
Recall:    0.90
F1-score:  0.90
```

---

## 📸 Application

The trained model was deployed using **Streamlit**.

Users can:

- Enter any movie review
- Click **Predict**
- Receive instant sentiment prediction

Example

Positive Review

```text
This movie was amazing.
```

↓

```text
😊 Positive
```

Negative Review

```text
Worst movie ever.
```

↓

```text
😟 Negative
```

---

## 📁 Project Structure

```text
Movie-Sentiment-Analysis/
│
├── app.py
├── predict.py
├── preprocess.py
├── download_nltk.py
│
├── linear_svm_model.pkl
├── tfidf_vectorizer.pkl
│
├── requirements.txt
├── README.md
│
├── screenshots/
│     └── app.png
│
└── notebook.ipynb
```

---

## ⚙ Installation

Clone the repository

```bash
git clone https://github.com/ZahraMohit/Movie-Sentiment-Analysis.git
```

Move into the project directory

```bash
cd Movie-Sentiment-Analysis
```

Install dependencies

```bash
pip install -r requirements.txt
```

Download NLTK resources

```bash
python download_nltk.py
```

Run the application

```bash
streamlit run app.py
```

---

## 🎯 Future Improvements

- Fine-tuning BERT
- Transformer-based models
- Confidence score visualization
- Docker support
- Cloud deployment
- CI/CD pipeline

---

## 👩‍💻 Author

**Zahra**

Machine Learning & AI Enthusiast

Passionate about building practical AI applications in healthcare, sustainability, and NLP.

---

⭐ If you like this project, consider giving it a star!