from flask import Flask, render_template, request, jsonify
from knowledge_base import run_diagnosis, get_symptom_groups, SYMPTOMS, BOW_RULES

app = Flask(__name__)

@app.route("/")
def index():
    symptom_groups = get_symptom_groups()
    return render_template("index.html", symptom_groups=symptom_groups)

@app.route("/diagnose", methods=["POST"])
def diagnose():
    data = request.get_json()
    selected = data.get("symptoms", [])
    
    if len(selected) < 2:
        return jsonify({"error": "Pilih minimal 2 gejala untuk analisis.", "results": []})
    
    results = run_diagnosis(selected)
    
    # Sertakan nama gejala yang dipilih
    selected_names = {k: SYMPTOMS[k] for k in selected if k in SYMPTOMS}
    
    return jsonify({
        "results": results,
        "selected_symptoms": selected_names,
        "total_selected": len(selected),
        "error": None
    })

@app.route("/bow/<bow_id>")
def bow_detail(bow_id):
    bow = next((b for b in BOW_RULES if b["id"] == bow_id), None)
    if not bow:
        return "Not Found", 404
    return render_template("bow_detail.html", bow=bow, symptoms=SYMPTOMS)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
