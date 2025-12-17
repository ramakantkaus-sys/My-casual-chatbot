# Ramakant Chatbot

A personality-driven chatbot that behaves like a real human named "Ramakant". 
Built with FastAPI and OpenAI.

## Features
- **Personality First**: Prioritizes emotional presence and casual Hinglish style.
- **Web UI**: Modern, dark-mode, WhatsApp-style interface.
- **Memory**: Maintains short-term conversation context (N turns).
- **Configurable**: Persona and examples are loaded from `config/` directory.

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Variables**
   Ensure `.env` file exists with your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-...
   ```

3. **Run Server**
   ```bash
   uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
   ```

4. **Use Chatbot**
   - **Web UI**: Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.
   - **Terminal**: Run `python interactive_chat.py`.
   ```bash
   python test_chat.py
   ```

## Configuration

- **Persona**: Edit `config/persona.txt` to change the system prompt.
- **Examples**: Edit `config/examples.json` to add few-shot examples (list of message objects).
- **Settings**: `config/settings.yaml` (reserved for future use).

## Architecture
- `app/main.py`: FastAPI entry point and endpoint logic.
- `app/prompt_builder.py`: Logic to construct prompt from persona + examples + memory.
- `memory/short_term.py`: Simple in-memory session tracking.
