import re


SKILL_MAP = {
    "ml": "machine learning",
    "machine learning": "machine learning",
    "dl": "deep learning",
    "powerbi": "power bi",
    "power-bi": "power bi",
    "js": "javascript",
    "nodejs": "node",
    "reactjs": "react"
}


SKILLS = [
    
    "python", "java", "c", "c++", "c#", "javascript",

    
    "html", "css", "react", "angular", "node", "django", "flask",

    
    "sql", "mysql", "postgresql", "mongodb", "oracle",

    
    "excel", "power bi", "tableau",
    "machine learning", "data analysis",
    "deep learning", "pandas", "numpy",

    
    "communication", "leadership", "problem solving"
]


def clean_text(text):
    """Clean and normalize text"""
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)  # remove special chars
    return text


def normalize_skill(word):
    """Convert synonyms to standard form"""
    return SKILL_MAP.get(word, word)


def extract_skills(text):
    text = clean_text(text)

    found_skills = set()

    words = text.split()

    
    normalized_words = [normalize_skill(w) for w in words]

    text = " ".join(normalized_words)

    for skill in SKILLS:
        if re.search(r"\b" + re.escape(skill) + r"\b", text):
            found_skills.add(skill)

    return list(found_skills)


def extract_experience_years(text):
    text = text.lower()

    patterns = [
        r"(\d+)\+?\s*years?",
        r"(\d+)\s*yrs?",
        r"over\s*(\d+)\s*years?"
    ]

    years = []

    for pattern in patterns:
        matches = re.findall(pattern, text)
        years.extend([int(y) for y in matches])

    return max(years) if years else 0