from app.repositories.member_repository import MemberRepository


class MemberService:

    def __init__(self):
        self.repository = MemberRepository()

    def add_member(self, username: str) -> bool:
        username = self._normalize_username(username)
        return self.repository.add(username)

    def remove_member(self, username: str) -> bool:
        username = self._normalize_username(username)
        return self.repository.remove(username)

    def get_members(self):
        return self.repository.get_all()

    @staticmethod
    def _normalize_username(username: str) -> str:
        if not username.startswith("@"):
            username = f"@{username}"

        return username.lower()