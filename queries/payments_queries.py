import pandas as pd

def get_payments(*args, **kwargs):
    """Stub: return empty DataFrame for payments list"""
    return pd.DataFrame()

def get_payment_by_id(payment_id):
    """Stub: return empty DataFrame for a single payment"""
    return pd.DataFrame()

__all__ = ["get_payments", "get_payment_by_id"]

import pandas as pd
from db import get_connection

def get_payments_filtered(credit_id: int | None = None,
                          payment_type: str | None = None):
    base_sql = """
        SELECT 
            p.payment_id,
            p.credit_id,
            p.payment_date,
            p.amount,
            p.payment_type,
            p.comment
        FROM payments p
        WHERE 1=1
    """
    params = []
    if credit_id is not None:
        base_sql += " AND p.credit_id = %s"
        params.append(credit_id)
    if payment_type and payment_type != "ALL":
        base_sql += " AND p.payment_type = %s"
        params.append(payment_type)

    base_sql += " ORDER BY p.payment_date DESC"

    conn = get_connection()
    try:
        df = pd.read_sql(base_sql, conn, params=tuple(params))
    finally:
        conn.close()
    return df

def get_user_payments_history(user_id: int):
    sql = """
        SELECT 
            u.user_id,
            CONCAT(u.first_name, ' ', u.last_name) AS client_name,
            c.credit_id,
            p.payment_id,
            p.payment_date,
            p.amount,
            p.payment_type
        FROM users u
        JOIN credits c ON u.user_id = c.user_id
        JOIN payments p ON c.credit_id = p.credit_id
        WHERE u.user_id = %s
        ORDER BY p.payment_date
    """
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn, params=(user_id,))
    finally:
        conn.close()
    return df
