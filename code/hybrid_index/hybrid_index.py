from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable
from code.baselines.path_index import PathIndex
from code.semantic_index.semantic_index import SemanticIndex

@dataclass
class HybridIndex:
    path: PathIndex
    sem: SemanticIndex
    alpha: float = 0.5

    @staticmethod
    def build(schemas: Iterable[dict], alpha: float = 0.5) -> "HybridIndex":
        return HybridIndex(
            path=PathIndex.build(schemas),
            sem=SemanticIndex.build(schemas),
            alpha=alpha,
        )

    def query(self, term: str) -> float:
        return self.alpha * self.sem.query(term) + (1.0 - self.alpha) * self.path.query(term)

    def storage_bytes(self) -> int:
        return self.path.storage_bytes() + self.sem.storage_bytes()
