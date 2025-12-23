from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    # Safely extract values
    total_bill = float(data.get('total_bill', 0))
    size = int(data.get('size', 1))

    # Example prediction logic (replace with ML model later)
    tip = round(total_bill * 0.15 + size, 2)

    # Always return JSON with "prediction" key
    return jsonify({"prediction": tip})

if __name__ == "__main__":
    app.run(debug=True)