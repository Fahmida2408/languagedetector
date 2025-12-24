#Streamlit is a framework for making quick web apps in Python.

import streamlit as st
#detect_language is custom function inside rules.py
from rules import detect_language
#Sets browser tab title, icon, and page layout.
st.set_page_config(
    page_title="Language Detector AI",
    page_icon="🌍",
    layout="centered"
)
#define two CSS classes:

#.main-title (big green title)

#.sub-text (smaller grey subtitle)
st.markdown("""
<style>
.main-title {
    font-size: 3rem;
    color: #4CAF50;
    text-align: center;
    font-weight: bold;
}
.sub-text {
    text-align: center;
    color: #555;
    font-size: 1.2rem;
}
</style>
""", unsafe_allow_html=True)
#draws a horizontal divider
st.markdown('<div class="main-title">🌍 Language Detector AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-text">Detect the language of any message using NLP</div>', unsafe_allow_html=True)
st.write("---")
#input_text 

input_text = st.text_area("✍️ Paste your text here:", height=150)
#for button
col1, col2, col3 = st.columns([1,2,1])
with col2:
    detect_btn = st.button("🚀 Detect Language", use_container_width=True)
    #sentence should be a longer one
if len(user_input.strip()) < 10:
    st.warning("Please enter a longer sentence for accurate language detection.")
else:
    # existing detection code
 if detect_btn:
    if input_text.strip():
        with st.spinner("Analyzing text patterns..."):
            language = detect_language(input_text)

        if language == "Unknown ❓":
            st.warning("⚠️ Could not confidently detect the language.")
        else:
            st.success(f"✅ Detected Language: **{language}**")
    else:
        st.warning("Please enter some text first!")
