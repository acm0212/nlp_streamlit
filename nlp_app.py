import streamlit as st
import re
import nltk

from nltk.stem.wordnet import WordNetLemmatizer
from textblob import TextBlob

# download needed NLTK resources
nltk.download("wordnet")
nltk.download("omw-1.4")

# title and instructions
st.title("NLP Sentiment Analyzer")
st.subheader("Enter text below and click Analyze")

# text area for user input
text_input = st.text_area("Text for sentiment analysis")

# analyze button
if st.button("Analyze"):
    if text_input.strip() == "":
        st.warning("Please enter some text before analyzing.")
    else:
        # clean the text
        text = text_input
        text = re.sub(r"[^A-Za-z0-9]", " ", text)
        text = re.sub(r"\'s", " ", text)
        text = re.sub(r"http\S+", " link ", text)
        text = re.sub(r"\b\d+(?:\.\d+)?\s+", "", text)

        # split and lemmatize
        text = text.split()
        lemmatizer = WordNetLemmatizer()
        lemmatized_words = [lemmatizer.lemmatize(word) for word in text]
        text = " ".join(lemmatized_words)

        # sentiment analysis
        blob = TextBlob(text)
        result = blob.sentiment.polarity

        # display sentiment result
        if result > 0:
            custom_emoji = ":blush:"
            st.success("Happy : {}".format(custom_emoji))
        elif result < 0:
            custom_emoji = ":disappointed:"
            st.warning("Sad : {}".format(custom_emoji))
        else:
            custom_emoji = ":confused:"
            st.info("Confused : {}".format(custom_emoji))

        st.success("Polarity Score is: {}".format(result))