import streamlit as st

from predict import predict_review


st.set_page_config(
    page_title="Movie Sentiment Analysis",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 Movie Sentiment Analysis")

st.markdown("""
This application uses a **Linear SVM** model with **TF-IDF** features
to predict whether a movie review is **Positive** or **Negative**.
""")
st.sidebar.title("🤖 About")

st.sidebar.write("""
**Model**
- Linear SVM

**Vectorizer**
- TF-IDF

**Dataset**
- IMDB Movie Reviews

**Accuracy**
- 89.6%
""")

st.divider()

st.caption("Built with ❤️ using Scikit-Learn & Streamlit")

example = st.selectbox(

    "🎬 Try an example",

    [

        "",

        "This movie was absolutely amazing!",

        "Worst movie I have ever watched.",

        "The acting was fantastic and I loved every scene.",

        "Terrible plot and boring characters."

    ]

)

if example:

    review = example

review = st.text_area(
    "📝 Enter your movie review:",
    height=180,
    placeholder="Type your review here..."
)

col1, col2 = st.columns(2)

with col1:
    predict = st.button("🚀 Predict")

with col2:
    clear = st.button("🧹 Clear")

if clear:
    st.rerun()

if predict:

    if review.strip():

        prediction = predict_review(review)

        st.divider()

        st.subheader("Prediction")

        if "Positive" in prediction:
            st.success("😊 Positive Review")

        else:
            st.error("😟 Negative Review")

    else:

        st.warning("⚠ Please enter a review.")