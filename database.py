"""
Simple database for Blood Test Analyser
"""

import os
import sqlite3
from datetime import datetime
from typing import Optional, List, Dict, Any
import json

class SimpleDB:
    """Simple SQLite database for storing analysis results"""

    def __init__(self, db_path: str = "blood_test_analyser.db"):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Initialize database with simple tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Simple analyses table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                query TEXT NOT NULL,
                analysis_result TEXT NOT NULL,
                processing_time REAL,
                created_at TEXT NOT NULL,
                status TEXT DEFAULT 'completed'
            )
        ''')

        # Simple users table (optional)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE,
                email TEXT UNIQUE,
                created_at TEXT NOT NULL
            )
        ''')

        conn.commit()
        conn.close()

    def save_analysis(self, filename: str, query: str, analysis_result: str,
                     processing_time: Optional[float] = None) -> int:
        """Save analysis result to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO analyses (filename, query, analysis_result, processing_time, created_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (filename, query, analysis_result, processing_time, datetime.now().isoformat()))

        analysis_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return analysis_id

    def get_analysis(self, analysis_id: int) -> Optional[Dict]:
        """Get analysis by ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, filename, query, analysis_result, processing_time, created_at, status
            FROM analyses WHERE id = ?
        ''', (analysis_id,))

        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                'id': row[0],
                'filename': row[1],
                'query': row[2],
                'analysis_result': row[3],
                'processing_time': row[4],
                'created_at': row[5],
                'status': row[6]
            }
        return None

    def get_recent_analyses(self, limit: int = 10) -> List[Dict]:
        """Get recent analyses"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, filename, query, processing_time, created_at, status
            FROM analyses
            ORDER BY created_at DESC
            LIMIT ?
        ''', (limit,))

        rows = cursor.fetchall()
        conn.close()

        return [
            {
                'id': row[0],
                'filename': row[1],
                'query': row[2],
                'processing_time': row[3],
                'created_at': row[4],
                'status': row[5]
            }
            for row in rows
        ]

    def get_stats(self) -> Dict[str, Any]:
        """Get simple statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Total analyses
        cursor.execute('SELECT COUNT(*) FROM analyses')
        total_analyses = cursor.fetchone()[0]

        # Successful analyses
        cursor.execute("SELECT COUNT(*) FROM analyses WHERE status = 'completed'")
        successful_analyses = cursor.fetchone()[0]

        # Average processing time
        cursor.execute('SELECT AVG(processing_time) FROM analyses WHERE processing_time IS NOT NULL')
        avg_time = cursor.fetchone()[0] or 0

        conn.close()

        return {
            'total_analyses': total_analyses,
            'successful_analyses': successful_analyses,
            'success_rate': (successful_analyses / total_analyses * 100) if total_analyses > 0 else 0,
            'average_processing_time': round(avg_time, 2)
        }

    def search_analyses(self, search_term: str, limit: int = 10) -> List[Dict]:
        """Search analyses by filename or query"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, filename, query, created_at, status
            FROM analyses
            WHERE filename LIKE ? OR query LIKE ?
            ORDER BY created_at DESC
            LIMIT ?
        ''', (f'%{search_term}%', f'%{search_term}%', limit))

        rows = cursor.fetchall()
        conn.close()

        return [
            {
                'id': row[0],
                'filename': row[1],
                'query': row[2],
                'created_at': row[3],
                'status': row[4]
            }
            for row in rows
        ]

# Global database instance
db = SimpleDB()
