from flask import Flask, render_template, request
from resume_parser import extract_text_from_docx
from skill_extractor import extract_skills, extract_experience, extract_education
from model import train_model, calculate_score
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    score = None

    if request.method == "POST":
        file = request.files["resume"]
        file_path = os.path.join("resumes", file.filename)
        file.save(file_path)

        text = extract_text_from_docx(file_path)

        skills = extract_skills(text)
        experience = extract_experience(text)
        education = extract_education(text)

        education_map = {"Unknown": 0, "Undergraduate": 1, "Postgraduate": 2}
        features = [[len(skills), experience, education_map.get(education, 0)]]

        model = train_model()
        result = model.predict(features)[0]
        score = calculate_score(skills, experience, education)

    return render_template("index.html", result=result, score=score)

app.run(debug=True)
