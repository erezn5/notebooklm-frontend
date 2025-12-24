# notebooklm-frontend
Streamlit-based frontend for a NotebookLM-style RAG application. Handles user interaction, document upload, and communication with a FastAPI backend.

streamlit run frontend/ui.py

# How to start
### 1) Create venv

python3 -m venv venv --p=3.11

### 2) activate the venv
source venv/bin/activate

### 3) install requirements into the virtual environment
pip install -r requirements.txt

### 4) Run the frontend
streamlit run frontend/ui.py