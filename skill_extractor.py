import re
SKILLS = [
    "python", "java", "c", "c++", "sql",
    "machine learning", "artificial intelligence",
    "data science", "deep learning",
    "cloud computing", "aws", "azure",
    "html", "css", "javascript", "react",
    "flask", "django"
]

def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    return list(set(found_skills))  # remove duplicates


def extract_experience(text):
    text = text.lower()

    # numeric years
    match = re.search(r'(\d+)\s*(years|year)', text)
    if match:
        return int(match.group(1))

    # internship handling
    if "internship" in text or "intern" in text:
        return 1

    return 0
def extract_education(text):
    text = text.lower()

    if "phd" in text:
        return "PhD"
    elif "m.tech" in text or "mtech" in text or "master" in text:
        return "Postgraduate"
    elif "b.tech" in text or "b.e" in text or "bachelor" in text:
        return "Undergraduate"
    else:
        return "Unknown"
