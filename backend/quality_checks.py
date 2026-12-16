"""Deterministic output-completeness and evidence-coverage checks.

These metrics describe the returned payload structure and source coverage.
They are NOT a measure of factual accuracy or business success.
"""
from typing import Any
from urllib.parse import urlparse


def _is_http_url(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = urlparse(value.strip())
        return parsed.scheme in {"http", "https"} and bool(parsed.netloc)
    except (TypeError, ValueError):
        return False


def check_market_output(data: dict[str, Any]) -> list[str]:
    required = ["market_size", "real_competitors", "confidence_score", "verified_sources"]
    errors = [f"Missing market field: {key}" for key in required if key not in data]
    if not isinstance(data.get("real_competitors"), list):
        errors.append("real_competitors must be a list")
    if not isinstance(data.get("verified_sources"), list):
        errors.append("verified_sources must be a list")
    return errors


def check_swot_output(data: dict[str, Any]) -> list[str]:
    errors = []
    swot = data.get("swot", {})
    if not isinstance(swot, dict):
        return ["swot must be an object"]
    for key in ("strengths", "weaknesses", "opportunities", "threats"):
        if not isinstance(swot.get(key), list):
            errors.append(f"SWOT field {key} must be a list")
    if "risk_analysis" not in data:
        errors.append("Missing risk_analysis")
    return errors


def check_mvp_output(data: dict[str, Any]) -> list[str]:
    errors = []
    moscow = data.get("moscow_framework", {})
    if not isinstance(moscow, dict):
        return ["moscow_framework must be an object"]
    for key in ("must_have", "should_have", "could_have", "wont_have"):
        if not isinstance(moscow.get(key), list):
            errors.append(f"MoSCoW field {key} must be a list")
    return errors


def check_gtm_output(data: dict[str, Any]) -> list[str]:
    errors = []
    for key in ("positioning", "channels", "customer_acquisition", "pricing_strategy", "launch_plan", "growth_metrics"):
        if key not in data:
            errors.append(f"Missing GTM field: {key}")
    return errors


def score_validation(data: dict[str, Any]) -> dict[str, Any]:
    """Return structural completeness and evidence coverage, never 'accuracy'."""
    sections = {
        "market_validation": check_market_output(data.get("market_validation", {})),
        "swot_analysis": check_swot_output(data.get("swot_analysis", {})),
        "mvp_features": check_mvp_output(data.get("mvp_features", {})),
        "gtm_strategy": check_gtm_output(data.get("gtm_strategy", {})),
    }
    total = len(sections)
    passed = sum(1 for errors in sections.values() if not errors)
    errors = [err for section_errors in sections.values() for err in section_errors]
    market = data.get("market_validation", {})
    sources = market.get("verified_sources", []) if isinstance(market, dict) else []
    valid_sources = [url for url in sources if _is_http_url(url)] if isinstance(sources, list) else []
    competitors = market.get("real_competitors", []) if isinstance(market, dict) else []
    competitor_count = len([item for item in competitors if isinstance(item, str) and item.strip()]) if isinstance(competitors, list) else 0

    # Cap the evidence measure at three valid source URLs; it reports coverage,
    # not whether those sources actually support every generated claim.
    source_coverage = round(min(len(set(valid_sources)), 3) / 3 * 100, 1)
    return {
        "passed": passed,
        "total": total,
        "completeness_score": round(passed / total * 100, 1) if total else 0.0,
        "accuracy_score": round(passed / total * 100, 1) if total else 0.0,  # backwards compatibility; not factual accuracy
        "valid_source_count": len(set(valid_sources)),
        "competitor_count": competitor_count,
        "evidence_coverage_score": source_coverage,
        "evidence_note": "Coverage counts valid source URLs and named competitor entries; it does not verify factual correctness.",
        "errors": errors,
    }
