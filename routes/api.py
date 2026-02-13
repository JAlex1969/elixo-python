from flask import Blueprint, request, jsonify
from database.db import query_db, execute_db

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/points', methods=['GET'])
def get_points():
    """Get collection points with optional type filter"""
    try:
        type_filter = request.args.get('type', '')
        
        query = '''
            SELECT p.*, t.name as type_name, t.icon_name 
            FROM collection_points p 
            LEFT JOIN point_types t ON p.type_id = t.id
        '''
        
        params = []
        
        if type_filter:
            query += ' WHERE t.name LIKE ? OR t.description LIKE ?'
            params = [f'%{type_filter}%', f'%{type_filter}%']
        
        points = query_db(query, params)
        
        # Convert Row objects to dictionaries
        points_list = [dict(point) for point in points]
        
        return jsonify(points_list), 200
        
    except Exception as e:
        print(f'Error fetching points: {e}')
        return jsonify({'message': 'Failed to fetch collection points'}), 500

@api_bp.route('/contact', methods=['POST'])
def contact():
    """Handle contact form submissions"""
    try:
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')
        message = data.get('message')
        
        # Validation
        if not name or not email or not message:
            return jsonify({'message': 'Name, email, and message are required'}), 400
        
        # In a real application, you would save this to a database or send an email
        # For now, just log it
        print('--- CONTACT FORM SUBMISSION ---')
        print(f'Name: {name}')
        print(f'Email: {email}')
        print(f'Message: {message}')
        print('-------------------------------')
        
        return jsonify({'message': 'Message sent successfully'}), 200
        
    except Exception as e:
        print(f'Contact form error: {e}')
        return jsonify({'message': 'Failed to send message'}), 500

@api_bp.route('/point-types', methods=['GET'])
def get_point_types():
    """Get all point types"""
    try:
        types = query_db('SELECT * FROM point_types')
        types_list = [dict(t) for t in types]
        return jsonify(types_list), 200
    except Exception as e:
        print(f'Error fetching point types: {e}')
        return jsonify({'message': 'Failed to fetch point types'}), 500
