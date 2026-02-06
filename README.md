# 🍳 Local AI Recipe Assistant & Chatbot

An end-to-end local LLM application that takes ingredients and suggests recipes. Built with a fine-tuned Llama-3.2-3B model, served via Ollama, and wrapped in a FastAPI/Streamlit stack.

## ✨ Features & Architecture

### 1. Server Setup (Local Inference)
- **Engine:** [Ollama](https://ollama.com/)
- **Logic:** Manages GGUF model files and provides a local REST API. It allows the model to run efficiently on **CPU** using 4-bit quantization.

### 2. Fine-Tuning (Specialized Intelligence)
- **Stack:** Unsloth + QLoRA
- **Dataset:** `data/recipes.jsonl` (Alpaca formatting).
- **Execution:** 
  - **GPU Users:** Run `scripts/finetune.py`.
  - **No-GPU Users:** Recomended to use the provided `scripts/colab_finetune.ipynb` on Google Colab to train for free and download the weights.

### 3. API Integration (Backend)
- **Framework:** FastAPI
- **Logic:** Handles user queries, manages prompt templating, communicates with the Ollama server, and returns structured JSON responses.
- **Resilience:** Includes an automatic fallback to the base Llama-3.2 model if a custom model is missing.

### 4. Chatbot Development (Frontend)
- **Framework:** Streamlit
- **UI:** Premium web interface with interactive input, status spinners, and beautifully rendered Markdown recipes.

---

## 🛠️ Setup Instructions

### 1. Prerequisites
- **Python 3.10+**
- **Ollama:** [Download & Install](https://ollama.com/download)

### 2. Installation
```bash
pip install -r requirements.txt
```

### 3. Model Preparation
**Option A: CPU Only (Quickest)**
```bash
ollama pull llama3.2
ollama create recipe-bot -f Modelfile.base
```

**Option B: Fine-Tuned (High Performance)**
1. Use `scripts/colab_finetune.ipynb` in Google Colab (select T4 GPU).
2. Download the resulting `.gguf` file to this folder.
3. Run: `ollama create recipe-bot -f Modelfile`

---

## 🏃 Running the Application

1. **Start Ollama:** Ensure the Ollama app is running in your system tray.
2. **Start Backend:**
   ```bash
   cd backend
   python main.py
   ```
3. **Start Frontend:**
   ```bash
   cd frontend
   streamlit run app.py
   ```

---

## 📂 Project Structure
- `data/`: Fine-tuning datasets (`recipes.jsonl`).
- `scripts/`: Training scripts for local and cloud (Colab).
- `backend/`: FastAPI server implementation.
- `frontend/`: Streamlit web UI.
- `Modelfile`: Configuration for localized Ollama deployment.

## 🧪 Sample Interaction
- **Input:** `Chicken, Spinach, Garlic`
- **Output:** A formatted Markdown recipe for "Garlic Spinach Chicken" with ingredients and step-by-step instructions.

---
*Created as part of the Local LLM Integration & Chatbot task.*
