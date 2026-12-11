# 🤖 Local AI Chatbot with LangChain, Ollama (Llama 3.2) & Streamlit

An interactive, privacy-focused AI chatbot built with **Python**, **LangChain**, **Ollama (Llama 3.2)**, and **Streamlit**. This application runs Large Language Models (LLMs) completely locally on your machine—requiring no paid API keys or external cloud dependencies.

---

## ✨ Features
- **100% Local Execution:** Powered by Meta's **Llama 2** via **Ollama**, keeping all conversations private and offline.
- **Prompt Orchestration:** Uses **LangChain** prompt templates and chains to configure system personas and handle user queries cleanly.
- **Interactive Web UI:** Built with **Streamlit** for a responsive, browser-based chat interface.
- **Zero API Costs:** Runs entirely on local hardware without OpenAI or third-party API fees.

---

## 🛠️ Tech Stack
- **Language:** Python 3.9+
- **LLM Framework:** LangChain (`langchain`, `langchain-community`)
- **Local LLM Runtime:** Ollama (`llama2`)
- **Frontend UI:** Streamlit

---

## 📋 Prerequisites

1. **Install Python:** Make sure Python 3.9 or higher is installed on your system.
2. **Install Ollama:** Download and install Ollama from [ollama.com](https://ollama.com/download).
3. **Pull the Llama 3.2 Model:** Open your terminal and download the Llama 3.2 model locally:
   ```bash
   ollama pull llama3.2
