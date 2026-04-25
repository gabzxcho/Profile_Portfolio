import streamlit as st

st.set_page_config(page_title="About - Jericho Tequillo", page_icon="🏫", layout="wide")

custom_css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    [data-testid="stAppViewContainer"] {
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
        font-size: 17px;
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

    .emoji1 { left: 20%; animation-delay: 1s; }
    .emoji2 { left: 60%; animation-delay: 3s; }
    .emoji3 { left: 85%; animation-delay: 5s; }

</style>

<div class="floating-emoji emoji1">📖</div>
<div class="floating-emoji emoji2">🏛️</div>
<div class="floating-emoji emoji3">🏆</div>
"""

st.markdown(custom_css, unsafe_allow_html=True)

# MAIN CONTENT
st.title("🧑‍💻 ABOUT ME")

st.title("🎓 EDUCATION")
st.subheader("Bachelor of Science in Computer Science")
st.write("**Dr. Emilio B. Espinosa Sr. Memorial State College of Agriculture and Technology (DEBESMSCAT)**")

st.subheader("Senior High School")
st.write("**Dimasalang National High School** — Graduated with High Honors")
st.write("*Consistent Honor Student since Elementary*")

st.markdown("---")
st.title("🏅 LEADERSHIP & ACHIEVEMENTS")

st.subheader("🌟 Current Year")
st.write("**CASCSC Senator on Research Education and Publication**")
st.write("Advocating for academic excellence and supporting student research initiatives within the College of Arts and Sciences.")

st.subheader("🌟 Second Year College")
st.write("**Dean's Lister** (First & Second Semester)")
st.write("**DISCSS Business Manager**")
st.write("Handled financial responsibilities and student organizational management with integrity.")

st.subheader("🌟 First Year College")
st.write("**NSTPSA Business Manager**")
st.write("**Champion (1st Place) - Folk Dance** | *Damgolympics 2024*")
st.write("Demonstrated cultural pride, teamwork, and dedication in the university sports and cultural festival.")

st.subheader("🌟 Future Milestones")
st.write("*[  Soon to be a Tutubi 🐉]*")