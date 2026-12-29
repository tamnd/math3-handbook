---
title: All convex bodies
---

## The limit

Two theorems of Chapters 2 and 3 move the inequality from a class of polytopes to all convex bodies. A limit keeps a weak inequality, so the step is short. A limit does not keep the information on equality, and @sec:alfe-equality shows that the equality cases change.

::: theorem thm:alfe-main (Alexandrov-Fenchel inequality) {lean="none: Mathlib has no mixed volumes"}
Let $n \ge 2$, and let $K, L, C_3, \dots, C_n$ be convex bodies in $\mathbb{R}^n$. Then
$$ V(K, L, C_3, \dots, C_n)^2 \ge V(K, K, C_3, \dots, C_n) \, V(L, L, C_3, \dots, C_n) . $$
:::

::: proof
Write $K_1 = K$, $K_2 = L$, and $K_i = C_i$ for $i \ge 3$. Let $k \ge 1$. By @thm:cbod-polytopes, part 1, there are polytopes $P_i \subseteq K_i$ with $d_H(P_i, K_i) \le 1/(2k)$. By @thm:pltp-common-perturbation there is a simple polytope $Q_k$ with interior points such that the polytopes $P_i + \varepsilon Q_k$ are simple and strongly isomorphic to $Q_k$ for each $\varepsilon > 0$. Choose $\varepsilon_k > 0$ with $\varepsilon_k \max_{|u| = 1} |h_{Q_k}(u)| \le 1/(2k)$, and let $K_i^{(k)} = P_i + \varepsilon_k Q_k$. Then $d_H(K_i^{(k)}, K_i) \le 1/k$, and all $K_i^{(k)}$ lie in the class of $Q_k$. By @thm:alfe-polytopes,
$$ V(K_1^{(k)}, K_2^{(k)}, K_3^{(k)}, \dots)^2 \ge V(K_1^{(k)}, K_1^{(k)}, K_3^{(k)}, \dots) \, V(K_2^{(k)}, K_2^{(k)}, K_3^{(k)}, \dots) . $$
Let $k \to \infty$. By @thm:mixv-rules, part 5, each mixed volume converges to the mixed volume of the limits, and the inequality stays.
:::

For $n = 2$ the theorem is @eq:alfe-plane, which is @thm:mixv-first for $n = 2$.

## Log-concave sequences

The inequality has a form that we can use in combinatorics. Before we state it, we look at a box. Let $K$ be the box with sides $1$, $2$ and $3$ in $\mathbb{R}^3$, and let $W_j = W_j(K) = V(K[3 - j], B[j])$ be its quermassintegrals (@def:mixv-quermassintegral). For a box with sides $a$, $b$ and $c$, the volume of $K + tB$ is
$$ abc + 2(ab + bc + ca) \, t + \pi(a + b + c) \, t^2 + \tfrac{4\pi}{3} t^3 , $$
and @eq:mixv-steiner gives $W_0 = 6$, $W_1 = 22/3$, $W_2 = 2\pi$ and $W_3 = 4\pi/3$. Then
$$ W_1^2 = \tfrac{484}{9} \approx 53.8 \ge W_0 W_2 \approx 37.7 , \qquad W_2^2 \approx 39.5 \ge W_1 W_3 \approx 30.7 . $$
So each inner term is at least the geometric mean of its two neighbours. @fig:alfe-sequence shows the four numbers and their logarithms. The points of the logarithms lie on a concave polyline.

::: figure fig:alfe-sequence {fig=g26-alfe-sequence width=0.9}
The quermassintegrals of the box with sides $1$, $2$ and $3$. (a) The numbers $W_0, \dots, W_3$. (b) The numbers $\log W_j$, joined by a polyline. The polyline is concave, so the sequence is log-concave.
:::

::: definition def:alfe-log-concave (Log-concave sequence) {lean="none: the sequence form is not the Mathlib notion of a log-concave function"}
A finite sequence $a_0, a_1, \dots, a_N$ of numbers $a_j \ge 0$ is a **log-concave sequence** if $a_j^2 \ge a_{j-1} a_{j+1}$ for $0 < j < N$. It has no internal zeros if $a_i > 0$ and $a_k > 0$ with $i < k$ imply $a_j > 0$ for all $j$ between $i$ and $k$.
:::

