---
title: Between P and NP-complete
---

A set $A$ is in $\mathrm{NP}$ if each $x \in A$ has a certificate that a verifier checks in polynomial time (@def:npc-verifier). $A \le_p B$ means that a function $f$ that a machine computes in polynomial time satisfies $x \in A$ exactly if $f(x) \in B$ (@def:npc-reduction). A set $B$ is NP-hard if $A \le_p B$ for each $A \in \mathrm{NP}$, and it is NP-complete if it is also in $\mathrm{NP}$ (@def:npc-complete). If one NP-complete set is in $\mathrm{P}$, then $\mathrm{P} = \mathrm{NP}$ (@thm:npc-complete-in-p).

## What D12 has proved

These problems are NP-complete.

| Problem | Proof |
| --- | --- |
| CNF-SAT: satisfy a formula in conjunctive normal form | @thm:ckl-cook-levin |
| 3-SAT: the same with three different variables in each clause | @thm:ckl-three-sat |
| INDEPENDENT-SET, CLIQUE, VERTEX-COVER | @prop:ckl-independent-set, @cor:ckl-clique-cover |
| Coloring with three colors | @thm:ckl-colouring |
| Hamiltonian cycle and path, which D3 left open | @thm:ckl-hamiltonian, @prop:ckl-undirected, @exr:ckl-ham-path |
| SUBSET-SUM, KNAPSACK | @thm:ckl-subset-sum, @cor:ckl-knapsack-partition |

The first proof writes the run of a verifier as a formula. The others are reductions from one problem to the next.

We write $\mathrm{SAT}$ for the set of the codes of all satisfiable CNF formulas, and $\mathrm{3SAT}$ for the set of 3-SAT. If $m$ variables occur in $\varphi$, then $m \leq |\varphi|$. An assignment is a word $a \in \{0, 1\}^m$, and its $i$-th letter is the value of the $i$-th variable that occurs.

## What is left

Most natural problems in $\mathrm{NP}$ are known to be in $\mathrm{P}$ or to be NP-complete. For the following two problems, neither is known on 24 December 2026.

- *Factoring.* Given $N$ and $d$, does $N$ have a divisor $e$ with $1 < e \leq d$? We show in @sec:npcr-tfnp that this problem is in $\mathrm{NP} \cap \mathrm{coNP}$. So it is not NP-complete, unless $\mathrm{NP} = \mathrm{coNP}$.
- *Graph isomorphism.* Are two given graphs the same up to the names of the vertices? A certificate is the renaming.

Must there be sets between? If $\mathrm{P} \neq \mathrm{NP}$, then Ladner's theorem says yes (@sec:npcr-ladner). His set is artificial, and it says nothing about factoring.

A second question is about size. The formula of D12 for a run of $T$ steps has more than $T^2$ clauses. How short can the formula be? We answer this first, because three later chapters need the answer.

::: check chk:npcr-opening
1. Let $\mathrm{P} = \mathrm{NP}$. Which sets are NP-complete?
2. Suppose that somebody finds a reduction from $\mathrm{3SAT}$ to factoring in polynomial time. What follows for $\mathrm{NP}$ and $\mathrm{coNP}$?
3. The formula $(x_2 \vee \neg x_7) \wedge (x_7)$ has the variables $x_2$ and $x_7$. Which words $a$ are satisfying assignments?
:::
