from flask import Flask, render_template, request
from parser import extract_text_from_pdf
from ai_service import analyze_resume

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        resume_file = request.files.get("resume")
        job_description = request.form.get("job_description", "").strip()

        if not resume_file or resume_file.filename == "":
            error = "Please upload a PDF resume."
        elif not resume_file.filename.lower().endswith(".pdf"):
            error = "Only PDF files are supported right now."
        elif not job_description:
            error = "Please paste a job description."
        else:
            try:
                resume_text = extract_text_from_pdf(resume_file.stream)
                if not resume_text:
                    error = "Could not extract text from this PDF. Make sure it isn't a scanned image."
                else:
                    result = analyze_resume(resume_text, job_description)
            except Exception as e:
                error = f"Something went wrong: {str(e)}"

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)
