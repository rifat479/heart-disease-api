from flask import Flask, render_template, request, jsonify
import numpy as np
import pickle

app = Flask(__name__)

# Load the saved scaler and stacked model
scaler = pickle.load(open("scaler.pkl", "rb"))
model = pickle.load(open("stack_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get values from form
        data = [float(request.form.get(col)) for col in request.form.keys()]
        data = np.array(data).reshape(1, -1)

        # Scale data
        scaled_data = scaler.transform(data)

        # Predict
        prediction = model.predict(scaled_data)[0]

        # Return result
        result = "High Risk of Heart Disease" if prediction == 1 else "Low Risk of Heart Disease"
        return jsonify({"result": result})
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
