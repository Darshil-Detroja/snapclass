import os

import streamlit as st
from supabase import create_client, Client


def _get_secret(key: str) -> str:
    """Read a secret from environment variables first, then Streamlit secrets."""
    if key in os.environ:
        return os.environ[key]
    return st.secrets[key]


supabase: Client = create_client(
    _get_secret("SUPABASE_URL"),
    _get_secret("SUPABASE_KEY")
)