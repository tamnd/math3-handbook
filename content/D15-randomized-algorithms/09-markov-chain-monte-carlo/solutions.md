---
title: Solutions
---

## Check yourself

::: answer chk:mcmc-opening

1. The steps of $abcbc$ are $+1, +1, -1, +1, +1$, so the winding number is $1$. The steps of $acbcb$ are $-1, -1, +1, -1, -1$, with the winding number $-1$. So the rule cannot move from one to the other.
:::

::: answer chk:mcmc-rules

1. With $M = 2$ each neighbour is proposed with the chance $\frac12$, and the ratio of the weights is $1$. So the chain is the simple random walk on the cycle.
2. The chain picks the vertex $2$ with the chance $\frac13$. It is not blocked in $\emptyset$, so it becomes occupied with the chance $\frac{\lambda}{1 + \lambda}$. The answer is $\frac{\lambda}{3(1 + \lambda)}$.
:::

::: answer chk:mcmc-path-coupling

1. The bound $\mathbb{E} \rho(W_0, W_r) \le r(1 - \alpha)$ has the length $r$ of the path. It is $(1 - \alpha) \rho(x, y)$ only if $r = \rho(x, y)$.
2. On the event $X_t \ne Y_t$ we have $\rho(X_t, Y_t) \ge 1$, and $\rho \ge 0$ everywhere.
:::

::: answer chk:mcmc-colourings

1. Then $A_w(y) \subseteq A_w(x)$, and with $|A_w(x)| \le |A_w(y)|$ the two sets are equal. Always $U \ne x(v)$, so both copies take $U$.
2. Here $n = 100$, $\Delta = 2$ and $(q - \Delta)/(q - 2\Delta) = 2$, so the bound is $\lceil 200 \ln 400 \rceil = \lceil 1198.29 \rceil = 1199$.
:::

::: answer chk:mcmc-hardcore

1. The vertex $v$ is occupied in $J$ and is a neighbour of $w$, so $w$ is blocked in $J$.
2. A cycle has $\Delta = 2$, so the condition is $\lambda < 1$.
:::

::: answer chk:mcmc-bottleneck

1. We have $2((1 + \lambda)^n - 1) = Z - 1 < Z$.
2. With $n = 2$ and $\lambda = 1$, $\Phi(A) = 1/(2 \cdot 2 \cdot 3) = \frac{1}{12}$.
:::

::: answer chk:mcmc-cftp

1. The theorem is about the state at the time $0$. The state where the copies first meet is chosen by the meeting, as in the forward method of @exr:mcmc-forward, and it can be biased. Here it is the state with all spins $-1$.
2. The proof writes $F^{0}_{-t} = F^{0}_{-M} \circ F^{-M}_{-t}$, so all rounds must use the same inputs. With new inputs the stop of a round depends on the failure of the earlier rounds, and the output can be biased.
:::

::: answer chk:mcmc-known

1. $\lambda_c(4) = \frac{27}{16}$ is larger than $\frac13$ by the factor $\frac{81}{16} = 5.0625$.
:::

::: answer chk:mcmc-large

1. The ratio is $g(1)/g(0) = e^{-1/2}$, so the move is accepted with the chance $e^{-1/2} \approx 0.6065$.
:::

## Exercises

::: solution exr:mcmc-c5-count
The path $1, 2, 3, 4$ has $3 \cdot 2^3 = 24$ proper colourings. In $3 \cdot 2 \cdot 1 = 6$ of them the vertices $1$ and $4$ have the same colour, since then the vertex $3$ must avoid two different colours. The vertex $5$ has $2$ choices in these $6$ cases and $1$ in the other $18$. So there are $12 + 18 = 30$.
:::

::: solution exr:mcmc-metropolis-uniform
All ratios are $1$, so $P(x, y) = 1/\Delta$ for each neighbour $y$ and $P(x, x) = 1 - \deg(x)/\Delta$. The simple random walk has $P(x, y) = 1/\deg(x)$ and the stationary law $\deg(x)/(2|E|)$. The two chains agree when $G$ is regular.
:::

::: solution exr:mcmc-hardcore-p3
In the order $\emptyset, \{1\}, \{2\}, \{3\}, \{1, 3\}$ the matrix is $\frac16$ times the rows $(3, 1, 1, 1, 0)$, $(1, 4, 0, 0, 1)$, $(1, 0, 5, 0, 0)$, $(1, 0, 0, 4, 1)$ and $(0, 1, 0, 1, 4)$. It is symmetric, so the uniform law satisfies detailed balance. The program finds $t_{\mathrm{mix}}(\frac14) = 8$.
:::

