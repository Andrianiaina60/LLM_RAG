from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Adresse de ton serveur LM Studio
LM_STUDIO_URL = "http://192.168.2.151:1234/v1"

@app.route('/v1/chat/completions', methods=['POST'])
def chat_completions():
    try:
        data = request.json
        response = requests.post(
            f"{LM_STUDIO_URL}/chat/completions",
            json=data,
            headers={'Content-Type': 'application/json'}
        )
        return response.json(), response.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/v1/models', methods=['GET'])
def models():
    try:
        response = requests.get(f"{LM_STUDIO_URL}/models")
        return response.json(), response.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/v1/completions', methods=['POST'])
def completions():
    try:
        data = request.json
        response = requests.post(
            f"{LM_STUDIO_URL}/completions",
            json=data,
            headers={'Content-Type': 'application/json'}
        )
        return response.json(), response.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
