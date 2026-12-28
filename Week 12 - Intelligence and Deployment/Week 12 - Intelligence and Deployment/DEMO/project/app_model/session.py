"""
session.py - Week 11: remember who is logged in. (st.session_state survives page reruns.)
"""

import streamlit as st


def apply_app_theme():
    st.markdown(
        """
        <style>
        .stApp {
            color: #e7eefb;
            background:
                radial-gradient(ellipse at 12% 0%, rgba(14, 165, 233, 0.16), transparent 34%),
                radial-gradient(ellipse at 92% 18%, rgba(99, 102, 241, 0.12), transparent 30%),
                #0b1220;
            background-attachment: fixed;
        }

        [data-testid="stHeader"] {
            background: rgba(11, 18, 32, 0.72);
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #121e30 0%, #0c1423 100%);
            border-right: 1px solid rgba(148, 163, 184, 0.16);
        }

        [data-testid="stSidebarNav"] a {
            border-radius: 10px;
            transition: background-color 140ms ease, color 140ms ease;
        }

        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background: rgba(56, 189, 248, 0.16);
            color: #7dd3fc !important;
        }

        [data-testid="stSidebarNav"] a[aria-current="page"] span {
            color: #7dd3fc !important;
        }

        h1, h2, h3 {
            color: #f1f5f9;
            letter-spacing: -0.025em;
        }

        [data-testid="stMetric"] {
            padding: 18px 20px;
            background: rgba(18, 30, 48, 0.86);
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 16px;
        }

        [data-testid="stMetricValue"] {
            color: #7dd3fc;
        }

        [data-testid="stTabs"] button[aria-selected="true"] {
            color: #7dd3fc;
            border-bottom-color: #38bdf8;
        }

        [data-testid="stAlert"] {
            border-radius: 12px;
        }

        .stButton > button, .stFormSubmitButton > button {
            border-radius: 10px;
            border: 1px solid rgba(56, 189, 248, 0.42);
            background: linear-gradient(135deg, #0e7490, #2563eb);
            color: #f8fafc;
            font-weight: 600;
            transition: filter 140ms ease, transform 140ms ease;
        }

        .stButton > button:hover, .stFormSubmitButton > button:hover {
            filter: brightness(1.12);
            border-color: #7dd3fc;
            transform: translateY(-1px);
        }

        [data-testid="stDataFrame"] {
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 14px;
            overflow: hidden;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def init_session():
    """Make sure the three login values exist."""
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
        st.session_state["username"] = ""
        st.session_state["role"] = ""
    apply_app_theme()


def log_in(username, role):
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role


def log_out():
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""


def require_login():
    """Put this at the top of every page that needs a login. Logged out? The page stops here."""
    init_session()
    if not st.session_state["logged_in"]:
        st.warning("Please log in first: go to the Home page.")
        st.stop()
    st.sidebar.write(f"Logged in as **{st.session_state['username']}**")
