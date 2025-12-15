from resume_parser import extract_text_from_docx
from skill_extractor import extract_skills, extract_experience, extract_education
from model import train_model, calculate_score

resume_path = "resumes/resume1.docx"

text = extract_text_from_docx(resume_path)

skills = extract_skills(text)
experience = extract_experience(text)
education = extract_education(text)

education_map = {
    "Unknown": 0,
    "Undergraduate": 1,
    "Postgraduate": 2,
    "PhD": 3
}

features = [[len(skills), experience, education_map.get(education, 0)]]

model = train_model()
result = model.predict(features)[0]

score = calculate_score(skills, experience, education)

print("Extracted Skills:", skills)
print("Experience (Years):", experience)
print("Education Level:", education)
print("Verification Result:", result)
print("Verification Score:", score, "/ 100")
