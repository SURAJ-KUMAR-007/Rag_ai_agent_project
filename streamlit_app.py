import requests
import streamlit as st

API_BASE = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="GenAI Agent – RAG + Tools",
    page_icon="🤖",
    layout="centered",
)

st.title("🤖 GenAI Agent – RAG + Tools Demo")
st.caption(
    "FastAPI + Ollama + ChromaDB + Tools (calculator, weather, search, RAG) "
    "with Streamlit frontend"
)

st.markdown("---")

# ---------- File upload section ----------
st.subheader("1️⃣ Upload Document to Vector DB")

uploaded_file = st.file_uploader(
    "Upload a .txt or simple PDF (for now plain text works best):",
    type=["txt", "pdf"],
)

if st.button("Upload to Backend"):
    if not uploaded_file:
        st.warning("Please choose a file first.")
    else:
        try:
            files = {
                "file": (uploaded_file.name, uploaded_file.getvalue())
            }
            with st.spinner("Uploading and indexing into ChromaDB..."):
                res = requests.post(f"{API_BASE}/upload", files=files, timeout=120)
            if res.status_code == 200:
                data = res.json()
                st.success(f"Uploaded: {data.get('filename', uploaded_file.name)} and stored in vector DB.")
            else:
                st.error(f"Upload failed: {res.status_code} - {res.text}")
        except Exception as e:
            st.error(f"Error calling backend: {e}")

st.markdown("---")

# ---------- Chat section ----------
st.subheader("2️⃣ Chat with the Agent")

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []  # list of (role, text)

# Show previous messages
for role, text in st.session_state["chat_history"]:
    if role == "user":
        st.markdown(f"**🧑 You:** {text}")
    else:
        st.markdown(f"**🤖 Agent:** {text}")

question = st.text_input(
    "Ask a question ",
    value="",
)

col1, col2 = st.columns([1, 4])
with col1:
    ask_clicked = st.button("Ask")

if ask_clicked and question.strip():
    # Add user message
    st.session_state["chat_history"].append(("user", question.strip()))

    try:
        with st.spinner("Agent is thinking..."):
            res = requests.post(
                f"{API_BASE}/ask",
                json={"question": question.strip()},
                timeout=120,
            )
        if res.status_code == 200:
            data = res.json()
            answer = data.get("answer", "[No 'answer' field in response]")
        else:
            answer = f"Backend error: {res.status_code} - {res.text}"
    except Exception as e:
        answer = f"Error calling backend: {e}"

    # Add agent message
    st.session_state["chat_history"].append(("agent", answer))

    # Rerun to display chat
    st.rerun()

st.markdown(
    """
**Tips:**
- After upload, try: `What is LangChain?` or `Explain agents in LangChain.` (should use RAG).
- Try: `evaluate (3+3)*3` (calculator tool).
- Try: `what is the weather in delhi` (weather tool).
- Try: `search python` (local JSON search tool).
""")
