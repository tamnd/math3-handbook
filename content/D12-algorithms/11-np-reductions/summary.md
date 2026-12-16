---
title: Summary
---

- A decision problem is a set of binary strings, and an encoding writes the instances as strings. Encodings that convert into each other in polynomial time give the same classes, but unary and binary numbers do not (@def:npc-decision-problem, @def:npc-encoding, @def:npc-related, @prop:npc-encodings).
- A Turing machine reads and writes one cell of a tape per step. The palindromes take a one-tape machine $(n + 1)(n + 2)/2$ steps in the worst case, and the word RAM and the Turing machine simulate each other with a polynomial loss (@def:npc-turing-machine, @alg:npc-turing-run, @ex:npc-palindromes).
- P is the class of the problems that a machine decides in polynomial time. It does not depend on the model or on related encodings (@def:npc-class-p).
- NP is the class of the problems whose yes instances have certificates of polynomial length that a verifier checks in polynomial time. CLIQUE, HAM-CYCLE and SUBSET-SUM are in NP, and $\mathrm{P} \subseteq \mathrm{NP} \subseteq \mathrm{EXP}$ (@def:npc-verifier, @def:npc-class-np, @alg:npc-verify-clique, @alg:npc-verify-hamiltonian, @alg:npc-verify-subset-sum, @thm:npc-p-in-np, @thm:npc-np-in-exp).
- A polynomial-time reduction maps the instances of one problem to those of another and keeps the answer. Reductions compose, and P and NP are closed under them (@def:npc-reduction, @thm:npc-reduction-transitive, @prop:npc-p-closed).
- The complement graph reduces independent set to clique, the complement of a set reduces vertex cover to independent set, and a new vertex reduces Hamiltonian path to Hamiltonian cycle (@prop:npc-independent-clique, @prop:npc-cover-independent, @prop:npc-path-cycle).
- A problem is NP-hard if every problem in NP reduces to it, and NP-complete if it is also in NP. One NP-complete problem in P would give $\mathrm{P} = \mathrm{NP}$. For CLIQUE, a decision procedure gives a search procedure with $n + 1$ calls (@def:npc-complete, @thm:npc-complete-in-p, @alg:npc-search-clique, @thm:npc-search-decision).
- coNP holds the complements of the problems in NP. P lies in $\mathrm{NP} \cap \mathrm{coNP}$, and whether $\mathrm{P} = \mathrm{NP}$ or $\mathrm{NP} = \mathrm{coNP}$ is open (@def:npc-class-conp, @fig:npc-landscape).
- In Lean, a problem is a predicate on its instances, a verifier is a decidable function, and the listing defines polynomial-time reductions on top of the Turing machines with stacks of Mathlib.
- Pratt's certificates put the primes in NP: a primitive root and the factorization of $p - 1$, with certificates for its prime factors, have $O((\log p)^2)$ bits.
