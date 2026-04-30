from __future__ import annotations

from dataclasses import dataclass, field
from statistics import median
from time import time
from typing import Iterable


@dataclass(frozen=True)
class Event:
    key: str
    value: float
    source: str
    timestamp: float


@dataclass
class Projection:
    totals: dict[str, float] = field(default_factory=dict)
    counts: dict[str, int] = field(default_factory=dict)

    def apply(self, event: Event) -> None:
        self.totals[event.key] = self.totals.get(event.key, 0.0) + event.value
        self.counts[event.key] = self.counts.get(event.key, 0) + 1

    def average(self, key: str) -> float:
        count = self.counts.get(key, 0)
        if count == 0:
            return 0.0
        return self.totals[key] / count


def detect_outliers(events: Iterable[Event]) -> list[Event]:
    items = list(events)
    if not items:
        return []
    values = [event.value for event in items]
    center = median(values)
    deviations = [abs(value - center) for value in values]
    mad = median(deviations) or 1.0
    return [event for event in items if abs(event.value - center) / mad > 6]


def build_projection(events: Iterable[Event]) -> Projection:
    projection = Projection()
    for event in events:
        if not event.key:
            raise ValueError("event key is required")
        projection.apply(event)
    return projection


def sample_events() -> list[Event]:
    now = time()
    return [
        Event("latency", 120, "api", now),
        Event("latency", 132, "api", now + 1),
        Event("latency", 980, "api", now + 2),
        Event("throughput", 410, "worker", now + 3),
    ]
