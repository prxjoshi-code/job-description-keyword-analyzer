import re
from collections import Counter

COMMON_SKILLS = [
    "python", "sql", "java", "c++", "javascript", "aws", "gcp", "azure",
    "machine learning", "data analysis", "data science", "etl",
    "spark", "hadoop", "docker", "kubernetes", "linux", "git"
]

def extract_keywords(text):
    text = text.lower()
    found = []

    for skill in COMMON_SKILLS:
        if re.search(rf"\b{re.escape(skill)}\b", text):
            found.append(skill)

    return found

def experience_mentions(text):
    matches = re.findall(r"\b\d+\+?\s+years?\b", text.lower())
    return matches

def analyze_job_description(text):
    skills = extract_keywords(text)
    experience = experience_mentions(text)

    return {
        "skills_found": Counter(skills),
        "experience_mentions": experience
    }

if __name__ == "__main__":
    print("Paste the job description below (press Enter twice to finish):\n")

    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    jd_text = " ".join(lines)

    result = analyze_job_description(jd_text)

    print("\n--- Analysis ---")
    print("Skills found:")
    for skill, count in result["skills_found"].items():
        print(f"- {skill}")

    print("\nExperience mentions:")
    for exp in result["experience_mentions"]:
        print(f"- {exp}")
