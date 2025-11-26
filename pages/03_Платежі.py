import streamlit as st
from queries.payments_queries import get_payments_filtered

st.set_page_config(page_title="Платежі", layout="wide")

st.title("Платежі")

st.subheader("Фільтр платежів")

col1, col2 = st.columns(2)

with col1:
    credit_id_input = st.text_input("ID кредиту (опціонально)")
with col2:
    payment_type = st.selectbox(
        "Тип платежу",
        options=["Усі", "PLANNED", "EARLY", "PENALTY"]
    )

credit_id = None
if credit_id_input.strip():
    try:
        credit_id = int(credit_id_input.strip())
    except ValueError:
        st.error("ID кредиту має бути числом.")

payment_type_param = None
if payment_type != "Усі":
    payment_type_param = payment_type
else:
    payment_type_param = "ALL"

if st.button("Завантажити платежі"):
    df = get_payments_filtered(credit_id=credit_id, payment_type=payment_type_param)
    if df.empty:
        st.info("Платежів за вказаними критеріями не знайдено.")
    else:
        st.subheader("Результати")
        st.dataframe(df, use_container_width=True)
