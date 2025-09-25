#!/usr/bin/env python3
"""
MySQL Database Creation Script
Creates the 'mova_db' database in MariaDB/MySQL
"""

import pymysql
import sys

def create_database():
    """Create the mova_db database if it doesn't exist"""
    
    try:
        # Connect to MySQL server (without specifying database)
        connection = pymysql.connect(
            host='127.0.0.1',
            port=3306,
            user='root',
            password='123',
            charset='utf8mb4'
        )
        
        cursor = connection.cursor()
        
        # Create database if it doesn't exist
        cursor.execute("CREATE DATABASE IF NOT EXISTS mova_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print("✅ Database 'mova_db' created successfully (or already exists)")
        
        # Show databases to confirm
        cursor.execute("SHOW DATABASES")
        databases = cursor.fetchall()
        
        print("\n📋 Available databases:")
        for db in databases:
            if db[0] == 'mova_db':
                print(f"   ✅ {db[0]} (our target database)")
            else:
                print(f"   - {db[0]}")
        
        cursor.close()
        connection.close()
        
        print("\n🎉 Database setup completed successfully!")
        print("You can now run 'python init_db.py' to initialize tables and data.")
        
    except pymysql.Error as e:
        print(f"❌ MySQL Error: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure MariaDB/MySQL server is running")
        print("2. Verify the credentials (user: root, password: 123)")
        print("3. Check if the server is accessible on 127.0.0.1:3306")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("🚀 Creating MySQL Database for Mova API...")
    print("Connecting to MariaDB/MySQL server...")
    print("-" * 50)
    create_database()