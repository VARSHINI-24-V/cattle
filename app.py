from flask import Flask, render_template, request
import google.generativeai as genai
import os

app = Flask(__name__)

# Configure Gemini API Key (replace with your key)
genai.configure(api_key="YOUR_GEMINI_API_KEY")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return "No file uploaded!"

    file = request.files['file']
    if file.filename == '':
        return "No file selected!"

    # Save uploaded image in static/
    filepath = os.path.join("static", file.filename)
    file.save(filepath)

    # Load Gemini Vision model
    model = genai.GenerativeModel("gemini-1.5-flash")

    # Send image to Gemini for classification
    result = model.generate_content([
        "You are an AI livestock classifier. Identify if the animal is 'Cattle' or 'Buffalo'. "
        "If not sure, say 'Unknown'.",
        {"mime_type": "image/jpeg", "data": open(filepath, "rb").read()}
    ])

    prediction = result.text.strip()

    return render_template("index.html", prediction=prediction, image=file.filename)

if __name__ == '__main__':
    app.run(debug=True)
