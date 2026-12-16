---
title: Summary
---

- The large formal proofs started with Automath and Landau's *Grundlagen* (1977). Then came the four colour theorem (2005) and the odd order theorem (2012) in Coq, and the Kepler conjecture in HOL Light and Isabelle (2014). They taught that a large proof needs a large library, many people and a plan.
- A blueprint (@def:blue-blueprint) cuts a proof into nodes with labels, Lean names and the nodes that each one uses. Its dependency graph (@def:blue-dependency-graph) must have no cycle, and a topological order lists each node after the nodes that it uses.
- A node is proved, stated, ready or waiting. In a finite graph without cycles, ready nodes never use each other, and some node is ready while work is left (@prop:blue-ready-nodes). So a sound blueprint never gets stuck.
- The tool `leanblueprint` builds the blueprint from LaTeX with `\lean`, `\leanok` and `\uses`. It calls a proof ready when the nodes that it uses are stated, since Lean can use a lemma whose proof is `sorry`.
- The planning of @alg:blue-frontier gives each worker a ready node each day, longest chain first. No plan beats the longest path or $\lceil n/k \rceil$ days.
- The Liquid Tensor Experiment (2020 to 2022) checked a new theorem of Scholze and showed the value of formal statements as abstraction boundaries. The PFR project (2023) checked a new proof in three weeks, with more than 20 people. The FLT project (from 2024) reduces Fermat's Last Theorem to results of the 1980s and brings modern number theory into Mathlib.
- To take part in a project: read the blueprint, claim a ready node, prove it on a branch, check it with `lake build` and `#print axioms`, and bring a small pull request through review.
