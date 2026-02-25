import streamlit as st
import random

st.set_page_config(page_title="Future Growth Intelligence", layout="wide")

# ---------------- THEME ----------------
theme = st.sidebar.radio("Theme Mode", ["Light Professional", "Dark Modern"])

if theme == "Dark Modern":
    st.markdown("""
    <style>
    .stApp{
        background: linear-gradient(135deg,#0f172a,#020617,#1e293b);
        color:white;
    }
    </style>
    """, unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("🚀 Future Growth Intelligence System")

# ---------------- SIDEBAR CHATBOT ----------------
st.sidebar.subheader("🤖 AI Career Chatbot")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.sidebar.text_input("Ask Career / Study / Future Questions")

# Simple AI responses
responses = [
    "Focus on skill building and consistency.",
    "Reduce distractions and increase practical learning.",
    "Build portfolio projects for better career growth.",
    "Practice daily instead of studying only theory.",
    "Network with professionals in your field."
]

if st.sidebar.button("Send"):
    if user_input:
        reply = random.choice(responses)

        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("AI", reply))

# Show Chat History
for role,text in st.session_state.chat_history:
    if role == "You":
        st.sidebar.write(f"🧑‍💻 You: {text}")
    else:
        st.sidebar.write(f"🤖 AI: {text}")

# ---------------- MAIN DASHBOARD ----------------
st.subheader("Lifestyle & Career Intelligence Dashboard")

user_id = st.text_input("Enter User ID")

study = st.slider("Study Hours",0,10,5)
skills = st.slider("Skill Hours",0,10,4)
sleep = st.slider("Sleep Hours",0,10,7)
distraction = st.slider("Distraction Hours",0,10,3)

score = (study*10)+(skills*15)+(sleep*5)-(distraction*8)
probability = max(min(score/1.5,100),0)

st.metric("Growth Probability",f"{round(probability)} %")

if probability > 70:
    st.success("You are on strong growth path")
elif probability > 40:
    st.warning("Increase skill practice")
else:
    st.error("High risk of distraction")

st.progress(probability/100)

# ---------------- CAREER INPUT ----------------
dream = st.text_input("Dream Profession")

if dream:
    st.info(f"AI suggests consistent practice to achieve {dream}")

# ---------------- PDF DOWNLOAD ----------------
import datetime
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch

def generate_pdf():

    file_name = f"{user_id}_Report.pdf"
    doc = SimpleDocTemplate(file_name,pagesize=A4)

    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("Future Growth Report",styles["Title"]))
    elements.append(Spacer(1,0.3*inch))

    elements.append(Paragraph(f"User ID: {user_id}",styles["Normal"]))
    elements.append(Paragraph(f"Score: {round(probability)}%",styles["Normal"]))

    doc.build(elements)
    return file_name

if user_id:
    if st.button("Generate PDF Report"):
        pdf_file = generate_pdf()

        with open(pdf_file,"rb") as f:
            st.download_button(
                "Download PDF",
                data=f,
                file_name=pdf_file,
                mime="application/pdf"
            )