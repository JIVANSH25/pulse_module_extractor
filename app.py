
import streamlit as st
from module_extractor import extract_modules
import json

st.title("Pulse – Module Extraction AI Agent")

urls = st.text_area("Enter Documentation URLs (one per line)")

if st.button("Extract Modules"):
    url_list = [u.strip() for u in urls.splitlines() if u.strip()]
    result = []
    for u in url_list:
        result.extend(extract_modules(u))
    st.json(result)
