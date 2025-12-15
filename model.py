from sklearn.tree import DecisionTreeClassifier

def train_model():
    # Training data: [skills_count, experience_years, education_level]
    X = [
        [3, 2, 1],   # Genuine
        [10, 0, 0],  # Fake
        [6, 1, 1],   # Suspicious
        [2, 0, 0],   # Fake
        [7, 3, 1]    # Genuine
    ]

    # Labels
    y = [
        "Genuine",
        "Fake",
        "Suspicious",
        "Fake",
        "Genuine"
    ]

    model = DecisionTreeClassifier()
    model.fit(X, y)

    return model
from sklearn.tree import DecisionTreeClassifier

def train_model():
    X = [
        [3, 2, 1],
        [10, 0, 0],
        [6, 1, 1],
        [2, 0, 0],
        [7, 3, 1]
    ]

    y = [
        "Genuine",
        "Fake",
        "Suspicious",
        "Fake",
        "Genuine"
    ]

    model = DecisionTreeClassifier()
    model.fit(X, y)
    return model

def calculate_score(skills, experience, education):
    score = 0

    # Skills
    if len(skills) >= 6:
        score += 35
    elif len(skills) >= 4:
        score += 25

    # Experience
    if experience >= 2:
        score += 30
    elif experience == 1:
        score += 20

    # Education
    if education == "Undergraduate":
        score += 25
    elif education == "Postgraduate":
        score += 30

    return min(score, 100)
