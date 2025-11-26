import streamlit as st

from db import test_connection
from queries.analytics_queries import (
    get_global_summary,
    get_top_products_by_principal,
)

st.set_page_config(
    page_title="Дашборд відділення кредитування",
    layout="wide"
)

st.title("Дашборд відділення надання кредитів")

ok, msg = test_connection()
if ok:
    st.success(msg)
else:
    st.error(msg)

st.markdown("## Загальні показники")

summary_df = get_global_summary()
if not summary_df.empty:
    total_credits = int(summary_df.loc[0, "total_credits"])
    active_credits = int(summary_df.loc[0, "active_credits"])
    total_principal = float(summary_df.loc[0, "total_principal"])
    active_principal = float(summary_df.loc[0, "active_principal"])

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Усього кредитів", total_credits)
    col2.metric("Активних кредитів", active_credits)
    col3.metric("Сума виданих кредитів", f"{total_principal:,.2f} грн")
    col4.metric("Активний портфель", f"{active_principal:,.2f} грн")
else:
    st.warning("Немає даних по кредитах.")

st.markdown("## Топ кредитних продуктів за обсягом")

top_products_df = get_top_products_by_principal(limit=5)
if not top_products_df.empty:
    st.dataframe(top_products_df)
else:
    st.info("Немає даних по кредитних продуктах.")

st.info(
    "Використовуйте сторінки ліворуч "
    "(`Клієнти`, `Кредити`, `Платежі`, `Аналітика`) для детального перегляду."
)
