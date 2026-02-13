from flask import Blueprint, request, jsonify, session
from database.db import execute_db, query_db
from utils.auth import encrypt_password, validate_password, generate_verification_token
import sqlite3

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    """User registration endpoint"""
    try:
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')
        password = data.get('password')
        
        # Validation
        if not name or not email or not password:
            return jsonify({'message': 'Name, email, and password are required'}), 400
        
        # Encrypt password
        encrypted_password = encrypt_password(password)
        verification_token = generate_verification_token()
        
        # Insert user into database
        try:
            user_id = execute_db(
                'INSERT INTO users (name, email, password_encrypted, verification_token) VALUES (?, ?, ?, ?)',
                (name, email, encrypted_password, verification_token)
            )
            
            # Simulate sending email (log to console)
            verification_link = f"{request.host_url}api/auth/verify?token={verification_token}"
            print('--- EMAIL SIMULATION ---')
            print(f'To: {email}')
            print(f'Subject: Verify your account')
            print(f'Body: Click here to verify: {verification_link}')
            print('------------------------')
            
            return jsonify({
                'message': 'User registered successfully. Please check your email for verification.'
            }), 201
            
        except sqlite3.IntegrityError:
            return jsonify({'message': 'Email already exists'}), 409
            
    except Exception as e:
        print(f'Registration error: {e}')
        return jsonify({'message': 'Internal server error'}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        # Validation
        if not email or not password:
            return jsonify({'message': 'Email and password are required'}), 400
        
        # Fetch user from database
        user = query_db('SELECT * FROM users WHERE email = ?', (email,), one=True)
        
        if not user:
            return jsonify({'message': 'Invalid credentials'}), 401
        
        # Validate password
        if not validate_password(password, user['password_encrypted']):
            return jsonify({'message': 'Invalid credentials'}), 401
        
        # Create session
        session['user_id'] = user['id']
        session['user_name'] = user['name']
        session['user_email'] = user['email']
        session.permanent = True
        
        # Return user info (excluding password)
        user_data = {
            'id': user['id'],
            'name': user['name'],
            'email': user['email'],
            'is_verified': bool(user['is_verified']),
            'created_at': user['created_at']
        }
        
        return jsonify({
            'message': 'Login successful',
            'user': user_data
        }), 200
        
    except Exception as e:
        print(f'Login error: {e}')
        return jsonify({'message': 'Internal server error'}), 500

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """User logout endpoint"""
    session.clear()
    return jsonify({'message': 'Logout successful'}), 200

@auth_bp.route('/me', methods=['GET'])
def get_current_user():
    """Get current logged-in user"""
    if 'user_id' not in session:
        return jsonify({'message': 'Not authenticated'}), 401
    
    return jsonify({
        'user': {
            'id': session['user_id'],
            'name': session['user_name'],
            'email': session['user_email']
        }
    }), 200
