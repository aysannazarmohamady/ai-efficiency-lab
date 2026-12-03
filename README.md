# AI Efficiency Lab

> Learn what AI efficiency really means and how to apply it: better results with fewer tokens, lower cost, and less compute.

<img width="1280" height="640" alt="image" src="https://github.com/user-attachments/assets/a5dcce47-d075-44de-a571-32221ca082d8" />

## What is AI efficiency?

AI efficiency means getting the same useful answer from an AI model while using less money, time, memory or electricity. Think of driving to the shops. You can take a big truck or a small car. You can take the long road or the short one. You can make one trip or five, and you can remember what you bought last week instead of checking every shelf again. Each trip ends in the same place, but the cost is very different. AI models work the same way: the same question can be answered by a huge or a small model, with a long or a short "chain of thought", and with or without reusing earlier work.

## Why does it matter?

Every word an AI model reads or writes costs compute, and the costs add up fast. For coding agents, one 2026 study found that tasks use about 1000× more tokens than a simple coding chat, and that rerunning the same task can cost up to 30× more on one run than another ([Bai et al., 2026](https://arxiv.org/abs/2604.22750)). Speed matters too, because people stop using tools that make them wait. Energy is another concern: one large measurement study found that the type of task alone can change a model's energy use by 25× ([Chung et al., 2026](https://arxiv.org/abs/2601.22076)). Finally, efficiency is about access. Cheaper, smaller models can run on ordinary hardware, so more people, schools and small teams can use them.

## How can we achieve it? (from easiest to most advanced)

**1. Send less text and reuse what you can.** The easiest wins need no changes to the model. Shorter, cleaner prompts cost less, and context compression can shrink long documents a lot while keeping what matters ([COMI](https://arxiv.org/abs/2602.01719)). Caching avoids repeating work. A semantic cache can safely return an earlier answer to a reworded question ([vCache](https://arxiv.org/abs/2502.03771)), and the model's internal memory of a conversation (the "KV cache") can be compressed and stored instead of recomputed ([KVTC](https://arxiv.org/abs/2511.01815)).

Fewer tokens do not automatically mean a faster or cheaper run, though. In a study of AI agents, some compression policies used about a third of the tokens yet took 20–80% longer in one test setting ([Beyond Token Savings](https://arxiv.org/abs/2609.32961), preprint).

**2. Pick the right model for each job.** Not every question needs the biggest model. A *router* sends easy questions to a small model and hard ones to a large one. A *cascade* tries the cheap model first and escalates only if the answer looks weak ([survey](https://arxiv.org/abs/2603.04445)). One 2026 router also limits how long each model may answer, and reports matching quality at 4–5× lower cost ([R2-Router](https://arxiv.org/abs/2602.02823)). Be careful, though: a large comparison found that most routers perform about equally well, and all fall far short of a perfect router ([Routing Plateau](https://arxiv.org/abs/2606.07587)).

**3. Make each answer cheaper to produce.** *Quantization* stores the model's numbers with fewer bits. One 2026 method keeps near-full accuracy at 4 bits ([TwinQuant](https://arxiv.org/abs/2606.01556)). *Speculative decoding* lets a small model guess ahead while the large model checks the guesses ([Saguaro](https://mlanthology.org/iclr/2026/kumar2026iclr-speculative/)). *Pruning* removes parts of the model. Always measure real speed: tests in a production serving engine show that speculative decoding often falls short of its theoretical speedup ([Liu et al.](https://arxiv.org/abs/2601.11580)), and pruning that cuts work on paper does not always save time ([Beyond FLOPs](https://arxiv.org/abs/2606.09080)).

**4. Train models to be lean.** The most advanced options change the model itself. *Distillation* teaches a small model to imitate a large one. In one 2026 paper, a 7B model closed the agent-task gap with a 72B teacher ([SCoRe](https://proceedings.mlr.press/v306/lyu26j.html)). Reasoning models can also be trained to stop "overthinking": one method cut answer length by 77% on easy math with about a 1% accuracy drop ([DRPO](https://arxiv.org/abs/2510.04474)). Whatever you try, report accuracy *together with* cost, latency and, where possible, energy. A saving that quietly lowers quality is not a real saving.

## Reading list

See [papers.md](papers.md) for the 2026 papers behind this introduction.

*This introduction was drafted with AI assistance. Numbers are the paper authors' own claims and have not been reproduced here.*
