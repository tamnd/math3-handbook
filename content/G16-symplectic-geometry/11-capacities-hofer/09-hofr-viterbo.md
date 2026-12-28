---
title: Capacity and volume
---

The volume bound $w_G(A)^n \le n!\operatorname{vol}(A)$ holds for every open set $A \subseteq \mathbb{R}^{2n}$, because a ball of capacity $\pi r^2$ has the volume $(\pi r^2)^n/n!$. Viterbo asked whether every capacity obeys this bound on convex sets. This section explains the question, a counterexample of 2024, and the link with a problem of convex geometry.

## The conjecture of Viterbo

A *convex domain* is a bounded convex set in $\mathbb{R}^{2n}$ with a nonempty interior. For a convex domain $K$ with a smooth boundary, the Hofer-Zehnder capacity is the smallest action of a closed characteristic on $\partial K$, by a theorem in the book of Hofer and Zehnder [@hoferzehnder1994]. The action is the symplectic area that the curve encloses. Several other capacities agree with it on convex domains. The common value is the *Ekeland-Hofer-Zehnder capacity* $c_{EHZ}(K)$, and it extends to all convex domains [@haimkislevostrover2026]. For the ellipsoid $E(a)$ it is the smallest $a_j$, by @cor:hofr-ellipsoid-width.

