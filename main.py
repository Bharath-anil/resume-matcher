import string
from collections import Counter

skills = ["python", "sql", "django", "fastapi", "react", "azure", "data", "pipelines"]

# --- Resume Processing ---
with open("resume.txt", "r") as file:
    resume_text = file.read().lower()

resume_text = resume_text.translate(str.maketrans("", "", string.punctuation))
resume_words = resume_text.split()
resume_dict = Counter(resume_words)

# Keep only relevant resume skills
resume_skill = {word: resume_dict[word] for word in resume_dict if word in skills}

# --- Job Description Processing ---
with open("job_description.txt", "r") as jd:
    jd_text = jd.read().lower()

jd_text = jd_text.translate(str.maketrans("", "", string.punctuation))
jd_words = jd_text.split()
jd_dict = Counter(jd_words)

# Keep only relevant JD skills
jd_skill = {word: jd_dict[word] for word in jd_dict if word in skills}

# --- Matching Logic ---
matched = [word for word in jd_skill if word in resume_skill]
missing = [word for word in jd_skill if word not in resume_skill]

# Frequency-aware scoring
matched_score = sum(min(resume_dict[word], jd_dict[word]) for word in matched)
total_score = sum(jd_dict[word] for word in jd_skill)
match_percentage = (matched_score / total_score) * 100 if total_score else 0

# --- Output ---
print("\nMatched Skills:")
for word in matched:
    print(f"- {word} (resume: {resume_dict[word]}, jd: {jd_dict[word]})")

print("\nMissing Skills:")
for word in missing:
    print(f"- {word} (jd: {jd_dict[word]})")

print(f"\nMatch Percentage: {round(match_percentage, 2)} %")

#---------------Save it into a File------------

with open("match_result.txt","w") as f:
    f.write("Resume vs Job Description Match Result\n\n")

    f.write("Matched Skills")

    for word in matched:
        f.write(f"-{word}(resume:{resume_dict[word]},jd:{jd_dict[word]})\n")

    f.write("\nMissing Skills:\n")
    for word in missing:
        f.write(f"- {word} (jd: {jd_dict[word]})\n")

    f.write(f"\nMatch Percentage: {round(match_percentage, 2)} %\n")    