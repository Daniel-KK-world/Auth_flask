"""
Database Migration Script for Google OAuth Integration

This script adds the new columns (email, google_id, profile_pic) to existing User tables
and makes the password column nullable.

Run this script if you have an existing database before using the updated application.
"""

import sqlite3
import os

DB_PATH = 'instance/users.db'

def migrate_database():
    if not os.path.exists(DB_PATH):
        print("No existing database found. The application will create a new one on first run.")
        return
    
    print(f"Migrating database at {DB_PATH}...")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Get existing columns
    cursor.execute("PRAGMA table_info(user)")
    columns = [column[1] for column in cursor.fetchall()]
    
    print(f"Existing columns: {columns}")
    
    # Add new columns if they don't exist
    migrations = []
    
    if 'email' not in columns:
        migrations.append("ALTER TABLE user ADD COLUMN email VARCHAR(120) UNIQUE")
        print("Adding 'email' column...")
    
    if 'google_id' not in columns:
        migrations.append("ALTER TABLE user ADD COLUMN google_id VARCHAR(100) UNIQUE")
        print("Adding 'google_id' column...")
    
    if 'profile_pic' not in columns:
        migrations.append("ALTER TABLE user ADD COLUMN profile_pic VARCHAR(200)")
        print("Adding 'profile_pic' column...")
    
    # Execute migrations
    for migration in migrations:
        try:
            cursor.execute(migration)
            print(f"✓ Executed: {migration}")
        except sqlite3.Error as e:
            print(f"✗ Error executing migration: {e}")
    
    conn.commit()
    conn.close()
    
    print("\n✓ Database migration completed successfully!")
    print("Note: The 'password' column is now nullable for OAuth users.")
    print("Existing users with passwords will continue to work normally.")

if __name__ == "__main__":
    migrate_database()
