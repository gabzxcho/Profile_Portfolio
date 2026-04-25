import streamlit as st

st.set_page_config(page_title="Contact - Jericho Tequillo", page_icon="📬", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    [data-testid="stAppViewContainer"], .stApp {
        background: linear-gradient(135deg, #e0f7fa 0%, #81d4fa 100%);
        color: #000;
        overflow: hidden;
    }

    [data-testid="stSidebar"] {
        background-color: #b3e5fc;
    }

    h1, h2, h3 {
        text-align: center;
        color: #002171 !important;
    }

    p {
        text-align: center;
        color: #333;
    }

    /* Input Field Styling */
    [data-testid="stWidgetLabel"] p {
        color: #002171 !important;
        font-weight: bold;
        text-align: center;
    }

    div[data-baseweb="input"], div[data-baseweb="textarea"] {
        background: #ffffff !important;
        border: 2px solid #0277bd !important;
        border-radius: 8px !important;
    }

    input, textarea {
        color: #000 !important;
        text-align: center;
    }

    /* WHITE BUTTON WITH BLUE TEXT */
    .stButton>button {
        background-color: #ffffff !important;
        border: 2px solid #002171 !important;
        color: #002171 !important;
        font-weight: bold;
        width: 100%;
        transition: 0.3s;
        border-radius: 8px;
    }

    .stButton>button:hover {
        background-color: #f0f8ff !important;
        box-shadow: 0 4px 10px rgba(0, 33, 113, 0.2);
        transform: scale(1.02);
    }

    /* Floating Emojis */
    .floating-emoji {
        position: fixed;
        font-size: 35px;
        opacity: 0.5;
        animation: floatUp 12s linear infinite;
        z-index: 0;
    }

    @keyframes floatUp {
        0% { transform: translateY(100vh) rotate(0deg); opacity: 0; }
        10% { opacity: 0.6; }
        90% { opacity: 0.6; }
        100% { transform: translateY(-10vh) rotate(360deg); opacity: 0; }
    }

    .emoji1 { left: 15%; animation-delay: 0s; }
    .emoji2 { left: 50%; animation-delay: 3s; }
    .emoji3 { left: 80%; animation-delay: 1s; }

</style>

<div class="floating-emoji emoji1">✉️</div>
<div class="floating-emoji emoji2">📞</div>
<div class="floating-emoji emoji3">🤝</div>
""", unsafe_allow_html=True)

# CONTACT CONTENT
st.title("📬 GET IN TOUCH")
st.write("### Let's connect for academic collaborations and professional opportunities.")

with st.container():
    name = st.text_input("FULL NAME")
    email = st.text_input("EMAIL ADDRESS")
    message = st.text_area("YOUR MESSAGE")

    if st.button("SEND MESSAGE"):
        if name and email and message:
            st.balloons()
            st.success(f"✅ Message sent successfully! Thank you for reaching out, {name}.")
        else:
            st.error("⚠️ Please fill out all fields before submitting.")

st.markdown("---")

st.markdown("### 🌐 CONNECT WITH ME")
st.markdown("<div style='text-align:center'>", unsafe_allow_html=True)
st.write("🔗 [GitHub](https://github.com/gabzxcho/)")
st.write("🔗 [Facebook](https://www.facebook.com/jericho.tequillo)")
st.write("📞 **09503486029**")
st.markdown("</div>", unsafe_allow_html=True)