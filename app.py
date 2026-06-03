import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Campus Placement Salary Predictor",
    page_icon="🎓",
    layout="wide"
)

# Load model and columns
model = joblib.load("salary_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")

st.sidebar.success("Model: Linear Regression")
st.sidebar.info("Dataset: 20,000 Student Records")


st.title("🎓 Campus Placement Salary Predictor")
st.markdown("""
Predict expected placement salary packages using academic performance,
internships, technical skills, and specialization.
""")
# -------------------------
# Academic Profile
# -------------------------

st.header("Academic Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 18, 30, 21)
    cgpa = st.slider("CGPA", 0.0, 10.0, 8.0)
    internships = st.slider("Internships", 0, 10, 2)
    certifications = st.slider("Certifications", 0, 20, 5)
    projects = st.slider("Projects Count", 0, 20, 5)

with col2:
    dsa = st.slider("DSA Problems Solved", 0, 1000, 200)
    leetcode = st.slider("LeetCode Rating", 0, 3000, 1200)
    github = st.slider("GitHub Contributions", 0, 1000, 200)
    hackathons = st.slider("Hackathons Participated", 0, 20, 2)

# -------------------------
# Skills
# -------------------------

st.header("Skills Assessment")

col3, col4 = st.columns(2)

with col3:
    communication = st.slider("Communication Skills", 1, 10, 5)
    aptitude = st.slider("Aptitude Test Score", 1, 100, 60)
    ai_ml = st.slider("AI/ML Skill Level", 1, 10, 5)

with col4:
    system_design = st.slider("System Design Knowledge", 1, 10, 5)
    resume_score = st.slider("Resume Score", 1, 100, 70)
    mock_interview = st.slider("Mock Interview Score", 1, 100, 70)

# -------------------------
# Profile Information
# -------------------------

st.header("Profile Details")

gender = st.selectbox(
    "Gender",
    ["Female", "Male", "Other"]
)

college_tier = st.selectbox(
    "College Tier",
    ["Tier 1", "Tier 2", "Tier 3"]
)

specialization = st.selectbox(
    "Specialization",
    [
        "Electrical",
        "Civil",
        "Computer Science",
        "Data Science",
        "Electronics",
        "Information Technology",
        "Mechanical"
    ]
)

# -------------------------
# Prediction
# -------------------------

if st.button("Predict Salary Package"):

    data = pd.DataFrame(
        0,
        index=[0],
        columns=feature_columns
    )

    # Numeric features
    data["Age"] = age
    data["CGPA"] = cgpa
    data["DSA_Problems_Solved"] = dsa
    data["Internships"] = internships
    data["Certifications"] = certifications
    data["Projects_Count"] = projects
    data["Communication_Skills"] = communication
    data["Aptitude_Test_Score"] = aptitude
    data["LeetCode_Rating"] = leetcode
    data["GitHub_Contributions"] = github
    data["Hackathons_Participated"] = hackathons
    data["AI_ML_Skill_Level"] = ai_ml
    data["System_Design_Knowledge"] = system_design
    data["Resume_Score"] = resume_score
    data["Mock_Interview_Score"] = mock_interview

    # Gender
    if gender == "Male":
        data["Gender_Male"] = 1
    elif gender == "Other":
        data["Gender_Other"] = 1

    # College Tier
    if college_tier == "Tier 2":
        data["College_Tier_Tier 2"] = 1
    elif college_tier == "Tier 3":
        data["College_Tier_Tier 3"] = 1

    # Specialization
    spec_col = f"Specialization_{specialization}"

    if spec_col in data.columns:
        data[spec_col] = 1

    prediction = model.predict(data)[0]

    if prediction < 8:
        category = "Low Package"
    elif prediction < 15:
        category = "Medium Package"
    else:
        category = "High Package"

    st.info(f"Package Category: {category}")

    st.success(
        f"🎉 Predicted Salary Package: ₹{prediction:.2f} LPA"
    )

    st.metric(
        "Expected Package",
        f"{prediction:.2f} LPA"
    )

st.markdown("---")
st.caption("Built by Kabir Banga | Machine Learning Project")