import re
from collections.abc import Iterable

from .types import LogSignal

PATTERN_STRINGS = {
    "connection_refused": r"connection refused|econnrefused|failed to connect",
    "timeout": r"timed?\s?out|deadline exceeded",
    "dns": r"name or service not known|temporary failure in name resolution",
    "oom": r"out of memory|oomkilled|memoryerror",
    "permission": r"permission denied|access denied",
    "traceback": r"traceback \(most recent call last\)|panic:",
}
PATTERNS = {name: re.compile(p, re.IGNORECASE) for name, p in PATTERN_STRINGS.items()}

_SECRET_RE = re.compile(
    r"(?i)\b(password|passwd|token|secret|api[_-]?key)\b\s*[:=]\s*\S+"
)


def sanitize(text: str, limit: int = 200) -> str:
    clean = _SECRET_RE.sub(r"\1=***", text.strip())
    return clean[:limit]


def parse_logs(lines: Iterable[str]) -> LogSignal:
    counts = {name: 0 for name in PATTERNS}
    total = 0
    last_error = None
    for line in lines:
        total += 1
        matched = False
        for name, pattern in PATTERNS.items():
            if pattern.search(line):
                counts[name] += 1
                matched = True
        if matched:
            last_error = sanitize(line)
    return LogSignal(buckets=counts, lines_seen=total, last_error=last_error)
