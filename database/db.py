import sqlite3
import os
from contextlib import contextmanager

DATABASE_PATH = None

def set_database_path(path):
    """Set the database path from config"""
    global DATABASE_PATH
    DATABASE_PATH = path

@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    if DATABASE_PATH is None:
        raise ValueError("Database path not set. Call set_database_path() first.")
    
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row  # Enable column access by name
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def init_db():
    """Initialize the database with schema"""
    if DATABASE_PATH is None:
        raise ValueError("Database path not set. Call set_database_path() first.")
    
    # Create database directory if it doesn't exist
    db_dir = os.path.dirname(DATABASE_PATH)
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir)
    
    # Read and execute schema
    schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
    with open(schema_path, 'r', encoding='utf-8') as f:
        schema = f.read()
    
    with get_db_connection() as conn:
        conn.executescript(schema)
    
    print(f"Database initialized at {DATABASE_PATH}")

def query_db(query, args=(), one=False):
    """Execute a query and return results"""
    with get_db_connection() as conn:
        cur = conn.execute(query, args)
        rv = cur.fetchall()
        return (rv[0] if rv else None) if one else rv

def execute_db(query, args=()):
    """Execute a query without returning results (INSERT, UPDATE, DELETE)"""
    with get_db_connection() as conn:
        cur = conn.execute(query, args)
        return cur.lastrowid
