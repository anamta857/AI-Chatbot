# AI-Chatbot
# AI Chatbot Version 2 – Professional Implementation

## Project Overview

AI Chatbot Version 2 is a production-ready terminal-based AI assistant built using the Groq API.  
This project is an improved and structured version of a basic chatbot and demonstrates professional software development practices including secure API handling, modular code design, command implementation, conversation memory limitation, and robust error handling.

This project was developed as part of an internship assignment to implement clean architecture and production-level coding standards.

---

## Features

- Secure API key handling using environment variables
- Modular code structure using functions
- Built-in command system
- Conversation memory limit (last 10 exchanges)
- Save chat history to file
- Proper error handling using try-except
- Graceful exit handling
- Clean and readable code structure

---

## Technologies Used

- Python 3.10+
- Groq API
- python-dotenv

---




## Install required dependencies:

pip install groq python-dotenv

---

## Environment Variable Setup (Security Requirement)

To keep your API key secure, it must NOT be hardcoded in the script.

Create a file named .env inside the project directory and add:

GROQ_API_KEY=your_api_key_here


---

## Running the Chatbot

After setting up the environment variable, run:

python main.py

The chatbot will start in terminal mode.

---

## Supported Commands

/exit     → Exit the chatbot  
/clear    → Clear conversation memory  
/history  → Display conversation history  
/save     → Save conversation to chat.txt  

Commands are handled locally and are NOT sent to the AI model.

---

## Conversation Memory Management

- The chatbot stores only the last 10 exchanges (20 messages total).
- When the limit is exceeded, the oldest user and assistant messages are automatically removed.
- This ensures efficient memory handling and prevents overflow.

---

## Error Handling

- API requests are wrapped in try-except blocks.
- Handles invalid API key errors.
- Handles request failures.
- Prevents unexpected crashes.
- Ensures graceful termination.

---

## Project Structure

AI-Chatbot-Version2/  
│── main.py  
│── code image  

---

## Assignment Requirements Covered

- Secure API Handling  
- Modular Code Structure  
- Command System Implementation  
- Conversation Memory Limitation  
- Error Handling Robustness  
- Professional Documentation  

---

Developed By  
Anamta Qureshi  
Generative AI Intern
