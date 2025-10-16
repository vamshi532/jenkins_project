from flask import Blueprint, jsonify, request

api_bp = Blueprint('api', __name__)

@api_bp.route('/')
def index():
    return "Hello from Automated CI Pipeline Demo (Flask)!"

@api_bp.route('/api/greet')
def greet():
    name = request.args.get('name', 'Guest')
    return jsonify({'message': f'Hello, {name}!'}), 200
