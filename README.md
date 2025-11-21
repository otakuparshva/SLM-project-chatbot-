# SLM-project-chatbot-
Local SLM Chatbot (TinyLlama)

A simple, lightweight command-line chatbot that runs a Small Language Model (SLM) locally on your computer. It uses the TinyLlama-1.1B model, which is efficient enough to run on most modern CPUs and standard GPUs.

Features

Local Privacy: Everything runs on your machine; no data is sent to the cloud.

Streaming: Text generates in real-time, just like ChatGPT.

Context Aware: Remembers previous messages in the conversation.

Lightweight: Uses approximately 600MB - 2GB of RAM.

Prerequisites

You need Python installed.

Install Dependencies:
Open your terminal/command prompt and run:

pip install torch transformers accelerate colorama


How to Run

Save the python script as simple_slm_chatbot.py.

Run the script:

python simple_slm_chatbot.py


Controls

Type your message and press Enter to chat.

Type quit or exit to stop the program.

Hardware Note

GPU (Nvidia/Mac M-series): fast responses.

CPU: Slower, but functional. The initial load might take a moment.
