from pathlib import Path

import pandas as pd
import streamlit as st

from app_model.session import require_login

st.set_page_config(page_title="Cybersecurity", layout="wide")
require_login()
st.title("Cybersecurity")
st.caption("Synthetic cybersecurity incident data for demonstration and practice.")

data_file = Path(__file__).parent.parent / "DATA" / "cybersecurity_sample.csv"
df = pd.read_csv(data_file)

dashboard_tab, view_tab = st.tabs(["Dashboard", "View Data"])

with dashboard_tab:
    if df.empty:
        st.info("The cybersecurity sample dataset is empty.")
        st.stop()

    text_columns = list(df.select_dtypes(exclude="number").columns)
    number_columns = list(df.select_dtypes("number").columns)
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
    st.dataframe(df)