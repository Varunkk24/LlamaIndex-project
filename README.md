# 💬 LlamaIndex Chat Application

Simple RAG chatbot using Llama3.1 + ChromaDB + LlamaIndex

## 🚀 Quick Start

### 1. Install Ollama
```bash
brew install ollama
ollama pull llama3.1
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Add Documents
Place PDF or TXT files in the `data/` folder

### 4. Run Application

**Web UI (Streamlit):**
```bash
# Terminal 1: Start Ollama
ollama serve

# Terminal 2: Start app
streamlit run app.py
```

**CLI:**
```bash
# Terminal 1: Start Ollama
ollama serve

# Terminal 2: Start CLI
python3 test.py
```

## 📁 Project Structure
```
LlamaIndex-project/
├── app.py           # Simple Streamlit web UI
├── test.py          # CLI version
├── requirements.txt # Dependencies
├── data/            # Your PDF/TXT files
└── .chromadb/       # Vector store (auto-created)
```

## 🎯 Features

✅ Chat with your documents
✅ Semantic search via ChromaDB
✅ Local LLM (no API keys needed)
✅ Simple and clean UI
✅ Context-aware responses

## 📚 Supported Files
- PDF files
- TXT files
- DOCX files

## 🔧 System Requirements
- Python 3.8+
- 4GB RAM minimum
- 5GB disk space

## 🛠️ Tech Stack
- **LLM**: Llama3.1 (via Ollama)
- **Vector DB**: ChromaDB
- **Framework**: LlamaIndex
- **UI**: Streamlit (web) or CLI
- **Embeddings**: HuggingFace

## 📖 Usage

### Streamlit Web UI
1. Click "Load Documents & Create Index" button
2. Wait for processing
3. Type your question
4. Get answers with context

### CLI
1. Run `python3 test.py`
2. Type questions at the prompt
3. Type 'exit' to quit

## ❌ Troubleshooting

**Error: "Connection refused"**
→ Make sure Ollama is running: `ollama serve`

**Error: "No documents found"**
→ Add files to `data/` folder

**Slow responses**
→ Check your system has enough RAM (4GB+)

## 📝 License
Open source - Use freely!

---

Built with Llama3.1 + ChromaDB + LlamaIndex + Streamlit 🚀
