from flask import Blueprint, jsonify
from datetime import datetime

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return jsonify({'message': 'API is running!'})

@bp.route('/health')
def health():
    return jsonify({
        'status': 'OK',
        'timestamp': datetime.utcnow().isoformat()
    })
