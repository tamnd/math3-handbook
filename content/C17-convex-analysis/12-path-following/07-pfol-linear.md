---
title: Linear programs in polynomial time
---

A path-following method only approaches the solution. For a linear program with rational data, a point that is close enough can be rounded to an exact optimal vertex. The bit size of @def:lpcx-bit-size tells how close is close enough, as it did for the ellipsoid method in @sec:lpcx-ellipsoid.

::: theorem thm:pfol-rounding (Exact solutions by path-following) {lean="none: self-concordant barriers are not in Mathlib"}
Let $A \in \mathbb{Q}^{m \times n}$, $b \in \mathbb{Q}^m$ and $c \in \mathbb{Q}^n$ have bit size $L$. Suppose that $P = \{ x : A x \le b \}$ is bounded, and that we know a point $y_0$ and a radius $r \in (0, 1]$ with $B(y_0, r) \subseteq P$. Then the method of @thm:pfol-milestone with the logarithmic barrier and $\varepsilon = 2^{-3L}$, followed by at most $n$ steps of purification, finds an optimal vertex of $\min \{ c^{\mathsf{T}} x : x \in P \}$. It uses $O \big( \sqrt{m} \, (L + \log(1/r)) \big)$ Newton steps.
:::

::: proof
Let $L_0 < L$ be the number of @lem:lpcx-vertex-bits for the system $A x \le b$, and let $c^*$ be the minimum. Since $P$ is bounded and not empty, $c^*$ is the value at a vertex. If $c = 0$, every vertex is optimal, and the purification in (2) gives one from $y_0$ without Newton steps. So let $c \ne 0$, as @thm:pfol-milestone asks.

(1) Distinct values at vertices differ by more than $2^{-2L}$. By @lem:lpcx-vertex-bits each vertex is $v = \alpha / \beta$ with integers and $\lvert \beta \rvert < 2^{L_0}$. Write $c_j = p_j / q_j$ in lowest terms and $q = \prod_j q_j < 2^{\operatorname{size}(c)}$. Then $q \beta \, c^{\mathsf{T}} v$ is an integer. So two distinct values $c^{\mathsf{T}} v \ne c^{\mathsf{T}} v'$ differ by at least $1 / (q \lvert \beta \beta' \rvert) > 2^{- \operatorname{size}(c) - 2 L_0} \ge 2^{-2L}$.

(2) Purification. Let $x \in P$. If the rows that are tight at $x$ have rank $n$, then $x$ is a vertex. Otherwise choose $d \ne 0$ with $a_i^{\mathsf{T}} d = 0$ for every tight row and $c^{\mathsf{T}} d \le 0$. Since $P$ is bounded, there is a largest $\tau$ with $x + \tau d \in P$. At $x + \tau d$ a new row $a_j$ is tight, with $a_j^{\mathsf{T}} d > 0$, so $a_j$ is not in the span of the old tight rows. The rank grows by at least one, and $c^{\mathsf{T}} x$ does not grow. After at most $n$ such steps we reach a vertex $v$ with $c^{\mathsf{T}} v \le c^{\mathsf{T}} x$.

(3) The accuracy. Each vertex has $\lvert v_j \rvert < 2^{L_0}$, and $\sum_j \lvert c_j \rvert < 2^{\operatorname{size}(c)}$. So $\lvert c^{\mathsf{T}} v \rvert < 2^{\operatorname{size}(c) + L_0}$, and the width $V$ of @sec:pfol-milestone satisfies $V < 2^{\operatorname{size}(c) + L_0 + 1} \le 2^L$. The method stops at $x$ with $c^{\mathsf{T}} x - c^* \le \varepsilon V < 2^{-2L}$. Purification gives a vertex $v$ with $c^{\mathsf{T}} v - c^* < 2^{-2L}$, and by (1), $c^{\mathsf{T}} v = c^*$.

(4) The count. If $\pi = 0$ there is nothing to bound. Otherwise the analytic centre $x_F$ and the boundary point $p = x_F + (y_0 - x_F)/\pi$ lie in $P \subseteq B(0, R)$ with $R = \sqrt{n} \, 2^{L_0}$, since $P$ is the hull of its vertices. Then $y_0 - p = (1 - \pi)(x_F - p)$. The ball $B(y_0, r)$ lies in $P$ and $p$ is a boundary point, so $r \le \lvert y_0 - p \rvert \le 2 R (1 - \pi)$. Put $\nu = m$, $1/(1 - \pi) \le 2R/r$ and $1/\varepsilon = 2^{3L}$ in @eq:pfol-milestone. Since $\log m$ and $\log n$ are at most $L$, the count is $O(\sqrt{m} (L + \log(1/r)))$.
:::

The theorem counts Newton steps in exact real arithmetic. A bound on bit operations needs rounded numbers, as @thm:lpcx-rounded provides for the ellipsoid method, and we do not carry this out here. The assumption of a known ball is not essential either: the self-dual embedding of @sec:pfol-primal-dual needs no interior point and keeps an iteration count of order $\sqrt{n} L$ [@yetoddmizuno1994]. Renegar gave the first path-following method for linear programs with a polynomial bound [@renegar1988], and Gonzaga gave another soon after [@gonzaga1989]. @tbl:pfol-ellipsoid compares the two methods of this volume.

| | ellipsoid method (@thm:lpcx-khachiyan) | path-following (@thm:pfol-rounding) |
|---|---|---|
| steps | $6 n (n + 1) L$ | $O(\sqrt{m} \, (L + \log(1/r)))$ |
| work per step | $O(m n + n^2)$ | $O(m n^2 + n^3)$ |
| what it needs | a separating row | the barrier and its first two derivatives |
| extends to | any convex set with a separation procedure | any convex set with a computable barrier |

: The ellipsoid method and path-following for a linear program with $m$ rows, $n$ variables and bit size $L$. The ellipsoid count is for one test of feasibility, and the work per step counts arithmetic operations. {#tbl:pfol-ellipsoid}

The two counts differ most in their dependence on the dimension. The ellipsoid method needs $O(n^2 L)$ steps for every number of rows. Path-following needs $O(\sqrt{m} \, L)$ Newton steps, and each Newton step is a linear system of the size of the program.

::: check chk:pfol-linear
(a) For the program of the volume, list the values $3 x_1 + 2 x_2$ at the four vertices. Which bound on the gap guarantees that purification gives the optimum? (b) In part (2) of the proof, why does a largest $\tau$ exist? (c) For $m = 10^4$ rows and $L = 10^6$, compare $\sqrt{m} L$ with $n^2 L$ for $n = 10^3$.
:::
