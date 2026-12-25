"""Rule-based first pass over a unified diff. Reports only on added lines."""
import re
import sys

RULES = [
    ("secret", re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*=\s*['\"][^'\"]{6,}['\"]")),
    ("eval", re.compile(r"\b(eval|exec)\(")),
    ("bare-except", re.compile(r"^\s*except\s*:")),
    ("shell-true", re.compile(r"shell\s*=\s*True")),
    ("debug-print", re.compile(r"^\s*(print\(|breakpoint\(\)|console\.log\()")),
]
HUNK = re.compile(r"^@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def review(diff):
    findings, path, number, old_left, new_left = [], None, 0, 0, 0
    for text in diff.splitlines():
        hunk = HUNK.match(text)
        if hunk:
            old_left = int(hunk.group(1) or 1)
            number = int(hunk.group(2))
            new_left = int(hunk.group(3) or 1)
        elif old_left <= 0 and new_left <= 0:
            if text.startswith("+++ "):
                path = text[4:].removeprefix("b/")
        elif text.startswith("+"):
            findings += [{"file": path, "line": number, "rule": name}
                         for name, pattern in RULES if pattern.search(text[1:])]
            number += 1
            new_left -= 1
        elif text.startswith("-"):
            old_left -= 1
        elif not text.startswith("\\"):
            number += 1
            old_left -= 1
            new_left -= 1
    return findings


if __name__ == "__main__":
    for f in review(sys.stdin.read()):
        print(f"{f['file']}:{f['line']} {f['rule']}")
