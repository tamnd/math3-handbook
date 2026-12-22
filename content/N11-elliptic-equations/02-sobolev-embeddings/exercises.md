---
title: Exercises
---

::: exercise exr:esm-pairs {level=1}
Compute $p^*$ for $(n, p) = (2, 1)$, $(3, 1)$, $(3, 2)$, $(4, 2)$ and $(5, 3)$. For which $p$ is $p^* = 2$ in the dimension $n$?
:::

::: exercise exr:esm-holder-plane {level=1}
Which Hölder exponent does Morrey's inequality give for $W^{1,4}(\mathbb{R}^2)$? In which space $C^{m,\gamma}(\bar U)$ does $W^{2,4}(U)$ lie for a Lipschitz domain $U \subset \mathbb{R}^2$?
:::

::: exercise exr:esm-h1-space {level=1}
Find all $q \ge 1$ with $H^1(\mathbb{R}^3) \subset L^q(\mathbb{R}^3)$. For each other $q$ give a function in $H^1(\mathbb{R}^3)$ that is not in $L^q(\mathbb{R}^3)$.
:::

::: exercise exr:esm-interval {level=1}
Find the best constant $C$ in $\lVert u - u_U \rVert_{L^2(U)} \le C \lVert u' \rVert_{L^2(U)}$ for $U = (0, L)$, and all functions with equality among the multiples of one function.
:::

::: exercise exr:esm-box {level=2}
1. Show that @eq:esm-shadows is an equality for a box with the sides $a_1, \dots, a_n$.
2. Compute both sides for the unit ball of $\mathbb{R}^3$.
:::

::: exercise exr:esm-plane {level=2}
Let $u \in C_c^1(\mathbb{R}^2)$. Prove without the lemma of Loomis and Whitney that $\int u^2 \, dx \le \frac14 \int |\partial_1 u| \, dx \int |\partial_2 u| \, dx$. Conclude that $\lVert u \rVert_{L^2} \le \frac{1}{2\sqrt2} \lVert \nabla u \rVert_{L^1}$.
:::

::: exercise exr:esm-strip {level=2}
Let $S = \mathbb{R} \times (0, 1)$. Show that $\lVert u \rVert_{L^2(S)} \le \frac1\pi \lVert \nabla u \rVert_{L^2(S)}$ for $u \in H_0^1(S)$, and that $H_0^1(S)$ lies in $L^q(S)$ for $2 \le q < \infty$. Then show that none of these embeddings is compact.
:::

::: exercise exr:esm-nash {level=2}
Let $n \ge 3$. Prove Nash's inequality for test functions on $\mathbb{R}^n$:
$$ \lVert u \rVert_{L^2}^{1 + 2/n} \le K_{n,2} \, \lVert \nabla u \rVert_{L^2} \, \lVert u \rVert_{L^1}^{2/n} . $$
Check that both sides scale in the same way.
:::

::: exercise exr:esm-zero-set {level=2}
Prove @prop:esm-zero-set.
:::

::: exercise exr:esm-differentiable {level=3}
Let $p > n$ and $u \in W^{1,p}(\mathbb{R}^n)$ be continuous.

1. Show that $r^{-n} \int_{B_r(x)} |\nabla u(z) - \nabla u(x)|^p \, dz \to 0$ as $r \to 0$ for almost every $x$.
2. For such an $x$ apply Morrey's inequality near $x$ to $w(y) = u(y) - u(x) - \nabla u(x) \cdot (y - x)$. Conclude that $u$ is differentiable at $x$ in the classical sense, with the gradient $\nabla u(x)$.
:::

::: exercise exr:esm-radial {level=3}
Let $n \ge 2$, and let $H$ be the closure in $H^1(\mathbb{R}^n)$ of the radial test functions.

1. For $u \in H$ show that $|x|^{n-1} u(x)^2 \le \frac{2}{n \omega_n} \lVert u \rVert_{L^2} \lVert \nabla u \rVert_{L^2}$ for almost every $x$.
2. Show that the embedding $H \to L^q(\mathbb{R}^n)$ is compact for $2 < q < 2^*$, where $2^* = \infty$ for $n = 2$.
3. Which way of losing compactness does the symmetry block? Is the embedding compact for $q = 2$?
:::

::: exercise exr:esm-convex {level=3}
Let $K \subset \mathbb{R}^n$ be open, bounded and convex with the diameter $d$, and let $1 \le p < \infty$. Prove $\lVert u - u_K \rVert_{L^p(K)} \le 2^{n/p} d \, \lVert \nabla u \rVert_{L^p(K)}$ for $u \in W^{1,p}(K)$. Start from $|u(x) - u(y)|^p \le d^p \int_0^1 |\nabla u(x + t(y - x))|^p \, dt$ for smooth $u$. Show that it is enough to take $t \ge \frac12$, and then substitute $z = x + t(y - x)$ for $y$.
:::

