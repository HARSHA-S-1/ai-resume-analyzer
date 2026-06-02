# Read resume

with open("resume.txt", "r") as f:
    resume = f.read().lower()

# Read job description

with open("job_description.txt", "r") as f:
    job = f.read().lower()

# Extract skills

resume_skills = set(resume.split())
job_skills = set(job.split())

# Find matching skills

matched = resume_skills.intersection(job_skills)

# Find missing skills

missing = job_skills - resume_skills

# Calculate match score

score = (len(matched) / len(job_skills)) * 100

# Display results

print("=================================")
print("      AI RESUME ANALYZER")
print("=================================")

print("\nResume Match Score:")
print(round(score, 2), "%")

print("\nMatching Skills:")
for skill in matched:
    print("-", skill)

print("\nMissing Skills:")
for skill in missing:
    print("-", skill)

# AI Suggestions

print("\nSuggestions:")

if "python" not in resume_skills:
    print("- Learn Python basics")

if "sql" not in resume_skills:
    print("- Learn SQL")

if "excel" not in resume_skills:
    print("- Add Excel skills to your resume")

if "power" in missing or "bi" in missing:
    print("- Learn Power BI")

if "tableau" in missing:
    print("- Learn Tableau")

if len(missing) == 0:
    print("- Great match! Resume aligns well with the job description.")

# Interview Questions

print("\nInterview Questions:")

questions = [
    "What is Python?",
    "What is SQL?",
    "What is Data Cleaning?",
    "What is a Database?",
    "What is Power BI?"
]

for q in questions:
    print("-", q)

print("\nAnalysis Complete!")
print("AI Resume Analyzer")

    