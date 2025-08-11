import streamlit as st

def DB_CONFIG():
    db_config = st.secrets["db_config"]
    return {
        "host": db_config.get("host"),
        "user": db_config.get("user"),
        "password": db_config.get("password"),
        "database": db_config.get("database"),
        "port": db_config.get("port", 3306),
        "charset": "utf8mb4"
    }

def ADMIN_PASSWORD():
    return st.secrets["admin_password"]
