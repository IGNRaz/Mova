#!/usr/bin/env python3
"""
Database Initialization Script
Creates admin and user accounts for testing the Mova API
"""

import asyncio
from sqlalchemy.orm import Session
from app.database import engine, get_db
from app.models import User
from app.auth import get_password_hash
from app import models

def init_database():
    """Initialize database with sample admin and user accounts"""
    
    # Create all tables
    models.Base.metadata.create_all(bind=engine)
    
    # Create a database session
    db = Session(bind=engine)
    
    try:
        # Check if admin user already exists
        admin_user = db.query(User).filter(User.email == "admin@mova.com").first()
        if not admin_user:
            # Create admin user
            admin_user = User(
                username="admin",
                email="admin@mova.com",
                full_name="System Administrator",
                hashed_password=get_password_hash("admin123"),
                is_admin=True,
                is_active=True
            )
            db.add(admin_user)
            print("✅ Admin user created:")
            print("   Email: admin@mova.com")
            print("   Password: admin123")
            print("   Role: Administrator")
        else:
            print("ℹ️  Admin user already exists")
        
        # Check if regular user already exists
        regular_user = db.query(User).filter(User.email == "user@mova.com").first()
        if not regular_user:
            # Create regular user
            regular_user = User(
                username="testuser",
                email="user@mova.com",
                full_name="Test User",
                hashed_password=get_password_hash("user123"),
                is_admin=False,
                is_active=True
            )
            db.add(regular_user)
            print("✅ Regular user created:")
            print("   Email: user@mova.com")
            print("   Password: user123")
            print("   Role: Regular User")
        else:
            print("ℹ️  Regular user already exists")
        
        # Create additional test user
        test_user = db.query(User).filter(User.email == "john@example.com").first()
        if not test_user:
            test_user = User(
                username="johndoe",
                email="john@example.com",
                full_name="John Doe",
                hashed_password=get_password_hash("password123"),
                is_admin=False,
                is_active=True
            )
            db.add(test_user)
            print("✅ Additional test user created:")
            print("   Email: john@example.com")
            print("   Password: password123")
            print("   Role: Regular User")
        else:
            print("ℹ️  Additional test user already exists")
        
        # Commit the changes
        db.commit()
        print("\n🎉 Database initialization completed successfully!")
        print("\n📝 Account Summary:")
        print("=" * 50)
        print("ADMIN ACCOUNT:")
        print("  Email: admin@mova.com")
        print("  Password: admin123")
        print("  Permissions: Full access to all endpoints")
        print("\nUSER ACCOUNTS:")
        print("  Email: user@mova.com")
        print("  Password: user123")
        print("  Permissions: Standard user access")
        print("\n  Email: john@example.com")
        print("  Password: password123")
        print("  Permissions: Standard user access")
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("🚀 Initializing Mova Database...")
    print("Creating admin and user accounts...")
    print("-" * 50)
    init_database()