import streamlit as st
import plotly.express as px
from queries.analytics_queries import (
    get_branch_portfolio,
    get_employees_efficiency,
    get_penalty_clients,
    get_top_products_by_principal
)

st.set_page_config(page_title="Аналітика", layout="wide")

st.title("Аналітика та звіти")

st.markdown("## Обсяг активного портфеля за відділеннями")

branch_df = get_branch_portfolio()
if branch_df.empty:
    st.info("Немає даних по відділеннях.")
else:
    st.dataframe(branch_df, use_container_width=True)
    fig = px.bar(
        branch_df,
        x="branch_name",
        y="active_principal_sum",
        title="Активний кредитний портфель за відділеннями",
        labels={"branch_name": "Відділення", "active_principal_sum": "Сума тіла кредитів, грн"}
    )
    st.plotly_chart(fig, use_container_width=True)

st.markdown("## Ефективність співробітників")

emp_df = get_employees_efficiency()
if emp_df.empty:
    st.info("Немає даних по співробітниках.")
else:
    st.dataframe(emp_df, use_container_width=True)
    fig2 = px.bar(
        emp_df,
        x="employee_name",
        y="total_principal_issued",
        color="branch_name",
        title="Сума виданих кредитів за співробітниками",
        labels={"employee_name": "Співробітник", "total_principal_issued": "Сума виданих кредитів, грн"}
    )
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("## Клієнти зі штрафними платежами")

penalty_df = get_penalty_clients()
if penalty_df.empty:
    st.info("Штрафних платежів не зафіксовано.")
else:
    st.dataframe(penalty_df, use_container_width=True)

st.markdown("## Топ кредитних продуктів за обсягом")

top_products_df = get_top_products_by_principal(limit=5)
if top_products_df.empty:
    st.info("Немає даних по кредитних продуктах.")
else:
    st.dataframe(top_products_df, use_container_width=True)
    fig3 = px.bar(
        top_products_df,
        x="product_name",
        y="total_principal",
        title="Топ кредитних продуктів за сумою виданих кредитів",
        labels={"product_name": "Продукт", "total_principal": "Сума виданих кредитів, грн"}
    )
    st.plotly_chart(fig3, use_container_width=True)
