import streamlit as st

st.set_page_config(page_title="Academic Portfolio - Jericho Tequillo", page_icon="🎓", layout="wide")

custom_css = """
<style>
    /* Clean, professional font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    /* Light Blue Background */
    [data-testid="stAppViewContainer"], .stApp {
        background: linear-gradient(135deg, #e0f7fa 0%, #81d4fa 100%);
        color: #0d47a1;
        overflow: hidden;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #b3e5fc;
    }

    /* Center ALL titles */
    h1, h2, h3 {
        text-align: center;
        color: #002171 !important;
        font-weight: 600;
    }

    /* Clean text styling */
    p {
        text-align: center;
        font-size: 18px;
        color: #000000;
        line-height: 1.6;
    }

    /* Floating Emojis Animation */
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

    .emoji1 { left: 10%; animation-delay: 0s; }
    .emoji2 { left: 30%; animation-delay: 2s; }
    .emoji3 { left: 60%; animation-delay: 4s; }
    .emoji4 { left: 80%; animation-delay: 6s; }
    .emoji5 { left: 50%; animation-delay: 8s; }

    /* White Buttons */
    .stButton>button {
        background-color: #ffffff !important;
        border: 2px solid #002171 !important;
        color: #002171 !important;
        font-weight: bold;
        transition: 0.3s;
        border-radius: 8px;
    }

    .stButton>button:hover {
        box-shadow: 0 4px 10px rgba(0, 33, 113, 0.3);
        transform: scale(1.05);
    }
</style>

<div class="floating-emoji emoji1">🎓</div>
<div class="floating-emoji emoji2">📚</div>
<div class="floating-emoji emoji3">💡</div>
<div class="floating-emoji emoji4">🏅</div>
<div class="floating-emoji emoji5">📝</div>
"""

# Inject CSS
st.markdown(custom_css, unsafe_allow_html=True)

# --- MAIN CONTENT ---
st.title("🎓 ACADEMIC PORTFOLIO 🎓")

st.title("🙋‍♂️ JERICHO GABRIEL P. TEQUILLO")
st.subheader("🧑‍💻 Bachelor of Science in Computer Science")
st.subheader("🏫 Dr. Emilio B. Espinosa Sr. Memorial State College of Agriculture and Technology (DEBESMSCAT)")

st.markdown("---")
st.title("📔 ACADEMIC & LEADERSHIP SUMMARY")

st.write("""
**I am Jericho Gabriel P. Tequillo**, a dedicated and ambitious student pursuing a Bachelor of Science in Computer Science at DEBESMSCAT. I have been a consistent honor student since elementary and senior high school, graduating with High Honors during my last year at Dimasalang National High School.
""")

st.write("""
Throughout my early college years, I have proven to be a consistent student leader. In my first year, I was appointed as the NSTPSA Business Manager and proudly secured 1st Place in Folk Dance during the Damgolympics 2024. In my second year, I took on the role of DISCSS Business Manager while maintaining academic excellence as a Dean's Lister for both the First and Second Semesters. 
""")

st.write("""
Currently, I serve as the College of Arts and Sciences College Student Council (CASCSC) Senator on Research Education and Publication. I remain deeply motivated to continue studying, striving for excellence, and shaping myself into a highly skilled professional in the future.
""")

st.write("""
**🏆 Additional Achievements:**
* [Folk Dance 2nd Placer - Dimasalang Folk Dance Competition - 2018 - 2019]]     
* [Academic Excellence Awards - 2022-2023]
* [Folk Dance Champion - Damgolympics 2024]
* [GDF Season 3, 6th Class Placer]
""")