import os
from dotenv import load_dotenv

DEFAULT_ALPHA = 1.0
DEFAULT_BETA = 2.0
DEFAULT_EVAPORATION_RATE = 0.5
DEFAULT_NUM_ANTS = 20
DEFAULT_NUM_ITERATIONS = 100
DEFAULT_Q = 100.0
START_INDEX = 0


def get_api_key():
    load_dotenv(override=True)
    try:
        import streamlit as st
        if "GOOGLE_MAPS_API_KEY" in st.secrets:
            return st.secrets["GOOGLE_MAPS_API_KEY"]
    except Exception:
        pass
    return os.getenv("GOOGLE_MAPS_API_KEY", "").strip()
