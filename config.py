# config.py（新写法，安全）

import streamlit as st

def DB_CONFIG():
    return st.secrets["db_config"]

def ADMIN_PASSWORD():
    return st.secrets["admin_password"]