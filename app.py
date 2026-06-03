from flask import Flask, render_template, request
import google.generativeai as genai
import os

# ==========================
# GEMINI API KEY
# ==========================

genai.configure(api_key="AIzaSyB052YDVgoKa1EbvLLHkKiwJXyFXGd3DPM")

model = genai.GenerativeModel("gemini-2.5-flash")

# ==========================
# FLASK APP
# ==========================

app = Flask(__name__)

# ==========================
# LOAD CAREER DOCUMENTS
# ==========================

career_docs = ""

for file in os.listdir("data"):
    with open(f"data/{file}", "r", encoding="utf-8") as f:
        career_docs += f.read() + "\n\n"

# ==========================
# HOME PAGE
# ==========================

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        skills = request.form["skills"]
        goal = request.form["goal"]

        prompt = f"""
You are CareerPath RAG, an AI Career Guidance Assistant.

Retrieved Career Knowledge:

{career_docs}

User Skills:
{skills}

Career Goal:
{goal}

Generate:

1. Career Match Analysis
2. Current Strengths
3. Skill Gaps
4. Learning Roadmap
5. Recommended Certifications
6. Career Readiness Score (0-100)
7. Final Recommendation

Format professionally.
"""

        response = model.generate_content(prompt)

        result = response.text

    return render_template("index.html", result=result)

# ==========================
# RUN APP
# ==========================

if __name__ == "__main__":
    app.run(debug=True)