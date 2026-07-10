import os

# ==============================
# Project Root Directory
# ==============================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ==============================
# Dataset
# ==============================

DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "healthcare_dataset.csv"
)

# ==============================
# SQLite Database
# ==============================

DATABASE_PATH = os.path.join(
    BASE_DIR,
    "database",
    "patients.db"
)

# ==============================
# Hospital Policy PDFs
# ==============================

POLICY_FOLDER = os.path.join(
    BASE_DIR,
    "policies"
)

# ==============================
# FAISS Vector Database
# ==============================

VECTOR_DB_PATH = os.path.join(
    BASE_DIR,
    "vectorstore"
)

# ==============================
# Embedding Model
# ==============================

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# ==============================
# Ollama Model
# ==============================

OLLAMA_MODEL = "llama3.2:3b"

# ==============================
# Flask Settings
# ==============================

HOST = "127.0.0.1"

PORT = 8000

DEBUG = True