import streamlit as st
from tabs import depression,eatingdisorder,psychosis,panic,balanced_specific_phobia  # Import all tabs

st.set_page_config(page_title="📊 Dashboard", layout="wide")

st.title("🧠 Mental Health Disorders")


tabs = st.tabs(["Anxiety and Depression","Eating Disorders","Psychosis Disorder","panic disorder","Specific Phobia"])

with tabs[0]:
    depression.show()
with tabs[1]:
    eatingdisorder.show()
with tabs[2]:
    psychosis.show()
with tabs[3]:
    panic.show()
with tabs[4]:
    balanced_specific_phobia.show()