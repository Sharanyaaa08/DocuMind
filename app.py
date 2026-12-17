
import streamlit as st
import tempfile
import os
import fitz
from rag import process_pdfs, answer_question

st.set_page_config(
    page_title="DocuMind",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f2f6ff;
    color: #172b4d;
}

[data-testid="stSidebar"] {
    background-color: #142544;
}

[data-testid="stSidebar"] * {
    color: #f1f5ff;
}

/* Make uploaded file name visible */
[data-testid="stFileUploader"] section {
    background-color: #ffffff;
}

[data-testid="stFileUploader"] section * {
    color: #172b4d !important;
}

[data-testid="stFileUploader"] small {
    color: #52647e !important;
}

/* Make success message text dark and visible */
[data-testid="stSidebar"] [data-testid="stAlert"] {
    background-color: #e5f7ed;
}

[data-testid="stSidebar"] [data-testid="stAlert"] * {
    color: #145c3b !important;
}

/* Make total chunks text visible */
[data-testid="stSidebar"] [data-testid="stMetricLabel"] {
    color: #dce8ff !important;
}

[data-testid="stSidebar"] [data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* Main heading */
.main-title {
    color: #173b70;
    font-size: 32px;
    font-weight: 750;
}

.subtitle {
    color: #71819a;
    font-size: 15px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: white;
    border: 1px solid #dce5f2;
    border-radius: 14px;
    padding: 16px;
    color: #172b4d;
}

/* Buttons */
.stButton > button {
    background: #3268df;
    color: white;
    border: none;
    border-radius: 9px;
}

.stButton > button:hover {
    background: #2455c5;
    color: white;
}

/* Chat input */
[data-testid="stChatInput"] {
    background-color: #ffffff;
}
</style>
""", unsafe_allow_html=True)


# SESSION STATE
if "processed" not in st.session_state:
    st.session_state.processed = False

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chunks" not in st.session_state:
    st.session_state.chunks = 0

if "pdf_files" not in st.session_state:
    st.session_state.pdf_files = {}

if "selected_source" not in st.session_state:
    st.session_state.selected_source = None


def display_sources(sources, key_prefix):

    if sources:
        st.caption("📄 Sources — click to open the relevant page:")

        cols = st.columns(len(sources))

        for i, source in enumerate(sources):

            filename = source["filename"]
            page = source["page"]

            with cols[i]:
                if st.button(
                    f"{filename} · Page {page}",
                    key=f"{key_prefix}_{i}_{filename}_{page}"
                ):
                    st.session_state.selected_source = {
                        "filename": filename,
                        "page": page
                    }


# SIDEBAR
with st.sidebar:

    st.markdown("# 📚 DocuMind")
    st.caption("YOUR AI DOCUMENT ASSISTANT")

    st.divider()

    st.markdown("### Upload your documents")

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("⚡ Process Documents", use_container_width=True):

        if not uploaded_files:
            st.warning("Please upload at least one PDF.")

        else:

            temp_files = []
            pdf_data = {}

            with st.spinner("Processing your documents..."):

                try:
                    for uploaded_file in uploaded_files:

                        with tempfile.NamedTemporaryFile(
                            delete=False,
                            suffix=".pdf"
                        ) as temp_file:

                            temp_file.write(uploaded_file.getbuffer())
                            temp_files.append(
                                (temp_file.name, uploaded_file.name)
                            )

                        pdf_data[uploaded_file.name] = uploaded_file.getvalue()

                    chunks = process_pdfs(temp_files)

                    st.session_state.processed = True
                    st.session_state.pdf_files = pdf_data
                    st.session_state.chunks = chunks
                    st.session_state.messages = []
                    st.session_state.selected_source = None

                    st.success("Documents processed successfully!")

                except Exception as e:
                    st.error(f"Processing failed: {e}")

                finally:
                    for temp_path, filename in temp_files:
                        if os.path.exists(temp_path):
                            os.remove(temp_path)

    if st.session_state.processed:

        st.divider()

        

        st.markdown("**Active documents:**")

        for filename in st.session_state.pdf_files:
            st.markdown(f"📄 {filename}")

        st.metric("Total chunks", st.session_state.chunks)

    st.divider()

    st.markdown("### How it works")

    st.markdown("""
    1. 📄 Upload your PDFs
    2. 🔍 Retrieve relevant information
    3. 🤖 Generate AI answers
    """)


# MAIN AREA
st.markdown(
    '<div class="main-title">Your Documents, Understood. ✨</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your personal AI workspace to explore documents, discover insights and get answers.</div>',
    unsafe_allow_html=True
)

st.write("")


if not st.session_state.processed:

    st.info("👈 Upload PDFs in the sidebar to get started.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📄 Upload")
        st.write("Upload your PDF documents and let DocuMind process them.")

    with col2:
        st.markdown("### 🔍 Discover")
        st.write("Find relevant information using semantic search.")

    with col3:
        st.markdown("### 🤖 Understand")
        st.write("Get AI-generated answers grounded in your documents.")


else:

    st.markdown("### 📄 Active documents")

    for filename in st.session_state.pdf_files:
        st.caption(f"• {filename}")

    # DISPLAY CHAT HISTORY
    for index, message in enumerate(st.session_state.messages):

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sources"):
                display_sources(
                    message["sources"],
                    f"history_{index}"
                )

    # CHAT INPUT
    question = st.chat_input("Ask anything about your documents...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching your documents and generating an answer..."):

                try:
                    answer, sources = answer_question(
                        question,
                        st.session_state.messages[:-1]
                    )

                    st.markdown(answer)

                    display_sources(
                        sources,
                        f"new_{len(st.session_state.messages)}"
                    )

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as e:
                    st.error(f"Error: {e}")


# PDF PAGE PREVIEW
if st.session_state.selected_source is not None:

    st.divider()

    filename = st.session_state.selected_source["filename"]
    page_number = st.session_state.selected_source["page"]

    st.markdown(
        f"### 📖 Document Preview — {filename}, Page {page_number}"
    )

    if st.button("Close page preview"):
        st.session_state.selected_source = None
        st.rerun()

    try:
        pdf_bytes = st.session_state.pdf_files[filename]

        document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        if 1 <= page_number <= len(document):

            page = document[page_number - 1]
            pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5))

            st.image(
                pix.tobytes("png"),
                use_container_width=True
            )

        else:
            st.error("This page does not exist in the PDF.")

        document.close()

    except Exception as e:
        st.error(f"Could not open PDF page: {e}")
