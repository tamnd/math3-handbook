---
title: Inverses and sums
---

Bounded operators on $\mathcal{H}$ form an algebra. Unbounded operators do not: sums and products are defined on intersections and preimages of domains, by @eq:ubd-sum-product, and these may be small. This section collects what survives.

## Inverses

Let $A$ be one to one. Its inverse $A^{-1}$ has the domain $\operatorname{ran} A$, and its graph is that of $A$ with the coordinates swapped:
$$ \Gamma(A^{-1}) = \{ (A x, x) : x \in D(A) \} . $$ {#eq:ubd-inverse-graph}

::: proposition prop:ubd-closed-inverse (Inverse of a closed operator)
Let $A$ be closed and one to one. Then $A^{-1}$ is closed. If moreover $\operatorname{ran} A = \mathcal{H}$, then $A^{-1}$ is bounded.
:::

The proof is @exr:ubd-closed-inverse. The second part is the case $z = 0$ of the remark after @def:ubd-spectrum: a closed $A$ that is a bijection of $D(A)$ onto $\mathcal{H}$ has $0 \in \rho(A)$. In the other direction, if $A^{-1}$ is bounded and defined on all of $\mathcal{H}$, then $A$ is closed. For example $R(0) = -A_0^{-1}$ by @eq:ubd-volterra-resolvent, so $A_0 = V^{-1}$, where $V f(x) = \int_0^x f$ is the Volterra operator. The closed unbounded operator $A_0$ is the inverse of a compact one.

## Sums

::: proposition prop:ubd-closed-sum (A closed operator plus a bounded one)
Let $A$ be closed and let $T$ be a bounded operator on $\mathcal{H}$. Then $A + T$, with the domain $D(A)$, is closed. If $A$ is closable, then $A + T$ is closable with the closure $\overline{A} + T$.
:::

The proof is @exr:ubd-closed-sum. The graph norms of $A$ and $A + T$ are equivalent on $D(A)$, which is the heart of it. The case $T = -z I$ shows again that $z - A$ is closed together with $A$.

The sum of two closed operators, both unbounded, need not be closed, or even closable (@exr:ubd-sum-not-closable). The trouble is that $D(A) \cap D(B)$ can be small, and that $\lVert A x + B x \rVert$ can be small while $\lVert A x \rVert$ and $\lVert B x \rVert$ are large.

## Products

Products behave worse than sums, and the order matters.

::: example ex:ubd-product-closed
Let $A$ be closed and $T$ bounded on $\mathcal{H}$. The product $A T$, with $D(A T) = \{ x : T x \in D(A) \}$, is closed. Let $x_n \in D(A T)$ with $x_n \to x$ and $A T x_n \to y$. Then $T x_n \to T x$, and $A$ is closed, so $T x \in D(A)$ and $A T x = y$.
:::

::: example ex:ubd-product-not-closed
The product in the other order need not be closed. Let $T = 0$. Then $T A$ is the zero operator on $D(A)$, which is not closed when $D(A)$ is dense and not all of $\mathcal{H}$. It is closable, with the closure $0$ on $\mathcal{H}$. But $T A$ need not even be closable. Let $A = M_x$ on $L^2(\mathbb{R})$, let $e(x) = 1/(1 + |x|)$, fix $h \ne 0$ and let $T f = \langle e, f \rangle h$. Then $T A f = \big( \int e(x) \, x f(x) \, dx \big) h$, a functional times $h$. The functional is not bounded on $D(M_x)$, since $x e(x)$ is not in $L^2$, so $T A$ is not closable, as after @ex:ubd-not-closable.
:::

The domains can collapse. The domain of $A B$ is the set of the $x \in D(B)$ with $B x \in D(A)$. If the range of $B$ meets $D(A)$ only in $0$ and $B$ is one to one, then $D(A B) = \{ 0 \}$, even when $A$ and $B$ are densely defined. @exr:ubd-square-domain builds a densely defined $A$ with $D(A^2) = \{ 0 \}$. A deeper example of von Neumann (@exr:ubd-von-neumann) gives a closed densely defined operator $T$ with $D(T) \cap D(T^*) = \{ 0 \}$, where $T^*$ is the adjoint of Chapter 2.

::: remark rem:ubd-algebra-rules
The rules that remain are these. Sums and products are associative: $(A + B) + C = A + (B + C)$ and $(A B) C = A (B C)$, with the same domains on both sides. Sums commute. The distributive law holds only as $A (B + C) \supset A B + A C$ and $(B + C) A = B A + C A$. For a bounded $T$ on $\mathcal{H}$ and $z \in \mathbb{C}$, the operators $A + T$, $A + z$ and $z A$ have the domain $D(A)$.
:::

::: pitfall
Do not cancel. $A A^{-1} = I$ holds only on $\operatorname{ran} A$, and $A - A$ is the zero operator on $D(A)$, not on $\mathcal{H}$. The identity $R(z) (z - A) = I$ holds on $D(A)$ only, while $(z - A) R(z) = I$ holds on all of $\mathcal{H}$.
:::

::: check chk:ubd-algebra
1. Let $A$ be closed. Show that $A + 3i$ is closed, without @prop:ubd-closed-sum.
2. Are $A_{max}$ and $A_{per}$ one to one?
3. Find $D(A_0 T)$ and $A_0 T$ for $T = 0$.
:::
