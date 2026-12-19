"""Compare: always-large vs always-small vs cascade, on simulated tasks.
Replace the mock models with real API calls to run it on your own data."""
import random
from router import Model, cascade

random.seed(0)
# each task has a difficulty in [0,1]; a model solves it if its skill >= difficulty (+noise)
def make(name, skill, cost):
    def call(prompt):
        difficulty = float(prompt)
        correct = skill + random.gauss(0, 0.05) >= difficulty
        # confidence is informative but imperfect
        conf = (0.9 if correct else 0.5) + random.gauss(0, 0.07)
        return ("ok" if correct else "wrong"), conf
    return Model(name, call, cost)

small, large = make("small", 0.55, 1.0), make("large", 0.95, 20.0)
tasks = [str(round(random.betavariate(1.2, 1.8), 3)) for _ in range(2000)]  # mostly easy

def run(label, fn):
    acc = cost = 0
    for t in tasks:
        r = fn(t); acc += r.answer == "ok"; cost += r.cost
    print(f"{label:<14} accuracy={acc/len(tasks):.3f}  cost/query={cost/len(tasks):.2f}")

run("always-large", lambda t: cascade(t, [large]))
run("always-small", lambda t: cascade(t, [small]))
for th in (0.7, 0.8, 0.9):
    run(f"cascade@{th}", lambda t, th=th: cascade(t, [small, large], threshold=th))
