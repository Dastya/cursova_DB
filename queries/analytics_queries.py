import pandas as pd
from db import get_connection


def get_global_summary():
    sql = """
        SELECT 
            COUNT(*) AS total_credits,
            SUM(CASE WHEN is_repaid = 0 THEN 1 ELSE 0 END) AS active_credits,
            IFNULL(SUM(principal_amount), 0) AS total_principal,
            IFNULL(SUM(CASE WHEN is_repaid = 0 THEN principal_amount ELSE 0 END), 0) AS active_principal
        FROM credits
    """
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn)
    finally:
        conn.close()
    return df


def get_top_products_by_principal(limit: int = 5):
    sql = """
        SELECT 
            cp.name AS product_name,
            COUNT(c.credit_id) AS credits_count,
            IFNULL(SUM(c.principal_amount), 0) AS total_principal
        FROM credit_products cp
        JOIN credits c ON cp.product_id = c.product_id
        GROUP BY cp.name
        ORDER BY total_principal DESC
        LIMIT %s
    """
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn, params=(limit,))
    finally:
        conn.close()
    return df


def get_branch_portfolio():
    sql = """
        SELECT 
            b.branch_id,
            b.name AS branch_name,
            b.city,
            COUNT(c.credit_id) AS active_credits_count,
            IFNULL(SUM(c.principal_amount), 0) AS active_principal_sum,
            IFNULL(SUM(c.total_amount), 0) AS active_total_amount_sum
        FROM branches b
        JOIN employees e ON b.branch_id = e.branch_id
        JOIN credits c ON e.employee_id = c.employee_id
        WHERE c.is_repaid = 0
        GROUP BY b.branch_id, b.name, b.city
        ORDER BY active_principal_sum DESC
    """
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn)
    finally:
        conn.close()
    return df


def get_employees_efficiency():
    sql = """
        SELECT 
            e.employee_id,
            CONCAT(e.first_name, ' ', e.last_name) AS employee_name,
            b.name AS branch_name,
            COUNT(c.credit_id) AS credits_count,
            IFNULL(SUM(c.principal_amount), 0) AS total_principal_issued,
            IFNULL(SUM(CASE WHEN c.is_repaid = 0 THEN c.principal_amount ELSE 0 END), 0) AS active_principal
        FROM employees e
        JOIN branches b ON e.branch_id = b.branch_id
        LEFT JOIN credits c ON e.employee_id = c.employee_id
        GROUP BY e.employee_id, employee_name, b.name
        ORDER BY total_principal_issued DESC
    """
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn)
    finally:
        conn.close()
    return df


def get_penalty_clients():
    sql = """
        SELECT 
            u.user_id,
            CONCAT(u.first_name, ' ', u.last_name) AS client_name,
            COUNT(p.payment_id) AS penalty_payments_count,
            IFNULL(SUM(p.amount), 0) AS total_penalty_amount
        FROM users u
        JOIN credits c ON u.user_id = c.user_id
        JOIN payments p ON c.credit_id = p.credit_id
        WHERE p.payment_type = 'PENALTY'
        GROUP BY u.user_id, client_name
        HAVING penalty_payments_count > 0
        ORDER BY total_penalty_amount DESC
    """
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn)
    finally:
        conn.close()
    return df
