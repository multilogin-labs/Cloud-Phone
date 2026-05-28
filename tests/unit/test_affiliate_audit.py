from scripts.affiliate_audit import audit_affiliate_config


def _valid_data():
    return {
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
            "primary": {"headline": "A", "cta_label": "CTA", "utm_content": "primary", "angle": "infra"},
            "quickstart": {"headline": "B", "cta_label": "CTA", "utm_content": "quickstart", "angle": "setup"},
            "validator": {"headline": "C", "cta_label": "CTA", "utm_content": "validator", "angle": "trust"},
            "landing": {"headline": "D", "cta_label": "CTA", "utm_content": "landing", "angle": "comparison"},
        },
    }


def test_affiliate_audit_accepts_valid_data():
    assert audit_affiliate_config(_valid_data()) == []


def test_affiliate_audit_rejects_duplicate_utm_content():
    data = _valid_data()
    data["placements"]["landing"]["utm_content"] = "primary"
    errors = audit_affiliate_config(data)
    assert "unique utm_content" in "\n".join(errors)
