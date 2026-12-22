---
title: Exercises
---

::: exercise exr:drnd-cycle-hand {level=1}
Run @alg:drnd-max-cut on the cycle $C_5$, with the vertices in their order along the cycle. Give the sides, the conditional mean after each step and the size of the cut. Is the cut a largest one?
:::

::: exercise exr:drnd-sat-hand {level=1}
Run @alg:drnd-max-sat on the four clauses $x_1 \lor x_2$, $\neg x_1 \lor x_2$, $x_1 \lor \neg x_2$ and $\neg x_1 \lor \neg x_2$. Show that no assignment satisfies all four, so that the bound $(1 - 2^{-k}) m$ cannot be improved for $k = 2$.
:::

::: exercise exr:drnd-tic-tac-toe {level=1}
In the Maker-Breaker game on the 3 by 3 board with the 8 lines as winning sets, compute $\Phi_0$ and the potential after Maker claims the center. Why does @thm:drnd-erdos-selfridge not apply? Show that Maker wins.
:::

::: exercise exr:drnd-ramsey-small {level=1}
Compute the bound of @prop:drnd-ramsey-coloring for $k = 3$ and $n = 5$, and find a coloring of $K_5$ with no monochromatic triangle. What is the bound for $n = 6$?
:::

::: exercise exr:drnd-poly-size {level=1}
For $p = 7$ and $k = 3$, how many points has the space of @thm:drnd-polynomial-space? Compare with the bound of @thm:drnd-sample-lower for 7 variables.
:::

::: exercise exr:drnd-greedy-bad {level=2}
Let $t \ge 2$ be even, and let $G$ be $K_{t,t}$ with the parts $x_1, \dots, x_t$ and $y_1, \dots, y_t$, less the edges $x_i y_i$. Run @alg:drnd-max-cut with the order $x_1, y_1, x_2, y_2, \dots$. Show that it cuts $t^2/2$ of the $t(t-1)$ edges, while a cut with all edges exists.
:::

::: exercise exr:drnd-weighted-cut {level=2}
Let each edge $e$ of a graph have a weight $c_e \ge 0$, with the sum $C$. Change @alg:drnd-max-cut so that it finds a cut of weight at least $C/2$, and prove it.
:::

::: exercise exr:drnd-breaker-first {level=2}
Let Breaker move first. Prove that Breaker wins if $\sum_{A} 2^{-\lvert A \rvert} < 1$. Find a family with the sum 1 on which Maker wins.
:::

::: exercise exr:drnd-property-b {level=2}
Let $H$ be a $k$-uniform hypergraph with $k \ge 2$ and fewer than $2^{k-1}$ edges. Use the method of conditional expectations to find a 2-coloring of its vertices with no monochromatic edge (@def:fmm-property-b). What is the running time?
:::

::: exercise exr:drnd-small-sets {level=2}
Let $S_1, \dots, S_m \subseteq [n]$ each have at most $s \ge 1$ points. Change the proof of @thm:drnd-set-balancing to find a coloring with $\lvert \chi(S_i) \rvert < \sqrt{2 s \ln(2m)}$ for every $i$.
:::

::: exercise exr:drnd-lean-step {level=2 lean=true}
In Lean 4 with Mathlib, prove that $a \le (x + y)/2$ implies $a \le x$ or $a \le y$ for real numbers. Then prove the step for a nonempty finite set of choices with `Finset.exists_le_of_le_expect`: if $a$ is at most the average of $f$ on $s$, then $a \le f(i)$ for some $i \in s$.
:::

::: exercise exr:drnd-compute-cut {level=2 compute=true}
With the programs in `examples/D4/derandom`, draw 50 random graphs on 20 vertices with edge probability $1/2$. Compare the cuts of `MaxCut` and `EnumerationCut`, the best of 20 random cuts, and a largest cut. How far from the largest cut is each method?
:::

::: exercise exr:drnd-three-wise {level=3}
Let $b \ge 2$, and let $B_1, \dots, B_{b+1}$ be independent uniform bits. Prove that the $2^b$ bits $Y_S$ of @eq:drnd-parity, for the sets $S \subseteq [b+1]$ with $1 \in S$, are 3-wise independent. Compare the size of their space with the bound of @thm:drnd-sample-lower.
:::

::: exercise exr:drnd-biased {level=3}
In a biased game Maker claims one point and then Breaker claims $q \ge 1$ points, in turn. Prove that Breaker wins if $\sum_A (1 + q)^{-\lvert A \rvert} < 1/(1 + q)$. Use the potential with the terms $(1 + q)^{-f(A)}$.
:::

::: exercise exr:drnd-kwise-sat {level=3}
Let $\varphi$ be a formula of 3-SAT with $n$ variables and $m$ clauses. Show that if the values of the variables are 3-wise independent uniform bits, the mean number of satisfied clauses is $7m/8$. With @exr:drnd-three-wise, find an assignment that satisfies at least $7m/8$ clauses by a search of $O(n)$ points.
:::

::: exercise exr:drnd-full-independence {level=3}
Let $X_1, \dots, X_n$ be independent random variables on a finite space, and let $X_j$ take $s_j \ge 2$ values with positive probability. Prove that the space has at least $s_1 s_2 \cdots s_n$ points of positive probability. Compare with @thm:drnd-sample-lower for $k = n$.
:::

::: exercise exr:drnd-lattice {level=4 source=raghavan1988}
Let $A$ be an $m \times n$ matrix with entries in $[0, 1]$, and let $p \in [0, 1]^n$. Find $q \in \{0, 1\}^n$ with $\lvert \sum_j a_{ij} (q_j - p_j) \rvert < \sqrt{n \ln(4m)/2}$ for every $i$, by a pessimistic estimator. Use Hoeffding's lemma, $\mathbb{E} e^{\lambda Z} \le e^{\lambda^2 (b - a)^2/8}$ for $Z$ with mean 0 and values in $[a, b]$ (@lem:lln-hoeffding-lemma).
:::

::: exercise exr:drnd-cube-lines {level=4 source=erdosselfridge1973}
Let $k \ge 2$ and $d \ge 1$. In the game of $k$ in a row on the board $[k]^d$, the winning sets are the lines of $k$ points. Show that there are $((k+2)^d - k^d)/2$ lines. Deduce that Breaker wins if $(k+2)^d - k^d < 2^k$, and find the least $k$ that this gives for $d = 2$ and for $d = 3$.
:::
