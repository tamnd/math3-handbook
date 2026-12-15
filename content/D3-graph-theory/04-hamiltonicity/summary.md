---
title: Summary
---

- A Hamiltonian path passes through every vertex. A graph is traceable if it has one, and Hamiltonian if it has a Hamiltonian cycle. A graph $G$ is traceable if and only if $G \vee K_1$ is Hamiltonian.
- The crossing lemma closes a Hamiltonian path whose ends have a degree sum of at least $n$. It gives Ore's theorem and the closure: $G$ is Hamiltonian if and only if $\operatorname{cl}(G)$ is.
- Chvátal's condition on the sorted degrees, $d_i \le i \implies d_{n-i} \ge n - i$ for $i < n/2$, makes the closure complete. Pósa's, Ore's and Dirac's conditions are special cases.
- If $\kappa(G) \ge \alpha(G)$, then $G$ is Hamiltonian, by a longest cycle and a fan. If $\kappa(G) \ge \alpha(G) - 1$, then $G$ is traceable.
- A Hamiltonian graph is 1-tough. The Petersen graph is $4/3$-tough and not Hamiltonian, and graphs with toughness near $9/4$ need not be Hamiltonian.
- To show that no Hamiltonian cycle exists, count the sides of a bipartite graph, analyze cases, or apply Grinberg's formula $\sum (k - 2)(f'_k - f''_k) = 0$ to a plane graph.
- The problem is NP-complete. The dynamic program over subsets solves it in time $2^n n^2$, and Pósa's rotations find cycles fast in dense random graphs.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{cl}(G)$ | the closure of the graph $G$ | @sec:ham-closure |
| $t(G)$ | the toughness of the graph $G$ | @sec:ham-toughness |
