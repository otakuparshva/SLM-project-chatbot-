import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, TextIteratorStreamer
from threading import Thread
from colorama import Fore, Style, init

# Initialize colorama for colored terminal output
init(autoreset=True)

class LocalSLM:
    def __init__(self, model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0"):
        """
        Initialize the Small Language Model.
        Checks for GPU (CUDA for Nvidia, MPS for Mac) or falls back to CPU.
        """
        print(f"{Fore.CYAN}Initializing SLM: {model_id}...")
        
        # Determine the best available device
        self.device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
        print(f"{Fore.YELLOW}Running on device: {self.device.upper()}")

        # Load Tokenizer
        self.tokenizer = AutoTokenizer.from_pretrained(model_id)
        
        # Load Model
        # torch_dtype=torch.float16 reduces memory usage by half (approx 2GB RAM for 1.1B model)
        # If on CPU only, float32 might be more stable, but float16 usually works.
        self.model = AutoModelForCausalLM.from_pretrained(
            model_id, 
            torch_dtype=torch.float16 if self.device != "cpu" else torch.float32,
            device_map="auto" if self.device == "cuda" else None,
            low_cpu_mem_usage=True
        )
        
        if self.device != "cuda":
            self.model.to(self.device)

        # Chat history stores the context of the conversation
        self.chat_history = [
            {"role": "system", "content": "You are a helpful, concise assistant running locally on a Python script."}
        ]
        
        print(f"{Fore.GREEN}Model loaded successfully!\n")

    def chat(self, user_input):
        """
        Processes user input, manages history, and streams the response.
        """
        # 1. Append user message to history
        self.chat_history.append({"role": "user", "content": user_input})

        # 2. Format the prompt using the model's specific chat template (User/Assistant tags)
        prompt_tokens = self.tokenizer.apply_chat_template(
            self.chat_history, 
            tokenize=True, 
            add_generation_prompt=True, 
            return_tensors="pt"
        ).to(self.device)

        # 3. Setup Streaming
        # This allows us to print words as they are generated, rather than waiting for the whole sentence.
        streamer = TextIteratorStreamer(self.tokenizer, skip_prompt=True, skip_special_tokens=True)
        
        generation_kwargs = dict(
            inputs=prompt_tokens, 
            streamer=streamer, 
            max_new_tokens=512,    # Maximum length of response
            temperature=0.7,       # Creativity (0.0 = strict, 1.0 = creative)
            do_sample=True,
            repetition_penalty=1.1 # Prevents the model from repeating itself
        )

        # 4. Generate in a separate thread so we can print the stream in the main thread
        thread = Thread(target=self.model.generate, kwargs=generation_kwargs)
        thread.start()

        # 5. Print the stream
        print(f"{Fore.MAGENTA}Assistant: {Style.RESET_ALL}", end="", flush=True)
        
        generated_text = ""
        for new_text in streamer:
            print(new_text, end="", flush=True)
            generated_text += new_text
        
        print() # Newline after response finishes

        # 6. Append assistant response to history for context in the next turn
        self.chat_history.append({"role": "assistant", "content": generated_text})

def main():
    try:
        bot = LocalSLM()
        print(f"{Fore.WHITE}--- Type 'quit' or 'exit' to stop ---")
        
        while True:
            user_input = input(f"{Fore.BLUE}You: {Style.RESET_ALL}")
            
            if user_input.lower() in ["quit", "exit"]:
                print(f"{Fore.RED}Goodbye!")
                break
            
            if not user_input.strip():
                continue
                
            bot.chat(user_input)
            
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Interrupted. Goodbye!")
    except Exception as e:
        print(f"\n{Fore.RED}An error occurred: {e}")

if __name__ == "__main__":
    main()
