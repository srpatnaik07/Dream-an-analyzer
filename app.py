# Importing required libraries and modules
from flask import Flask, render_template, request, jsonify
import json
from openai_bot_console import analyze_dream, generate_questions

# Initializing the Flask application
app = Flask(__name__)

# Defining the root route, which will display the HTML template
@app.route('/')
def index():
    # Rendering the index.html template
    return render_template("index.html")


# Defining a route to handle the generation of questions based on the dream text.
# This route listens for POST requests.
@app.route('/get_questions', methods=['POST'])
def get_questions():
    # Extracting the 'dream' field from the JSON payload in the POST request
    dream = json.loads(request.data).get("dream", "")

    # Generating questions using your custom function
    questions = generate_questions(dream)

    # Returning the generated questions as a JSON object
    return jsonify({"questions": questions})


# Defining a route to handle the analysis of the dream based on user inputs.
# This route listens for POST requests.
@app.route('/analyze_dream', methods=['POST'])
def analyze_dream_api():
    # Parsing the incoming request data as JSON
    data = json.loads(request.data)

    # Extracting the 'dream' and 'user_responses' fields from the JSON object
    dream = data.get("dream", "")
    user_responses = data.get("user_responses", {})

    # Printing the dream and user responses to the console for debugging
    print(dream)
    print(user_responses)

    # Using your custom function to analyze the dream
    analysis = analyze_dream(dream, user_responses)

    # Returning the analysis as a JSON object
    return jsonify({"analysis": analysis})


# Running the Flask application
if __name__ == '__main__':
    app.run(debug=True)
