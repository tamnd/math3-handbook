---
title: The capacity of Hofer and Zehnder
---

At the end of Chapter 10 we met a number that belongs to an open set: the supremum of the maxima of functions on the set that have no fast closed orbit. This section makes this number into a capacity. It is defined on every symplectic manifold, and it connects capacities with closed orbits.

## Admissible functions

Let $(M, \omega)$ be a symplectic manifold of dimension $2n$, and let $X_H$ be the field of a smooth function $H \colon M \to \mathbb{R}$, with $\iota_{X_H}\omega = dH$.

::: definition def:hofr-hz-capacity (Capacity of Hofer and Zehnder) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Let $U \subseteq M$ be open. A smooth function $H \colon M \to \mathbb{R}$ is *admissible* for $U$ if the following holds.

1. The support of $H$ is compact and lies in $U$.
2. $0 \le H \le m(H)$, where $m(H) = \max H$.
3. $H = m(H)$ on a nonempty open set, and $H = 0$ on a nonempty open subset of $U$.
4. Each solution $x$ of $x' = X_H(x)$ with $x(T) = x(0)$ for some $T \in (0, 1]$ is constant.

The **Hofer-Zehnder capacity** of $U$ is $c_{HZ}(U) = \sup\{ m(H) : H \text{ is admissible for } U \}$, with $\sup \emptyset = 0$. For an arbitrary set $A \subseteq M$ let $c_{HZ}(A)$ be the infimum of $c_{HZ}(U)$ over all open sets $U \supseteq A$.
:::

Condition 4 forbids fast closed orbits, which close up in a time of at most $1$. Slow closed orbits and constant orbits are allowed. If $M$ is closed, then condition 1 says nothing for $U = M$. Then the second half of condition 3 is needed, because otherwise a constant function would be admissible with each value. @prop:hofr-hz-monotone shows that for an open set $A$ the two definitions give the same number.

So a large capacity means that functions with a large oscillation can still have slow orbits. Conversely, every function above the capacity has a fast orbit:

::: corollary cor:hofr-fast-orbit (Functions above the capacity) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Let $U \subseteq M$ be open, and let $H$ satisfy conditions 1 to 3 of @def:hofr-hz-capacity with $m(H) > c_{HZ}(U)$. Then $H$ has a solution $x$ with $x(T) = x(0)$ for some $T \in (0, 1]$ that is not constant.
:::

::: proof
Otherwise $H$ is admissible, and $m(H) \le c_{HZ}(U)$.
:::

## Monotone and conformal

::: proposition prop:hofr-hz-monotone (Transport of admissible functions) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Let $(M, \omega)$ and $(N, \sigma)$ be symplectic manifolds of dimension $2n$, let $U \subseteq M$ and $V \subseteq N$ be open, and let $\varphi \colon U \to N$ be a smooth injective map with $\varphi^*\sigma = \omega$ and $\varphi(U) \subseteq V$. Then $c_{HZ}(U) \le c_{HZ}(V)$.
:::

::: proof
Let $H$ be admissible for $U$, with the compact support $S \subseteq U$. The derivative of $\varphi$ is invertible, because $\varphi^*\sigma = \omega$ is nondegenerate. So $\varphi(U)$ is open, and $\varphi^{-1} \colon \varphi(U) \to U$ is smooth. Put $K = H \circ \varphi^{-1}$ on $\varphi(U)$ and $K = 0$ on $N \setminus \varphi(S)$. The set $\varphi(S)$ is compact and hence closed. The two open sets cover $N$, and on their intersection both definitions give $0$. So $K$ is smooth.

Conditions 1 to 3 hold for $K$ and $V$. The support of $K$ is $\varphi(S) \subseteq V$. The values and the maximum are those of $H$, and the open sets on which $H = m(H)$ and $H = 0$ have open images. For condition 4 let $y$ be a solution of $y' = X_K(y)$ with $y(T) = y(0)$, $0 < T \le 1$, and suppose that $y$ is not constant. The field $X_K$ is $0$ on the open set $N \setminus \varphi(S)$. So a solution through a point of this set is constant, and $y$ stays in $\varphi(S)$. The computation of @eq:hflw-transport on $\varphi(U)$ gives $\varphi_*X_H = X_K$. So $x = \varphi^{-1} \circ y$ solves $x' = X_H(x)$, with $x(T) = x(0)$, and it is not constant. This is impossible, because $H$ is admissible. So $K$ is admissible for $V$ with $m(K) = m(H)$.
:::

In particular $c_{HZ}(U) \le c_{HZ}(V)$ if $U \subseteq V$. So for an open set $A$ the infimum of @def:hofr-hz-capacity is attained at $U = A$, and the two definitions agree.

::: theorem thm:hofr-hz (The capacity of Hofer and Zehnder) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
On the subsets of $\mathbb{R}^{2n}$ the map $c_{HZ}$ is a symplectic capacity.
:::

