
from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)

# Load trained ML model
MODEL_PATH = "model/studysense_model.joblib"

model = None

if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)


def get_recommendations(pattern):
    if pattern == "Consistent":
        return [
            "Maintain your regular study routine.",
            "Continue revising your subjects.",
            "Take short breaks between study sessions."
        ]

    elif pattern == "Moderate":
        return [
            "Try following a regular study timetable.",
            "Include more revision sessions.",
            "Maintain a balanced study and rest routine."
        ]

    else:
        return [
            "Start with a simple and manageable study schedule.",
            "Try to follow regular study timings.",
            "Include short revision sessions in your routine."
        ]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    if model is None:
        return render_template(
            "index.html",
            error="ML model is not available. Please train the model first."
        )

    try:
        study_hours = float(request.form["study_hours"])
        break_frequency = int(request.form["break_frequency"])
        sleep_hours = float(request.form["sleep_hours"])
        preferred_time = request.form["preferred_time"]
        revision_frequency = int(request.form["revision_frequency"])
        weekly_study_days = int(request.form["weekly_study_days"])

        if not (
            0 <= study_hours <= 24
            and 0 <= break_frequency <= 20
            and 0 <= sleep_hours <= 24
            and 0 <= revision_frequency <= 20
            and 0 <= weekly_study_days <= 7
            and preferred_time in ["Morning", "Evening", "Night"]
        ):
            raise ValueError("Please enter valid study details.")

        import pandas as pd

        input_data = pd.DataFrame([{
            "study_hours": study_hours,
            "break_frequency": break_frequency,
            "sleep_hours": sleep_hours,
            "preferred_time": preferred_time,
            "revision_frequency": revision_frequency,
            "weekly_study_days": weekly_study_days
        }])

        prediction = model.predict(input_data)[0]

        recommendations = get_recommendations(prediction)

        return render_template(
            "index.html",
            prediction=prediction,
            recommendations=recommendations
        )

    except (ValueError, KeyError):
        return render_template(
            "index.html",
            error="Please enter valid values in all fields."
        )


if __name__ == "__main__":
    app.run(debug=True)
  
