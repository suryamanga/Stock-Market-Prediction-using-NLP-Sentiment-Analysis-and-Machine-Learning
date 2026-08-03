from flask import Flask, request, jsonify
import sys
import os

# Ensure project root is in sys.path when running app.py directly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.predictor import run_pipeline

app = Flask(__name__)

@app.route('/')
def home():
    """
    Health check endpoint.
    """
    return jsonify({
        "status": "online",
        "message": "Stock Sentiment API is running 🚀"
    })

@app.route('/analyze', methods=['GET'])
def analyze():
    """
    API endpoint for stock sentiment analysis and price prediction.
    Expects 'company' and 'ticker' as query parameters.
    """
    company = request.args.get('company', default='', type=str)
    ticker = request.args.get('ticker', default='', type=str)

    if not company or not ticker:
        return jsonify({"error": "Please provide both 'company' and 'ticker' parameters."}), 400

    result = run_pipeline(company, ticker)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
