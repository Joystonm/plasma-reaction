"""Fusion — a multi-window plasma field.

Each browser window is a cell showing a WebGL2 shader plasma orb. Windows register their
screen rectangle in localStorage; when two windows touch, their orbs link with a plasma
bridge and fuse into one continuous field across the seam.
"""

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Reaction — a plasma field across your windows",
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      header[data-testid="stHeader"] { display: none !important; }
      [data-testid="stToolbar"] { display: none !important; }
      [data-testid="stDecoration"] { display: none !important; }
      .stApp { background: #03040a !important; overflow: hidden !important; }
      [data-testid="stAppViewContainer"] { padding: 0 !important; }
      .block-container { max-width: 100% !important; padding: 0 !important; margin: 0 !important; }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      [data-testid="stElementContainer"] { margin: 0 !important; }
      iframe { display: block; border: 0; }
      #MainMenu, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

scene_html = Path(__file__).with_name("scene.html").read_text(encoding="utf-8")
components.html(scene_html, height=900, scrolling=False)
