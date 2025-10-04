from flask import Flask, jsonify
import os
import boto3
from botocore.exceptions import ClientError

app = Flask(__name__)

SECRET_NAME = os.getenv("SECRET_NAME", "demo/db_password")
REGION = os.getenv("AWS_REGION", "us-east-1")

@app.route("/")
def home():
    return "Hello from Flask on EKS", 200

@app.route("/healthz")
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/secret")
def secret():
    try:
        sm = boto3.client("secretsmanager", region_name=REGION)
        resp = sm.get_secret_value(SecretId=SECRET_NAME)
        return jsonify({"secret_length": len(resp.get("SecretString", ""))}), 200
    except ClientError as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)