::: solution exr:mcmc-two-states
Detailed balance gives $\pi(0) \cdot 1 = \pi(1) \cdot \frac12$, so $\pi = (\frac13, \frac23)$.
:::

::: solution exr:mcmc-threshold-values
$\lambda_c(3) = 2^2/1^3 = 4$ and $\lambda_c(4) = 3^3/2^4 = \frac{27}{16}$. The factor is $\frac{27}{16} \cdot 3 = \frac{81}{16}$.
:::

::: solution exr:mcmc-lean
Compare the two vectors entry by entry. Each entry is a sum of two products, and with $p + q \ne 0$ it is a field identity. The code is written for Lean 4.36.0 and Mathlib at the commit of [@mathlib2026].

```lean
import Mathlib

theorem two_state_stationary (p q : ℝ) (h : p + q ≠ 0) :
    Matrix.vecMul ![q / (p + q), p / (p + q)] !![1 - p, p; q, 1 - q] =
      ![q / (p + q), p / (p + q)] := by
  ext j
  fin_cases j <;> simp [Matrix.vecMul, dotProduct, Fin.sum_univ_two] <;> field_simp <;> ring
```
:::

::: solution exr:mcmc-cycle-count
Let $a_n$ and $b_n$ count the proper colourings of the path $1, \dots, n$ whose ends differ or agree. Then $a_n + b_n = q(q - 1)^{n-1}$ and $b_n = a_{n-1}$, since the vertex $n$ then has the colour of $1$, which differs from that of $n - 1$. The claim $a_n = (q - 1)^n + (-1)^n (q - 1)$ holds for $n = 2$, and
$$
a_n = q (q - 1)^{n-1} - (q - 1)^{n-1} - (-1)^{n-1} (q - 1) = (q - 1)^n
    + (-1)^n (q - 1).
$$
The proper colourings of $C_n$ are those of the path with different ends.
:::

::: solution exr:mcmc-few-colours

1. Each vertex sees the other $\Delta$ colours, so $A_v(x) = \{x(v)\}$.
2. Let the path be $v_1, \dots, v_n$, and assume the claim for $n - 1$ vertices. Follow the moves from $x$ to $y$ on $v_1, \dots, v_{n-1}$. Before a move gives $v_{n-1}$ a colour $c$ that $v_n$ has, give $v_n$ the third colour, other than $c$ and the present colour of $v_{n-1}$. At the end give $v_n$ the colour $y(v_n)$, which differs from $y(v_{n-1})$.
:::

::: solution exr:mcmc-outside

1. They differ at the vertices $2$, $3$ and $4$. An edge of $H$ between two proper colourings is a move of the chain, and moves keep the winding number, which is $1$ for $ababc$ and $-1$ for $acbac$.
2. The proof glues couplings along a shortest path of $H$, and it compares $\mathbb{E} \rho$ with the Hamming distance. On $[q]^V$ these paths exist and have the Hamming length. Inside $\Omega$ they can be longer, as for $ab$ and $ba$ in @sec:mcmc-colourings, or missing.
:::

::: solution exr:mcmc-knn

1. The states are $\emptyset, \{1\}, \{2\}$, and $\pi$ is uniform. From $\{1\}$ the laws at the times $1, 2, 3$ are $(\frac14, \frac34, 0)$, $(\frac{5}{16}, \frac{10}{16}, \frac{1}{16})$ and $(\frac{21}{64}, \frac{35}{64}, \frac{8}{64})$, at the distances $\frac{5}{12}$, $\frac{7}{24} \approx 0.2917$ and $\frac{41}{192} \approx 0.2135$. The start $\emptyset$ is closer. So $t_{\mathrm{mix}}(\frac14) = 3$.
2. We need $2^n - 1 > 10^6$, so $n = 20$.
3. Put $u = (1 + \lambda)^n$, so the bound is $B = (1 + \lambda)(u - 1)/(2\lambda)$. Then $B \ge \frac12 u$ if and only if $(1 + \lambda)(u - 1) \ge \lambda u$, that is $u \ge 1 + \lambda$, and this holds for $n \ge 1$.
:::

::: solution exr:mcmc-forward

