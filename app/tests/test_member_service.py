from app.services.member_service import MemberService


def test_normalize_username():

    service = MemberService()

    assert service._normalize_username(
        "John"
    ) == "@john"


def test_add_member():

    service = MemberService()

    result = service.add_member("@alice")

    assert result is True

def test_duplicate_user(temp_file):

    repo = MemberRepository(temp_file)

    repo.add("@john")

    result = repo.add("@john")

    assert result is False