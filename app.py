from flask import Flask, render_template, request, jsonify
import json, os

app = Flask(__name__)

# Load flattened drug data
file_path = os.path.join(os.getcwd(), "drugs_flattened.json")
with open(file_path, "r") as f:
    local_drugs = json.load(f)


# Home page
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        drug_name = request.form["drug_name"].lower()
        if drug_name in local_drugs:
            drug = local_drugs[drug_name]
            result = {**drug, "source": "Local Database"}
        else:
            result = {"error": "Drug not found in database."}
    # Send all drug keys for autocomplete
    all_drugs = list(local_drugs.keys())
    return render_template("index.html", result=result, all_drugs=all_drugs)


# Optional: API route for AJAX autocomplete (if needed)
@app.route("/autocomplete")
def autocomplete():
    query = request.args.get("q", "").lower()
    suggestions = [name for name in local_drugs.keys() if query in name][:10]
    return jsonify(suggestions)


if __name__ == "__main__":
    app.run(debug=True)