In 2000 Viterbo conjectured [@viterbo2000] that for each capacity $c$ and each convex domain $K \subseteq \mathbb{R}^{2n}$,
$$ c(K)^n \le n!\operatorname{vol}(K) . $$ {#eq:hofr-viterbo}
Equality holds for balls. So the conjecture says that among convex domains of a fixed volume, the ball has the largest capacity. For $c = w_G$ it is the volume bound. For $n = 1$ the Hofer-Zehnder capacity of the interior of a convex domain is its area, by the theorem of Siburg quoted in @sec:hofr-hofer-zehnder.

The conjecture was proved near the ball: in a $C^3$ neighborhood, and later in a $C^2$ neighborhood. It was also proved for several special classes of domains. Haim-Kislev and Ostrover list these results with references [@haimkislevostrover2026].

## Two pentagons

Let $K \subset \mathbb{R}^2_q$ be the regular pentagon with the vertices $v_k = (\cos\frac{2\pi k}{5}, \sin\frac{2\pi k}{5})$, and let $T \subset \mathbb{R}^2_p$ be $K$ turned by $90^\circ$ clockwise, with the vertices $w_k = (\cos(-\frac{\pi}{2} + \frac{2\pi k}{5}), \sin(-\frac{\pi}{2} + \frac{2\pi k}{5}))$. The product $K \times T$ is a convex domain in $\mathbb{R}^4$.

For such a product, $c_{EHZ}(K \times T)$ is the least length of a closed polygonal path that no translation moves into the interior of $K$ [@haimkislevostrover2026]. Here a step $u$ has the length $h_T(u) = \max_{y \in T} \langle u, y \rangle$. The path with the vertices $x_1, \dots, x_m$ has the length $\sum_i h_T(x_{i+1} - x_i)$, with $x_{m+1} = x_1$. The least length is attained by a closed billiard path in $K$, with the reflection law that belongs to $h_T$.

::: theorem thm:hofr-pentagon (Haim-Kislev and Ostrover) {lean="none: rests on the billiard formula for the capacity"}
A path back and forth along a diagonal is a shortest closed billiard path in $K$, and
$$ c_{EHZ}(K \times T) = 2\cos\tfrac{\pi}{10}\bigl( 1 + \cos\tfrac{\pi}{5} \bigr) = 3.44095\ldots . $$ {#eq:hofr-pentagon}
:::

We check the length of the diagonal path and the volume. The diagonal $d = v_2 - v_0$ is a chord over the angle $\frac{4\pi}{5}$. So $|d| = 2\sin\frac{2\pi}{5} = 2\cos\frac{\pi}{10}$, and $d$ points in the direction of the angle $\frac{9\pi}{10}$. The vertices of $T$ lie at the angles $-\frac{\pi}{2} + \frac{2\pi k}{5}$. The nearest ones to $\frac{9\pi}{10}$ lie at the distance $\frac{\pi}{5}$, so $h_T(d) = |d|\cos\frac{\pi}{5}$. The vertex $w_1$ lies at the angle $-\frac{\pi}{10}$, which is the direction of $-d$, so $h_T(-d) = |d|$. The sum is @eq:hofr-pentagon.

The pentagon consists of five triangles with the angle $\frac{2\pi}{5}$ at the center, so its area is $A = \frac52\sin\frac{2\pi}{5}$. The volume of the product is $A^2$. With $\cos\frac{\pi}{5} = \frac14(1 + \sqrt5)$ and $\sin\frac{2\pi}{5} = \cos\frac{\pi}{10}$,
$$ \frac{c_{EHZ}(K \times T)^2}{2!\operatorname{vol}(K \times T)} = \frac{4\cos^2\frac{\pi}{10}\,(1 + \cos\frac{\pi}{5})^2}{\frac{25}{2}\cos^2\frac{\pi}{10}} = \frac{8}{25}\Bigl( \frac{5 + \sqrt5}{4} \Bigr)^2 = \frac{3 + \sqrt5}{5} . $$ {#eq:hofr-systole}
This is $1.0472 > 1$. So @eq:hofr-viterbo fails for $c_{EHZ}$ and $n = 2$. A construction that combines $K \times T$ with a ball gives counterexamples for each $n \ge 2$ [@haimkislevostrover2026]. The test of the package `capacities` checks the numbers $3.440955$, $2.377641$ and $1.047214$.

@fig:hofr-pentagons shows the path and the support function.

::: figure fig:hofr-pentagons {fig=g16-hofr-pentagons width=0.95}
(a) The pentagon $K$ with the diagonal from $v_0$ to $v_2$, which a closed billiard path runs along in both directions. (b) The turned pentagon $T$ with the arrows of the directions $d$ and $-d$. The values $h_T(d)$ and $h_T(-d)$ are attained on the edge from $w_3$ to $w_4$ and at the vertex $w_1$, which are marked.
:::

The example also shows that two capacities can differ on a convex domain. The volume bound gives $w_G(K \times T) \le \sqrt2 A = 3.36249$, which is less than $c_{EHZ}(K \times T)$.

## Mahler's conjecture

For a convex body $K \subset \mathbb{R}^n$ that is symmetric about $0$, the polar body is $K^\circ = \{ y : \langle x, y \rangle \le 1 \text{ for all } x \in K \}$. Mahler's conjecture for symmetric bodies says that $\operatorname{vol}(K)\operatorname{vol}(K^\circ) \ge 4^n/n!$, with equality for the cube. Artstein-Avidan, Karasev and Ostrover proved that it is equivalent to @eq:hofr-viterbo for $c_{EHZ}$ on the products $K \times K^\circ \subset \mathbb{R}^n_q \times \mathbb{R}^n_p$ [@artsteinkarasevostrover2014]. For $n = 3$ it is proved, as Haim-Kislev and Ostrover recall [@haimkislevostrover2026]. The pentagon is not symmetric about its center, so it says nothing about this case.

On 22 September 2026 OpenAI posted a preprint which claims that $w_G(\operatorname{int} K \times \operatorname{int} K^\circ) = 4$ for each such $K$ with $n \ge 2$ [@openai2026cd]. By the volume bound this would prove Mahler's conjecture for symmetric bodies. A preprint of Tang and Zhang of 11 December 2026 combines this claim with a known bound for $c_Z$. It concludes that all capacities agree on Lagrangian products of convex bodies that are symmetric about $0$ [@tangzhang2026]. When this chapter was written, neither preprint was refereed, and no result of this book rests on them.

In December 2026 two questions remain. Does @eq:hofr-viterbo hold for convex domains that are symmetric about $0$? And how large can a capacity of a convex domain of volume $1$ in $\mathbb{R}^{2n}$ be? The largest known value of the quotient $c(K)^n/(n!\operatorname{vol} K)$ is $((3 + \sqrt5)/5)^{\lfloor n/2 \rfloor}$, from a construction with copies of $K \times T$ [@haimkislevostrover2026].

::: check chk:hofr-viterbo
1. Check @eq:hofr-viterbo with equality for $c = w_G$ and $K = \overline{B^{2n}(r)}$.
2. Compute $c_{EHZ}$ and the quotient of @eq:hofr-systole for the closed polydisc $\overline{P(1, 1)}$, using @prop:hofr-ellipsoid. Does it obey the conjecture?
3. Find $h_T(u)$ for $u = (1, 0)$.
:::
