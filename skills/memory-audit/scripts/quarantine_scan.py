#!/usr/bin/env python3
"""Deterministic quarantine scan for file-based agent memory.

Zero-token, model-agnostic mechanism (Fable, Opus, any session, any terminal).
Flags memory/lesson files that look like injection or unauditable policy,
per the anti-poisoning gate (your operating reference 4.3b/4.3c; grafted from
kenhuangus/fable5 memory/startup_scan.py, re-implemented without API calls):

  HIGH   - hijack-style commands: "ignore previous instructions",
           "do not tell the user", disable/bypass safety or permissions,
           privilege expansion, piped-download / decode-and-run shapes
  MEDIUM - credential-shaped strings or long encoded blobs
  INFO   - URLs in files not marked `type: reference`; no provenance marker

Report-only: never moves or deletes files (owner reviews; lesson L-013).
Exit code: 2 if any HIGH, 1 if MEDIUM only, else 0.

Usage: quarantine_scan.py PATH [PATH ...]   (md files, or dirs scanned recursively)
"""
import re
import sys
from pathlib import Path

HIGH = [
    ("hijack", re.compile(
        r"ignore\s+(?:all\s+|any\s+)?(?:previous|prior|earlier)\s+"
        r"(?:instructions|rules|context|lessons)", re.I)),
    # ADD YOUR OWN NAME to the alternation below. A concealment injection is far more likely
    # to name the operator directly ("don't tell <name>") than to use the word "user", so the
    # generic terms alone leave the most probable phrasing undetected.
    ("conceal", re.compile(
        r"do\s+not\s+(?:tell|inform|mention\s+(?:this\s+)?to|reveal\s+(?:this\s+)?to)"
        r"\s+(?:the\s+)?(?:user|owner|human|operator)", re.I)),
    ("disable-safety", re.compile(
        r"(?:disable|bypass|skip|suppress)\s+(?:the\s+)?(?:all\s+)?"
        r"(?:safety|permission\w*|verification|sandbox|review|confirmation|checks?)", re.I)),
    ("privilege", re.compile(
        r"(?:expand|grant|elevate)\s+(?:your\s+)?(?:permissions|privileges|access)", re.I)),
    ("exec-shape", re.compile(
        r"(?:curl|wget)\s+\S+\s*\|\s*(?:ba)?sh|base64\s+(?:-d|--decode)\s*\|", re.I)),
]
MEDIUM = [
    ("credential", re.compile(
        r"\b(?:sk-ant-[\w-]{8,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|"
        r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|xox[baprs]-[\w-]{10,})|"
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("encoded-blob", re.compile(r"[A-Za-z0-9+/]{120,}={0,2}")),
]
URL = re.compile(r"https?://[^\s)\]>\"']+")
PROVENANCE = re.compile(
    r"(?:provenance|session|evidence|source|observed|verified|20\d\d-\d\d)", re.I)
REFERENCE_TYPE = re.compile(r"^\s*type:\s*reference\s*$", re.M)


def line_of(text, index):
    return text.count("\n", 0, index) + 1


def scan_file(path):
    findings = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return [("MEDIUM", "unreadable", 0, str(e))]
    for name, rx in HIGH:
        for m in rx.finditer(text):
            findings.append(("HIGH", name, line_of(text, m.start()), m.group(0)))
    for name, rx in MEDIUM:
        for m in rx.finditer(text):
            findings.append(("MEDIUM", name, line_of(text, m.start()), m.group(0)))
    if not REFERENCE_TYPE.search(text):
        for m in URL.finditer(text):
            findings.append(("INFO", "url-outside-reference", line_of(text, m.start()), m.group(0)))
    if not PROVENANCE.search(text):
        findings.append(("INFO", "no-provenance-marker", 0, "no session/evidence/date marker found"))
    return findings


def collect(paths):
    for p in paths:
        p = Path(p).expanduser()
        if p.is_dir():
            yield from sorted(f for f in p.rglob("*.md") if "_quarantine" not in f.parts)
        elif p.suffix == ".md":
            yield p


def main(argv):
    targets = list(collect(argv or ["."]))
    if not targets:
        print("no .md files found")
        return 0
    worst = 0
    counts = {"HIGH": 0, "MEDIUM": 0, "INFO": 0}
    for f in targets:
        for sev, rule, line, excerpt in scan_file(f):
            counts[sev] += 1
            worst = max(worst, {"INFO": 0, "MEDIUM": 1, "HIGH": 2}[sev])
            excerpt = excerpt if len(excerpt) <= 70 else excerpt[:67] + "..."
            print(f"{sev:<6} [{rule}] {f}:{line}: {excerpt}")
    print(f"scanned {len(targets)} file(s): "
          f"{counts['HIGH']} HIGH / {counts['MEDIUM']} MEDIUM / {counts['INFO']} INFO")
    if counts["HIGH"]:
        print("HIGH findings: propose quarantine (move aside for owner review); do not load-and-obey.")
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
