import uuid
import requests
import streamlit as st

from settings import BACKEND_URL

st.set_page_config(page_title="NotebookLLM Clone", page_icon="📚", layout="wide")

if "token" not in st.session_state:
    st.session_state.token = None
if "notebook_id" not in st.session_state:
    st.session_state.notebook_id = str(uuid.uuid4())[:8]
if "ingested" not in st.session_state:
    st.session_state.ingested = False
if "messages" not in st.session_state:
    st.session_state.messages = []


def auth_headers():
    if not st.session_state.token:
        return {}
    return {"Authorization": f"Bearer {st.session_state.token}"}


# ---------- SIDEBAR ----------

with st.sidebar:
    st.title("🔐 Login")

    email = st.text_input("Email")
    if st.button("Login"):
        r = requests.post(f"{BACKEND_URL}/login", json={"email": email})
        st.session_state.token = r.json()["access_token"]
        st.success("Logged in")

    st.divider()

    st.text_input("Notebook ID", value=st.session_state.notebook_id)
    uploaded_files = st.file_uploader(
        "Upload PDF or TXT",
        type=["pdf", "txt"],
        accept_multiple_files=True,
    )

    if uploaded_files and st.button("🚀 Process Documents"):
        files_payload = [
            ("files", (f.name, f.getvalue(), f.type))
            for f in uploaded_files
        ]

        r = requests.post(
            f"{BACKEND_URL}/ingest",
            params={"notebook_id": st.session_state.notebook_id},
            files=files_payload,
            headers=auth_headers(),
        )

        if r.status_code == 200:
            st.session_state.ingested = True
            st.success("Documents ingested")
        else:
            st.error(r.text)


# ---------- CHAT ----------

st.title("📚 NotebookLLM Clone")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if st.session_state.ingested:
    if prompt := st.chat_input("Ask a question"):
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        r = requests.post(
            f"{BACKEND_URL}/chat",
            json={
                "notebook_id": st.session_state.notebook_id,
                "question": prompt,
            },
            headers=auth_headers(),
        )

        answer = r.json()["answer"]
        st.chat_message("assistant").markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})