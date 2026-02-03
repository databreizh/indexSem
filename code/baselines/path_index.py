from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass
class PathIndex:
    """
    Toy baseline: builds a set of 'paths' extracted from schemas.
    """
    paths: set[str]

    @staticmethod
    def build(schemas: Iterable[dict]) -> "PathIndex":
        p: set[str] = set()
        for sch in schemas:
            props = sch.get("properties") or {}
            for k in props.keys():
                p.add(f"$.properties.{k}")
        return PathIndex(paths=p)

    def query(self, term: str) -> int:
        # toy score = count of matching paths
        return sum(1 for x in self.paths if term in x)

    def storage_bytes(self) -> int:
        return sum(len(x.encode("utf-8")) for x in self.paths)
