from __future__ import annotations
from typing import Any
import numpy as np

def make_schemas(n: int, seed: int = 42) -> list[dict[str, Any]]:
    """
    Create toy JSON Schemas with varying property names.
    """
    rng = np.random.default_rng(seed)
    base = ["amount", "balance", "iban", "owner_name", "zip_code", "currency", "created_at", "status"]
    schemas: list[dict[str, Any]] = []
    for i in range(n):
        k = int(rng.integers(3, 7))
        props = {}
        for _ in range(k):
            field = str(rng.choice(base))
            # add small variations
            if rng.random() < 0.3:
                field = field.replace("_", "")
            if rng.random() < 0.2:
                field = field + str(int(rng.integers(0, 10)))
            props[field] = {"type": "string"}
        schemas.append({"type": "object", "properties": props})
    return schemas

def sample_queries(seed: int = 42, m: int = 50) -> list[str]:
    rng = np.random.default_rng(seed)
    qbase = ["amount", "balance", "iban", "owner", "zip", "currency", "created", "status"]
    return [str(rng.choice(qbase)) for _ in range(m)]
