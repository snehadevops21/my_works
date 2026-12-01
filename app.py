from flask import Flask, render_template, request
from data import PROJECTS

app = Flask(__name__)

@app.route("/")
def home():
    # Check if user clicked a category filter in the URL (e.g., /?category=ai-video)
    selected_category = request.args.get("category", "all")
    
    if selected_category == "all":
        filtered_projects = PROJECTS
    else:
        filtered_projects = [p for p in PROJECTS if p["category"] == selected_category]
        
    return render_template(
        "index.html", 
        projects=filtered_projects, 
        selected_category=selected_category
    )

@app.route("/project/<project_id>")
def project_detail(project_id):
    # Find the exact project clicked by the user
    project = next((p for p in PROJECTS if p["id"] == project_id), None)
    return render_template("detail.html", project=project)

if __name__ == "__main__":
    app.run(debug=True)