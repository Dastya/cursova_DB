import pandas as pd

def get_credits(*args, **kwargs):
    """Stub: return empty DataFrame for credits list"""
    return pd.DataFrame()

def get_credit_by_id(credit_id):
    """Stub: return empty DataFrame for a single credit"""
    return pd.DataFrame()

__all__ = ["get_credits", "get_credit_by_id"]

import pandas as pd
from db import get_connection

def get_all_credits(status_filter: str = "ALL"):
    base_sql = """
        SELECT 
            c.credit_id,
            CONCAT(u.first_name, ' ', u.last_name) AS client_name,
            cp.name AS product_name,
            CONCAT(e.first_name, ' ', e.last_name) AS employee_name,
            c.start_date,
            c.principal_amount,
            c.term_months,
            c.total_amount,
            c.monthly_payment,
            CASE WHEN c.is_repaid = 1 THEN 'Погашений' ELSE 'Активний' END AS status
        FROM credits c
        JOIN users u ON c.user_id = u.user_id
        JOIN credit_products cp ON c.product_id = cp.product_id
        JOIN employees e ON c.employee_id = e.employee_id
    """
    where = ""
    params = ()
    if status_filter == "ACTIVE":
        where = " WHERE c.is_repaid = 0"
    elif status_filter == "REPAID":
        where = " WHERE c.is_repaid = 1"

    sql = base_sql + where + " ORDER BY c.start_date DESC"

    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn, params=params)
    finally:
        conn.close()
    return df

def get_active_credits_overview_by_user(user_id: int):
    sql = """
        SELECT 
            c.credit_id,
            CONCAT(u.first_name, ' ', u.last_name) AS client_name,
            cp.name AS product_name,
            c.term_months,
            COUNT(p.payment_id) AS payments_made,
            (c.term_months - COUNT(p.payment_id)) AS payments_left,
            c.total_amount AS total_to_pay,
            IFNULL(SUM(p.amount), 0) AS already_paid,
            (c.total_amount - IFNULL(SUM(p.amount), 0)) AS remaining_amount
        FROM credits c
        JOIN users u ON c.user_id = u.user_id
        JOIN credit_products cp ON c.product_id = cp.product_id
        LEFT JOIN payments p ON c.credit_id = p.credit_id
        WHERE c.user_id = %s
          AND c.is_repaid = 0
        GROUP BY c.credit_id, client_name, product_name, c.term_months, c.total_amount
    """
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn, params=(user_id,))
    finally:
        conn.close()
    return df

def get_credit_payments_overview(credit_id: int):
    sql_credit = """
        SELECT 
            c.credit_id,
            CONCAT(u.first_name, ' ', u.last_name) AS client_name,
            cp.name AS product_name,
            c.start_date,
            c.term_months,
            c.principal_amount,
            c.total_amount,
            c.monthly_payment,
            CASE WHEN c.is_repaid = 1 THEN 'Погашений' ELSE 'Активний' END AS status
        FROM credits c
        JOIN users u ON c.user_id = u.user_id
        JOIN credit_products cp ON c.product_id = cp.product_id
        WHERE c.credit_id = %s
    """

    sql_payments = """
        SELECT 
            p.payment_id,
            p.payment_date,
            p.amount,
            p.payment_type,
            p.comment
        FROM payments p
        WHERE p.credit_id = %s
        ORDER BY p.payment_date
    """

    sql_summary = """
        SELECT 
            IFNULL(SUM(p.amount), 0) AS already_paid,
            (c.total_amount - IFNULL(SUM(p.amount), 0)) AS remaining_amount,
            COUNT(p.payment_id) AS payments_made
        FROM credits c
        LEFT JOIN payments p ON c.credit_id = p.credit_id
        WHERE c.credit_id = %s
        GROUP BY c.total_amount
    """

    conn = get_connection()
    try:
        df_credit = pd.read_sql(sql_credit, conn, params=(credit_id,))
        df_payments = pd.read_sql(sql_payments, conn, params=(credit_id,))
        df_summary = pd.read_sql(sql_summary, conn, params=(credit_id,))
    finally:
        conn.close()

    return df_credit, df_payments, df_summary
