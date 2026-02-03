from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable

def _normalize(token: str) -> str:
    return token.lower().replace("_", " ").replace("-", " ")

@dataclass
class SemanticIndex:
    """
    Toy semantic index: indexes normalized field names as 'semantic tokens'.
    """
    tokens: set[str]

    @staticmethod
    def build(schemas: Iterable[dict]) -> "SemanticIndex":
        t: set[str] = set()
        for sch in schemas:
            props = (sch.get("properties") or {})
            for k in props.keys():
                t.add(_normalize(k))
        return SemanticIndex(tokens=t)

    def query(self, term: str) -> int:
        term = _normalize(term)
        return sum(1 for x in self.tokens if term in x)

    def storage_bytes(self) -> int:
        return sum(len(x.encode("utf-8")) for x in self.tokens)
