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
    "docs/PROJECT_CONTROL/DOCUMENT_PACK_REGISTER_v0.1.md",
    "docs/architecture/SOFTWARE_ARCHITECTURE_DOCUMENT_v1.0.md",
    "docs/PROJECT_CONTROL/ECOSYSTEM_MISSION_CHARTER_v1.0.md",
    "docs/PROJECT_CONTROL/ECOSYSTEM_DISCOVERY_BRIEF_v0.2.md",
    "docs/PROJECT_CONTROL/FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md",
    "docs/PROJECT_CONTROL/INITIAL_PRODUCT_BRIEF_v1.0.md",
    "docs/PROJECT_CONTROL/REQUIREMENTS_AND_NFR_SPEC_v1.0.md",
    "docs/PROJECT_CONTROL/SECURITY_PRIVACY_DESIGN_v1.0.md",
    "docs/PROJECT_CONTROL/FAILURE_REPLAY_DESIGN_v1.0.md",
    "docs/PROJECT_CONTROL/EXECUTION_AND_TEST_PLAN_v1.0.md",
    "docs/PROJECT_CONTROL/RUNBOOK_OPERATIONAL_READINESS_v1.0.md",
    "docs/PROJECT_CONTROL/PRODUCT_REPOSITORY_STANDARD_ADOPTION_PLAN_v0.1.md",
    "docs/PROJECT_CONTROL/DISCOVERY_EVIDENCE_REGISTER_v0.1.md",
    "docs/PROJECT_CONTROL/CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md",
    "docs/PROJECT_CONTROL/DISCOVERY_INTERVIEW_RECORD_TEMPLATE_v0.1.md",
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
KEY_REF_RE = re.compile(r"\bKEY-[A-Z]+-[0-9]+\b")
OD_RE = re.compile(r"\bOD-\d{2}\b")
HANDOFF_SECTION_RE = re.compile(r"^## (\d+)\. ", re.MULTILINE)
OWNER_REGISTER = "docs/PROJECT_CONTROL/OWNER_DIRECTION_AND_OPEN_DECISIONS_v0.1.md"
TRACEABILITY_MATRIX = "docs/PROJECT_CONTROL/OWNER_DIRECTION_TRACEABILITY_MATRIX_v0.1.md"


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


def defined_document_ids(files: list[Path]) -> set[str]:
    ids: set[str] = set()
    for path in files:
        for match in DOC_ID_RE.finditer(path.read_text(encoding="utf-8")):
            ids.add(match.group(1) or match.group(2))
    return ids


def check_document_id_references(files: list[Path]) -> list[str]:
    defined = defined_document_ids(files)
    errors: list[str] = []
    for path in files:
        for match in sorted(set(KEY_REF_RE.findall(path.read_text(encoding="utf-8")))):
            if match not in defined:
                errors.append(f"undefined Document ID {match} referenced in {path.relative_to(ROOT)}")
    return errors


def check_od_coverage(files: list[Path]) -> list[str]:
    register = ROOT / OWNER_REGISTER
    matrix = ROOT / TRACEABILITY_MATRIX
    if not register.is_file() or not matrix.is_file():
        return []
    defined = set(OD_RE.findall(register.read_text(encoding="utf-8")))
    errors: list[str] = []
    for path in files:
        for match in sorted(set(OD_RE.findall(path.read_text(encoding="utf-8")))):
            if match not in defined:
                errors.append(
                    f"OD id {match} in {path.relative_to(ROOT)} is not defined in {OWNER_REGISTER}"
                )
    matrix_text = matrix.read_text(encoding="utf-8")
    for od in sorted(defined):
        if od not in matrix_text:
            errors.append(f"OD id {od} defined in the register is missing from {TRACEABILITY_MATRIX}")
    return errors


def check_readme_coverage(files: list[Path]) -> list[str]:
    readme = ROOT / "README.md"
    if not readme.is_file():
        return []
    readme_text = readme.read_text(encoding="utf-8")
    errors: list[str] = []
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        if rel == "README.md":
            continue
        if rel not in readme_text:
            errors.append(f"document not linked from README.md: {rel}")
    return errors


def check_handoff_header() -> list[str]:
    handoff = ROOT / "docs/PROJECT_CONTROL/MASTER_STATE_AND_CONTINUITY_HANDOFF.md"
    if not handoff.is_file():
        return []
    text = handoff.read_text(encoding="utf-8")
    numbers = [int(n) for n in HANDOFF_SECTION_RE.findall(text)]
    if not numbers:
        return []
    header = next((line for line in text.splitlines() if line.startswith("- **آخرین ثبت:**")), "")
    match = re.search(r"§(\d+)", header)
    if not match:
        return ["continuity handoff header has no «آخرین ثبت» line pointing at a §N section"]
    if int(match.group(1)) != numbers[-1]:
        return [
            f"handoff header آخرین ثبت points at §{match.group(1)} "
            f"but the latest section is §{numbers[-1]}"
        ]
    return []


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
        ("Document ID references are defined", check_document_id_references(files)),
        ("OD references are defined and traced in the matrix", check_od_coverage(files)),
        ("every document is linked from README.md", check_readme_coverage(files)),
        ("continuity handoff sections are consecutive", check_handoff_sections()),
        ("handoff header آخرین ثبت matches the latest section", check_handoff_header()),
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
