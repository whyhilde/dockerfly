from dataclasses import dataclass
from datetime import datetime


@dataclass
class LogSignal:
    buckets: dict[str, int]
    lines_seen: int = 0
    last_error: str | None = None


@dataclass
class ContainerSnapshot:
    name: str
    status: str  # running / exited / restarting / paused...
    health: str | None  # healthy / unhealthy / starting / None
    exit_code: int | None
    oom_killed: bool
    restart_count: int
    cpu_percent: float
    memory_percent: float
    captured_at: datetime
