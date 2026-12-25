---
title: "Link: Sturm-Liouville problems"
---

N4, Chapter 8 studied the regular Sturm-Liouville problems (@def:strm-regular)
$$ L y = -(p y')' + q y = \lambda w y \quad \text{on } [a, b] , $$
with the separated conditions @eq:strm-conditions, and proved that the eigenfunctions are complete (@thm:strm-expansion). N4 promised a proof through the spectral theorem. This section gives it, and proves the min-max formula @eq:strm-minmax. In this section all functions are real. The later chapters do not depend on this section.

## The Green operator {#sec:cst-green-operator link=N4}

As in N4, suppose that $\lambda_1 > 0$, which a shift of $q$ by $c w$ achieves. Then $0$ is not an eigenvalue, and the problem $L y = w f$ with the conditions has the Green's function $G(t, s) = G(s, t)$, continuous on $[a, b]^2$. N4 wrote $K$ for the Green operator @eq:strm-green-operator. Here we write $T_G f(t) = \int_a^b G(t, s) f(s) w(s) \, ds$, since $K$ is the operator of the string.

Let $L^2_w$ be $L^2[a, b]$ with the inner product $\langle f, g \rangle_w = \int_a^b f g w$. Since $w > 0$ is continuous, $L^2_w$ is a Hilbert space. The map $f \mapsto \sqrt{w} f$ is unitary from $L^2_w$ onto $L^2[a, b]$, and it carries $T_G$ to the integral operator with the continuous kernel $\sqrt{w(t)} G(t, s) \sqrt{w(s)}$. So $T_G$ is compact on $L^2_w$ (@prop:cst-hs-compact), and it is self-adjoint since $G$ is symmetric (@prop:strm-green-compact). By the same proposition, $T_G \varphi = \mu \varphi$ with $\mu \ne 0$ holds exactly when $\varphi$ is an eigenfunction for $\lambda = 1/\mu$. Eigenfunctions in $L^2_w$ are continuous, since $T_G f$ is continuous for each $f$.

The kernel of $T_G$ is $\{0\}$. Let $T_G f = 0$, and let $y$ be of class $C^2$ with the conditions @eq:strm-conditions. Then $g = L y / w$ is continuous and $y = T_G g$, so $\langle y, f \rangle_w = \langle g, T_G f \rangle_w = 0$. These $y$ include the functions of class $C^2$ that vanish near $a$ and $b$, which are dense in $L^2_w$. So $f = 0$.

::: proposition prop:cst-sturm-liouville (Sturm-Liouville problems and the spectral theorem) {lean="none: Mathlib has no regular Sturm-Liouville problems and no Green function for them"}
Let the regular Sturm-Liouville problem have $\lambda_1 > 0$, with eigenvalues $\lambda_1 < \lambda_2 < \cdots$ and eigenfunctions $\varphi_k$ with $\lVert \varphi_k \rVert_w = 1$. Then:

1. the $\varphi_k$ form a complete orthonormal system of $L^2_w$, and $\lambda_k \to \infty$;
2. if $y$ is of class $C^2$ and meets @eq:strm-conditions, then $\sum_k \langle \varphi_k, y \rangle_w \varphi_k$ converges to $y$ absolutely and uniformly on $[a, b]$.
:::

::: proof
For part 1 apply @cor:cst-eigenbasis to $T_G$ on $L^2_w$, with $\ker T_G = \{0\}$. Its eigenvalues are the $\mu_k = 1/\lambda_k$, each simple by N4, and $\mu_k \to 0$. For part 2 let $g = L y / w$, so that $y = T_G g$ and $\langle \varphi_k, y \rangle_w = \mu_k \langle \varphi_k, g \rangle_w$. With $g_t = G(t, \cdot)$, $\langle \varphi_k, g_t \rangle_w = (T_G \varphi_k)(t) = \mu_k \varphi_k(t)$. So the proof of part 1 of @thm:cst-hilbert-schmidt-solution applies word for word in $L^2_w$, and gives the absolute and uniform convergence of $\sum_k \mu_k \langle \varphi_k, g \rangle_w \varphi_k$ to $T_G g = y$.
:::

This is @thm:strm-expansion, now for each $f \in L^2_w$ in part 1. The problem $L y - \lambda w y = w f$ is $y - \lambda T_G y = T_G f$, and by @thm:cst-spectral in $L^2_w$ it has one solution if $\lambda$ is not an eigenvalue. If $\lambda = \lambda_k$, it has a solution exactly when $\langle \varphi_k, T_G f \rangle_w = \mu_k \langle \varphi_k, f \rangle_w$ is $0$, that is, when $f$ is orthogonal to $\varphi_k$ in $L^2_w$. This is @prop:bvp-solvability, the case of @thm:bvp-alternative, read as @prop:fred-solvability.

## An example

For $-y'' + y = \lambda y$ on $[0, 1]$ with $y(0) = y(1) = 0$, the Green's function is
$$ G(t, s) = \frac{\sinh(\min(t, s)) \, \sinh(1 - \max(t, s))}{\sinh 1} $$
by @exr:bvp-green-helmholtz. The eigenfunctions are again $\sqrt2 \sin(n \pi t)$, with $\lambda_n = 1 + n^2 \pi^2$, so $T_G$ has the eigenvalues $1/(1 + n^2 \pi^2)$. @fig:cst-green shows $G(\cdot, s)$ for three values of $s$.

::: figure fig:cst-green {fig=n7-cst-green width=0.6}
The Green's function $G(t, s)$ of $-y'' + y$ on $[0, 1]$ with $y(0) = y(1) = 0$, as a function of $t$ for $s = 0.25, 0.5, 0.75$ (solid), and the kernel $\min(t, s) - t s$ of $K$ for $s = 0.5$ (dashed). Each curve has a corner at $t = s$.
:::

## The min-max formula

Now let the conditions be $y(a) = y(b) = 0$, and let $\mathcal{D}$ be the space of continuous, piecewise $C^1$ functions on $[a, b]$ that vanish at $a$ and $b$. The Rayleigh quotient of N4 (@thm:strm-rayleigh) is $R[y] = D(y, y) / \langle y, y \rangle_w$, where
$$ D(y, z) = \int_a^b (p y' z' + q y z) . $$
For $y \in \mathcal{D}$, an integration by parts gives $D(\varphi_k, y) = \lambda_k \langle \varphi_k, y \rangle_w$. So the functions $\varphi_k / \sqrt{\lambda_k}$ are orthonormal for $D$, and Bessel's inequality for $D$ gives
$$ \sum_k \lambda_k \, \langle \varphi_k, y \rangle_w^2 \le D(y, y) , \qquad y \in \mathcal{D} . $$ {#eq:cst-energy-bessel}
Here $D$ is an inner product on $\mathcal{D}$, since $D(y, y) \ge \lambda_1 \lVert y \rVert_w^2 > 0$ for $y \ne 0$ by @thm:strm-rayleigh. The shift $q \to q + c w$ moves $R$ and each $\lambda_k$ by $c$, so @eq:strm-minmax does not depend on it.

::: proposition prop:cst-strm-minmax (The min-max formula of N4) {lean="none: Mathlib has no regular Sturm-Liouville problems, so their eigenvalues are not in Lean"}
Let the problem have the conditions $y(a) = y(b) = 0$. Then @eq:strm-minmax holds: $\lambda_k$ is the minimum, over the subspaces $E \subseteq \mathcal{D}$ of dimension $k$, of the maximum of $R[y]$ on $E \setminus \{0\}$.
:::

::: proof
Let $E \subseteq \mathcal{D}$ have dimension $k$. The $k - 1$ linear conditions $\langle \varphi_j, y \rangle_w = 0$, $j < k$, leave some $y \in E$ with $y \ne 0$. For it, @eq:cst-energy-bessel and Parseval's identity in $L^2_w$ give $D(y, y) \ge \lambda_k \sum_{j \ge k} \langle \varphi_j, y \rangle_w^2 = \lambda_k \lVert y \rVert_w^2$. So the maximum on $E$ is at least $\lambda_k$. On the span of $\varphi_1, \dots, \varphi_k$, $R[y] = \sum_{j \le k} \lambda_j c_j^2 / \sum_{j \le k} c_j^2 \le \lambda_k$ with $c_j = \langle \varphi_j, y \rangle_w$, and equality holds at $\varphi_k$.
:::

So the promises of N4, Chapters 7 and 8, are kept.

::: check chk:cst-link-n4
1. Find the eigenvalues of $T_G$ for $-y'' = \lambda y$ on $[0, 2]$ with $y(0) = y(2) = 0$.
2. Take $E$ spanned by $y = t (1 - t)$ in @prop:cst-strm-minmax for $-y'' + y = \lambda y$ on $[0, 1]$. What bound for $\lambda_1$ results, and how does it compare with $1 + \pi^2$?
:::
