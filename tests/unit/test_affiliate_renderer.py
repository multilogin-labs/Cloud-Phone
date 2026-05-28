from scripts.build_docs import build_tracked_url, inject_offer


def test_build_tracked_url_contains_utm():
    data = {
        "brand": {"official_url": "https://multilogin.com/"},
        "tracking": {"utm_source": "github", "utm_medium": "docs"},
    }
    url = build_tracked_url(data)
    assert "utm_source=github" in url
    assert "utm_medium=docs" in url


def test_inject_offer_replaces_marker_block():
    readme = (
        "A\n"
        "<!-- SPONSORED_OFFER:PRIMARY:START -->\n"
        "old\n"
        "<!-- SPONSORED_OFFER:PRIMARY:END -->\n"
        "B\n"
    )
    out = inject_offer(readme, "NEW_BLOCK")
    assert "NEW_BLOCK" in out
    assert "old" not in out
