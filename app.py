
import streamlit as st
import pickle
import nltk
import string
import html

from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer


# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="SpamGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ================= NLTK SETUP =================

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

ps = PorterStemmer()
stop_words = set(stopwords.words("english"))


# ================= TEXT PREPROCESSING =================

def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)

    words = []

    for i in text:
        if i.isalnum():
            words.append(i)

    filtered = []

    for i in words:
        if i not in stop_words and i not in string.punctuation:
            filtered.append(i)

    stemmed = []

    for i in filtered:
        stemmed.append(ps.stem(i))

    return " ".join(stemmed)


# ================= LOAD MODEL =================

@st.cache_resource
def load_model():

    with open("vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)

    with open("model.pkl", "rb") as f:
        model = pickle.load(f)

    return vectorizer, model


try:
    tk, model = load_model()

except FileNotFoundError:
    st.error("Model files not found. Keep model.pkl and vectorizer.pkl in the project folder.")
    st.stop()


# ================= SESSION STATE =================

if "history" not in st.session_state:
    st.session_state.history = []

if "result" not in st.session_state:
    st.session_state.result = None


# ================= CUSTOM CSS =================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #080d1c, #11172d, #1b1235);
    color: white;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

#MainMenu, footer, header {
    visibility: hidden;
}

/* MAIN HEADING */

.main-heading {
    text-align: center;
    color: #bda7ff;
    font-size: 48px;
    font-weight: 850;
    margin-bottom: 5px;
}

.main-subtitle {
    text-align: center;
    color: #a5b0ca;
    font-size: 17px;
    margin-bottom: 40px;
}

/* FEATURE CARDS */

