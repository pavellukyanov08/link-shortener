import os
import tempfile
import pytest
import sqlite3
from pathlib import Path

from app.db import get_connection, init_db, get_db_path
from app import db


class TestDatabase:
    """Тесты работы с базой данных"""
    
    @pytest.fixture
    def temp_db(self):
        """Создает временную БД для тестов"""
        db_fd, db_path = tempfile.mkstemp(suffix='.db')
        os.close(db_fd)
        
        original_get_db_path = get_db_path
        
        def mock_get_db_path():
            return Path(db_path)
        
        db.get_db_path = mock_get_db_path
        
        yield db_path
        
        db.get_db_path = original_get_db_path
        
        try:
            os.unlink(db_path)
        except OSError:
            pass

    def test_get_db_path(self):
        """Тест получения пути к БД"""
        path = get_db_path()
        assert isinstance(path, Path)
        assert path.name == "shortener.db"

    def test_get_connection(self, temp_db):
        """Тест создания соединения с БД"""
        conn = get_connection()
        assert isinstance(conn, sqlite3.Connection)
        
        cursor = conn.execute("SELECT 1")
        result = cursor.fetchone()
        assert result[0] == 1
        
        conn.close()

    def test_init_db(self, temp_db):
        """Тест инициализации БД"""
        init_db()
        
        with get_connection() as conn:
            cursor = conn.execute("""
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name='links'
            """)
            result = cursor.fetchone()
            assert result is not None
            assert result[0] == 'links'

    def test_table_structure(self, temp_db):
        """Тест структуры таблицы"""
        init_db()
        
        with get_connection() as conn:
            cursor = conn.execute("PRAGMA table_info(links)")
            columns = cursor.fetchall()
            
            column_names = [col[1] for col in columns]
            expected_columns = ['id', 'code', 'url', 'created_at']
            
            for col in expected_columns:
                assert col in column_names

    def test_unique_constraint(self, temp_db):
        """Тест уникального ограничения на код"""
        init_db()
        
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO links (code, url) VALUES (?, ?)",
                ("test123", "https://example.com")
            )
            conn.commit()
            
            with pytest.raises(sqlite3.IntegrityError):
                conn.execute(
                    "INSERT INTO links (code, url) VALUES (?, ?)",
                    ("test123", "https://another.com")
                )
                conn.commit()

    def test_insert_and_select(self, temp_db):
        """Тест вставки и выборки данных"""
        init_db()
        
        test_code = "abc123"
        test_url = "https://example.com/test"
        
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO links (code, url) VALUES (?, ?)",
                (test_code, test_url)
            )
            conn.commit()
            
            cursor = conn.execute(
                "SELECT code, url FROM links WHERE code = ?",
                (test_code,)
            )
            result = cursor.fetchone()
            
            assert result is not None
            assert result[0] == test_code
            assert result[1] == test_url

    def test_created_at_timestamp(self, temp_db):
        """Тест автоматического создания timestamp"""
        init_db()
        
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO links (code, url) VALUES (?, ?)",
                ("test123", "https://example.com")
            )
            conn.commit()
            
            cursor = conn.execute(
                "SELECT created_at FROM links WHERE code = ?",
                ("test123",)
            )
            result = cursor.fetchone()
            
            assert result is not None
            assert result[0] is not None

    def test_connection_context_manager(self, temp_db):
        """Тест использования соединения как context manager"""
        init_db()
        
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO links (code, url) VALUES (?, ?)",
                ("test123", "https://example.com")
            )
            conn.commit()
        
        with get_connection() as conn:
            cursor = conn.execute(
                "SELECT COUNT(*) FROM links WHERE code = ?",
                ("test123",)
            )
            count = cursor.fetchone()[0]
            assert count == 1

    def test_multiple_connections(self, temp_db):
        """Тест работы с несколькими соединениями"""
        init_db()
        
        conn1 = get_connection()
        conn2 = get_connection()
        
        try:
            conn1.execute(
                "INSERT INTO links (code, url) VALUES (?, ?)",
                ("test1", "https://example1.com")
            )
            conn1.commit()
            
            cursor = conn2.execute(
                "SELECT url FROM links WHERE code = ?",
                ("test1",)
            )
            result = cursor.fetchone()
            
            assert result is not None
            assert result[0] == "https://example1.com"
            
        finally:
            conn1.close()
            conn2.close()