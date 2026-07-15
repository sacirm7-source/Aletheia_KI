# Aletheia

Aletheia is a local AI-powered scientific writing assistant based on Retrieval-Augmented Generation (RAG).

The goal of the project is to create a private research assistant that can analyze scientific documents, retrieve relevant information from sources and support academic writing.

## Features

- Import of scientific PDF documents
- Automatic OCR processing for scanned documents
- Text extraction and segmentation
- Semantic search using embeddings
- Local vector database with ChromaDB
- Retrieval-Augmented Generation (RAG)
- Local language model support through Ollama
- Streaming AI responses
- Graphical user interface

### Architecture
PDF Sources
|
v
PDF Importer
|
v
OCR / Text Extraction
|
v
Sentence Transformers
|
v
ChromaDB Vector Database
|
v
Semantic Search
|
v
Prompt Builder
|
v
Local LLM (Qwen 2.5)
|
v
AI Response

#### Technologies

- Python
- PyMuPDF
- Tesseract OCR
- Sentence Transformers
- ChromaDB
- Ollama
- Qwen 2.5
- Tkinter

##### Installation

Clone the repository:

```bash
git clone https://github.com/sacirm7-source/Aletheia.git

Install dependencies:
pip install -r requirements.txt
Install Ollama and download a model: ollama pull qwen2.5:3b

###### Usage
Start the application:
</> python main.py

Add PDF documents to:
Quellen/

The system will process the documents and use them as knowledge sources.

####### Project Status
Version 1.0

Current capabilities:
-Working RAG pipeline
-Local AI inference
-PDF knowledge extraction
-Scientific source retrieval
-GUI interaction

Future Plans
-Improved citation generation
-Automatic bibliography support
-Research project organization
-Better document management
-Advanced academic writing  assistance

######## License
This project is currently for educational and research purposes.
