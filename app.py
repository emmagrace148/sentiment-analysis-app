import streamlit as st
from textblob import TextBlob
import pandas as pd

st.title("AI Sentiment Analysis")

if "history" not in st.session_state:
    st.session_state.history = []

review = st.text_area("Enter a customer review:")

if st.button("Analyze Sentiment"):

    analysis = TextBlob(review)

    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive 😊"

    elif polarity < 0:
        sentiment = "Negative 😡"

    else:
        sentiment = "Neutral 😐"

    confidence = abs(polarity) * 100

    st.subheader("Prediction:")
    st.write(sentiment)

    st.subheader("Confidence Score:")
    st.progress(abs(polarity))
    st.write(f"{confidence:.1f}%")

    st.session_state.history.append({
        "Review": review,
        "Sentiment": sentiment,
        "Confidence": f"{confidence:.1f}%",
        "Polarity": round(polarity, 4),
    })

if st.session_state.history:
    st.subheader("Session History:")
    df = pd.DataFrame(st.session_state.history)
    st.dataframe(df, use_container_width=True)
