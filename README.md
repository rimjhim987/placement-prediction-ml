# Student Placement Predictor

A Flask web app that estimates placement outcomes from a student's IQ score and
CGPA using a saved scikit-learn model.

## Requirements

- Python
- The model and scaler files: `model.pkl` and `scaler.pkl`

Both files must be in the project root. The app scales the submitted IQ and CGPA
before passing them to the model, so these artifacts must use the same feature
order and preprocessing as the app.

## Run locally

From the project directory, create and activate a virtual environment, then
install the dependencies:

```bash
python3 -m venv myenv
source myenv/bin/activate
pip install -r requirements.txt
```

Start the Flask app:

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser, enter IQ
and CGPA, and submit the form.

If port 5000 is already in use, stop the other server or start this app on a
different port:

```bash
python -c "from app import app; app.run(debug=True, port=5001)"
```

Then open [http://127.0.0.1:5001](http://127.0.0.1:5001).

## Model notes

Predictions and probabilities are estimates, not guarantees of placement. The
model's training data and training script are not included in this project;
retraining or validating the model requires representative, labeled placement
data.

The saved model and scaler should be created together with the same
scikit-learn version used to run the app. If scikit-learn reports an
`InconsistentVersionWarning`, use the version that created the artifacts or
retrain and save them with the version in `requirements.txt`.

Only load `model.pkl` and `scaler.pkl` from sources you trust.
