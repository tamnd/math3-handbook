---
title: Moving points
---

Darboux's theorem says that any two points of symplectic manifolds of the same dimension have neighborhoods that look the same. Now both points lie in one connected manifold $M$. We show that a symplectomorphism of $M$ moves one point to the other, and that it can be built from Hamiltonian flows.

If $H$ is a function on $M$ with compact support, then $X_H$ is $0$ outside a compact set. So its flow $\varphi_H^t$ exists for all times, and each $\varphi_H^t$ is a symplectomorphism (@thm:dfm-hamiltonian-flow). Let $\mathcal{G}(M)$ be the set of all finite products of maps $\varphi_H^1$ with functions $H$ of compact support. It is a group, because the inverse of $\varphi_H^1$ is $\varphi_{-H}^1$. Chapter 3 studies such maps.

::: theorem thm:darb-transitive (Moving finitely many points) {lean="none: Mathlib has no symplectic manifolds and no Hamiltonian flows on manifolds"}
Let $(M, \omega)$ be a connected symplectic manifold of dimension $2n \ge 2$. Let $x_1, \dots, x_k$ be $k$ different points of $M$, and let $y_1, \dots, y_k$ also be $k$ different points of $M$. Then there is a $\varphi \in \mathcal{G}(M)$ with $\varphi(x_i) = y_i$ for $i = 1, \dots, k$.
:::

::: proof
*A short move.* Let $x \in M$, and take a Darboux chart that maps a neighborhood of $x$ onto a ball $B^{2n}(r)$ and $x$ to $0$. We claim that $\mathcal{G}(M)$ moves $x$ to each point of this neighborhood. Let $u \in B^{2n}(r)$. The linear function $\ell(z) = \omega_0(u, z)$ satisfies $\omega_0(u, \cdot) = d\ell$, so its Hamiltonian field is the constant field $u$. Let $\chi$ be a smooth function with compact support in $B^{2n}(r)$ that is $1$ on a neighborhood of the closed ball of radius $|u|$ (@prop:pou-cutoff). The function $\chi\ell$, continued by $0$, is a function $H$ on $M$ with compact support. On the segment from $0$ to $u$ its field is $u$. So the curve $tu$, $0 \le t \le 1$, is a curve of the flow, and $\varphi_H^1$ takes $x$ to the point with the coordinates $u$.

*One point.* Call two points equivalent when an element of $\mathcal{G}(M)$ takes one to the other. This is an equivalence relation, because $\mathcal{G}(M)$ is a group. By the first step the classes are open. The complement of a class is a union of classes, so it is open too. Since $M$ is connected, there is one class.

*Removing points.* Let $Y \subset M$ be a finite set. We show that $M \setminus Y$ is connected. It is enough to remove one point $y$. Suppose that $M \setminus \{ y \}$ is the union of two disjoint open sets $A$ and $A'$. Let $V$ be a neighborhood of $y$ that is a ball in a chart. Since the dimension is at least $2$, $V \setminus \{ y \}$ is connected, so it lies in one of the sets, say in $A$. Then $A \cup V$ and $A'$ are open and disjoint, and their union is $M$. So $A'$ is empty.

*The induction.* For $k = 1$ the theorem is proved. For $k > 1$ choose a $\varphi' \in \mathcal{G}(M)$ with $\varphi'(x_i) = y_i$ for $i < k$. Let $x' = \varphi'(x_k)$. This point is different from $y_1, \dots, y_{k-1}$. The manifold $M' = M \setminus \{ y_1, \dots, y_{k-1} \}$ is connected and symplectic, and it contains $x'$ and $y_k$. By the case of one point there is a $\varphi'' \in \mathcal{G}(M')$ with $\varphi''(x') = y_k$. The functions that define $\varphi''$ have compact support in $M'$. Continued by $0$, they are functions on $M$, and their flows fix $y_1, \dots, y_{k-1}$. So $\varphi = \varphi'' \circ \varphi'$ has the values that we want.
:::

@fig:darb-chain shows the proof: the group moves a point through a finite chain of charts. The number of maps is finite, but it depends on the points and on the size of the charts. Nothing here controls the energy that the motion needs. Chapter 11 measures it.

::: figure fig:darb-chain {fig=g16-darb-chain width=0.9}
A chain of Darboux charts from $x$ to $y$. In each chart a Hamiltonian flow with compact support moves the point along a segment. The product of the maps takes $x$ to $y$. It fixes the point $y_1$, which lies outside the supports.
:::

The theorem holds for surfaces as well as in higher dimensions. Its proof uses the dimension only when it removes points. A circle without two points is not connected.

::: example ex:darb-two-points (Two points of the sphere)
On $(S^2, \sigma)$ the rotations around the axis are the flow of the height $h$, up to the sign of the time. A rotation around a suitable axis moves any point to any other point, but it keeps distances. So rotations cannot move a pair of near points to a pair of points at a large distance. By @thm:darb-transitive an area-preserving map can do this, for $k$ points at a time and for any $k$. So no function of finitely many points, except the test whether they are equal, is kept by all symplectomorphisms.
:::

What can be an invariant then? Not a point, not a finite set of points, not a neighborhood that may be as small as we like. The next candidates are sets of a given size, such as a ball of a given radius, and submanifolds. The orbits of a Hamiltonian system are another candidate. They are the subjects of the rest of the volume.

::: check chk:darb-transitive
1. Which function $H$ on $\mathbb{R}^2$ has the constant field $u = (a, b)$ in the coordinates $(q, p)$?
2. Let $M$ have two components that are symplectomorphic. Is a point of the first component moved to a point of the second by $\mathcal{G}(M)$, or by $\operatorname{Symp}(M, \omega)$?
3. Find a compactly supported function whose flow moves $0$ to $(3, 0)$ in $\mathbb{R}^2$ inside the ball of radius $4$.
:::
