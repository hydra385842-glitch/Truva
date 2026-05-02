import streamlit as st
import os

st.set_page_config(
    page_title="TRUVA — Üç Bin Yılın Hikâyesi",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide all Streamlit chrome
st.markdown("""
<style>
#MainMenu, header, footer, .stDeployButton,
[data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stStatusWidget"], .stAppDeployButton { display: none !important; }
body, .stApp, [data-testid="stAppViewContainer"],
[data-testid="stMain"], .main, .block-container {
    margin: 0 !important; padding: 0 !important;
    background: #09090b !important;
    overflow: hidden !important;
}
iframe { border: none !important; display: block !important; }
</style>
""", unsafe_allow_html=True)

html_path = os.path.join(os.path.dirname(__file__), "truva.html")
with open(html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

st.components.v1.html(html_content, height=1080, scrolling=False)
