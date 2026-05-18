def calculate_match(jd_skills, resume_skills):
    
    if not jd_skills:
        return 0, [], []

    
    skill_weights = {
        "python": 2,
        "machine learning": 3,
        "deep learning": 3,
        "sql": 2,
        "data analysis": 2,
        "power bi": 1,
        "excel": 1
    }

    matched = []
    missing = []

    total_weight = 0
    matched_weight = 0

    for skill in jd_skills:
        weight = skill_weights.get(skill, 1)
        total_weight += weight

        if skill in resume_skills:
            matched.append(skill)
            matched_weight += weight
        else:
            missing.append(skill)

    score = (matched_weight / total_weight) * 100

    return round(score, 2), matched, missing

def generate_summary(matched, missing):
    
    if matched and missing:
        return f"Candidate has strong skills in {', '.join(matched[:3])} but lacks {', '.join(missing[:3])}."
    
    elif matched:
        return f"Candidate matches most of the required skills including {', '.join(matched[:3])}."
    
    else:
        return "Candidate does not match the required job skills."