1. From $(0, 1)$ the next pair is $(1, u)$. If $u = 1$ they meet at $1$. Else the pair is $(1, 0)$, and the next one is $(u, 1)$. So the first meeting is always at $1$.
2. The map $F^{0}_{-1}$ is constant when $U_{-1} = 1$, and the chain is irreducible and aperiodic. @thm:mcmc-cftp gives the law $\pi$. With `rand.NewPCG(2026, 96)` in `TestNumbersTwoStates`, coupling from the past gave $0$ in a fraction $0.3329 \pm 0.0029$ of $10^5$ runs, and the forward method gave $1$ in all of them.
:::

::: solution exr:mcmc-compute

1. The program `TestNumbersCycleMixing` finds $d(20) \approx 0.2601$ and $d(21) \approx 0.2435$, so $t_{\mathrm{mix}}(\frac14) = 21$. Here $q = 2\Delta$, outside the theorem.
2. It finds $13$, against the bound $45$.
3. With `rand.NewPCG(2026, 95)` the program `TestNumbersComputeSimulation` gives $0.5337 \pm 0.0031$, $0.3535 \pm 0.0030$ and $0.2382 \pm 0.0026$. The exact values are $0.5350$, $0.3539$ and $0.2379$, and the limit is $\frac15$.
:::

::: solution exr:mcmc-bipartite-monotone
The sets $L$ and $R$ are independent, and $R \preceq J \preceq L$ for each $J$. Let $I \preceq J$ and pick $v$ and the coin. Only $v$ can change. Let $v \in L$. On heads, if $v$ is not blocked in $I$, then it is not blocked in $J$, since its neighbours lie in $R$ and $J \cap R \subseteq I \cap R$. So if $I$ gets $v$, then $J$ gets $v$. Let $v \in R$. In the same way, if $J$ gets $v$, then $I$ gets $v$. On tails both lose $v$. In each case the new sets keep the order.
:::

::: solution exr:mcmc-metropolis-colouring
The swap is a bijection of $[q]$, so each copy makes a step of the chain. If $w = v$, both copies accept or both reject, and they agree when $c \in A_v(x)$, with the chance at least $(q - \Delta)/q$. If $w$ is a neighbour of $v$ and $c \notin \{x(v), y(v)\}$, both decide in the same way. If $c = x(v)$, then $x$ rejects $x(v)$ and $y$ rejects $y(v)$. Only $c = y(v)$, with the chance $\frac1q$, can make them differ at $w$. Other $w$ give the same step. So
$$
\mathbb{E} \rho(X_1, Y_1) \le 1 - \frac{q - \Delta}{qn} + \frac{\Delta}{qn}
    = 1 - \frac{q - 2\Delta}{qn} .
$$
The chain makes the same moves as Glauber dynamics, so it is irreducible on the proper colourings, and its matrix is symmetric. @thm:mcmc-path-coupling with $D \le n$ gives the bound.
:::

::: solution exr:mcmc-cftp-time

1. By monotonicity $X_k \preceq Y_k$. If they differ, then $h(Y_k) \ge h(X_k) + 1$. As $0 \le h \le \ell$, the difference of the means of $h$ under $P^k(\hat 1, \cdot)$ and $P^k(\hat 0, \cdot)$ is at most $\ell$ times their distance.
2. By @prop:mcmc-monotone, $T^{*} > t$ means that $f_t \circ \dots \circ f_1$ is not constant. If the block $f_{k_1 + k_2} \circ \dots \circ f_{k_1 + 1}$ is constant, then so is the whole map. The two blocks are independent.
3. By @prop:mixt-submultiplicative, $\bar d(k) \le e^{-\lceil 1 + \ln \ell \rceil} \le 1/(e \ell)$, so part 1 gives $\mathbb{P}(T^{*} > k) \le 1/e$. By part 2, $\mathbb{P}(T^{*} > jk) \le e^{-j}$, and $\mathbb{E} T^{*} = \sum_{t \ge 0} \mathbb{P}(T^{*} > t) \le k \sum_{j \ge 0} e^{-j} = k/(1 - 1/e) < 2k$.
:::

::: solution exr:mcmc-ising-high

