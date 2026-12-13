from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Model load karo
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    result_text = None

    if request.method == "POST":
        try:
            iq = float(request.form["iq"])
            cgpa = float(request.form["cgpa"])

            # Prediction
            features = np.array([[iq, cgpa]])
            pred = model.predict(features)[0]
            prob = model.predict_proba(features)[0][1]  # placement hone ki probability

            if pred == 1:
                result_text = f"✅ Placement hone ka chance hai! (Probability: {prob*100:.1f}%)"
            else:
                result_text = f"❌ Placement hone ka chance kam hai. (Probability: {prob*100:.1f}%)"

            prediction = pred

        except Exception as e:
            result_text = f"Error: {str(e)}"

    return render_template("index.html", result=result_text)

if __name__ == "__main__":
    app.run(debug=True)