"""
Backend tests for PandA wedding website.
Covers: root, admin/verify, stories CRUD, gallery CRUD, rsvp CRUD, messages CRUD.
"""
import os
import pytest
import requests

BASE_URL = os.environ.get("REACT_APP_BACKEND_URL", "https://panda-wedding.preview.emergentagent.com").rstrip("/")
ADMIN_KEY = "panda-admin-2026"
API = f"{BASE_URL}/api"


@pytest.fixture(scope="session")
def admin_headers():
    return {"x-admin-key": ADMIN_KEY, "Content-Type": "application/json"}


@pytest.fixture(scope="session")
def bad_admin_headers():
    return {"x-admin-key": "wrong-key", "Content-Type": "application/json"}


# ---------- Root ----------
class TestRoot:
    def test_root_returns_wedding_info(self):
        r = requests.get(f"{API}/")
        assert r.status_code == 200
        data = r.json()
        assert data.get("message") == "PandA API"
        assert "13 May 2026" in data.get("wedding", "")


# ---------- Admin verify ----------
class TestAdminVerify:
    def test_verify_wrong_key(self):
        r = requests.post(f"{API}/admin/verify", json={"key": "wrong"})
        assert r.status_code == 401

    def test_verify_correct_key(self):
        r = requests.post(f"{API}/admin/verify", json={"key": ADMIN_KEY})
        assert r.status_code == 200
        assert r.json().get("ok") is True


# ---------- Stories ----------
class TestStories:
    def test_list_seeded_stories(self):
        r = requests.get(f"{API}/stories")
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        assert len(data) >= 5
        # Sorted by order asc
        orders = [s["order"] for s in data]
        assert orders == sorted(orders)
        # Required fields
        for s in data:
            assert "id" in s and "year" in s and "title" in s and "image" in s

    def test_create_story_no_key_401(self):
        payload = {"year": "2099", "title": "TEST_chapter", "body": "x", "image": "https://x/i.jpg", "order": 99}
        r = requests.post(f"{API}/stories", json=payload)
        assert r.status_code == 401

    def test_create_story_wrong_key_401(self, bad_admin_headers):
        payload = {"year": "2099", "title": "TEST_chapter", "body": "x", "image": "https://x/i.jpg", "order": 99}
        r = requests.post(f"{API}/stories", json=payload, headers=bad_admin_headers)
        assert r.status_code == 401

    def test_story_full_crud(self, admin_headers):
        # CREATE
        payload = {"year": "2099", "title": "TEST_chapter_crud", "body": "body text",
                   "image": "https://images.unsplash.com/x.jpg", "order": 99}
        r = requests.post(f"{API}/stories", json=payload, headers=admin_headers)
        assert r.status_code == 200, r.text
        created = r.json()
        assert created["title"] == "TEST_chapter_crud"
        assert "id" in created
        sid = created["id"]

        # GET verify persisted
        r = requests.get(f"{API}/stories")
        ids = [s["id"] for s in r.json()]
        assert sid in ids
        before_count = len(r.json())

        # UPDATE without key -> 401
        upd = {"year": "2099", "title": "TEST_chapter_updated", "body": "b", "image": "https://x/i.jpg", "order": 99}
        r = requests.put(f"{API}/stories/{sid}", json=upd)
        assert r.status_code == 401

        # UPDATE with key
        r = requests.put(f"{API}/stories/{sid}", json=upd, headers=admin_headers)
        assert r.status_code == 200
        assert r.json()["title"] == "TEST_chapter_updated"

        # GET verify update
        r = requests.get(f"{API}/stories")
        match = [s for s in r.json() if s["id"] == sid][0]
        assert match["title"] == "TEST_chapter_updated"

        # DELETE without key -> 401
        r = requests.delete(f"{API}/stories/{sid}")
        assert r.status_code == 401

        # DELETE with key
        r = requests.delete(f"{API}/stories/{sid}", headers=admin_headers)
        assert r.status_code == 200

        # GET verify deletion (count - 1)
        r = requests.get(f"{API}/stories")
        ids = [s["id"] for s in r.json()]
        assert sid not in ids
        assert len(r.json()) == before_count - 1


