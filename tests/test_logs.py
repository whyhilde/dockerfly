from dockerfly.logs import parse_logs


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
