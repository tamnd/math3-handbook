---
title: Parallel rounds and Shearer's bound
---

The proof of @sec:alll-entropy loses a constant factor in the condition. This section states, without proofs, two ways in which the resampling algorithm does better. It can work in parallel rounds, and it works up to the best possible condition for each dependency graph.

## Parallel rounds

::: remark rem:alll-parallel (The parallel algorithm)
Moser and Tardos also give a parallel form of @alg:lll-resample [@mosertardos2010]. In each round, take a maximal set of events that occur and that are pairwise not neighbours, and draw new values for all their variables at once. Their Theorem 1.3 assumes a slack $\varepsilon > 0$: there are $x_i \in (0, 1)$ with $\mathbb{P}(A_i) \le (1 - \varepsilon)\, x_i \prod_{j \in \Gamma(i)} (1 - x_j)$ for all $i$. Then the mean number of rounds is $O\big(\frac{1}{\varepsilon} \ln \sum_{i} \frac{x_i}{1 - x_i}\big)$.
:::

For the ring of @ex:alll-ring with $x_i = 1/3$, the slack is $1 - (1/8)/(4/27) = 5/32$. A round that resamples a maximal set of false clauses at once is close to the algorithm of @sec:alll-prs, which resamples all of them.

## Shearer's numbers

Let $G$ be a graph on the vertex set $[n]$, and let $p_1, \dots, p_n$ be numbers in $[0, 1]$. Let $\mathcal{I}$ be the set of the [[independent-set|independent sets]] of $G$, the empty set included. For $I \subseteq [n]$ put

$$
q_I = \sum_{J \in \mathcal{I},\ J \supseteq I} (-1)^{|J| - |I|} \prod_{j \in J} p_j,
$$

so that $q_I = 0$ when $I$ is not independent. We write $q_i$ for $q_{\{i\}}$. The number $q_\emptyset$ is the independence polynomial of $G$, with the value $-p_j$ put in for the variable of each vertex $j$.

