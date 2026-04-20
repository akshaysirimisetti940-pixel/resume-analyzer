import streamlit as st
from PyPDF2 import PdfReader

# 🎨 CSS (direct ga)
st.markdown("""
<style>
body {
    background-color: #0E1117;
}
h1 {
    color: #4CAF50;
    text-align: center;
}
button {
    background-color: #4CAF50 !important;
    color: white !important;
    border-radius: 10px !important;
    height: 3em;
    width: 100%;
    font-size: 18px;
}
button:hover {
    background-color: #45a049 !important;
}
.result-box {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 10px;
    margin-top: 20px;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# 🧠 UI
st.title("🚀 AI Resume Analyzer")
st.write("Upload your resume and get instant feedback")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type="pdf")

# 📄 Extract text
def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# 🤖 Analyze logic
def analyze_resume(text):
    text = text.lower()

    score = 0
    skills = []

    if "python" in text:
        skills.append("Python")
        score += 2
    if "java" in text:
        skills.append("Java")
        score += 2
    if "sql" in text:
        skills.append("SQL")
        score += 2
    if "machine learning" in text:
        skills.append("Machine Learning")
        score += 2
    if "project" in text:
        score += 1
    if "internship" in text:
        score += 2

    if len(text) > 1000:
        score += 1
    if len(text) > 2000:
        score += 1

    score = min(score, 10)

    if score >= 8:
        level = "Excellent"
    elif score >= 5:
        level = "Good"
    else:
        level = "Needs Improvement"

    return f"""
<b>Skills:</b> {", ".join(skills) if skills else "Basic"} <br><br>
<b>Level:</b> {level} <br><br>
<b>Score:</b> {score}/10 <br><br>
<b>Suggestions:</b><br>
- Add more projects<br>
- Add internships<br>
- Improve formatting
"""

# 🚀 Main logic
if uploaded_file:
    text = extract_text(uploaded_file)

    if st.button("🔍 Analyze Resume"):
        result = analyze_resume(text)

        st.subheader("Analysis Result")
        st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)
        