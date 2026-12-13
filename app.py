from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# 1. Model aur Scaler dono ko load karo
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    result_text = None

    if request.method == "POST":
        try:
            iq = float(request.form["iq"])
            cgpa = float(request.form["cgpa"])

            # 2. Raw inputs ko 2D array mein badlein
            features = np.array([[iq, cgpa]])
            
            # 3. Input ko predict karne se pehle transform (scale) karein
            scaled_features = scaler.transform(features)

            # 4. Scaled data par prediction aur probability nikalein
            pred = model.predict(scaled_features)[0]
            prob = model.predict_proba(scaled_features)[0][1]

            if pred == 1:
                result_text = f"✅ chances of placement! (Probability: {prob*100:.1f}%)"
            else:
                result_text = f"❌ No chances of placement. (Probability: {prob*100:.1f}%)"

            prediction = pred

        except Exception as e:
            result_text = f"Error: {str(e)}"

    return render_template("index.html", result=result_text)

if __name__ == "__main__":
    app.run(debug=True)