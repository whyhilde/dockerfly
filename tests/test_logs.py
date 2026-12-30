from dockerfly.logs import parse_logs, sanitize


def test_empty_input():
    sig = parse_logs([])
    assert sig.lines_seen == 0
    assert sig.last_error == None
    assert all(v == 0 for v in sig.buckets.values())


def test_count_buckets():
    lines = [
        "ERROR connect db: connection refused",
        "ERROR connect db: Connection refused",
        "WARN request timeout after 30s",
        "INFO ok",
    ]
    sig = parse_logs(lines)
    assert sig.lines_seen == 4
    assert sig.buckets["connection_refused"] == 2
    assert sig.buckets["timeout"] == 1
    assert sig.buckets["dns"] == 0
    assert sig.last_error == "WARN request timeout after 30s"


def test_one_line_hits_two_buckets():
    sig = parse_logs(["ERROR timeout while connect: connection refused"])
    assert sig.buckets["timeout"] == 1
    assert sig.buckets["connection_refused"] == 1


def test_sanitize_hides_secrets():
    out = sanitize("login failed password=hunter2 token: abc123 user=bob")
    assert "hunter2" not in out
    assert "abc123" not in out
    assert "user=bob" in out


def test_sanitize_truncates():
    assert len(sanitize("x" * 500)) == 200


def test_oom_and_permission():
    sig = parse_logs(
        [
            "ERROR: Out of memory: Killed process 123",
            "open /etc/secret: permission denied",
        ]
    )
    assert sig.buckets["oom"] == 1
    assert sig.buckets["permission"] == 1
    assert sig.lines_seen == 2


def test_traceback_bucket():
    sig = parse_logs(["Traceback (most recent call last):", '  File "x.py"'])
    assert sig.buckets["traceback"] == 1
    assert sig.lines_seen == 2
