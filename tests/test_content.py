from app.Database.models import Advocate, CaseType


def _add_advocate(session):
    criminal = CaseType(name="Criminal", description="x")
    advocate = Advocate(
        full_name="Test Advocate",
        city="Hyderabad",
        experience_years=8,
        email="adv@example.com",
        phone="9000000001",
        case_types=[criminal],
    )
    session.add(advocate)
    session.commit()
    return advocate.id, criminal.id


def test_sections_require_login(client):
    for path in ["/advocates", "/case-types", "/hearing-rules"]:
        assert client.get(path).status_code == 401
    assert client.post("/chat", json={"question": "hello there"}).status_code == 401


def test_advocate_list_and_filters(client, session, auth_headers):
    _, case_type_id = _add_advocate(session)

    res = client.get("/advocates", headers=auth_headers)
    assert res.status_code == 200
    assert len(res.json()) == 1

    assert len(client.get("/advocates?city=hyd", headers=auth_headers).json()) == 1
    assert len(client.get("/advocates?city=mumbai", headers=auth_headers).json()) == 0
    assert len(client.get(f"/advocates?case_type_id={case_type_id}", headers=auth_headers).json()) == 1


def test_contact_only_in_detail(client, session, auth_headers):
    advocate_id, _ = _add_advocate(session)

    listing = client.get("/advocates", headers=auth_headers).json()[0]
    assert "email" not in listing and "phone" not in listing

    detail = client.get(f"/advocates/{advocate_id}", headers=auth_headers).json()
    assert detail["email"] == "adv@example.com"
    assert detail["phone"] == "9000000001"


def test_advocate_not_found(client, auth_headers):
    assert client.get("/advocates/999", headers=auth_headers).status_code == 404