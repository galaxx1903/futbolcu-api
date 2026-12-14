import sqlite3
from pathlib import Path


SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def connect_db(db_path):
    """SQLite bağlantısı açar ve satırları isimleriyle erişilebilir yapar."""
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_db(db_path):
    """Veritabanı dosyasını oluşturur ve tablo şemasını uygular."""
    database_path = Path(db_path)
    database_path.parent.mkdir(parents=True, exist_ok=True)

    connection = connect_db(str(database_path))
    try:
        with SCHEMA_PATH.open(encoding="utf-8") as schema_file:
            connection.executescript(schema_file.read())
    finally:
        connection.close()
