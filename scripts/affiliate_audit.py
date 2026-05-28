from pathlib import Path
import sys
from urllib.parse import urlparse

import yaml


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.build_docs import build_affiliate_manifest, build_tracked_url, normalize_promo_codes

AFFILIATE_FILE = ROOT / "config" / "affiliate.yml"
REQUIRED_CODES = {"SAAS50", "MIN50"}


def audit_affiliate_config(data: dict) -> list[str]:
    errors: list[str] = []
    normalized = normalize_promo_codes(data)
    codes = {promo["code"] for promo in normalized["offer"]["promo_codes"]}
    missing_codes = REQUIRED_CODES - codes
    if missing_codes:
        errors.append(f"Missing required promo codes: {', '.join(sorted(missing_codes))}")

    placements = normalized.get("placements", {})
    utm_contents: list[str] = []
    for placement_key in ("primary", "quickstart", "validator", "landing"):
        placement = placements.get(placement_key)
        if not placement:
            errors.append(f"Missing affiliate placement: {placement_key}")
            continue
        if not placement.get("utm_content"):
            errors.append(f"Placement '{placement_key}' is missing utm_content")
        else:
            utm_contents.append(placement["utm_content"])
        tracked_url = build_tracked_url(normalized, placement_key=placement_key)
        parsed = urlparse(tracked_url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            errors.append(f"Placement '{placement_key}' produced invalid URL: {tracked_url}")

    if len(utm_contents) != len(set(utm_contents)):
        errors.append("Affiliate placements must use unique utm_content values")

    min50 = next((promo for promo in normalized["offer"]["promo_codes"] if promo["code"] == "MIN50"), None)
    if min50 is not None and "Min50" not in min50.get("aliases", []):
        errors.append("MIN50 should keep Min50 as an alias for user-facing typo tolerance")

    manifest = build_affiliate_manifest(normalized)
    if len(manifest["placements"]) < 4:
        errors.append("Affiliate manifest should expose all CRO placements")

    return errors


def main() -> None:
    data = yaml.safe_load(AFFILIATE_FILE.read_text(encoding="utf-8"))
    errors = audit_affiliate_config(data)
    if errors:
        raise SystemExit("\n".join(errors))
    print("Affiliate audit passed: required codes and placements are configured.")


if __name__ == "__main__":
    main()
