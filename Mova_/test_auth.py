from app.auth import verify_password, get_password_hash, authenticate_user
from app.database import get_db
from app.models import User
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Create engine and session
engine = create_engine('mysql+pymysql://root:123@127.0.0.1:3306/mova_db')
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def test_passwords():
    db = SessionLocal()
    try:
        # Get admin user
        admin = db.query(User).filter(User.username == 'admin').first()
        if admin:
            print(f'Admin user found: {admin.username}')
            print(f'Stored hash: {admin.hashed_password[:50]}...')
            
            # Test password verification
            test_passwords = ['admin123', 'admin', '123']
            for pwd in test_passwords:
                result = verify_password(pwd, admin.hashed_password)
                print(f'Password "{pwd}": {result}')
        
        # Get regular user
        user = db.query(User).filter(User.username == 'testuser').first()
        if user:
            print(f'\nUser found: {user.username}')
            print(f'Stored hash: {user.hashed_password[:50]}...')
            
            # Test password verification
            test_passwords = ['user123', 'user', 'user123']
            for pwd in test_passwords:
                result = verify_password(pwd, user.hashed_password)
                print(f'Password "{pwd}": {result}')
                
    finally:
        db.close()

def test_email_login():
    """Test email-based login functionality"""
    db = SessionLocal()
    try:
        print("\n=== Testing Email Login ===")
        
        # Get admin user for testing
        admin = db.query(User).filter(User.username == 'admin').first()
        if admin and admin.email:
            print(f'Testing login with admin email: {admin.email}')
            
            # Test authentication with email
            auth_result = authenticate_user(db, admin.email, 'admin123')
            if auth_result:
                print(f'✓ Email login successful for: {auth_result.username}')
            else:
                print('✗ Email login failed')
                
            # Test authentication with username (should still work)
            auth_result = authenticate_user(db, admin.username, 'admin123')
            if auth_result:
                print(f'✓ Username login successful for: {auth_result.username}')
            else:
                print('✗ Username login failed')
        
        # Test with regular user
        user = db.query(User).filter(User.username == 'testuser').first()
        if user and user.email:
            print(f'\nTesting login with user email: {user.email}')
            
            # Test authentication with email
            auth_result = authenticate_user(db, user.email, 'user123')
            if auth_result:
                print(f'✓ Email login successful for: {auth_result.username}')
            else:
                print('✗ Email login failed')
                
            # Test authentication with username (should still work)
            auth_result = authenticate_user(db, user.username, 'user123')
            if auth_result:
                print(f'✓ Username login successful for: {auth_result.username}')
            else:
                print('✗ Username login failed')
                
        # Test with invalid credentials
        print('\n--- Testing invalid credentials ---')
        auth_result = authenticate_user(db, 'nonexistent@email.com', 'wrongpassword')
        print(f'Invalid email test: {"✗ Failed (expected)" if not auth_result else "✓ Unexpected success"}')
        
        auth_result = authenticate_user(db, 'admin@example.com', 'wrongpassword')
        print(f'Wrong password test: {"✗ Failed (expected)" if not auth_result else "✓ Unexpected success"}')
                
    finally:
        db.close()

if __name__ == "__main__":
    test_passwords()
    test_email_login()