::: exercise exr:esm-iso-constant {level=3}
1. Divide the constant in @eq:esm-isoperimetric by the best constant @eq:esm-ball-quotient. Compute this ratio for $n = 2$ and $n = 3$, and find its limit for $n \to \infty$.
2. Go through the proofs again and show $|E|^{(n-1)/n} \le \frac12 \prod_{i=1}^n \big( \int_{\partial E} |\nu_i| \, dS \big)^{1/n}$. For which simple body is this an equality?
:::

::: exercise exr:esm-trudinger-sharp {level=3}
For $k \ge 2$ let $w_k(x) = (n \omega_n \log k)^{-1/n} \min \big( \log \frac{1}{|x|}, \log k \big)$ on the unit ball of $\mathbb{R}^n$, $n \ge 2$.

1. Show that $w_k \in W_0^{1,n}(B_1)$ and $\lVert \nabla w_k \rVert_{L^n} = 1$.
2. Let $\beta > \frac{n}{n-1}$ and $c > 0$. Show that $\int_{B_1} \exp(c \, w_k^\beta) \, dx$ is not bounded in $k$.
3. Let $\beta = \frac{n}{n-1}$. For which $c$ does the same argument show that the integrals are not bounded?
:::

::: exercise exr:esm-talenti {level=4 source=talenti1976}
Talenti shows with the isoperimetric inequality that the supremum in @eq:esm-best-constant does not change if $u$ is a decreasing function of $|x|$. Take this for granted, and let $n = 3$. Let $u \ge 0$ be such a function, Lipschitz with compact support and not $0$.

1. Put $u(r) = e^{-s/2} v(s)$ with $r = e^s$. Show that $\int |\nabla u|^2 \, dx = 4\pi A$ and $\int u^6 \, dx = 4\pi B$ with $A = \int_{\mathbb{R}} (v'^2 + \frac14 v^2) \, ds$ and $B = \int_{\mathbb{R}} v^6 \, ds$.
2. Let $m = \max v$. Use $v'^2 + g(v)^2 \ge 2 |v'| \, g(v)$ with $g(t) = \frac t2 \sqrt{1 - t^4/m^4}$ to prove $A \ge \frac{B}{4m^4} + \frac{\pi m^2}{4}$.
3. Conclude that $A^3 \ge \frac{27 \pi^2}{256} B$, and compare with $S_3$. For which $v$ is there equality in part 2?
:::

::: exercise exr:esm-rellich {level=4 source=rellich1930}
Rellich proved his theorem in 1930, before the theorem of Kolmogorov and Riesz. Prove it with means over small cubes. Let $U$ be bounded and let $(u_j)$ be bounded in $H_0^1(U)$, extended by $0$.

1. Let $Q$ be a cube of side $h$. Show that $\int_Q u^2 \, dx \le h^{-n} \big( \int_Q u \, dx \big)^2 + 2^n n h^2 \int_Q |\nabla u|^2 \, dx$ for $u \in H^1(Q)$. Use @exr:esm-convex.
2. Find a subsequence for which $\int_Q u_j \, dx$ converges for all cubes $Q$ of the grids with the sides $h = 1, \frac12, \frac14, \dots$.
3. Show that this subsequence converges in $L^2(U)$.
:::

::: exercise exr:esm-compute-dumbbell {level=2 compute=true}
Two unit squares are joined by a corridor of length $1$ and width $w$. Compute the first Neumann eigenvalue $\lambda > 0$ for $w = \frac14, \frac18, \frac1{16}$ with cells of side $\frac{1}{64}$, and the constant $\lambda^{-1/2}$ of the Poincaré-Wirtinger inequality. Compare with @eq:esm-dumbbell. Does $\frac{\lambda}{2w}$ tend to a limit?
:::

::: exercise exr:esm-lean-exponent {level=2 lean=true}
By @eq:esm-scaling the quotient of the two norms of $u(rx)$ contains the power $r^{1 - n/p + n/q}$ on the side of the gradient. In Lean with Mathlib, let `n p q : ℝ` with `0 < p`, `p < n` and `0 < q`. Prove `1 - n / p + n / q = 0 ↔ q = n * p / (n - p)`. Use `field_simp`.
:::

## Talk about it

- Explain to a friend why a thin spike is cheap in space and expensive on a line.
- Which step of the proof of @thm:esm-sobolev would you show to someone who has two minutes?
- A proof by compactness gives a constant without a value. When is this enough for you, and when not?
- Project: build the two rooms and the corridor from cardboard, warm one room with a lamp, and measure the temperatures in both. How does the time to balance change with the width of the corridor?
