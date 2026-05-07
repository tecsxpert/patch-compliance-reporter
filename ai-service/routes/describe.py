from flask import Blueprint, request, jsonify
from services.groq_service import groq_service

describe_bp = Blueprint('describe', __name__)

@describe_bp.route('/describe', methods=['POST'])
def describe_issue():
    data = request.get_json()
    
    if not data or 'issue' not in data:
        return jsonify({"error": "Missing 'issue' field in request body"}), 400
    
    issue = data['issue']
    result = groq_service.analyze(issue)
    
    if "error" in result:
        return jsonify(result), 500
        
    return jsonify(result)
