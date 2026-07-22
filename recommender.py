def recommend_job(skills):

    skills = [skill.lower() for skill in skills]

    # AI / ML Engineer
    if ("python" in skills and
        ("machine learning" in skills or "deep learning" in skills)):
        return "🤖 Machine Learning Engineer"

    # Data Analyst
    elif ("python" in skills and
          "sql" in skills and
          "pandas" in skills):
        return "📊 Data Analyst"

    # Frontend Developer
    elif ("html" in skills and
          "css" in skills and
          "javascript" in skills):
        return "💻 Frontend Developer"

    # Backend Developer
    elif ("python" in skills and
          ("django" in skills or "flask" in skills)):
        return "⚙️ Backend Developer"

    # AI Engineer
    elif ("python" in skills and
          "tensorflow" in skills):
        return "🧠 AI Engineer"

    # Full Stack Developer
    elif ("react" in skills and
          "node.js" in skills):
        return "🌐 Full Stack Developer"

    else:
        return "❓ General Software Developer"