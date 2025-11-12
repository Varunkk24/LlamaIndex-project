"""
Simple LlamaIndex CLI App
Chat with documents in terminal
"""

import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama
import chromadb


def main():
    print("\n" + "="*60)
    print("💬 LlamaIndex Chat - CLI Version")
    print("="*60)
    
    # Check data folder
    if not os.path.exists("data"):
        print("❌ 'data' folder not found!")
        return
    
    # Setup
    print("\n📚 Loading documents...", end=" ")
    documents = SimpleDirectoryReader("data").load_data()
    
    if not documents:
        print("❌ No documents found in data/")
        return
    
    print(f"✅ {len(documents)} documents")
    
    # Configure embeddings and LLM
    print("🧠 Setting up embeddings...", end=" ")
    embed_model = HuggingFaceEmbedding(model_name="all-MiniLM-L6-v2")
    print("✅")
    
    print("🤖 Configuring LLM...", end=" ")
    llm = Ollama(model="llama3.1", base_url="http://localhost:11434")
    print("✅")
    
    # Setup global settings
    Settings.embed_model = embed_model
    Settings.llm = llm
    
    # Create vector store
    print("🗄️ Setting up ChromaDB...", end=" ")
    chroma_client = chromadb.PersistentClient(path=".chromadb")
    chroma_collection = chroma_client.get_or_create_collection("documents")
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    print("✅")
    
    # Create index
    print("🔗 Creating index...", end=" ")
    index = VectorStoreIndex.from_documents(
        documents,
        vector_store=vector_store
    )
    print("✅")
    
    # Create chat engine
    print("💬 Creating chat engine...", end=" ")
    chat_engine = index.as_chat_engine(
        chat_mode="context",
        similarity_top_k=3
    )
    print("✅")
    
    print("\n" + "="*60)
    print("✅ Ready! Type 'exit' to quit\n")
    
    # Chat loop
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ["exit", "quit"]:
                print("\n👋 Goodbye!")
                break
            
            # Get response
            response = chat_engine.chat(user_input)
            print(f"\nAssistant: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()
