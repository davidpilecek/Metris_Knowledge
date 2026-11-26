#!/usr/bin/env python3
"""Validate the Metris knowledge repository using only the Python standard library."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_PATHS = (
    "README.md",
    "AGENTS.md",
    "catalog/applications.json",
    "catalog/sources.json",
    "docs/index.md",
    "docs/platform/evidence-model.md",
    "docs/applications/index.md",
)

VALID_EVIDENCE = {
    "confirmed_calibration",
    "confirmed_export",
    "official_documentation",
    "historical_unverified",
    "reconstructed_untested",
    "inferred",
    "unknown",
}

MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def load_json(relative_path: str, errors: list[str]) -> dict:
    path = ROOT / relative_path
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{relative_path}: cannot load JSON: {exc}")
        return {}


def validate_required_paths(errors: list[str]) -> None:
    for relative_path in REQUIRED_PATHS:
        if not (ROOT / relative_path).exists():
            errors.append(f"Missing required path: {relative_path}")


def validate_catalogs(errors: list[str]) -> None:
    applications_data = load_json("catalog/applications.json", errors)
    sources_data = load_json("catalog/sources.json", errors)

    applications = applications_data.get("applications", [])
    sources = sources_data.get("sources", [])
    source_ids = {source.get("id") for source in sources}
    application_ids = {app.get("id") for app in applications}

    if len(source_ids) != len(sources):
        errors.append("catalog/sources.json: source IDs must be present and unique")
    if len(application_ids) != len(applications):
        errors.append("catalog/applications.json: application IDs must be present and unique")

    for source in sources:
        status = source.get("evidence_status")
        if status not in VALID_EVIDENCE:
            errors.append(
                f"Source {source.get('id')!r} has invalid evidence_status {status!r}"
            )
        app_id = source.get("application_id")
        if app_id not in application_ids:
            errors.append(
                f"Source {source.get('id')!r} references unknown application {app_id!r}"
            )

    for application in applications:
        app_id = application.get("id", "<missing-id>")
        for field in ("primary_document", "overview_document"):
            relative_path = application.get(field)
            if not relative_path or not (ROOT / relative_path).is_file():
                errors.append(f"Application {app_id!r}: missing {field} {relative_path!r}")
        for source_id in application.get("source_ids", []):
            if source_id not in source_ids:
                errors.append(
                    f"Application {app_id!r} references unknown source {source_id!r}"
                )


def validate_markdown_links(errors: list[str]) -> None:
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for raw_target in MARKDOWN_LINK.findall(text):
            target = raw_target.strip().strip("<>")
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            file_part = target.split("#", 1)[0]
            if not file_part:
                continue
            resolved = (path.parent / file_part).resolve()
            if not resolved.exists():
                errors.append(
                    f"{path.relative_to(ROOT)}: broken local link {raw_target!r}"
                )


def validate_display_studio_seed(errors: list[str]) -> None:
    path = ROOT / "docs/applications/display-studio/knowledge.md"
    if not path.is_file():
        errors.append("Missing seeded Display Studio knowledge document")
        return
    text = path.read_text(encoding="utf-8")
    required_terms = (
        "Two different binding models",
        "BoolObjectScada",
        "ProcessData.*.OpcPath.Path",
        "{PERMISSION_LEVEL}",
        "Knowledge confidence summary",
    )
    for term in required_terms:
        if term not in text:
            errors.append(f"Display Studio knowledge is missing required topic: {term}")


def main() -> int:
    errors: list[str] = []
    validate_required_paths(errors)
    validate_catalogs(errors)
    validate_markdown_links(errors)
    validate_display_studio_seed(errors)

    if errors:
        print(f"Validation failed with {len(errors)} error(s):")
        for error in errors:
            print(f"- {error}")
        return 1

    markdown_count = sum(1 for _ in ROOT.rglob("*.md"))
    print(f"Validation passed: {markdown_count} Markdown files and both catalogs checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
