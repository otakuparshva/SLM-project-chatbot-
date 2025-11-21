🦙 SLM-project-chatbot-
Local SLM Chatbot using TinyLlama

Python License: MIT

A simple, lightweight command-line chatbot running a Small Language Model (SLM) locally. Uses the TinyLlama-1.1B model, suitable for most modern CPUs & GPUs.

🚀 Features
Local Privacy: Everything runs on your machine; no cloud required.
Streaming Output: Replies generate in real-time, ChatGPT style.
Context Awareness: Remembers previous messages during your session.
Lightweight: Uses ~600MB–2GB RAM, fit for most laptops/desktops.
🛠 Prerequisites
Python (>=3.7)
📦 Installation
Open your terminal and run:

pip install torch transformers accelerate colorama
▶️ Usage
Save the Python script as:
simple_slm_chatbot.py
Start chatting:
python simple_slm_chatbot.py
💬 Controls
Send message:   Type and press Enter
Exit chat:   Type quit or exit
🖥️ Hardware Tips
GPU (Nvidia/Mac M-series): Fastest responses
CPU: Slower, initial model load may take a minute
📄 License
This project uses the MIT License.

Enjoy privacy-first local AI! 🚀
