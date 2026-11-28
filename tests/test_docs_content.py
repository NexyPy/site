from src.content.docs import (
    all_pages,
    find_page,
    headings,
    neighbours,
    search_pages,
    sections,
)


def test_all_pages_follows_the_information_architecture_order():
    assert [page.slug for page in all_pages()] == [
        "getting-started/what-is-nexy",
        "getting-started/installation",
        "getting-started/quick-start",
        "core-concepts/project-structure",
        "core-concepts/rendering",
        "routing/file-based-routing",
        "routing/dynamic-routes",
        "views/nexy-pages",
        "views/frontend-pages",
    ]


def test_find_page_returns_the_requested_page():
    assert find_page("getting-started/quick-start").title == "Quick start"


def test_find_page_returns_none_for_an_unknown_slug():
    assert find_page("missing/page") is None


def test_search_pages_matches_a_word_from_the_summary():
    assert [page.slug for page in search_pages("file path")] == [
        "routing/file-based-routing"
    ]


def test_search_pages_ignores_an_empty_query():
    assert search_pages("   ") == ()


def test_neighbours_follow_the_page_order():
    assert (
        neighbours("getting-started/installation")[0].slug
        == "getting-started/what-is-nexy"
    )


def test_neighbours_have_no_previous_page_at_the_start():
    assert neighbours("getting-started/what-is-nexy")[0] is None


def test_neighbours_have_no_pages_for_an_unknown_slug():
    assert neighbours("missing/page") == (None, None)


def test_sections_follow_the_information_architecture_order():
    assert [name for name, _ in sections()] == [
        "Getting started",
        "Core concepts",
        "Routing",
        "Views",
    ]


def test_headings_extract_second_level_titles():
    page = find_page("getting-started/quick-start")
    assert "Create a project" in [title for _, title in headings(page)]
