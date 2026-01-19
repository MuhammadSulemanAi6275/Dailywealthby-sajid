from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import jsonify
from functools import wraps
from models import User

def jwt_required_decorator(f):
    """
    Decorator to require JWT token for accessing protected routes.
    """
    @jwt_required()
    @wraps(f)
    def wrapper(*args, **kwargs):
        return f(*args, **kwargs)
    return wrapper

def role_required(role):
    """
    Decorator to require a specific role for accessing routes.
    """
    def decorator(f):
        @jwt_required()
        @wraps(f)
        def wrapper(*args, **kwargs):
            user_id = get_jwt_identity()
            user = User.query.get(user_id)
            if not user or user.role != role:
                return jsonify({'error': f'{role.capitalize()} access required'}), 403
            return f(*args, **kwargs)
        return wrapper
    return decorator