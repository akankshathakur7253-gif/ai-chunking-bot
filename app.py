import streamlit as st
from chunking_agent import chunk_text

# Page Config
st.set_page_config(
    page_title="AI Chunking Bot",
    page_icon="📄",
    layout="wide"
)

# Custom Dark Theme CSS
st.markdown("""
<style>

/* Main App */
.stApp {
    background-color: #0E1117;
    color: white;
}

/* Title */
.main-title {
    text-align: center;
    color: #FFFFFF;
    font-size: 40px;
    font-weight: bold;
    margin-bottom: 20px;
}

/* Text Area */
.stTextArea textarea {
    background-color: #1E1E1E !important;
    color: white !important;
    border: 1px solid #4F46E5 !important;
    border-radius: 12px !important;
}

/* Slider Labels */
label {
    color: white !important;
    font-weight: 600 !important;
}

/* Button */
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #4F46E5, #7C3AED);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-size: 16px;
    font-weight: bold;
}

.stButton > button:hover {
    transform: scale(1.02);
    transition: 0.3s;
}

/* Expander */
.streamlit-expanderHeader {
    font-size: 18px;
    font-weight: bold;
}

/* Success Message */
.stSuccess {
    border-radius: 10px;
}

/* Warning Message */
.stWarning {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# Title
st.markdown(
    '<h1 class="main-title">📄 AI Chunking Bot</h1>',
    unsafe_allow_html=True
)

# Text Input
text = st.text_area(
    "Paste your text here",
    height=250,
    placeholder="Enter or paste your text..."
)

# Sliders
col1, col2 = st.columns(2)

with col1:
    chunk_size = st.slider(
        "Chunk Size",
        min_value=100,
        max_value=1000,
        value=300
    )

with col2:
    overlap = st.slider(
        "Chunk Overlap",
        min_value=0,
        max_value=200,
        value=50
    )

# Generate Button
if st.button("🚀 Generate Chunks"):

    if text.strip():

        chunks = chunk_text(
            text,
            chunk_size,
            overlap
        )

        st.success(f"✅ Total Chunks Generated: {len(chunks)}")

        for i, chunk in enumerate(chunks, start=1):
            with st.expander(f"📦 Chunk {i}"):
                st.write(chunk)

        st.download_button(
            label="⬇ Download Chunks",
            data="\n\n".join(chunks),
            file_name="chunks.txt",
            mime="text/plain"
        )

    else:
        st.warning("⚠ Please enter some text first.")