.feature-card {
    background: linear-gradient(145deg, #1b2540, #17162f);
    border: 1px solid #34375b;
    padding: 24px 15px;
    border-radius: 18px;
    text-align: center;
    min-height: 130px;
}

.feature-card h3 {
    color: #e5dcff;
    font-size: 18px;
}

.feature-card p {
    color: #9ca9c5;
    font-size: 13px;
}

/* SECTION TITLES */

.section-title {
    color: white;
    font-size: 25px;
    font-weight: 750;
    margin-top: 25px;
}

.section-subtitle {
    color: #9ca9c5;
    font-size: 14px;
}

/* TEXT AREA */

.stTextArea textarea {
    background: #151e35 !important;
    color: white !important;
    border: 1px solid #414b70 !important;
    border-radius: 15px !important;
    font-size: 16px !important;
    padding: 15px !important;
}

.stTextArea textarea:focus {
    border: 1px solid #9b7bff !important;
    box-shadow: 0 0 12px rgba(139,92,246,0.2) !important;
}

/* BUTTON */

.stButton button {
    width: 100%;
    border: none;
    border-radius: 12px;
    background: linear-gradient(90deg, #7148e8, #a855f7);
    color: white;
    font-size: 16px;
    font-weight: 700;
    padding: 14px;
    transition: 0.3s;
}

.stButton button:hover {
    background: linear-gradient(90deg, #8b5cf6, #c084fc);
    border: none;
    color: white;
}

/* RESULT CARDS */

.safe-card {
    background: linear-gradient(120deg, #103b35, #12332f);
    border: 1px solid #25b88c;
    border-radius: 18px;
    padding: 27px;
    text-align: center;
    margin-top: 25px;
}

.spam-card {
    background: linear-gradient(120deg, #431d32, #301b34);
    border: 1px solid #ed547b;
    border-radius: 18px;
    padding: 27px;
    text-align: center;
    margin-top: 25px;
}

.safe-card h2 {
    color: #48e0ae;
}

.spam-card h2 {
    color: #ff7896;
}

.safe-card p, .spam-card p {
    color: #e1e6f2;
}

/* HISTORY */

.history-card {
    background: #171f36;
    border: 1px solid #343b59;
    border-radius: 12px;
    padding: 15px;
    margin: 10px 0;
    color: white;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #7885a5;
    padding-top: 45px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ================= HEADER =================

st.markdown("""
<h1 class="main-heading">🛡️ SpamGuard AI</h1>
<p class="main-subtitle">
Intelligent NLP-Based SMS Spam Detection System
</p>
""", unsafe_allow_html=True)


# ================= FEATURE CARDS =================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>🧠 NLP Technology</h3>
        <p>Smart text preprocessing and analysis</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>🤖 ML Detection</h3>
        <p>Machine learning based classification</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>🔐 Smart Protection</h3>
        <p>Identify potentially suspicious messages</p>
    </div>
    """, unsafe_allow_html=True)


# ================= MESSAGE ANALYZER =================

st.markdown(
    '<div class="section-title">📩 Message Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="section-subtitle">
Paste your SMS below and let SpamGuard AI analyze it.
</div>
""", unsafe_allow_html=True)


input_sms = st.text_area(
    "Your message",
    placeholder="Example: Congratulations! You have won a free prize. Claim now...",
    height=160
)


# ================= PREDICTION =================

if st.button("🔍 SCAN MESSAGE"):

    if not input_sms.strip():

        st.warning("Please enter a message first.")
        st.session_state.result = None

    else:

        with st.spinner("AI is analyzing your message..."):

            transformed_sms = transform_text(input_sms)

            vector_input = tk.transform([transformed_sms])

            prediction = model.predict(vector_input)[0]

            confidence = None

            if hasattr(model, "predict_proba"):

                probabilities = model.predict_proba(vector_input)[0]

                confidence = float(max(probabilities)) * 100

            st.session_state.result = {
                "prediction": int(prediction),
                "confidence": confidence,
                "message": input_sms
            }

            st.session_state.history.insert(
                0,
                {
                    "message": input_sms,
                    "result": "SPAM" if prediction == 1 else "SAFE"
                }
            )


# ================= RESULT DISPLAY =================

if st.session_state.result is not None:

    result = st.session_state.result

    if result["prediction"] == 1:

        st.markdown("""
        <div class="spam-card">
            <h2>⚠️ SPAM MESSAGE DETECTED</h2>
            <p>This message has been classified as suspicious.</p>
            <p>Be careful before clicking links or sharing personal information.</p>
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class="safe-card">
            <h2>✅ MESSAGE CLASSIFIED AS NOT SPAM</h2>
            <p>This message has been classified as non-spam by the model.</p>
            <p>Always remain careful with unknown links and senders.</p>
        </div>
        """, unsafe_allow_html=True)

    if result["confidence"] is not None:

        st.markdown("### 🎯 Model Prediction Confidence")

        st.progress(result["confidence"] / 100)

        st.write(
            "Confidence: {:.2f}%".format(result["confidence"])
        )


# ================= HISTORY =================

st.markdown("---")

st.markdown(
    '<div class="section-title">📊 Recent Scan History</div>',
    unsafe_allow_html=True
)

if st.session_state.history:

    for item in st.session_state.history[:5]:

        icon = "🚨" if item["result"] == "SPAM" else "✅"

        safe_message = html.escape(item["message"][:120])

        st.markdown(
            f"""
            <div class="history-card">
                {icon} <b>{item["result"]}</b><br>
                {safe_message}
            </div>
            """,
            unsafe_allow_html=True
        )

else:

    st.info("Your scanned messages will appear here.")


# ================= CLEAR HISTORY =================

if st.session_state.history:

    if st.button("🗑️ CLEAR HISTORY"):

        st.session_state.history = []
        st.session_state.result = None

        st.rerun()


# ================= FOOTER =================

st.markdown("""
<div class="footer">
    <p>🛡️ SpamGuard AI | NLP & Machine Learning Project</p>
    <p>Designed with ❤️ by Shreshtha</p>
</div>
""", unsafe_allow_html=True)
