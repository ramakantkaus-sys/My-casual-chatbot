from typing import List, Dict

class ShortTermMemory:
    def __init__(self, limit: int = 10):
        self.limit = limit
        self.history: List[Dict[str, str]] = []

    def add_message(self, role: str, content: str):
        self.history.append({"role": role, "content": content})
        if len(self.history) > self.limit:
            self.history = self.history[-self.limit:]

    def get_history(self) -> List[Dict[str, str]]:
        return self.history

    def clear(self):
        self.history = []
