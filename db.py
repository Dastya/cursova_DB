import mysql.connector
from mysql.connector import Error
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME, DB_PORT


def get_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        port=DB_PORT
    )



def test_connection():
    try:
        conn = get_connection()
        conn.close()
        return True, "Підключення до БД успішне."
    except Error as e:
        return False, f"Помилка підключення до БД: {e}"
