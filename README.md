# RAG-PDF-Chatbot

A **Retrieval-Augmented Generation (RAG)** pipeline to chat with your own PDFs using **FAISS**, **MiniLM embeddings**, and a local **LLaMA model**.

---

## 🔧 Installation & Setup

### 1️⃣ Get the Project Code

**Option A (Recommended): Clone using Git**
```bash
git clone https://github.com/Saira25/rag-pdf-chatbot.git
cd rag-pdf-chatbot
````

**Option B: Download as ZIP**

* Go to the repository: [rag-pdf-chatbot](https://github.com/Saira25/rag-pdf-chatbot)
* Click **Code → Download ZIP**
* Extract the ZIP file
* Open the folder in your terminal

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

**Activate it:**

* **Windows (PowerShell)**

  ```powershell
  .venv\Scripts\activate
  ```

* **Linux / Mac**

  ```bash
  source .venv/bin/activate
  ```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Download Required Models

**Sentence Embedding Model (MiniLM)**

* Download from Hugging Face: [`all-MiniLM-L6-v2`](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
* Place the folder inside:

  ```
  rag-pdf-chatbot/models/all-MiniLM-L6-v2
  ```

**LLaMA / Mistral Model (GGUF format)**

* Example: `Mistral-7B-Instruct-v0.2.Q4_K_M.gguf`
* Place it inside:

  ```
  rag-pdf-chatbot/models/
  ```

---

### 5️⃣ Add the PDFs

Place your PDF documents inside:

```
rag-pdf-chatbot/docs/
```

---

### 6️⃣ Preprocess PDFs into Chunks + FAISS Index

```bash
python extract_and_chunk.py
```

This will:

* Extract text from PDFs
* Split into chunks
* Generate embeddings
* Save `chunks.pkl` and `chunks.index` for retrieval

---

## Usage

You can run the chatbot in **two modes**:

### **Option A: Command-Line (rag\_agent.py)**

```bash
python rag_agent.py
```

Type your question when prompted.

**Example:**

```
Ask a question related to your PDFs (type 'exit' or 'quit' to end): What are the safety precautions for Industrial Cutting Machine?
Answer: Always wear protective gear including gloves, goggles, and ear protection.
```

---

### **Option B: Streamlit Web App**

```bash
streamlit run app.py
```

* Opens a browser interface
* Upload a query and get responses interactively

---

## 📂 Project Structure

```
rag-pdf-chatbot/
│── app.py                 # Streamlit UI for chatbot
│── rag_agent.py           # Terminal chatbot
│── extract_and_chunk.py   # Preprocess PDFs → chunks + embeddings + FAISS index
│── requirements.txt       # Dependencies list
│── README.md              # Installation & usage guide
│── docs/                  # Place your PDFs here
│── models/                # Store downloaded models here
│── chunks.pkl             # Saved text chunks (auto-generated)
│── chunks.index           # FAISS index (auto-generated)
```

---

## ⚠️ Troubleshooting

* **Git not installed / not working**
  👉 Use the ZIP download method (Step 1, Option B).

* **FAISS ImportError**
  👉 Run:

  ```bash
  pip install faiss-cpu
  ```

* **Model path errors (MiniLM or LLaMA not found)**
  👉 Check that models are inside `rag-pdf-chatbot/models/` and paths in the code match.

* **Streamlit not found**
  👉 Install manually:

  ```bash
  pip install streamlit
  ```

* **Python version issues**
  👉 Use **Python 3.9 or 3.10** (recommended for compatibility).

* **Slow performance**
  👉 The code runs on **CPU** by default. If you have **GPU + CUDA**, enable GPU in `SentenceTransformer`.
