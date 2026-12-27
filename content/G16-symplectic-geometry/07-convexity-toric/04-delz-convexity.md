---
title: The convexity theorem
---

The normal form of @sec:delz-normal-form and the theorem of @sec:delz-local-global give the convexity of the image. It remains to find its corners.

::: theorem thm:delz-convexity (Atiyah, Guillemin and Sternberg) {lean="none: Mathlib has no moment maps"}
Let a torus $T$ act on a compact connected symplectic manifold $(M, \omega)$ with a moment map $\mu \colon M \to \mathfrak{t}^*$.

1. Each fiber of $\mu$ is connected.
2. The set $M^T$ of the fixed points is not empty, and $\mu$ takes only finitely many values on it. The image $\mu(M)$ is the convex hull of these values.
3. Near $\mu(x)$ the image is equal to $\mu(x) + C_x$, where $C_x$ is the local cone @eq:delz-local-cone.
:::

This is the **Atiyah-Guillemin-Sternberg theorem** [@atiyah1982; @guilleminsternberg1982]. The set $\mu(M)$ is the **moment polytope** of the action. A *polytope* is the convex hull of a finite set.

::: proof
By @cor:delz-local-cone the map $\mu$ has local cones, and @thm:delz-local-global gives parts 1 and 3 and the convexity of $\Delta = \mu(M)$.

By @thm:delz-normal-form each fixed point has a neighborhood in which $\mu$ is constant on $M^T$. Since $M^T$ is closed in $M$, it is compact, so $\mu(M^T)$ is finite. Let $P$ be the convex hull of $\mu(M^T)$. Then $P \subseteq \Delta$.

Suppose that $\Delta$ has a point $p$ outside $P$. We choose $\xi \in \mathfrak{t}$ with $\langle v, \xi\rangle < \langle p, \xi\rangle$ for all $v \in P$. If $P = \emptyset$, any $\xi$ will do. Otherwise let $v_0$ be a point of $P$ with the least distance to $p$, and $\xi = p - v_0$ in coordinates. For $v \in P$ the segment from $v_0$ to $v$ lies in $P$ and does not come closer to $p$, so $\langle v - v_0, \xi\rangle \le 0$. This is the claim, since $\langle p - v_0, \xi\rangle > 0$.

Let $\Delta'$ be the set of the points of $\Delta$ where $\langle\,\cdot\,, \xi\rangle$ is largest. It is compact and convex. Let $e$ be its largest point in the lexicographic order of the coordinates. Then $e$ is not the midpoint of two other points $e \pm v$ of $\Delta$. Indeed both would lie in $\Delta'$, and one of them would be larger. Let $\mu(x) = e$. By part 3 the cone $C_x$ contains no line. But it contains the subspace $\mathfrak{h}^\circ$. So $\mathfrak{h}^\circ = 0$, and $\mathfrak{h} = \mathfrak{t}$. The stabilizer of $x$ is $T$, and $e \in P$. But $\langle e, \xi\rangle \ge \langle p, \xi\rangle$, so $e \notin P$, a contradiction. Hence $\Delta = P$. In particular $P$ is not empty.
:::

A point of $\Delta$ that is not the midpoint of two other points of $\Delta$ is called a *vertex*. The proof shows that all points over a vertex are fixed. But the value of a fixed point does not have to be a vertex, as @ex:delz-spheres will show.

::: corollary cor:delz-local-minimum (Local and global minima) {lean="none: Mathlib has no moment maps"}
In @thm:delz-convexity let $\xi \in \mathfrak{t}$ and $\mu_\xi = \langle\mu, \xi\rangle$. Each local minimum of $\mu_\xi$ is a global minimum, and each local maximum is a global maximum.
:::

::: proof
Let $x$ be a local minimum. Since $\mu \colon M \to \Delta$ is open by @thm:delz-local-global, $\langle a - \mu(x), \xi\rangle \ge 0$ for all $a \in \Delta$ close to $\mu(x)$. For any $a \in \Delta$ and small $s > 0$ the point $\mu(x) + s(a - \mu(x))$ is such a point. So $\langle a - \mu(x), \xi\rangle \ge 0$. For a maximum use $-\xi$.
:::

So a function with two local maxima of different heights is never a component of such a moment map.

## The hypotheses

*A moment map is needed.* The torus $T^2$ with $dq \wedge dp$ has the action of a circle by translations of $q$. It has no fixed point, and it has no moment map, because $dp$ is not exact.

*Compactness is needed.* The ring of @fig:delz-components is the image of a manifold that is not compact.

::: example ex:delz-spheres (Three spheres)
Let one circle act on $S^2 \times S^2 \times S^2$ by rotation of all factors, and let the areas be $1$, $2$ and $4$. The moment map is $h_1 + h_2 + h_3$ with $h_1 \in [0, 1]$, $h_2 \in [0, 2]$ and $h_3 \in [0, 4]$. The eight fixed points have the values $0, 1, \dots, 7$, and the image is $[0, 7]$. Only the first and the last value are vertices. For the action of $T^3$ the image is a box with eight vertices.
:::

If a subtorus $T' \subseteq T$ acts, its moment map is $\mu$ followed by the projection $\mathfrak{t}^* \to (\mathfrak{t}')^*$. So its polytope is the projection of $\Delta$. The projected vertices can be vertices or inner points, as the example shows.

## Groups that are not commutative

Let a compact connected group $G$ act on a compact connected $M$ with an equivariant moment map. The image in $\mathfrak{g}^*$ is a union of coadjoint orbits, and it is not convex in general. A coadjoint sphere in $\mathfrak{su}(2)^*$ is an example. The right question is which orbits occur. We state the answer without proof. If each orbit is recorded by its point in a fixed Weyl chamber, the recorded points form a convex polytope. For holomorphic actions on Kähler manifolds Guillemin and Sternberg proved this in 1982 and 1984 [@guilleminsternberg1982; @guilleminsternberg1984]. Kirwan proved the general case in 1984 [@kirwan1984]. For $G = U(n)$ the record of a Hermitian matrix is its ordered list of eigenvalues.

::: check chk:delz-convexity
1. A circle acts on a compact connected $M$ with a moment map that is not constant. Why are there at least two fixed points?
2. What are the image and the fixed points for the action of $T^2$ on $\mathbb{C}P^2$ in @ex:momt-cpn-simplex?
3. Which step of the proof of part 2 uses the convexity of $\Delta$?
:::
