---
title: Derivations
---

@sec:tgt-velocities found that a tangent vector of $S^2$ acts on functions by a linear map with the product rule. We now take this property as the definition. The definition uses only the smooth functions on $M$, so it works on every manifold, with or without a space around it.

## Derivations at a point

The set $C^\infty(M)$ is a vector space under the pointwise sum and the multiplication by numbers, and the product $fg$ of two smooth functions is smooth. In a chart, $\widehat{fg} = \hat{f}\hat{g}$, a product of smooth functions on an open set of $\mathbb{R}^n$.

::: definition def:tgt-derivation (Derivation at a point)
Let $M$ be a smooth manifold and $p \in M$. A **derivation at a point** $p$ is a linear map $v \colon C^\infty(M) \to \mathbb{R}$ such that
$$ v(fg) = f(p) \, v(g) + g(p) \, v(f) \qquad \text{for all } f, g \in C^\infty(M) . $$ {#eq:tgt-leibniz}
:::

::: lean def:tgt-derivation
:::

Equation @eq:tgt-leibniz is the product rule, or the Leibniz rule, at $p$. The values of $f$ and $g$ enter only at the one point $p$.

::: definition def:tgt-tangent-space (Tangent space)
The set of the derivations at $p$ is the **tangent space of the manifold** $M$ at $p$, written $T_pM$. It is a vector space under
$$ (v + w)(f) = v(f) + w(f) , \qquad (cv)(f) = c \, v(f) . $$
An element of $T_pM$ is a **tangent vector** of $M$ at $p$.
:::

::: lean def:tgt-tangent-space
:::

A sum of two derivations at $p$ is again a derivation at $p$, since both sides of @eq:tgt-leibniz are linear in $v$. So $T_pM$ is a subspace of the dual space of $C^\infty(M)$, a space of infinite dimension. The theorem of this section is that $T_pM$ has dimension $n$, for an $n$-manifold.

::: example ex:tgt-directional (Directional derivatives)
Let $\mathbf{a} \in \mathbb{R}^n$ and $\mathbf{v} \in \mathbb{R}^n$. The directional derivative
$$ D_{\mathbf{v}}|_{\mathbf{a}} f = D_{\mathbf{v}} f(\mathbf{a}) = \sum_{i=1}^n v^i \, \frac{\partial f}{\partial x^i}(\mathbf{a}) $$
is a derivation at $\mathbf{a}$, by the product rule for partial derivatives. In particular the partial derivatives $\partial/\partial x^i|_{\mathbf{a}} \colon f \mapsto \partial_i f(\mathbf{a})$ are derivations at $\mathbf{a}$. On $S^2$, the velocity of a curve gives a derivation by @eq:tgt-velocity-derivative.
:::

Not every linear map on $C^\infty(M)$ is a derivation. On $\mathbb{R}$, the map $f \mapsto f(0)$ is linear, but $f = g = 1$ gives $1$ on the left of @eq:tgt-leibniz and $2$ on the right. The map $f \mapsto f''(0)$ fails as well, since $(fg)'' = f''g + 2f'g' + fg''$ has the extra term $2f'(0)g'(0)$. A derivation sees only the first derivatives of $f$ at $p$. @fig:tgt-derivation shows this: $D_{\mathbf{v}} f(\mathbf{a})$ is the slope of the graph of $f$ over the line through $\mathbf{a}$ in the direction $\mathbf{v}$.

::: figure fig:tgt-derivation {fig=g4-tgt-derivation width=1.0}
A derivation as a slope. (a) The graph of $f(x, y) = 1 + x^2/2 - y^2/3 + xy/4$ over the plane, with the line through $\mathbf{a} = (0.5, 0.5)$ in the direction $\mathbf{v} = (1, 0.6)$, the curve of the graph above it, and its tangent line at $\mathbf{a}$. (b) The function $t \mapsto f(\mathbf{a} + t\mathbf{v})$ with the same tangent line, whose slope is $D_{\mathbf{v}} f(\mathbf{a})$.
:::

::: proposition prop:tgt-constants (Derivations kill constants)
Let $v \in T_pM$. Then $v(c) = 0$ for each constant function $c$. If $f(p) = g(p) = 0$, then $v(fg) = 0$.
:::

::: proof
By @eq:tgt-leibniz with $f = g = 1$, we get $v(1) = v(1 \cdot 1) = 1 \cdot v(1) + 1 \cdot v(1) = 2v(1)$. So $v(1) = 0$, and $v(c) = c \, v(1) = 0$ by linearity. If $f(p) = g(p) = 0$, both terms on the right of @eq:tgt-leibniz vanish.
:::

::: lean prop:tgt-constants
:::

## Derivations are local

A derivation is defined on the functions of all of $M$. We expect it to depend only on the values of $f$ near $p$. To prove this, we need functions that are $1$ near $p$ and $0$ far from $p$. Chapter 4 studies these bump functions with care; here we build the one we need.

::: lemma lem:tgt-bump (A bump function)
Let $W$ be an open neighbourhood of a point $p$ of $M$. There is a $\beta \in C^\infty(M)$ with $0 \le \beta \le 1$, $\beta = 1$ on an open neighbourhood of $p$, and $\beta = 0$ outside a compact set $K \subseteq W$.
:::

::: proof
Let $g(t) = e^{-1/t}$ for $t > 0$ and $g(t) = 0$ for $t \le 0$. This function is smooth on $\mathbb{R}$, by the argument of @ex:tay-flat in N1. So is $H(t) = g(t)/\big( g(t) + g(1 - t) \big)$, since the denominator is positive. $H = 0$ for $t \le 0$, $H = 1$ for $t \ge 1$, and $0 \le H \le 1$.

Take a smooth chart $(U, \varphi)$ at $p$ with $U \subseteq W$ and $\varphi(p) = \mathbf{0}$, and an $r > 0$ such that the closed ball $\bar{B}_{2r}$ about $\mathbf{0}$ lies in $\varphi(U)$. The function
$$ b(\mathbf{x}) = H\Big( \frac{4r^2 - \lVert \mathbf{x} \rVert^2}{3r^2} \Big) $$
is smooth on $\mathbb{R}^n$, equal to $1$ for $\lVert \mathbf{x} \rVert \le r$ and to $0$ for $\lVert \mathbf{x} \rVert \ge 2r$. Let $\beta = b \circ \varphi$ on $U$ and $\beta = 0$ outside $U$. The set $K = \varphi^{-1}(\bar{B}_{2r})$ is compact, as the image of a compact set under the continuous map $\varphi^{-1}$. Since $M$ is Hausdorff, $K$ is closed. On the open set $U$, $\beta$ is smooth, as the composite of $b$ and the chart. On the open set $M \setminus K$, $\beta = 0$. These two open sets cover $M$, so $\beta$ is smooth. It equals $1$ on the open set $\varphi^{-1}(B_r)$ that contains $p$.
:::

::: lean lem:tgt-bump
:::

This is where the Hausdorff condition of a manifold matters for calculus. On the line with two origins, a bump at one origin cannot vanish near the other origin, and the proof fails.

::: proposition prop:tgt-local (Derivations are local) {lean="none: this library has the tangent space as the space of derivations at a point, but not this result"}
Let $v \in T_pM$, and let $f, g \in C^\infty(M)$ agree on a neighbourhood of $p$. Then $v(f) = v(g)$.
:::

::: proof
Let $h = f - g$. It vanishes on an open neighbourhood $W$ of $p$. Take $\beta$ as in @lem:tgt-bump. Then $\beta h = 0$ on all of $M$: on $W$ since $h = 0$, and outside $K \subseteq W$ since $\beta = 0$. So $0 = v(\beta h) = \beta(p) \, v(h) + h(p) \, v(\beta) = v(h)$, since $\beta(p) = 1$ and $h(p) = 0$.
:::

Locality lets us compare the tangent spaces of $M$ and of an open set $U \ni p$. The open set $U$ is a manifold with the charts of $M$ inside $U$ (@prop:smf-open-subset).

::: proposition prop:tgt-open-subset (The tangent space of an open subset) {lean="none: this library has the tangent space as the space of derivations at a point, but not this result"}
Let $U$ be an open subset of $M$ and $p \in U$. The map $T_pU \to T_pM$ that sends $v$ to the derivation $f \mapsto v(f|_U)$ is an isomorphism of vector spaces.
:::

::: proof
The map $\iota(v) \colon f \mapsto v(f|_U)$ is a derivation at $p$, since restriction respects sums and products. The map $\iota$ is linear. We build an inverse. Fix a bump $\beta$ for the neighbourhood $U$ of $p$, as in @lem:tgt-bump. For $f \in C^\infty(U)$, let $\tilde{f}$ be $\beta f$ on $U$ and $0$ outside $U$. As in the proof of @lem:tgt-bump, $\tilde{f}$ is smooth on $M$, and it agrees with $f$ near $p$. For $w \in T_pM$, set $\kappa(w)(f) = w(\tilde{f})$.

This is a derivation. The functions $\widetilde{fg}$ and $\tilde{f}\tilde{g}$ agree near $p$, where both equal $fg$. By @prop:tgt-local, $w(\widetilde{fg}) = w(\tilde{f}\tilde{g}) = f(p) \, w(\tilde{g}) + g(p) \, w(\tilde{f})$.

The two maps are inverse to each other. For $f \in C^\infty(M)$, $\iota(\kappa(w))(f) = w\big( (f|_U)^\sim \big) = w(f)$, since $(f|_U)^\sim$ agrees with $f$ near $p$. For $f \in C^\infty(U)$, $\kappa(\iota(v))(f) = v(\tilde{f}|_U) = v(f)$, by @prop:tgt-local on the manifold $U$.
:::

From now on we identify $T_pU$ with $T_pM$ by this map. A tangent vector at $p$ acts on the functions defined near $p$.

## The tangent space of Euclidean space

For $\mathbb{R}^n$ we can find all derivations. The tool is a formula of Hadamard that writes a function as its value at $\mathbf{a}$ plus a sum of the coordinates $x^i - a^i$ times smooth functions.

::: proposition prop:tgt-hadamard (Hadamard's lemma) {lean="none: this library has not stated it yet"}
Let $U \subseteq \mathbb{R}^n$ be an open ball about $\mathbf{a}$, or $\mathbb{R}^n$, and let $f \in C^\infty(U)$. There are $g_1, \dots, g_n \in C^\infty(U)$ such that
$$ f(\mathbf{x}) = f(\mathbf{a}) + \sum_{i=1}^n (x^i - a^i) \, g_i(\mathbf{x}) \quad \text{for } \mathbf{x} \in U , \qquad g_i(\mathbf{a}) = \frac{\partial f}{\partial x^i}(\mathbf{a}) . $$ {#eq:tgt-hadamard}
:::

::: proof
For $\mathbf{x} \in U$ the segment from $\mathbf{a}$ to $\mathbf{x}$ lies in $U$. By the fundamental theorem of calculus and the chain rule,
$$ f(\mathbf{x}) - f(\mathbf{a}) = \int_0^1 \frac{d}{dt} f\big( \mathbf{a} + t(\mathbf{x} - \mathbf{a}) \big) \, dt = \sum_{i=1}^n (x^i - a^i) \int_0^1 \frac{\partial f}{\partial x^i}\big( \mathbf{a} + t(\mathbf{x} - \mathbf{a}) \big) \, dt . $$
Let $g_i(\mathbf{x})$ be the last integral. At $\mathbf{x} = \mathbf{a}$ the integrand is the constant $\partial_i f(\mathbf{a})$, so $g_i(\mathbf{a}) = \partial_i f(\mathbf{a})$. The integrand is smooth in $(t, \mathbf{x})$, and its derivatives in $\mathbf{x}$ of each order are bounded on $[0, 1] \times \bar{B}$ for each closed ball $\bar{B} \subseteq U$. So we may differentiate under the integral sign, as many times as we like, by @lem:tech-differentiate-under of N1 applied to one variable at a time. Thus $g_i$ is smooth.
:::

For $n = 1$ and $a = 0$, the lemma says $f(x) = f(0) + x \, g(x)$ with $g(x) = \int_0^1 f'(tx) \, dt$, which is $(f(x) - f(0))/x$ for $x \ne 0$ and $f'(0)$ for $x = 0$. For $f = \cos$ we get $g(x) = (\cos x - 1)/x$. Hadamard's lemma says that this quotient, filled in at $0$, is smooth.

::: theorem thm:tgt-basis (The tangent space of Euclidean space) {lean="none: the proof needs Hadamard's lemma, which this library has not stated yet"}
Let $\mathbf{a} \in \mathbb{R}^n$. The derivations $\partial/\partial x^1|_{\mathbf{a}}, \dots, \partial/\partial x^n|_{\mathbf{a}}$ form a basis of $T_{\mathbf{a}}\mathbb{R}^n$. Each $v \in T_{\mathbf{a}}\mathbb{R}^n$ is the directional derivative $D_{\mathbf{v}}|_{\mathbf{a}}$ along the vector $\mathbf{v} = \big( v(x^1), \dots, v(x^n) \big)$:
$$ v = \sum_{i=1}^n v(x^i) \, \frac{\partial}{\partial x^i}\Big|_{\mathbf{a}} . $$ {#eq:tgt-basis}
So $\mathbf{v} \mapsto D_{\mathbf{v}}|_{\mathbf{a}}$ is an isomorphism $\mathbb{R}^n \to T_{\mathbf{a}}\mathbb{R}^n$, and $\dim T_{\mathbf{a}}\mathbb{R}^n = n$. The same holds for $T_{\mathbf{a}}U$, for each open set $U \ni \mathbf{a}$.
:::

::: proof
*Independence.* Apply a combination $\sum_i c^i \, \partial/\partial x^i|_{\mathbf{a}}$ to the coordinate function $x^j$. The result is $c^j$. So if the combination is $0$, all $c^j$ are $0$.

*Spanning.* Let $v \in T_{\mathbf{a}}\mathbb{R}^n$ and $f \in C^\infty(\mathbb{R}^n)$. Write $f$ as in @eq:tgt-hadamard, with $U = \mathbb{R}^n$. By linearity, @prop:tgt-constants and @eq:tgt-leibniz,
$$ v(f) = v\big( f(\mathbf{a}) \big) + \sum_{i=1}^n \Big( (a^i - a^i) \, v(g_i) + g_i(\mathbf{a}) \, v(x^i - a^i) \Big) = \sum_{i=1}^n v(x^i) \, \frac{\partial f}{\partial x^i}(\mathbf{a}) . $$
This is @eq:tgt-basis applied to $f$. For an open set $U \ni \mathbf{a}$, use @prop:tgt-open-subset.
:::

The proof shows where the product rule does its work. A derivation kills the constant $f(\mathbf{a})$, and it kills the products $(x^i - a^i)(g_i - g_i(\mathbf{a}))$ of two functions that vanish at $\mathbf{a}$. What is left is the first order part of $f$, and a derivation must act on it as a directional derivative. Hadamard's lemma needs $f$ to be smooth. For the functions of class $C^k$ with $k$ finite, the space of derivations at a point has infinite dimension, and the definition would fail.

::: check chk:tgt-derivations
1. Which of these maps on $C^\infty(\mathbb{R}^2)$ are derivations at $\mathbf{0}$: $f \mapsto \partial_1 f(\mathbf{0}) - 3\partial_2 f(\mathbf{0})$, $f \mapsto \partial_1 f(\mathbf{0}) + f(\mathbf{0})$, $f \mapsto \partial_1 \partial_2 f(\mathbf{0})$?
2. Let $v \in T_{\mathbf{0}}\mathbb{R}^2$ with $v(x) = 2$ and $v(y) = -1$. Compute $v(e^x \cos y)$.
3. Find the functions $g_1, g_2$ of @eq:tgt-hadamard for $f(x, y) = x^2 y$ and $\mathbf{a} = (1, 1)$.
:::
