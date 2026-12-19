# Switching between models the right way

## The problem
Most teams use one model for everything (overpaying on easy questions) or switch by gut feeling (silently losing quality on hard ones). Almost everyone running an LLM feature hits this.

## Why it matters
Easy requests are the majority. Sending them to the largest model multiplies cost and latency with no gain in answer quality.

## The solution (start simple)
1. **Cascade first.** Call the cheap model, check the answer, escalate to the larger model only if it looks weak. See [`router.py`](router.py).
2. **Check cheaply.** Use a signal you already have: model confidence, a format/schema check, a unit test, or a short verifier. Never "ask the big model if the small answer is good" (that costs what you tried to save).
3. **Always accept the last tier.** The most capable model is the fallback, so quality never drops below it.
4. **Cap output length per tier.** A router that also limits answer length saves more ([R2-Router](https://arxiv.org/abs/2602.02823)).
5. **Tune the threshold on your own data.** It is the one knob that trades cost for quality.
6. **Don't over-engineer.** Most learned routers perform about the same ([Routing Plateau](https://arxiv.org/abs/2606.07587)), so a cascade plus a good check is a strong baseline.

## Try it
```bash
python demo.py
```
Simulated result (2000 tasks, mostly easy; small = 1 cost unit, large = 20):

| Strategy | Accuracy | Cost / query |
|---|---|---|
| always-large | 0.991 | 20.00 |
| always-small | 0.725 | 1.00 |
| cascade @0.7 | 0.991 | 6.67 |
| cascade @0.8 | 0.992 | 7.98 |
| cascade @0.9 | 0.992 | 13.70 |

The numbers come from mock models, so they show the shape of the trade-off, not real prices. Replace the mocks in `demo.py` with real API calls and your own tasks to get real ones.

## Pitfalls
- Confidence from a model is often miscalibrated; validate it on labeled examples.
- A cascade adds latency for escalated requests (two calls). Measure p95, not just the average.
- Re-check quality when either model is updated.
