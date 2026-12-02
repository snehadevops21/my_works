from flask import Flask, render_template, request
from data import PROJECTS

app = Flask(__name__)


@app.route("/")
@app.route("/<category_slug>")
def home(category_slug=None):
    selected_category = (category_slug or request.args.get("category", "all")).strip().lower()

    if selected_category == "all" or not selected_category:
        filtered_projects = PROJECTS
        selected_category = "all"
    else:
        filtered_projects = [
            item for item in PROJECTS if item.get("category", "").lower() == selected_category
        ]

    return render_template(
        "index.html",
        projects=filtered_projects,
        selected_category=selected_category,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)