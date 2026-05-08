import json
import os
from typing import List

from app.config.settings import DATA_FILE


class MemberRepository:

    def __init__(self):
        self._ensure_file()

    def _ensure_file(self):
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, "w") as f:
                json.dump([], f)

    def get_all(self) -> List[str]:
        with open(DATA_FILE, "r") as f:
            return json.load(f)

    def save_all(self, members: List[str]):
        with open(DATA_FILE, "w") as f:
            json.dump(members, f, indent=4)

    def add(self, username: str) -> bool:
        members = self.get_all()

        if username in members:
            return False

        members.append(username)
        self.save_all(members)

        return True

    def remove(self, username: str) -> bool:
        members = self.get_all()

        if username not in members:
            return False

        members.remove(username)
        self.save_all(members)

        return True