::: proof
*Monotone.* Let $\varphi \colon U_0 \to \mathbb{R}^{2n}$ put $A$ into $B$, with an open set $U_0 \supseteq A$. Let $W \supseteq B$ be open. Then $V = U_0 \cap \varphi^{-1}(W)$ is open, it contains $A$, and $\varphi$ maps $V$ into $W$. By @prop:hofr-hz-monotone $c_{HZ}(A) \le c_{HZ}(V) \le c_{HZ}(W)$. The infimum over $W$ gives $c_{HZ}(A) \le c_{HZ}(B)$.

*Conformal.* Let $\lambda > 0$, let $U$ be open, and let $H$ be admissible for $U$. Put $H_\lambda(x) = \lambda^2H(x/\lambda)$. Then $\nabla H_\lambda(x) = \lambda\nabla H(x/\lambda)$, so
$$ X_{H_\lambda}(x) = \lambda X_H(x/\lambda) . $$ {#eq:hofr-scaled-field}
If $x$ solves $x' = X_H(x)$, then $y = \lambda x$ solves $y' = \lambda X_H(y/\lambda) = X_{H_\lambda}(y)$, and conversely. So the solutions of the two systems correspond with the same times, and $H_\lambda$ is admissible for $\lambda U$ with $m(H_\lambda) = \lambda^2m(H)$. Hence $c_{HZ}(\lambda U) \ge \lambda^2c_{HZ}(U)$, and with $1/\lambda$ we get equality. The open sets around $\lambda A$ are the sets $\lambda U$ with $U \supseteq A$, so the rule holds for each set $A$.

*The cylinder.* Let $H$ be admissible for $Z(1)$, and suppose that $m(H) > \pi$. Then @thm:nsqz-periodic applies with $m = m(H)$. It gives a solution with $x(1) = x(0)$ that is not constant. This contradicts condition 4 with $T = 1$. So $c_{HZ}(Z(1)) \le \pi$.

*The ball.* Let $0 < m < \pi$. Choose $w > 0$ with $\pi - 3w > m$ and $\pi > 4w$, and let $g$ be the function of @eq:nsqz-profile with $a = \pi$. Its slope lies in $(-1, 0]$, it is $m$ for $u \le w$, and it is $0$ for $u \ge \pi - w$. Let $G(z) = g(\pi|z|^2)$. Its support is the compact ball $\{ \pi|z|^2 \le \pi - w \} \subset B^{2n}(1)$, it is $m$ near $0$, and it is $0$ on the shell where $\pi - w < \pi|z|^2 < \pi$. By @eq:nsqz-radial-orbits each solution is $z(t) = e^{-2\pi ig'(u)t}z(0)$ with $u = \pi|z(0)|^2$. If it is not constant, then $g'(u) \ne 0$ and $z(0) \ne 0$. For $0 < T \le 1$ the number $g'(u)T$ lies in $(-1, 0)$, so it is not an integer, and $z(T) \ne z(0)$. So $G$ is admissible, and $c_{HZ}(B^{2n}(1)) \ge m$. Hence
$$ \pi \le c_{HZ}(B^{2n}(1)) \le c_{HZ}(Z(1)) \le \pi . $$ {#eq:hofr-hz-normalized}
:::

The proof needs the theorem on closed orbits only for the cylinder. The case $n = 1$ is included, because @thm:nsqz-periodic holds for $n \ge 1$. For $n = 1$ more is true. Siburg proved in 1993 that the capacity of Hofer and Zehnder of a connected surface is its area [@siburg1993].

By @prop:hofr-ellipsoid the capacity of Hofer and Zehnder of $E(a, b)$ with $a \le b$ is $a$. This is the shortest period of a Reeb orbit on its boundary. So the function in @cor:hofr-fast-orbit and the flow on the boundary see the same number. In @sec:hofr-orbits this connection goes the other way: a finite capacity gives closed orbits.

@fig:hofr-transport shows the transport of @prop:hofr-hz-monotone. A symplectic map carries the levels of an admissible function to the levels of a new admissible function, and it carries the orbits along.

::: figure fig:hofr-transport {fig=g16-hofr-transport width=0.95}
(a) Six level circles of the radial admissible function $G$ on the disc $B^2(1)$. The function is constant on the inner dashed disc and $0$ outside the outer dashed circle. (b) The images of the same circles and of the dashed circles under the map $(q, p) \mapsto (q, p + \frac12q^2)$, which keeps the area. The six solid curves are levels of $K = G \circ \varphi^{-1}$, and each one is an orbit of $K$.
:::

::: check chk:hofr-hofer-zehnder
1. Let $n = 1$ and $H(z) = g(\pi|z|^2)$ with $g(u) = \frac12(2 - u)$ for $u$ near $1$. Find the least period of the orbit of $H$ on the circle $\pi|z|^2 = 1$.
2. Show that $c_{HZ}(U) \ge c_{HZ}(V)$ fails for $U = B^2(1)$ and $V = B^2(2)$, and find both numbers.
3. Which condition of @def:hofr-hz-capacity fails for the function $H = 1$ on a closed surface?
:::
