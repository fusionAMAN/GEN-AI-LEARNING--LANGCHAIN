# Gen AI Learning – LangChain

A hands-on learning repository documenting my journey into **Generative AI, LangChain, and LLM-powered applications**. This repository contains practical implementations, code examples, experiments, and notes covering the core concepts of LangChain and its ecosystem.

The goal is to understand how to build applications using Large Language Models (LLMs), connect external tools, manage prompts, process documents, and develop intelligent AI workflows.

## 📚 Topics Covered

### 1. LangChain Fundamentals
- LLMs and Chat Models
- OpenAI, Anthropic, Google, and Hugging Face integrations
- Embedding Models
- Document Similarity

### 2. Prompt Engineering
- Prompt Templates
- Chat Prompt Templates
- Messages and Message Placeholders
- Chat History

### 3. Chains
- Simple Chains
- Sequential Chains
- Parallel Chains
- Conditional Chains

### 4. Runnables
- Runnable Sequence
- Runnable Parallel
- Runnable Lambda
- Runnable Passthrough
- Runnable Branch

### 5. Output Parsers
- String Output Parser
- JSON Output Parser
- Pydantic Output Parser
- Structured Output Parser

### 6. Document Loaders
- PDF Loader
- CSV Loader
- Text Loader
- Directory Loader
- WebBase Loader

### 7. Text Splitters
- Length-Based Splitting
- Semantic Splitting
- Markdown Splitting
- Python Code Splitting
- Text Structure-Based Splitting

### 8. Vector Stores
- ChromaDB
- Document Embeddings
- Vector Storage and Retrieval

### 9. Retrievers
- LangChain Retrievers
- Document Retrieval
- Similarity-Based Search

### 10. Tool Calling
- Tool Creation and Integration
- Tool Calling with LLMs
- Agent-Based Workflows

### 11. Agents
- Agent Fundamentals
- Agent Execution
- Tool Integration

## 🛠️ Tech Stack

- **Language:** Python
- **Framework:** LangChain
- **LLM Providers:** OpenAI, Anthropic, Google, Hugging Face
- **Vector Database:** ChromaDB
- **Libraries:** LangChain Community, Python-dotenv
- **Environment:** Jupyter Notebook, VS Code

## 📂 Repository Structure

```text
GEN-AI-LEARNING/
│
├── Agents in LangChain/
├── LANGCHAIN/
│   ├── LANGCHAIN_CHAINS/
│   ├── LANGCHAIN_DOCUMENT_LOADER/
│   ├── LANGCHAIN_MODELS/
│   ├── LANGCHAIN_OUTPUT_PARSERS/
│   ├── LANGCHAIN_PROMPTS/
│   ├── LANGCHAIN_RUNNABLES/
│   ├── LANGCHAIN_STRUCTURED_OUTPUT/
│   └── LANGCHAIN_TEXT_SPLITTER/
│
├── Langchain Reterivers/
├── Tool calling in Langchain/
├── Tools in LangChain/
├── Vector Stores/
├── youtube chatbot using langchain/
│
├── .gitignore
└── GEN AI Learning.docx
```

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/fusionAMAN/GEN-AI-LEARNING--LANGCHAIN.git
```

### 2. Navigate to the project

```bash
cd GEN-AI-LEARNING--LANGCHAIN
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r LANGCHAIN/requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root and add the API keys required for your experiments.

```env
OPENAI_API_KEY=your_api_key
ANTHROPIC_API_KEY=your_api_key
GOOGLE_API_KEY=your_api_key
HUGGINGFACEHUB_API_TOKEN=your_api_token
```

Never commit your `.env` file or expose API credentials publicly.

## 🎯 Learning Objectives

- Understand the fundamentals of Large Language Models.
- Learn how to integrate different LLM providers.
- Build LLM-powered applications using LangChain.
- Understand prompt engineering and output parsing.
- Work with document loaders, text splitters, and embeddings.
- Implement vector databases and retrieval mechanisms.
- Build AI agents capable of interacting with external tools.

## 🚀 Future Learning

This repository will continue to evolve as I explore:

- Retrieval-Augmented Generation (RAG)
- Advanced AI Agents
- LangGraph
- Multi-Agent Systems
- Production-ready Generative AI applications

## 👨‍💻 Author

**Aman Gupta**

Computer Science & Engineering | AI & ML

- GitHub: [@fusionAMAN](https://github.com/fusionAMAN)

---

⭐ If you find this repository useful, feel free to explore, fork, and learn along!
