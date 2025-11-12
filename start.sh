#!/bin/bash
# Quick Start Script for LlamaIndex RAG

echo "🚀 Starting LlamaIndex RAG Application..."
echo ""

# Check if data folder exists
if [ ! -d "data" ]; then
    echo "📁 Creating data folder..."
    mkdir -p data
    echo "✅ Data folder created"
fi

# Check if PDFs exist
pdf_count=$(find data -name "*.pdf" | wc -l)
if [ "$pdf_count" -eq 0 ]; then
    echo "⚠️  No PDFs found in data/ folder"
    echo "📝 Please add PDF files to continue"
fi

echo ""
echo "🌐 Starting Streamlit application..."
echo "📍 Open: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop"
echo ""

# Start Streamlit
python3 -m streamlit run app.py

