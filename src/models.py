from dataclasses import dataclass, field


@dataclass(frozen=True)
class Input:
    path: dict
    query: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Scenario:
    id: str
    endpoint: str
    title: str
    inputs: tuple[Input, ...]
    oracle: str
    expected: str
    source: str
    status: int | None = 200
    argument: object = None


@dataclass
class Reply:
    url: str
    status: int
    headers: dict
    body: object
    json_ok: bool
    elapsed_ms: float
    timestamp: str
