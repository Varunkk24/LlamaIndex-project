"""
Simple LlamaIndex Streamlit App
Chat with your documents using Llama3.1 + ChromaDB
"""

import streamlit as st
import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama
import chromadb

# Page config
st.set_page_config(page_title="LlamaIndex Chat", page_icon="💬", layout="wide")
st.title("💬 Chat with Documents")
st.caption("Powered by Llama3.1 + ChromaDB + LlamaIndex")

# Initialize session state
if "chat_engine" not in st.session_state:
    st.session_state.chat_engine = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "index_ready" not in st.session_state:
    st.session_state.index_ready = False

# Sidebar
with st.sidebar:
    st.header("⚙️ Setup")
    
    if st.button("�� Load Documents & Create Index"):
        try:
            with st.spinner("Loading documents..."):
                # Setup embeddings and LLM
                embed_model = HuggingFaceEmbedding(model_name="all-MiniLM-L6-v2")
                llm = Ollama(model="llama3.1", base_url="http://localhost:11434")
                
                Settings.embed_model = embed_model
                Settings.llm = llm
                
                # Load documents
                documents = SimpleDirectoryReader("data").load_data()
                
                if not documents:
                    st.error("❌ No documents found in data/ folder")
                else:
                    # Setup ChromaDB
                    chroma_client = chromadb.PersistentClient(path=".chromadb")
                    chroma_collection = chroma_client.get_or_create_collection("documents")
                    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
                    
                    # Create index
                    index = VectorStoreIndex.from_documents(
                        documents,
                        vector_store=vector_store
                    )
                    
                    # Create chat engine
                    st.session_state.chat_engine = index.as_chat_engine(
                        chat_mode="context",
                        similarity_top_k=3
                    )
                    st.session_state.index_ready = True
                    st.success(f"✅ Index created with {len(documents)} documents!")
        except Exception as e:
            st.error(f"❌ Error: {e}")
    
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()
    
    if st.button("🗑️ Reset Index"):
        if os.path.exists(".chromadb"):
            import shutil
            shutil.rmtree(".chromadb")
        st.session_state.index_ready = False
        st.session_state.chat_engine = None
        st.rerun()

# Main chat area
if st.session_state.index_ready:
    # Display chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
    
    # Chat input
    if user_input := st.chat_input("Ask a question..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        with st.chat_message("user"):
            st.write(user_input)
        
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = st.session_state.chat_engine.chat(user_input)
                    response_text = str(response)
                    st.write(response_text)
                    st.session_state.messages.append({"role": "assistant", "content": response_text})
                except Exception as e:
                    st.error(f"Error: {e}")
else:
    st.info("👈 Click 'Load Documents & Create Index' in the sidebar to get started!")
