# 🎓 Campus Placement Salary Predictor

## Project Overview

This project predicts the expected salary package (LPA) of students based on academic performance, technical skills, internships, projects, and specialization using Machine Learning.

## Dataset

* 20,000 student records
* 25 features
* Target Variable: Salary_LPA

## Features Used

* CGPA
* DSA Problems Solved
* Internships
* Certifications
* Projects Count
* Communication Skills
* Aptitude Score
* LeetCode Rating
* GitHub Contributions
* AI/ML Skill Level
* Resume Score
* Mock Interview Score
* College Tier
* Specialization
* Gender

## Models Implemented

* Linear Regression
* Random Forest Regressor
* XGBoost Regressor

## Best Model Performance

| Metric   | Value    |
| -------- | -------- |
| R² Score | 0.347    |
| MAE      | 1.64 LPA |
| RMSE     | 2.05 LPA |

## Key Insights

* AI/ML Skill Level is the strongest salary driver.
* Internship experience significantly improves salary outcomes.
* CGPA remains a major factor in compensation.
* Certifications alone have limited impact.

## Explainability

SHAP analysis was used to identify the most influential features affecting salary predictions.

## Tech Stack

* Python
* Pandas
* NumPy
* Scikit-Learn
* XGBoost
* SHAP
* Streamlit

## Deployment

The project is deployed as an interactive Streamlit application where users can enter student attributes and receive predicted salary packages.

## Author

Kabir Banga

## Project link

https://packageprediction-5d7cpp2kkspxqpsfp3x7ag.streamlit.app/