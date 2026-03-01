import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("ERROR: GROQ_API_KEY not found.\nPlease set your environment variable before running.")
    exit()

client = Groq(api_key=api_key)
messages = [{"role": "system", "content": "You are a helpful AI assistant."}]
MAX_EXCHANGES = 10

def print_banner():
    print("\n" + "="*40 + "\nAI ASSISTANT TERMINAL - Version 2\n" + "="*40)
    print("Session Started...\nAvailable Commands:\n/exit   - Exit chatbot\n/clear  - Clear conversation memory\n/history - Show conversation history\n/save   - Save conversation to chat.txt\n")

def handle_command(cmd):
    global messages
    if cmd == "/exit": exit(print("\nExiting chat. Goodbye!"))
    elif cmd == "/clear": messages = [{"role": "system", "content": "You are a helpful AI assistant."}]; print("Conversation memory cleared."); return True
    elif cmd == "/history": 
        print("\n--- Conversation History ---")
        for m in messages[1:]: print(f'{m["role"].capitalize()}: {m["content"]}')
        print("----------------------------\n"); return True
    elif cmd == "/save":
        with open("chat.txt", "w", encoding="utf-8") as f:
            for m in messages[1:]: f.write(f'{m["role"].capitalize()}: {m["content"]}\n')
        print("Conversation saved to chat.txt"); return True
    return False

def limit_memory():  # keep last 10 exchanges
    global messages
    if len(messages)-1 > MAX_EXCHANGES*2: messages = [messages[0]] + messages[-(MAX_EXCHANGES*2):]

def get_response(user_input):
    global messages
    messages.append({"role": "user", "content": user_input})
    try:
        ai_reply = client.chat.completions.create(messages=messages, model="llama-3.3-70b-versatile", temperature=0.7).choices[0].message.content
        messages.append({"role": "assistant", "content": ai_reply})
        limit_memory()
        return ai_reply
    except Exception as e: return f"An error occurred: {e}"

def main():
    print_banner()
    while True:
        user_input = input("You: ").strip()
        if user_input.startswith("/") and handle_command(user_input): continue
        print("AI:", get_response(user_input))

if __name__ == "__main__":
    main()