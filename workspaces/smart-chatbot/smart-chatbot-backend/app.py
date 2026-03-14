from flask import request, redirect
from flask_cors import CORS

CORS(app, 
    origins=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
    supports_credentials=True,
    methods=["GET", "POST", "DELETE", "OPTIONS", "PUT", "PATCH"])

@app.before_request
def before_request():
    # Handle HTTPS redirect in Codespaces
    if request.headers.get('X-Forwarded-Proto') == 'http':
        url = request.url.replace('http://', 'https://', 1)
        return redirect(url, code=301)

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response
