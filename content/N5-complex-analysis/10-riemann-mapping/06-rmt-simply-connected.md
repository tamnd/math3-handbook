---
title: Simply connected regions
---

Chapter 3 defined a simply connected region by homotopy: every closed curve can be shrunk to a point (@def:cint-simply-connected). Other conditions appear in other books: winding numbers, primitives, logarithms. The mapping theorem closes a circle of implications and shows that all these conditions agree.

::: theorem thm:rmt-simply-connected (Simply connected regions) {lean="none: rests on thm:rmt-riemann-mapping"}
For a region $U \subseteq \mathbb{C}$ the following are equivalent.

1. $U$ is simply connected: every closed curve in $U$ is null-homotopic in $U$.
2. $n(\gamma, b) = 0$ for every closed piecewise smooth curve $\gamma$ in $U$ and every $b \notin U$.
3. Every holomorphic function on $U$ has a primitive on $U$.
4. Every holomorphic function on $U$ without zeros has a holomorphic logarithm.
5. Every holomorphic function on $U$ without zeros has a holomorphic square root.
6. $U = \mathbb{C}$, or $U$ is conformally equivalent to $\mathbb{D}$.
7. $U$ is homeomorphic to $\mathbb{D}$.
:::

::: proof
1 implies 2. For $b \notin U$ the function $\frac{1}{z - b}$ is holomorphic on $U$. By Cauchy's theorem for simply connected regions (@thm:cint-simply-connected) its integral along $\gamma$ is $0$, so $n(\gamma, b) = 0$.

2 implies 3. Let $f$ be holomorphic on $U$ and $\gamma$ a closed piecewise smooth curve in $U$. By 2 the cycle $\gamma$ satisfies the hypothesis of @thm:cif-general-formula, so $\oint_\gamma f \, dz = 0$. By @thm:cint-primitive-exists $f$ has a primitive.

3 implies 4. Let $f$ have no zeros. Then $f'/f$ is holomorphic, so it has a primitive $L$. The function $f e^{-L}$ has the derivative $(f' - f L') e^{-L} = 0$, so it is a constant $C \ne 0$ on the region $U$. Choose $c$ with $e^c = C$. Then $e^{L + c} = f$.

4 implies 5. If $e^{L} = f$, then $h = e^{L/2}$ satisfies $h^2 = f$.

5 implies 6. Suppose $U \ne \mathbb{C}$. The proof of the Riemann mapping theorem in @sec:rmt-proof used simple connectivity only to take square roots of functions without zeros, and 5 provides them. So $U$ is conformally equivalent to $\mathbb{D}$.

6 implies 7. A conformal map is a homeomorphism, and $z \mapsto \frac{z}{1 + |z|}$ is a homeomorphism of $\mathbb{C}$ onto $\mathbb{D}$.

7 implies 1. Let $\Phi \colon U \to \mathbb{D}$ be a homeomorphism and $\gamma$ a closed curve in $U$. The curve $\Phi \circ \gamma$ in the convex set $\mathbb{D}$ is null-homotopic through $H(s, t) = (1 - t) \, \Phi(\gamma(s))$. Then $\Phi^{-1} \circ H$ is a homotopy in $U$ from $\gamma$ to the constant curve at $\Phi^{-1}(0)$, as in @def:cint-homotopy.
:::

The theorem has a surprising feature: the analytic conditions 3, 4 and 5 imply the topological conditions 1 and 7. The proof goes through the mapping theorem, and so through Montel's theorem. Proofs that stay inside topology exist, but they are longer.

Condition 2 gives a practical test. A region is not simply connected as soon as it has a closed curve that winds about a point outside it. The annulus $\{ 1 < |z| < 2 \}$ fails: the circle $|z| = 3/2$ winds once about $0$. So the annulus is not conformally equivalent to the disc, and by condition 5 the function $z$ has no square root on it.

::: example ex:rmt-complement (Complements of connected sets)
Let $E \subseteq \mathbb{C}$ be closed and connected, with $E$ unbounded, and let $U = \mathbb{C} \setminus E$ be connected. Then $U$ is simply connected. Indeed, let $\gamma$ be a closed curve in $U$ and $b \in E$. The index $n(\gamma, \cdot)$ is constant on the connected set $E$, which lies in the complement of the trace of $\gamma$ (@thm:cint-index-integer). Since $E$ is unbounded, it meets the unbounded component of that complement, where the index is $0$. So $n(\gamma, b) = 0$, and condition 2 holds. This covers the slit plane $\mathbb{C} \setminus (-\infty, 0]$ and the plane minus any ray or any unbounded curve with no loops.
:::

::: check chk:rmt-simply-connected
Which of these regions are simply connected: (a) $\mathbb{C} \setminus [0, 1]$; (b) $\mathbb{C} \setminus [0, \infty)$; (c) $\mathbb{D} \setminus [0, 1)$; (d) $\mathbb{D} \setminus \{ 0 \}$?
:::

