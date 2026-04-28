import streamlit as st
st.markdown(
    """
    <style>
    .stApp {
        background-color: #d4edda;
    }
    </style>
    """,
    unsafe_allow_html=True
)
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from heapq import nlargest
from transformers import pipeline

# Download NLTK resources
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

# Download required NLTK resources safely
import nltk

resources = ['punkt', 'punkt_tab', 'stopwords']

for resource in resources:
    try:
        nltk.data.find(resource)
    except LookupError:
        nltk.download(resource)

st.set_page_config(page_title="AI Policy System", layout="wide")
st.title("AI Policy Summarisation & Scenario Generator")

# -------------------------------------------------------
# LOAD MODEL (NO text2text-generation ANYWHERE)
# -------------------------------------------------------

@st.cache_resource
def load_generator():
    return pipeline(
        "text-generation",   # ✅ THIS IS CORRECT
        model="gpt2"         # ✅ Stable lightweight model
    )

generator = load_generator()

# -------------------------------------------------------
# PREPROCESS
# -------------------------------------------------------

def preprocess(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^a-zA-Z0-9., ]', '', text)
    return text

# -------------------------------------------------------
# SUMMARISATION
# -------------------------------------------------------

def summarize(text, ratio=0.25):

    sentences = sent_tokenize(text)
    stop_words = set(stopwords.words("english"))

    word_freq = {}

    for word in word_tokenize(text.lower()):
        if word not in stop_words and word.isalnum():
            word_freq[word] = word_freq.get(word, 0) + 1

    sentence_scores = {}

    for sentence in sentences:
        for word in word_tokenize(sentence.lower()):
            if word in word_freq:
                sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_freq[word]

    select_length = max(1, int(len(sentences) * ratio))
    summary_sentences = nlargest(select_length, sentence_scores, key=sentence_scores.get)

    return " ".join(summary_sentences)

# -------------------------------------------------------
# SCENARIOS
# -------------------------------------------------------

SCENARIOS = {
    "Budget Crisis":
        "Government is under severe budget constraints. Focus on essential and low-cost services.",

    "Rural Inclusion":
        "Government aims to improve digital access for rural communities.",

    "Cybersecurity Threat":
        "Government must strengthen cybersecurity and protect digital systems."
}

# -------------------------------------------------------
# GENERATION
# -------------------------------------------------------

def generate(summary, scenario):

    prompt = f"""
Policy Summary:
{summary}

Scenario:
{scenario}

Write a formal government policy draft including:
- Objectives
- Key Measures
- Implementation Strategy
"""

    output = generator(
        prompt,
        max_length=400,
        do_sample=True,
        temperature=0.7
    )

    return output[0]["generated_text"]

# -------------------------------------------------------
# LAYOUT
# -------------------------------------------------------

left, right = st.columns(2)

# LEFT PANEL
with left:
    st.header("Policy Summarisation")

    policy_text = st.text_area("Paste Policy Text Here", height=300)

    if st.button("Generate Summary"):

        if policy_text.strip() == "":
            st.warning("Please paste a policy.")
        else:
            clean = preprocess(policy_text)
            summary = summarize(clean)

            st.session_state["summary"] = summary

            st.subheader("Summary")
            st.success(summary)

# RIGHT PANEL
with right:
    st.header("Scenario-Based Generation")

    if "summary" not in st.session_state:
        st.info("Generate summary first.")
    else:
        selected = st.selectbox("Select Scenario", list(SCENARIOS.keys()))

        if st.button("Generate Policy Draft"):
            draft = generate(
                st.session_state["summary"],
                SCENARIOS[selected]
            )

            st.subheader("Generated Draft")
            st.success(draft)