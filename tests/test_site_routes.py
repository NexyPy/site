from fastapi.testclient import TestClient
from nexy.app import app

client = TestClient(app)


def test_home_returns_ok():
    assert client.get("/").status_code == 200


def test_home_shows_the_primary_action():
    assert "Read the quick start" in client.get("/").text


def test_home_shows_the_promise():
    assert "Python first" in client.get("/").text


def test_docs_index_lists_the_first_section():
    assert "Getting started" in client.get("/docs").text


def test_docs_page_renders_its_title():
    assert "Quick start" in client.get("/docs/getting-started/quick-start").text


def test_docs_page_renders_the_sidebar():
    assert "Core concepts" in client.get("/docs/getting-started/quick-start").text


def test_docs_page_renders_the_pager():
    assert "Next page" in client.get("/docs/getting-started/quick-start").text


def test_search_finds_a_page():
    assert (
        "File-based routing"
        in client.get("/docs/search", params={"q": "file path"}).text
    )


def test_empty_search_explains_the_no_match_state():
    assert "No page matched" in client.get("/docs/search", params={"q": "zzzz"}).text


def test_unknown_docs_page_returns_not_found():
    assert client.get("/docs/missing/page").status_code == 404


def test_search_escapes_a_hostile_query():
    assert "&lt;script&gt;" in client.get("/docs/search", params={"q": "<script>"}).text
