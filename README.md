# 🦙 SLM-project-chatbot-  
**Local SLM Chatbot using TinyLlama**

[![Python](https://img.shields.io/badge/python-3.7%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

A **simple, lightweight command-line chatbot** running a Small Language Model (SLM) _locally_. Uses the [TinyLlama-1.1B](https://huggingface.co/TinyLlama/TinyLlama-1.1B) model, suitable for most modern CPUs & GPUs.

---

## 🚀 Features
- **Local Privacy:** Everything runs on _your_ machine; no cloud required.
- **Streaming Output:** Replies generate in real-time, ChatGPT style.
- **Context Awareness:** Remembers previous messages during your session.
- **Lightweight:** Uses _~600MB–2GB RAM_, fit for most laptops/desktops.

---

## 🛠 Prerequisites

- Python (>=3.7)

### 📦 Installation

Open your terminal and run:
```bash
pip install torch transformers accelerate colorama
```

---

## ▶️ Usage

1. **Save** the Python script as:  
   `simple_slm_chatbot.py`
2. **Start chatting:**  
   ```bash
   python simple_slm_chatbot.py
   ```

---

## 💬 Controls

- **Send message:** &nbsp; Type and press Enter
- **Exit chat:** &nbsp; Type `quit` or `exit`

---

## 🖥️ Hardware Tips

- **GPU (Nvidia/Mac M-series):** _Fastest_ responses
- **CPU:** Slower, initial model load may take a minute

---

## 📄 License

This project uses the [MIT License](LICENSE).

---

Enjoy privacy-first local AI! 🚀