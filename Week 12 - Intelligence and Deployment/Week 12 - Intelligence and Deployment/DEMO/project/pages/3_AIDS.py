import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="AI", layout="wide")
require_login()
st.title("AI")

dashboard_tab, view_tab = st.tabs(["Dashboard", "View Data"])

with dashboard_tab:
    conn = connect_database()
    df = get_all_records(conn)
    conn.close()
    if df.empty:
        st.info("The database is empty. Run `python load_data.py` in the terminal first.")
        st.stop()

    text_columns = list(df.select_dtypes(exclude="number").columns)
    number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]
    category = st.selectbox("Group by (text column)", text_columns)
    value = st.selectbox("Measure (number column)", number_columns)
    choices = sorted(df[category].dropna().unique())
    chosen = st.multiselect(f"Show these {category} values", choices, default=choices)
    df = df[df[category].isin(chosen)].dropna(subset=[value])

    c1, c2, c3 = st.columns(3)
    c1.metric("Rows", len(df))
    c2.metric(f"Average {value}", round(df[value].mean(), 2))
    c3.metric(f"Highest {value}", df[value].max())

    left, right = st.columns(2)
    left.subheader(f"Rows per {category}")
    left.bar_chart(df[category].value_counts())
    right.subheader(f"Average {value} per {category}")
    right.bar_chart(df.groupby(category)[value].mean())
    st.subheader(f"Every row: {value}")
    st.line_chart(df[value].reset_index(drop=True))

with view_tab:
    conn = connect_database()
    df = get_all_records(conn)
    conn.close()
    st.dataframe(df)