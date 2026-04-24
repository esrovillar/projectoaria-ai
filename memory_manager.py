from typing import Dict, List
from datetime import datetime, timedelta


class SimpleMemory:
    """Reemplaza ConversationBufferMemory (eliminado en LangChain 1.x)."""

    def __init__(self):
        self._messages: List[dict] = []

    def load_memory_variables(self, _inputs: dict) -> dict:
        return {"history": self._messages}

    def save_context(self, inputs: dict, outputs: dict):
        self._messages.append({"role": "user", "content": inputs.get("input", "")})
        self._messages.append({"role": "assistant", "content": outputs.get("output", "")})


class MemoryManager:
    """Gestiona memoria conversacional para múltiples sesiones."""

    def __init__(self, max_age_minutes: int = 60):
        self._memories: Dict[str, SimpleMemory] = {}
        self._last_access: Dict[str, datetime] = {}
        self.max_age = timedelta(minutes=max_age_minutes)

    def get_memory(self, session_id: str) -> SimpleMemory:
        """Obtiene (o crea) la memoria para una sesión."""
        self._cleanup_old_sessions()

        if session_id not in self._memories:
            self._memories[session_id] = SimpleMemory()

        self._last_access[session_id] = datetime.now()
        return self._memories[session_id]

    def clear_session(self, session_id: str):
        """Elimina la memoria de una sesión."""
        if session_id in self._memories:
            del self._memories[session_id]
            del self._last_access[session_id]

    def get_active_sessions_count(self) -> int:
        """Retorna cuántas sesiones están activas."""
        return len(self._memories)

    def _cleanup_old_sessions(self):
        """Elimina sesiones sin uso reciente."""
        now = datetime.now()
        expired = [
            sid for sid, last in self._last_access.items()
            if now - last > self.max_age
        ]
        for sid in expired:
            self.clear_session(sid)

memory_manager = MemoryManager(max_age_minutes=60)