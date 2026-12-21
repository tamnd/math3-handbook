---
title: Exercises
---

::: exercise exr:lll-symmetric-numbers {level=1}
A 10-uniform hypergraph has each edge meeting at most 100 other edges. Check @eq:lll-property-b. What is the largest $d$ that @thm:lll-property-b allows for $k = 10$, and for $k = 11$?
:::

::: exercise exr:lll-3sat-dependencies {level=1}
For which $d$ does @thm:lll-ksat apply to a formula of 3-SAT? Show directly that a formula of 3-SAT in which each clause shares a variable with at most one other clause is satisfiable.
:::

::: exercise exr:lll-union-fails {level=1}
Let $k \ge 5$, and let $H$ be a $k$-uniform hypergraph with $m \ge 2^{k - 1}$ edges in which each edge meets at most $2^{k - 3}$ others. Show that the union bound of @thm:fmm-property-b-lower proves nothing for $H$, but @thm:lll-property-b gives property B. Show that for $d = 2^{k - 2}$ the condition @eq:lll-property-b fails for every $k$.
:::

::: exercise exr:lll-ramsey-numbers {level=1}
Find the largest $n$ that satisfies @eq:lll-ramsey for $k = 10$ and for $k = 20$. Compare with the values of @ex:lll-ramsey-twenty, and explain the difference.
:::

::: exercise exr:lll-even-cycle-regular {level=1}
In a directed graph each vertex has out-degree $\delta$ and in-degree $\delta$. Find the least $\delta$ for which @eq:lll-even-cycle holds with $\Delta = \delta$.
:::

::: exercise exr:lll-erdos-lovasz-condition {level=2}
Let $d \ge 1$. Let $A_1, \dots, A_n$ have a dependency graph of events with maximum degree at most $d$, and let $\mathbb{P}(A_i) \le p$ for each $i$, with $4 p d \le 1$. Prove that $\mathbb{P}\big( \bigcap_i A_i^c \big) > 0$ from @thm:lll-general with $x_i = 2p$.
:::

::: exercise exr:lll-property-b-degree {level=2}
Let $H$ be a $k$-uniform hypergraph in which each vertex lies in at most $\Delta \ge 1$ edges. Show that $H$ has property B when $e \, (k (\Delta - 1) + 1) \le 2^{k - 1}$. For $k = 10$, find the largest such $\Delta$.
:::

::: exercise exr:lll-ksat-variable-degree {level=2}
Let $k \ge 2$. Show that a formula of $k$-SAT in which each variable appears in at most $2^k/(ek)$ clauses is satisfiable.
:::

::: exercise exr:lll-vdw-colors {level=2}
Let $W(r, k)$ be the least $n$ such that each coloring of $[n]$ with $r$ colors has a monochromatic $k$-term arithmetic progression (@thm:van-der-waerden). Adapt the proof of @prop:lll-van-der-waerden to show that $W(r, k) > \lfloor r^{k - 1} (k - 1)/(e k^2) \rfloor$ for $r \ge 2$ and $k \ge 2$.
:::

::: exercise exr:lll-sharpness {level=2}
Let $d \ge 1$. Find $d + 1$ events of probability $1/(d + 1)$ each, with a dependency graph of events of maximum degree $d$, such that one of them always happens. Conclude that in @eq:lll-symmetric the factor $e$ cannot be replaced by 1.
:::

::: exercise exr:lll-resample-compute {level=2 compute=true}
Run @alg:lll-hypergraph-coloring 100 times on random 8-uniform hypergraphs with $m = 100, 200, 400, 800, 1600$ edges on $2m$ vertices, in which each vertex lies in at most 6 edges. Find the maximum degree $d$ of the dependency graph of events, check @eq:lll-property-b, and compare the mean number of resamplings with $m/d$ and with $m \cdot 2^{-7}$.
:::

::: exercise exr:lll-lean-exp {level=2 lean=true}
In Lean with Mathlib, prove $1 - x \le e^{-x}$ for real $x$, and deduce $(1 + 1/d)^d \le e$ for each natural number $d \ge 1$. This is the inequality behind the proof of @cor:lll-symmetric.
:::

::: exercise exr:lll-conditional {level=3}
Let $A_1, \dots, A_n$ and $x_1, \dots, x_n$ satisfy the hypotheses of @thm:lll-general. Let $B$ be an event and $T \subseteq [n]$ such that $B$ is mutually independent of $\{A_j : j \notin T\}$. Prove that
$$ \mathbb{P}\Big( B \;\Big|\; \bigcap_{i=1}^{n} A_i^c \Big) \le \mathbb{P}(B) \prod_{j \in T} (1 - x_j)^{-1} . $$
:::

::: exercise exr:lll-list-coloring-resampling {level=3}
Under the hypotheses of @thm:lll-list-coloring on a graph with $n$ vertices, show that the resampling algorithm finds an $L$-coloring after at most $n/2$ resamplings on average.
:::

::: exercise exr:lll-even-cycle-mod-k {level=3}
Let $k \ge 2$, and let $D$ be a finite directed graph with minimum out-degree $\delta \ge 1$ and maximum in-degree $\Delta$. Prove that if $e \, (\Delta \delta + 1) (1 - 1/k)^{\delta} \le 1$, then $D$ has a directed cycle whose length is a multiple of $k$.
:::

::: exercise exr:lll-witness-path {level=3}
Take one event $A$ with $\mathbb{P}(A) = p < 1$. Describe the witness trees, find the law of the number of resamplings, and show that the bound of @thm:lll-moser-tardos with $x = p$ is exact. What changes for two events on disjoint sets of variables?
:::

::: exercise exr:lll-erdos-lovasz-paper {level=4 source=erdoslovasz1975}
Read the paper of Erdős and Lovász. Find the form of the local lemma there, and the condition on the hypergraph that it gives for property B. Compare it with @thm:lll-property-b.
:::

::: exercise exr:lll-moser-tardos-paper {level=4 source=mosertardos2010}
Read the paper of Moser and Tardos. Explain why the rule for the choice of the event does not change the bound, and how the paper bounds the number of rounds of the parallel form of the algorithm.
:::
