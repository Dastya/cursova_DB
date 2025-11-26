import streamlit as st
from queries.users_queries import get_all_users, search_users, get_user_details
from queries.credits_queries import get_active_credits_overview_by_user
from queries.payments_queries import get_user_payments_history

st.title("Клієнти")

search_text = st.text_input("Пошук клієнтів (прізвище, імʼя, телефон, email):")

if st.button("Знайти") and search_text.strip():
    users_df = search_users(search_text.strip())
else:
    users_df = get_all_users()

st.subheader("Список клієнтів")
st.dataframe(users_df, use_container_width=True)

st.markdown("---")
st.subheader("Деталі клієнта та його кредити")

user_id = st.number_input("Введіть ID клієнта", min_value=1, step=1)

col1, col2 = st.columns(2)

with col1:
    if st.button("Показати дані клієнта"):
        details_df = get_user_details(int(user_id))
        if details_df.empty:
            st.warning("Клієнта з таким ID не знайдено.")
        else:
            st.write("Основні дані клієнта:")
            st.dataframe(details_df)

with col2:
    if st.button("Показати активні кредити клієнта"):
        credits_df = get_active_credits_overview_by_user(int(user_id))
        if credits_df.empty:
            st.info("Для цього клієнта немає активних кредитів.")
        else:
            st.write("Активні кредити клієнта:")
            st.dataframe(credits_df, use_container_width=True)

st.markdown("---")
st.subheader("Історія платежів клієнта")

if st.button("Показати платежі клієнта"):
    payments_df = get_user_payments_history(int(user_id))
    if payments_df.empty:
        st.info("Для цього клієнта немає платежів.")
    else:
        st.dataframe(payments_df, use_container_width=True)
