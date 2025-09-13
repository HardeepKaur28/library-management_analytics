import mysql.connector
import pandas as pd
from typing import Dict, Any, Optional
import streamlit as st

class DatabaseConnection:
    """Database connection manager for MySQL Library Management System"""
    
    def __init__(self, host: str = "localhost", user: str = "root", 
                 password: str = 'enter your password here', database: str = "Library_Management_System"):
        """
        Initialize database connection parameters
        
        Args:
            host: MySQL server host
            user: MySQL username
            password: MySQL password  
            database: Database name
        """
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            return True
        except mysql.connector.Error as e:
            st.error(f"Database connection failed: {e}")
            return False
    
    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
    
    def execute_query(self, query: str) -> Optional[pd.DataFrame]:
        """
        Execute SQL query and return results as DataFrame
        
        Args:
            query: SQL query string
            
        Returns:
            DataFrame with query results or None if error
        """
        try:
            if not self.connection or not self.connection.is_connected():
                if not self.connect():
                    return None
            
            df = pd.read_sql(query, self.connection)
            return df
            
        except Exception as e:
            st.error(f"Query execution failed: {e}")
            return None
    
    def get_table_info(self) -> Dict[str, int]:
        """Get row counts for all tables"""
        tables = ['members', 'books', 'employees', 'branch', 'issued_status', 'return_status']
        info = {}
        
        for table in tables:
            query = f"SELECT COUNT(*) as count FROM {table}"
            result = self.execute_query(query)
            if result is not None:
                info[table] = result['count'].iloc[0]
            else:
                info[table] = 0
        
        return info

# Database configuration for Streamlit
@st.cache_resource
def init_connection():
    """Initialize and cache database connection"""
    return DatabaseConnection()

def get_db_connection():
    """Get database connection instance"""
    return init_connection()