The binomial coefficients $a_j = \binom{N}{j}$ form a log-concave sequence, since
$$ \frac{a_j^2}{a_{j-1} a_{j+1}} = \frac{(j + 1)(N - j + 1)}{j (N - j)} > 1 . $$
The sequence $1, 0, 0, 1$ is log-concave, but it has internal zeros.

::: proposition prop:alfe-long (Log-concavity over long steps) {lean="none: Mathlib has no log-concave sequences"}
Let $a_0, \dots, a_N$ be a log-concave sequence without internal zeros. Then for $0 \le i < j < k \le N$,
$$ a_j^{k - i} \ge a_i^{k - j} \, a_k^{j - i} . $$ {#eq:alfe-long}
:::

::: proof
If $a_i = 0$ or $a_k = 0$, the right side is $0$. Otherwise all $a_l$ with $i \le l \le k$ are positive. Let $b_l = \log a_l$ and $d_l = b_l - b_{l-1}$ for $i < l \le k$. The condition $a_l^2 \ge a_{l-1} a_{l+1}$ says $d_l \ge d_{l+1}$, so the sequence $d$ decreases. Each $d_l$ with $l \le j$ is at least each $d_l$ with $l > j$. So the mean of $d_{i+1}, \dots, d_j$ is at least the mean of $d_{j+1}, \dots, d_k$:
$$ \frac{b_j - b_i}{j - i} \ge \frac{b_k - b_j}{k - j} . $$
Multiply by $(j - i)(k - j)$ to get $(k - i) b_j \ge (k - j) b_i + (j - i) b_k$, and apply $\exp$.
:::

The sequence $1, 0, 0, 1$ shows that we need the condition on zeros: with $i = 0$, $j = 1$ and $k = 3$, @eq:alfe-long would say $0 \ge 1$.

::: corollary cor:alfe-log-concave (Mixed volumes form log-concave sequences) {lean="none: Mathlib has no mixed volumes"}
Let $1 \le m \le n$, let $K, L, C_{m+1}, \dots, C_n$ be convex bodies in $\mathbb{R}^n$, and let
$$ a_j = V(K[m - j], L[j], C_{m+1}, \dots, C_n) , \qquad j = 0, 1, \dots, m . $$
Then $a_0, \dots, a_m$ is a log-concave sequence without internal zeros, and @eq:alfe-long holds for it.
:::

::: proof
Let $0 < j < m$. Apply @thm:alfe-main to the bodies $K$ and $L$, with $K[m - j - 1], L[j - 1], C_{m+1}, \dots, C_n$ in the other $n - 2$ places. The left side is $a_j^2$, and the right side is $a_{j-1} a_{j+1}$. For the zeros, let $\varepsilon > 0$, add $\varepsilon B$ to each body, and let $a_j(\varepsilon)$ be the new numbers. All bodies now have interior points, so $a_j(\varepsilon) > 0$ by @prop:mixv-positive. By the first part and @prop:alfe-long,
$$ a_j(\varepsilon)^{k - i} \ge a_i(\varepsilon)^{k - j} \, a_k(\varepsilon)^{j - i} . $$
Since $d_H(M + \varepsilon B, M) = \varepsilon$ for each body $M$, @thm:mixv-rules, part 5, lets $\varepsilon \to 0$, and @eq:alfe-long holds for the numbers $a_j$. If $a_i > 0$ and $a_k > 0$, it gives $a_j > 0$.
:::

::: corollary cor:alfe-quermass (Inequalities for quermassintegrals) {lean="none: Mathlib has no mixed volumes"}
Let $K$ be a convex body in $\mathbb{R}^n$, and let $0 \le i < j < k \le n$. Then $W_j(K)^{k - i} \ge W_i(K)^{k - j} \, W_k(K)^{j - i}$.
:::

::: proof
Apply @cor:alfe-log-concave with $m = n$ and $L = B$. Then $a_j = W_j(K)$.
:::

For $i = 0$, $j = 1$ and $k = n$ the corollary says $W_1^n \ge \operatorname{vol}(K)^{n-1} \kappa_n$, which is the isoperimetric inequality of @sec:mixv-steiner. That case already follows from @thm:mixv-first with $L = B$. The other cases are new. For a box with sides $a$, $b$ and $c$, let $e_1 = a + b + c$, $e_2 = ab + bc + ca$ and $e_3 = abc$. Then $W_1 = 2e_2/3$ and $W_2 = \pi e_1 / 3$, and $W_1^2 \ge W_0 W_2$ reads $4 e_2^2 \ge 3\pi e_1 e_3$. Newton's inequality $e_2^2 \ge 3 e_1 e_3$ is stronger, because $3\pi < 12$.

## The general Brunn-Minkowski inequality

::: theorem thm:alfe-general-brunn-minkowski (General Brunn-Minkowski inequality) {lean="none: Mathlib has no mixed volumes"}
Let $1 \le m \le n$, let $K_0, K_1, C_{m+1}, \dots, C_n$ be convex bodies in $\mathbb{R}^n$, and let $K_t = (1 - t) K_0 + t K_1$. Then the function $f(t) = V(K_t[m], C_{m+1}, \dots, C_n)$ has a concave $m$-th root $f^{1/m}$ on $[0, 1]$.
:::

::: proof
Write $C = (C_{m+1}, \dots, C_n)$. Let $\tilde V$ be the symmetric $m$-linear form on $\mathbb{R}^2$ with $\tilde V(e_{i_1}, \dots, e_{i_m}) = V(K_{i_1 - 1}, \dots, K_{i_m - 1}, C)$ for $i_l \in \{1, 2\}$. By @thm:mixv-rules, parts 1 and 2, $\tilde V(\alpha^1, \dots, \alpha^m) = V(\alpha^1_1 K_0 + \alpha^1_2 K_1, \dots, C)$ for vectors $\alpha^l$ with entries $\ge 0$. Let $\tau = (1 - t, t)$ and $\delta = (-1, 1)$. Then $f(t) = \tilde V(\tau[m])$, so $f$ is a polynomial. For $m = 1$ it has degree at most $1$, and it is concave. Let $m \ge 2$, and let $Q(\alpha, \beta) = \tilde V(\alpha, \beta, \tau[m - 2])$. Since $\tau' = \delta$,
$$ f = Q(\tau, \tau) , \qquad f' = m \, Q(\delta, \tau) , \qquad f'' = m(m - 1) \, Q(\delta, \delta) . $$
First let all bodies have interior points. Then $f > 0$ by @prop:mixv-positive. For $g = f^{1/m}$ we get $g'' = \frac{1}{m} f^{1/m - 2} \big( f f'' - (1 - \frac1m) f'^2 \big)$. So $g'' \le 0$ exactly when $Q(\tau, \tau) Q(\delta, \delta) \le Q(\delta, \tau)^2$. The vectors $\tau = (1 - t) e_1 + t e_2$ and $\delta = -e_1 + e_2$ have the determinant $(1 - t) + t = 1$, so by @eq:alfe-gram
$$ Q(\delta, \tau)^2 - Q(\tau, \tau) Q(\delta, \delta) = Q(e_1, e_2)^2 - Q(e_1, e_1) Q(e_2, e_2) . $$
Here $Q(e_1, e_2) = V(K_0, K_1, K_t[m - 2], C)$, and similarly for the other terms. So the right side is $\ge 0$ by @thm:alfe-main, and $g$ is concave. In general, add $\varepsilon B$ to each body. Then $K_t$ becomes $K_t + \varepsilon B$, and by @thm:mixv-rules, part 5, the functions $f_\varepsilon^{1/m}$ converge to $f^{1/m}$ at each $t$. A limit of concave functions is concave.
:::

For $m = n$ the function is $\operatorname{vol}(K_t)$, and concavity of $\operatorname{vol}(K_t)^{1/n}$ gives $\operatorname{vol}(K_t)^{1/n} \ge (1 - t) \operatorname{vol}(K_0)^{1/n} + t \operatorname{vol}(K_1)^{1/n}$. This is the Brunn-Minkowski inequality @thm:brmk-compact for convex bodies.

::: check chk:alfe-general

1. Is the sequence $1, 2, 3, 5$ log-concave?
2. In the plane let $K = [0, 1]^2$. Use $V(K, B) = 2$ and @cor:alfe-quermass to compare $4$ with $\pi$.
3. Why does the proof of @thm:alfe-main not give the cases of equality?
:::
