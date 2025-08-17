#!/usr/bin/env python3
"""
Script to make a user an admin
Usage: python make_admin.py <username>
"""

import sys
from app import create_app
from app.models import User, db

def make_admin(username):
    app = create_app()
    
    with app.app_context():
        user = User.query.filter_by(username=username).first()
        
        if not user:
            print(f"Error: User '{username}' not found.")
            return False
        
        if user.is_admin:
            print(f"User '{username}' is already an admin.")
            return True
        
        user.is_admin = True
        db.session.commit()
        
        print(f"✅ User '{username}' has been made an admin!")
        return True

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python make_admin.py <username>")
        sys.exit(1)
    
    username = sys.argv[1]
    success = make_admin(username)
    
    if not success:
        sys.exit(1)
