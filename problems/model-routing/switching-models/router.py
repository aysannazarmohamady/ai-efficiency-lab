"""Cascade router: try the cheap model first, escalate only when the answer looks weak.

Plug in your own `call` functions (any provider). No dependencies.
"""
from dataclasses import dataclass
from typing import Callable

@dataclass
class Model:
    name: str
    call: Callable[[str], tuple[str, float]]  # prompt -> (answer, confidence 0..1)
    cost_per_call: float                       # or compute from tokens in your real setup
    max_output_tokens: int = 512               # cap answer length per tier

@dataclass
class Result:
    answer: str
    model: str
    cost: float
    tried: list

def cascade(prompt: str, tiers: list[Model], threshold: float = 0.8,
            verify: Callable[[str], bool] | None = None) -> Result:
    """tiers: ordered cheapest -> most capable. The last tier is always accepted."""
    spent, tried = 0.0, []
    for i, m in enumerate(tiers):
        answer, conf = m.call(prompt)
        spent += m.cost_per_call
        tried.append(m.name)
        last = i == len(tiers) - 1
        ok = conf >= threshold and (verify is None or verify(answer))
        if ok or last:
            return Result(answer, m.name, spent, tried)
