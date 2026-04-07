

# 🎙️ Maruti Voice Agent (LangGraph + STT + TTS)

A simple **voice-based AI agent** built using LangGraph that listens to your voice, processes it with an LLM, and responds back using speech.

This is the **base version** — currently it only supports conversation.
In the future, we will extend it by adding **skills (tools/actions)** so it can perform real-world tasks.

---

## 🚀 Features

* 🎧 Speech-to-Text (STT) input
* 🧠 LLM-based response generation
* 🔊 Text-to-Speech (TTS) output
* 🔁 Continuous conversation loop
* ❌ Exit command support ("exit")

---

## 🧠 Architecture Overview

The system is built using a **LangGraph workflow** with the following nodes:

```
User Voice → Listener → LLM → Speak → Loop
                       ↓
                     Exit → Ending
```

### Nodes Explanation:

* **listener**

  * Records audio for a few seconds
  * Converts speech → text

* **llmoutput**

  * Sends user query to base agent (LLM)
  * Generates response

* **speak**

  * Converts response → voice output

* **ending**

  * Final message when user says "exit"

---

## 📂 Project Structure (Simplified)

```
project/
│
├── core/
│   └── base_agent.py        # LLM logic
│
├── voice/
│   ├── SpeachToText.py      # STT
│   └── TextToSpeach.py      # TTS
│
├── graph.py                 # LangGraph workflow
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd <project-folder>
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
# in folder models
```

---

## 🔊 Download Voice Model (IMPORTANT)

This project uses **Piper TTS**.

Run the following command:

```bash
python -m piper.download_voices en_US-lessac-medium
```

---

## ▶️ Run the Project

```bash
python graph.py
```

The agent will:

1. Listen to your voice
2. Convert it to text
3. Generate a response
4. Speak it back

Say **"exit"** to stop the conversation.

---

## 🧪 Example Interaction

```
You: What is AI?
Maruti: AI stands for Artificial Intelligence...
```

---

## 🛣️ Future Roadmap

We will evolve this into a **Jarvis-like system** by adding:

* 🧩 Skills (Tools)

  * Open apps
  * Fetch data
  * Automate tasks

* 🌐 Internet access

* 🗂️ Memory (short + long term)

* ⚡ Multi-agent architecture

* 💬 Streaming responses

---

## 💡 Vision

This is not just a chatbot.
This is the **foundation of a real AI assistant** that can:

* Understand
* Think
* Act

---

## 🛠️ Note

Most of the core logic is AI-generated.
Modify carefully — especially around the graph structure.

---

## ❤️ Contribution

Feel free to fork and build your own assistant on top of this.

---

**Built with LangGraph, Python, and a bit of Jarvis energy 🚀**
