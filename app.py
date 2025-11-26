# -*- coding: utf-8 -*-
import streamlit as st

st.set_page_config(
    page_title="Chaitanya Academy Database",
    page_icon="📖",
    layout="wide"
)

st.title("📖 Chaitanya Academy Database")

st.markdown("""
Welcome to the Chaitanya Academy Database!

Please select a tool from the sidebar:

### 🔍 Verse Finder
Search for verses by entering text fragments. The system will find matching verses using fuzzy search.

### 📚 Writings Database  
Browse verses by source and original reference. Navigate through texts sequentially.

---

Use the sidebar on the left to navigate between tools.
""")

st.info("👈 Select a tool from the sidebar to get started!")
