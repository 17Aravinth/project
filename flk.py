from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data
students = [
    {"id": 1, "name": "Aravinthan"},
    {"id": 2, "name": "kumar"}
]
    
