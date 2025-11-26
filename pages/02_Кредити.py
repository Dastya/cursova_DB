import streamlit as st
from queries.credits_queries import get_all_credits, get_credit_payments_overview

st.set_page_config(page_title="Кредити", layout="wide")

st.title("Кредити")

status_filter = st.selectbox(
    "Статус кредитів",
    options=["Усі", "Активні", "Погашені"]
)

status_map = {
    "Усі": "ALL",
    "Активні": "ACTIVE",
    "Погашені": "REPAID"
}

credits_df = get_all_credits(status_filter=status_map[status_filter])

st.subheader("Список кредитів")
st.dataframe(credits_df, use_container_width=True)

st.markdown("---")
st.subheader("Деталі конкретного кредиту")

credit_id = st.number_input("Введіть ID кредиту", min_value=1, step=1)

if st.button("Показати деталі кредиту"):
    df_credit, df_payments, df_summary = get_credit_payments_overview(int(credit_id))
    if df_credit.empty:
        st.warning("Кредит з таким ID не знайдено.")
    else:
        st.write("Основні параметри кредиту:")
        st.dataframe(df_credit)

        if not df_summary.empty:
            already_paid = float(df_summary.loc[0, "already_paid"])
            remaining_amount = float(df_summary.loc[0, "remaining_amount"])
            payments_made = int(df_summary.loc[0, "payments_made"])
            col1, col2, col3 = st.columns(3)
            col1.metric("Кількість здійснених платежів", payments_made)
            col2.metric("Вже сплачено", f"{already_paid:,.2f} грн")
            col3.metric("Залишок до сплати", f"{remaining_amount:,.2f} грн")

        st.write("Платежі за цим кредитом:")
        if df_payments.empty:
            st.info("За цим кредитом ще немає платежів.")
        else:
            st.dataframe(df_payments, use_container_width=True)
