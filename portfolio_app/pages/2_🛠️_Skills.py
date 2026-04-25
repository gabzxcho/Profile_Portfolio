import streamlit as st

st.set_page_config(page_title="Skills - Jericho Tequillo", page_icon="💡", layout="wide")

custom_css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #e0f7fa 0%, #81d4fa 100%);
        color: #000000;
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
        font-size: 17px;
        color: #111;
    }

    /* Floating Emojis */
    .floating-emoji {
        position: fixed;
        font-size: 35px;
        opacity: 0.6;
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
    .emoji2 { left: 45%; animation-delay: 3s; }
    .emoji3 { left: 75%; animation-delay: 1s; }

    /* Progress Bar Theme */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #0277bd, #002171) !important;
    }

</style>

<div class="floating-emoji emoji1">💻</div>
<div class="floating-emoji emoji2">📊</div>
<div class="floating-emoji emoji3">🤝</div>
"""

st.markdown(custom_css, unsafe_allow_html=True)

# --- MAIN CONTENT ---
st.title("🛠️ CORE SKILLS & COMPETENCIES")

st.subheader("🗣️ Leadership & Organizational Management")
st.write("Experienced in handling financial operations and strategic planning as a Business Manager for both NSTPSA and DISCSS. Currently driving initiatives as a CASCSC Senator.")

st.subheader("📚 Research & Academic Excellence")
st.write("Strong foundation in academic research and publication, maintaining a high standard of education as a consistent Dean's Lister and honor student.")

st.subheader("🎭 Event Coordination & Performing Arts")
st.write("Demonstrated ability to balance academics with extracurriculars, highlighted by winning 1st Place in Folk Dance during the Damgolympics 2024.")

st.subheader("💻 Technical Aptitude (Computer Science)")
st.write("Developing strong analytical, problem-solving, and programming skills to become a well-rounded tech professional.")

st.markdown("---")
# --- SKILL METRICS ---
st.subheader("Leadership & Collaboration")
st.progress(95)

st.subheader("Academic Research & Writing")
st.progress(90)

st.subheader("Financial Management & Organization")
st.progress(85)

st.subheader("Technical IT Skills")
st.progress(80)

st.subheader("Public Speaking & Presentation")
st.progress(85)