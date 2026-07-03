import re
import string

from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()


def remove_html(text):
    return re.sub(r"<.*?>", "", text)


def remove_url(text):
    return re.sub(r"http\S+|www\S+", "", text)


def remove_punctuation(text):
    return text.translate(str.maketrans("", "", string.punctuation))

def lemmatize_text(text):
    words = text.split()
    words = [lemmatizer.lemmatize(word) for word in words]
    return " ".join(words)

def clean_text(text):
    text = text.lower()
    text = remove_html(text)
    text = remove_url(text)
    text = remove_punctuation(text)
    text = lemmatize_text(text)

    return text