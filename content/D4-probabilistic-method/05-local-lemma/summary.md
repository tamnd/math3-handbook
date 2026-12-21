---
title: Summary
---

- A dependency graph of events joins each event to the events that it may depend on; each event is mutually independent of its non-neighbors. Events that depend on independent variables give one: join two events when they share a variable.
- The local lemma: if $\mathbb{P}(A_i) \le x_i \prod_{j \in \Gamma(i)} (1 - x_j)$ for weights $x_i \in [0, 1)$, then with probability at least $\prod_i (1 - x_i) > 0$ no event happens. The symmetric form asks $e \, p \, (d + 1) \le 1$.
- A $k$-uniform hypergraph in which each edge meets at most $d$ others has property B when $e (d + 1) \le 2^{k - 1}$. A formula of $k$-SAT in which each clause meets at most $d$ others is satisfiable when $e (d + 1) \le 2^k$.
- The lemma gives $R(k, k) \ge (\sqrt{2}/e + o(1)) \, k \, 2^{k/2}$, a bound of order $(k/\ln k)^2$ for $R(3, k)$, and $W(k) > \lfloor 2^{k - 1} (k - 1)/(e k^2) \rfloor$.
- Lists of $2ed$ colors give a proper coloring when each color clashes with at most $d$ neighbors. A directed graph with $e (\Delta \delta + 1) 2^{-\delta} \le 1$ has an even cycle.
- The resampling algorithm draws the variables of a bad event again until no bad event holds. Under the condition of the lemma it makes at most $\sum_i x_i/(1 - x_i)$ resamplings on average. The proof counts witness trees.
- The lopsided form needs only that events become less likely when their non-neighbors are avoided. It gives Latin transversals.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Gamma(i)$ | the set of the neighbors of $i$ in a dependency graph of events | @sec:lll-opening |
| $W(k)$ | the van der Waerden number $W(2, k)$ | @sec:lll-ramsey |
| $N^+(v)$ | the set of the out-neighbors of $v$ | @sec:lll-colorings |
| $C(t)$ | the event resampled at step $t$ | @sec:lll-moser-tardos |
| $\tau(t)$ | the witness tree of step $t$ | @sec:lll-moser-tardos |
