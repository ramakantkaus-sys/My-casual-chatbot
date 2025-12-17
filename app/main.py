import os
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, Dict
from dotenv import load_dotenv
from openai import OpenAI

# Local imports
from app.prompt_builder import build_prompt
from memory.short_term import ShortTermMemory

# Load environment variables
load_dotenv()

raw_key = os.getenv("OPENAI_API_KEY")
OPENAI_API_KEY = raw_key.strip() if raw_key else None

if not OPENAI_API_KEY:
    print("Warning: OPENAI_API_KEY not found or empty")
else:
    print(f"Loaded API Key: {OPENAI_API_KEY[:5]}...{OPENAI_API_KEY[-4:]}")

client = OpenAI(api_key=OPENAI_API_KEY)

app = FastAPI(title="Ramakant Chatbot")

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
async def read_root():
    return FileResponse('app/static/index.html')

# In-memory storage for sessions: session_id -> ShortTermMemory object
sessions: Dict[str, ShortTermMemory] = {}

class ChatRequest(BaseModel):
    user_input: str
    session_id: str = "default"

class ChatResponse(BaseModel):
    response: str
    session_id: str

def get_memory(session_id: str) -> ShortTermMemory:
    if session_id not in sessions:
        sessions[session_id] = ShortTermMemory(limit=10)
    return sessions[session_id]

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        print(f"Received request: {request}")
        session_id = request.session_id
        memory = get_memory(session_id)
        
        # Build messages
        messages = build_prompt(
            user_input=request.user_input,
            memory_messages=memory.get_history()
        )
        print(f"Built messages (count: {len(messages)})")
        # print(messages) # Uncomment for deep debug
        
        # Call OpenAI
        # print("Calling OpenAI API...")
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.8,
            max_tokens=200
        )
        
        bot_response = completion.choices[0].message.content
        # print(f"Received response: {bot_response}")
        
        # Update memory
        memory.add_message("user", request.user_input)
        memory.add_message("assistant", bot_response)
        
        return ChatResponse(response=bot_response, session_id=session_id)
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "ok", "persona": "Ramakant"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