::: theorem thm:alll-shearer (Shearer's lemma) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Let $A_1, \dots, A_n$ be events with the dependency graph $G$ and with $\mathbb{P}(A_i) = p_i$. If $q_I \ge 0$ for all $I \subseteq [n]$, then

$$
\mathbb{P}\Big(\bigcap_{i=1}^{n} A_i^c\Big) \ge q_\emptyset.
$$ {#eq:alll-shearer}
:::

This is Theorem 2 of [@guojerrumliu2019], from [@shearer1985]; we do not prove it. Guo, Jerrum and Liu call Shearer's condition the optimal condition for the local lemma for a fixed dependency graph [@guojerrumliu2019]. The symmetric threshold $(d-1)^{d-1}/d^d$ of @rem:lll-shearer is a single bound that works for all graphs of degree at most $d$.

::: example ex:alll-triangle (The triangle)
Let $G$ be the triangle $K_3$. Its independent sets are $\emptyset$ and the three single vertices. So $q_i = p_i$ and $q_\emptyset = 1 - p_1 - p_2 - p_3$. Shearer's condition is $p_1 + p_2 + p_3 \le 1$, and with equal values it is $p \le 1/3$.

Compare this with the earlier bounds for degree $2$. The symmetric lemma (@cor:lll-symmetric) allows $p \le 1/(3e) \approx 0.1226$. The general lemma with equal weights allows $p \le 4/27 \approx 0.1481$. Shearer's bound for all graphs of degree $2$ in @rem:lll-shearer is $p < 1/4$. The triangle allows more. For three events that are pairwise neighbours, $q_\emptyset = 1 - p_1 - p_2 - p_3$, so Shearer's condition fails only when the sum of the probabilities is more than $1$, as for the union bound.
:::

::: example ex:alll-path (The path with three vertices)
Let $G$ be the path with the vertices $1, 2, 3$ and the edges $12$ and $23$. Its independent sets are $\emptyset$, $\{1\}$, $\{2\}$, $\{3\}$ and $\{1, 3\}$. So

$$
\begin{gathered} q_\emptyset = 1 - p_1 - p_2 - p_3 + p_1 p_3 = (1 - p_1)(1 - p_3) - p_2, \\ q_1 = p_1 (1 - p_3), \quad q_2 = p_2, \quad q_3 = p_3 (1 - p_1), \quad q_{13} = p_1 p_3. \end{gathered}
$$

With equal values $q_\emptyset = 1 - 3p + p^2$, which is positive for $p < (3 - \sqrt{5})/2 \approx 0.3820$. At $p = 1/10$ the triangle has $q_\emptyset = 7/10$, the path $71/100$, and the cycle $C_4$ has $1 - 4p + 2p^2 = 62/100$.
:::

@fig:alll-shearer shows $q_\emptyset$ for these three graphs with all $p_i = p$.

::: figure fig:alll-shearer {fig=d15-alll-shearer width=0.8}
The number $q_\emptyset$ with all $p_i = p$, for $0 \le p \le 0.45$. It is $1 - 3p$ for the triangle (solid), $1 - 3p + p^2$ for the path with three vertices (dashed) and $1 - 4p + 2p^2$ for the cycle $C_4$ (dash dot), with the labels $K_3$, $P_3$ and $C_4$. Their zeros, marked by dots, are $1/3$, $0.382$ and $0.293$. The dotted vertical lines are at $1/(3e)$ and $4/27$, the bounds of @cor:lll-symmetric and of @thm:lll-general with equal weights.
:::

## The time of the resampling algorithm

Kolipaka and Szegedy proved that the resampling algorithm works up to Shearer's condition [@kolipakaszegedy2011]. We state their result in the form of [@guojerrumliu2019].

::: theorem thm:alll-kolipaka-szegedy (Kolipaka and Szegedy) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
In the setting of @def:lll-resampling, let $G$ be the dependency graph of @lem:lll-variables and let $p_i = \mathbb{P}(A_i)$.

1. If $q_I \ge 0$ for all $I$ and $q_\emptyset > 0$, then the mean number of resamplings of @alg:lll-resample is at most $\sum_{i=1}^{n} q_i / q_\emptyset$.
2. Let $d \ge 2$, and let $p_c = (d-1)^{d-1}/d^d$. If $G$ has maximum degree $d$ and $p_i \le p < p_c$ for all $i$, then $\sum_{i=1}^{n} q_i / q_\emptyset \le n p/(p_c - p)$.
:::

Part 1 is Theorem 4 of [@guojerrumliu2019], and part 2 is their Theorem 14, which is Theorem 5 of [@kolipakaszegedy2011]. We do not prove them here. The bound of part 1 can be computed for small graphs.

The program `TestNumbersRing` computes Shearer's numbers of the cycle $C_8$ with all $p_i = 1/8$ exactly, with fractions. It finds $q_\emptyset = 577/2048$, and

$$
\sum_{i=1}^{8} \frac{q_i}{q_\emptyset} = \frac{956}{577} \approx 1.657.
$$

So for the ring the bound of part 1 is $1.657$, against $1.6541 \pm 0.0104$ in the simulation of @sec:alll-opening and against $4$ from @thm:lll-moser-tardos. Part 2 with $d = 2$, $p_c = 1/4$ and $p = 1/8$ gives $8 \cdot (1/8)/(1/8) = 8$. For the triangle with $p = (1/5, 1/3, 1/4)$, part 1 gives $q_\emptyset = 13/60$ and the bound $(47/60)/(13/60) = 47/13$.

The number $q_\emptyset = 577/2048$ is also the exact probability that the ring formula is true, from @ex:alll-ring. This is no accident. @sec:alll-prs shows that $q_\emptyset$ is the probability that no event happens when neighbours can never happen together.

::: check chk:alll-beyond

1. Compute $q_\emptyset$ for the graph with two vertices and one edge, and for the graph with two vertices and no edge.
:::
