from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

REQUIRED_FILES = [
    "README.md",
    "docs/PROJECT_CONTROL/MASTER_STATE_AND_CONTINUITY_HANDOFF.md",
    "docs/PROJECT_CONTROL/DEVELOPMENT_LIFECYCLE_AND_DOCUMENT_GATES_v1.0.md",
    "docs/PROJECT_CONTROL/OWNER_DIRECTION_AND_OPEN_DECISIONS_v0.1.md",
    "docs/PROJECT_CONTROL/OWNER_DIRECTION_TRACEABILITY_MATRIX_v0.1.md",
    "docs/PROJECT_CONTROL/ECOSYSTEM_MISSION_CHARTER_v0.1.md",
    "docs/PROJECT_CONTROL/ECOSYSTEM_DISCOVERY_BRIEF_v0.2.md",
    "docs/PROJECT_CONTROL/FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md",
    "docs/PROJECT_CONTROL/DISCOVERY_EVIDENCE_REGISTER_v0.1.md",
    "docs/PROJECT_CONTROL/CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md",
    "docs/integration/CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.2.md",
    "docs/integration/openapi/catalog-price-snapshot.v1.yaml",
    "docs/integration/schemas/catalog-price-snapshot-page.v1.schema.json",
    "docs/integration/examples/catalog-snapshot-page.valid.json",
]

LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
DOC_ID_RE = re.compile(
    r"(?:^\| Document ID \| (KEY-[A-Z]+-[0-9]+) \||شناسه: (KEY-[A-Z]+-[0-9]+))",
    re.MULTILINE,
)
HANDOFF_SECTION_RE = re.compile(r"^## (\d+)\. ", re.MULTILINE)


def markdown_files() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)


def check_required_files() -> list[str]:
    return [f"missing required file: {rel}" for rel in REQUIRED_FILES if not (ROOT / rel).is_file()]


def check_links(files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(text):
            target = match.group(1).split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (path.parent / target).exists():
                errors.append(f"broken link in {path.relative_to(ROOT)}: {match.group(1)}")
    return errors


def check_document_ids(files: list[Path]) -> list[str]:
    seen: dict[str, Path] = {}
    errors: list[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        for match in DOC_ID_RE.finditer(text):
            doc_id = match.group(1) or match.group(2)
            if doc_id in seen:
                errors.append(
                    f"duplicate Document ID {doc_id}: "
                    f"{seen[doc_id].relative_to(ROOT)} and {path.relative_to(ROOT)}"
                )
            else:
                seen[doc_id] = path
    if not seen:
        errors.append("no Document IDs found in docs; the ID pattern or documents changed")
    return errors


def check_handoff_sections() -> list[str]:
    handoff = ROOT / "docs/PROJECT_CONTROL/MASTER_STATE_AND_CONTINUITY_HANDOFF.md"
    if not handoff.is_file():
        return []
    numbers = [int(n) for n in HANDOFF_SECTION_RE.findall(handoff.read_text(encoding="utf-8"))]
    if not numbers:
        return ["continuity handoff has no numbered sections"]
    expected = list(range(1, len(numbers) + 1))
    if numbers != expected:
        return [f"continuity handoff sections must be numbered consecutively from 1, got {numbers}"]
    return []


def main() -> int:
    files = markdown_files()
    checks = [
        ("required canonical files present", check_required_files()),
        ("relative markdown links resolve", check_links(files)),
        ("Document IDs are unique", check_document_ids(files)),
        ("continuity handoff sections are consecutive", check_handoff_sections()),
    ]
    failed = False
    for label, errors in checks:
        if errors:
            failed = True
            print(f"FAIL: {label}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"PASS: {label}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