# ---------- Gallery ----------
class TestGallery:
    def test_list_seeded_gallery(self):
        r = requests.get(f"{API}/gallery")
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        assert len(data) >= 10
        orders = [g["order"] for g in data]
        assert orders == sorted(orders)

    def test_add_gallery_no_key_401(self):
        r = requests.post(f"{API}/gallery", json={"url": "https://x/i.jpg"})
        assert r.status_code == 401

    def test_gallery_create_delete(self, admin_headers):
        url = "https://images.unsplash.com/photo-1767333586238-5fe2e8e62b0e?w=400"
        r = requests.post(f"{API}/gallery", json={"url": url, "caption": "TEST_cap", "order": 999}, headers=admin_headers)
        assert r.status_code == 200, r.text
        gid = r.json()["id"]
        assert r.json()["url"] == url

        # verify persisted
        r = requests.get(f"{API}/gallery")
        assert any(g["id"] == gid for g in r.json())

        # delete without key
        r = requests.delete(f"{API}/gallery/{gid}")
        assert r.status_code == 401

        # delete with key
        r = requests.delete(f"{API}/gallery/{gid}", headers=admin_headers)
        assert r.status_code == 200

        r = requests.get(f"{API}/gallery")
        assert not any(g["id"] == gid for g in r.json())


# ---------- RSVP ----------
class TestRSVP:
    def test_create_rsvp_valid(self):
        payload = {"name": "TEST_Guest", "email": "test_guest@example.com",
                   "phone": "9999999999", "attending": "yes", "guests": 2,
                   "event": "both", "note": "see you there"}
        r = requests.post(f"{API}/rsvp", json=payload)
        assert r.status_code == 200, r.text
        data = r.json()
        assert data["name"] == "TEST_Guest"
        assert data["attending"] == "yes"
        assert data["guests"] == 2
        assert "id" in data and "created_at" in data

    def test_create_rsvp_invalid_attending_400(self):
        r = requests.post(f"{API}/rsvp", json={"name": "X", "attending": "definitely-yes"})
        # Pydantic accepts "definitely-yes" (str), our app should reject in route -> 400
        assert r.status_code == 400

    def test_get_rsvp_no_key_401(self):
        r = requests.get(f"{API}/rsvp")
        assert r.status_code == 401

    def test_get_rsvp_with_key(self, admin_headers):
        r = requests.get(f"{API}/rsvp", headers=admin_headers)
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        # Should contain at least the TEST_Guest we just created
        assert any(x["name"] == "TEST_Guest" for x in data)


# ---------- Messages ----------
class TestMessages:
    created_id = None

    def test_post_message_valid(self):
        r = requests.post(f"{API}/messages", json={"name": "TEST_Wisher", "message": "Best wishes!"})
        assert r.status_code == 200, r.text
        data = r.json()
        assert data["name"] == "TEST_Wisher"
        assert data["message"] == "Best wishes!"
        assert data["approved"] is True
        TestMessages.created_id = data["id"]

    def test_post_message_empty_name_400(self):
        r = requests.post(f"{API}/messages", json={"name": "  ", "message": "hi"})
        assert r.status_code == 400

    def test_post_message_empty_msg_400(self):
        r = requests.post(f"{API}/messages", json={"name": "X", "message": ""})
        # Empty string may be 422 from pydantic if required, or 400 from app; accept either
        assert r.status_code in (400, 422)

    def test_post_message_too_long_400(self):
        r = requests.post(f"{API}/messages", json={"name": "X", "message": "a" * 601})
        assert r.status_code == 400

    def test_list_messages(self):
        r = requests.get(f"{API}/messages")
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        assert any(m["name"] == "TEST_Wisher" for m in data)

    def test_delete_message_no_key_401(self):
        if not TestMessages.created_id:
            pytest.skip("No created message")
        r = requests.delete(f"{API}/messages/{TestMessages.created_id}")
        assert r.status_code == 401

    def test_delete_message_with_key(self, admin_headers):
        if not TestMessages.created_id:
            pytest.skip("No created message")
        r = requests.delete(f"{API}/messages/{TestMessages.created_id}", headers=admin_headers)
        assert r.status_code == 200
        # verify gone
        r = requests.get(f"{API}/messages")
        assert not any(m["id"] == TestMessages.created_id for m in r.json())
