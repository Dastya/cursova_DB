import pandas as pd

def get_users(*args, **kwargs):
    """Stub: return empty DataFrame for users list"""
    return pd.DataFrame()

def get_user_by_id(user_id):
    """Stub: return empty DataFrame for a single user"""
    return pd.DataFrame()

__all__ = ["get_users", "get_user_by_id"]

import pandas as pd
from db import get_connection

def get_all_users():
    sql = """
        SELECT 
            u.user_id,
            u.first_name,
            u.last_name,
            u.email,
            u.phone,
            u.address
        FROM users u
        ORDER BY u.last_name, u.first_name
    """
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn)
    finally:
        conn.close()
    return df

def search_users(search_text: str):
    sql = """
        SELECT 
            u.user_id,
            u.first_name,
            u.last_name,
            u.email,
            u.phone,
            u.address
        FROM users u
        WHERE u.last_name LIKE %s
           OR u.first_name LIKE %s
           OR u.phone LIKE %s
           OR u.email LIKE %s
        ORDER BY u.last_name, u.first_name
    """
    like = f"%{search_text}%"
    params = (like, like, like, like)
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn, params=params)
    finally:
        conn.close()
    return df

def get_user_details(user_id: int):
    sql = """
        SELECT 
            u.user_id,
            u.first_name,
            u.last_name,
            u.email,
            u.phone,
            u.address,
            JSON_EXTRACT(u.passport_json, '$.series') AS passport_series,
            JSON_EXTRACT(u.passport_json, '$.number') AS passport_number,
            JSON_EXTRACT(u.passport_json, '$.issued_by') AS passport_issued_by,
            JSON_EXTRACT(u.passport_json, '$.issue_date') AS passport_issue_date
        FROM users u
        WHERE u.user_id = %s
    """
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn, params=(user_id,))
    finally:
        conn.close()
    return df