1. $p_v = e^{\beta s}/(e^{\beta s} + e^{-\beta s}) = \frac12 (1 + \tanh \beta s)$. One flip changes $s$ by $2$. The function $g(a) = \tanh(a + 2\beta) - \tanh a$ is positive, tends to $0$ at $\pm \infty$, and has $g' = 0$ only where $|a + 2\beta| = |a|$, at $a = -\beta$. So $g \le g(-\beta) = 2 \tanh \beta$, and $|p_w(\sigma) - p_w(\tau)| = \frac12 g(\beta s) \le \tanh \beta$ for the smaller sum $s$.
2. Let $\sigma$ and $\tau$ differ only at $u$. At $w = u$ the copies agree. At a neighbour $w$ of $u$ they differ with the chance $|p_w(\sigma) - p_w(\tau)| \le \tanh \beta$. Elsewhere they do the same. So $\mathbb{E} \rho \le 1 - (1 - \Delta \tanh \beta)/n$, and @thm:mcmc-path-coupling with $D = n$ gives the bound.
:::

::: solution exr:mcmc-star

1. To change the centre from $a$ to $b$, give each leaf the third colour, and then give $b$ to the centre. Then give the leaves their target colours.
2. By symmetry of the colours, $\pi(A) = \frac13$. The centre can leave the colour $1$ only if all leaves have the colour $2$ or all have $3$. In these $2$ states it is picked with the chance $\frac{1}{n+1}$ and moves with the chance $\frac12$. So $Q(A, A^c) = 2 \cdot \frac{1}{3 \cdot 2^n} \cdot \frac{1}{2(n+1)}$, and $\Phi(A) = 1/((n + 1) 2^n)$. @prop:mixt-bottleneck gives the bound. For $n = 2, 3, 4, 5$ the bounds are $3, 8, 20, 48$, and `TestNumbersStar` finds the exact values $13, 33, 81, 184$.
:::

::: solution exr:mcmc-trees

1. The uniform law is stationary for each step, and so for the clocks. Colour a tree from the root down: each child takes any of the $k - 1$ colours other than that of its parent, independently.
2. We prove the claim given the colour of $v$ at the start of the interval. A vertex can change its colour only after its children avoid a colour, and a leaf only after its clock rings. So $v$ keeps its colour up to the first time that its children avoid a colour. Up to that time the run agrees with the run in which $v$ is held at its colour at the start. In that run, by part 1, the colouring below $v$ at each time is uniform given the colour of $v$. So it is right to take a colour $c$ other than that of $v$ at the start. A leaf rings in a time $T_0$ with the chance $1 - e^{-T_0} < \frac{1}{10(k-1)}$. Take a piece $[t, t + T_{i-1})$. Let $E_j$ be the event that the child $u_j$ has the colour $c$ at the time $t$ and that the children of $u_j$ avoid no colour in the piece. For a leaf $u_j$, the second part means that its clock does not ring in the piece. On $E_j$ the child $u_j$ keeps the colour $c$ in the whole piece, so the children of $v$ avoid $c$ in the piece only if no $E_j$ holds. The child $u_j$ keeps its colour up to the first time that its children avoid a colour. So $E_j$ depends only on the colouring of the subtree of $u_j$ at the time $t$ and on the clocks in this subtree. Given the colour of $v$, part 1 makes these colourings independent, and the clocks are disjoint, so $E_1, \dots, E_b$ are independent. By part 1 the child $u_j$ has the colour $c$ with the chance $\frac{1}{k-1}$, and given this colour, by induction, its children avoid a colour in the piece with the chance at most $\frac{1}{10(k-1)}$. So $E_j$ has the chance at least $\frac{1}{k-1} - \frac{1}{10(k-1)}$, and no $E_j$ holds with the chance at most $(1 - \frac{9}{10(k-1)})^b$. Over the $k - 1$ colours, one piece is bad with the chance at most $(k - 1)(1 - \frac{9}{10(k-1)})^b$. There are at most $2 T_i/T_{i-1} = 2\gamma$ pieces, so the mean number of bad pieces is at most $\frac{1}{10(k-1)}$. Markov's inequality ends the step.
3. Average over the uniform start: some start $\eta_0$ keeps the colour of the root up to $T_h$ with the chance at least $1 - \frac{1}{10(k-1)}$. Under $\pi$ the root has this colour with the chance $\frac1k$. So $d(T_h) \ge 1 - \frac{1}{20} - \frac13 > \frac13$. As $n < b^{h+1}$ and $-\ln(1 - x) \ge x$, $T_h \ge n^{\ln \gamma/\ln b}/(10 (k-1) \gamma)$, with $\ln \gamma \ge \frac{9b}{10(k-1)} - \ln(20 (k-1)^2)$. If $\gamma \le 1$, then $T_h \le T_0$, and the root changes its colour before $T_h$ only if its clock rings, with the chance less than $\frac{1}{10(k-1)}$.
:::
