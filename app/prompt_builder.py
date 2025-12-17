import json
import os
from typing import List, Dict

def load_persona(filepath: str) -> str:
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return ""

def load_examples(filepath: str) -> List[Dict]:
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Flatten the examples if possible or just return the messages list
            # The structure in examples.json is [{"messages": [...]}]
            all_messages = []
            for item in data:
                all_messages.extend(item.get("messages", []))
            return all_messages
    except FileNotFoundError:
        return []

def build_prompt(
    user_input: str,
    memory_messages: List[Dict[str, str]],
    persona_path: str = "config/persona.txt",
    examples_path: str = "config/examples.json"
) -> List[Dict[str, str]]:
    
    messages = []
    
    # 1. System Persona
    persona_text = load_persona(persona_path)
    if persona_text:
        messages.append({"role": "system", "content": persona_text})
        
    # 2. Few-shot Examples (Style Anchoring)
    # We filter out system messages from examples to avoid confusion, 
    # or keep them if they reinforce the persona. 
    # The requirement says "Persona and examples must always be injected before user input."
    examples = load_examples(examples_path)
    for msg in examples:
        # Avoid duplicating system prompts if they exist in examples
        if msg.get("role") != "system": 
             messages.append({"role": msg.get("role"), "content": msg.get("content")})

    # 3. Conversation Memory
    messages.extend(memory_messages)

    # 4. Current User Input
    messages.append({"role": "user", "content": user_input})

    return messages
