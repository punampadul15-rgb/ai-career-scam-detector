def suggest_career(math, reading, writing):
    avg = (math + reading + writing) / 3

    if avg >= 80:
        return "💻 Software Engineer / Data Scientist"
    elif avg >= 60:
        return "📊 Analyst / Support Engineer"
    elif avg >= 40:
        return "🧑‍💼 BPO / Clerk / Assistant"
    else:
        return "⚠️ Skill Improvement Needed"