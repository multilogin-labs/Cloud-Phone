from scripts.build_docs import (
    build_affiliate_manifest,
    build_tracked_url,
    inject_named_block,
    inject_offer,
    normalize_promo_codes,
    render_affiliate_landing,
    render_offer_matrix,
)


def test_build_tracked_url_contains_utm():
    data = {
        "brand": {"official_url": "https://multilogin.com/"},
        "tracking": {"utm_source": "github", "utm_medium": "docs"},
    }
    url = build_tracked_url(data)
    assert "utm_source=github" in url
    assert "utm_medium=docs" in url


def test_build_tracked_url_adds_placement_content():
    data = {
        "brand": {"official_url": "https://multilogin.com/"},
        "tracking": {"utm_source": "github"},
        "placements": {"quickstart": {"utm_content": "quickstart_cta"}},
    }
    url = build_tracked_url(data, placement_key="quickstart")
    assert "utm_content=quickstart_cta" in url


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


def test_inject_named_block_replaces_any_generated_marker():
    readme = (
        "<!-- AFFILIATE_OFFER_MATRIX:START -->\n"
        "old\n"
        "<!-- AFFILIATE_OFFER_MATRIX:END -->\n"
    )
    out = inject_named_block(readme, "AFFILIATE_OFFER_MATRIX", "matrix")
    assert "matrix" in out
    assert "old" not in out


def test_normalize_promo_codes_keeps_saas50_and_min50():
    data = {"offer": {"promo_codes": ["MIN50", "SAAS50"]}}
    normalized = normalize_promo_codes(data)
    codes = [promo["code"] for promo in normalized["offer"]["promo_codes"]]
    assert "SAAS50" in codes
    assert "MIN50" in codes


def test_render_offer_matrix_contains_codes():
    data = {
        "offer": {
            "promo_codes": [
                {"code": "SAAS50", "audience": "teams", "value_prop": "scale", "priority": 1},
                {"code": "MIN50", "audience": "builders", "value_prop": "test", "priority": 2},
            ]
        }
    }
    matrix = render_offer_matrix(data)
    assert "SAAS50" in matrix
    assert "MIN50" in matrix


def test_affiliate_manifest_contains_placement_urls():
    data = {
        "brand": {"name": "Multilogin", "product": "Cloud Phone", "official_url": "https://multilogin.com/"},
        "tracking": {"utm_source": "github"},
        "offer": {
            "promo_codes": [
                {"code": "SAAS50", "aliases": [], "label": "SaaS", "audience": "teams", "value_prop": "scale", "priority": 1},
                {
                    "code": "MIN50",
                    "aliases": ["Min50"],
                    "label": "Lean",
                    "audience": "builders",
                    "value_prop": "test",
                    "priority": 2,
                },
            ]
        },
        "placements": {
            "primary": {"headline": "H", "angle": "a", "cta_label": "CTA", "utm_content": "primary"},
            "landing": {"headline": "L", "angle": "b", "cta_label": "Open", "utm_content": "landing"},
        },
    }
    manifest = build_affiliate_manifest(data)
    urls = [placement["tracked_url"] for placement in manifest["placements"]]
    assert any("utm_content=primary" in url for url in urls)
    assert any("utm_content=landing" in url for url in urls)


def test_render_affiliate_landing_contains_min50_alias():
    data = {
        "brand": {"name": "Multilogin", "product": "Cloud Phone", "official_url": "https://multilogin.com/"},
        "tracking": {"utm_source": "github"},
        "offer": {
            "trust_line": "Trust line",
            "promo_codes": [
                {"code": "SAAS50", "aliases": [], "label": "SaaS", "audience": "teams", "value_prop": "scale", "priority": 1},
                {
                    "code": "MIN50",
                    "aliases": ["Min50"],
                    "label": "Lean",
                    "audience": "builders",
                    "value_prop": "test",
                    "priority": 2,
                },
            ],
        },
        "placements": {
            "landing": {
                "headline": "Choose Discount",
                "angle": "comparison",
                "cta_label": "Open Offer",
                "utm_content": "landing",
            }
        },
    }
    landing = render_affiliate_landing(data)
    assert "SAAS50" in landing
    assert "MIN50" in landing
    assert "Min50" in landing
