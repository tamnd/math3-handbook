---
title: Plane lattices and the crystallographic restriction
---

The vectors of the translations of the chessboard in @ex:wpg-chessboard are the points $(m, n)$ with $m + n$ even. The vectors $(2, 0)$ and $(0, 2)$ lie in this set, but they do not give all of it: $(1, 1)$ is no sum of their multiples. The vectors $(1, 1)$ and $(1, -1)$ do give all of it. In this section we study such sets of vectors, how to choose a good basis, and which rotations can map them onto themselves.

::: definition def:wpg-lattice (Plane lattice)
A **plane lattice** is a set $\Lambda = \mathbb{Z}\mathbf{u} + \mathbb{Z}\mathbf{v}$ of vectors, where $\mathbf{u}$ and $\mathbf{v}$ are linearly independent. The pair $\mathbf{u}, \mathbf{v}$ is a basis of $\Lambda$, and the parallelogram with the corners $0$, $\mathbf{u}$, $\mathbf{u} + \mathbf{v}$ and $\mathbf{v}$ is a [cell]{.idx} of $\Lambda$.
:::

::: lean def:wpg-lattice
:::

So $\mathbb{Z}^2$ is a plane lattice, and by @lem:wpg-discrete-translations so is the set $\Lambda$ of each discrete group with two independent translations. The set $\mathbb{Z}(1, 0) + \mathbb{Z}(\sqrt{2}, 0)$ is not a plane lattice: its vectors lie on one line and come arbitrarily close to $0$. As an abstract group a plane lattice is free abelian of rank $2$ (@def:fab-free-abelian).

If $\mathbf{u}', \mathbf{v}'$ is another basis, then $\mathbf{u}' = a\mathbf{u} + b\mathbf{v}$ and $\mathbf{v}' = c\mathbf{u} + d\mathbf{v}$ with integers $a, b, c, d$, and in the same way back. The two matrices of integers are inverse to each other, so their determinants are integers with product $1$, that is $ad - bc = \pm 1$. Hence the area $|\det(\mathbf{u}, \mathbf{v})|$ of a cell does not depend on the basis. It is the [area of the lattice]{.idx}.

The group of a lattice is $H(\Lambda) = \{A \in O(2) : A\Lambda = \Lambda\}$. It always contains $-I$. We write $C_n$ for the cyclic group of the $n$ rotation matrices $R_{2\pi k/n}$, and $D_n$ for a dihedral group of order $2n$, with these rotations and $n$ reflection matrices, as in @thm:ipl-leonardo.

::: definition def:wpg-reduced-basis (Reduced basis)
A **reduced basis** of a plane lattice is a basis $\mathbf{u}, \mathbf{v}$ with $\lVert \mathbf{u} \rVert \le \lVert \mathbf{v} \rVert$ and $2|\mathbf{u} \cdot \mathbf{v}| \le \lVert \mathbf{u} \rVert^2$.
:::

::: lean def:wpg-reduced-basis
:::

The basis $(1, 1)$, $(1, -1)$ of the chessboard lattice is reduced. The basis $(1, 0)$, $(1, 1)$ of $\mathbb{Z}^2$ is not, since $2 (1, 0) \cdot (1, 1) = 2 > 1$.

::: proposition prop:wpg-reduced-basis (Reduced bases) {lean="none: the proof is long and is left to a later pass"}
1. Each plane lattice has a reduced basis.
2. Let $\mathbf{u}, \mathbf{v}$ be a reduced basis. Then $\mathbf{u}$ is a shortest nonzero vector of $\Lambda$, and $\mathbf{v}$ is a shortest vector of $\Lambda$ that is not on the line $\mathbb{R}\mathbf{u}$. The vectors of $\Lambda$ off this line with the length $\lVert \mathbf{v} \rVert$ are $\pm\mathbf{v}$, together with $\pm(\mathbf{v} - \varepsilon\mathbf{u})$ if $2\mathbf{u} \cdot \mathbf{v} = \varepsilon \lVert \mathbf{u} \rVert^2$ with $\varepsilon = \pm 1$.
:::

::: proof
(1) Start from any basis, and swap $\mathbf{u}$ and $\mathbf{v}$ if $\mathbf{v}$ is shorter. Let $k$ be an integer nearest to $\mathbf{u} \cdot \mathbf{v} / \lVert \mathbf{u} \rVert^2$, and replace $\mathbf{v}$ by $\mathbf{v} - k\mathbf{u}$. This is again a basis, and now $|\mathbf{u} \cdot \mathbf{v}| \le \lVert \mathbf{u} \rVert^2 / 2$. If $\lVert \mathbf{v} \rVert \ge \lVert \mathbf{u} \rVert$, the basis is reduced. If not, swap and repeat. Each swap makes $\mathbf{u}$ strictly shorter, and a disc holds only finitely many vectors of $\Lambda$, so the process stops.

(2) Let $\mathbf{w} = a\mathbf{u} + b\mathbf{v}$ with integers $a$ and $b$. From $2|\mathbf{u} \cdot \mathbf{v}| \le \lVert \mathbf{u} \rVert^2$ we get
$$\lVert \mathbf{w} \rVert^2 = a^2 \lVert \mathbf{u} \rVert^2 + 2ab\, \mathbf{u} \cdot \mathbf{v} + b^2 \lVert \mathbf{v} \rVert^2 \ge (a^2 - |ab|) \lVert \mathbf{u} \rVert^2 + b^2 \lVert \mathbf{v} \rVert^2.$$
Let $b \ne 0$. If $|a| \ge |b|$, the right side is at least $b^2 \lVert \mathbf{v} \rVert^2$. If $|a| < |b|$, then $a^2 - |ab| \ge -b^2/4$ and $\lVert \mathbf{u} \rVert \le \lVert \mathbf{v} \rVert$ give at least $\frac{3}{4} b^2 \lVert \mathbf{v} \rVert^2$. In both cases $\lVert \mathbf{w} \rVert \ge \lVert \mathbf{v} \rVert$, with equality only if $|b| = 1$. For $b = \pm 1$ the bound reads $\lVert \mathbf{w} \rVert^2 \ge |a|(|a| - 1) \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2$, so equality needs $|a| \le 1$. For $|a| = 1$ it needs $2ab\, \mathbf{u} \cdot \mathbf{v} = -\lVert \mathbf{u} \rVert^2$, which is the case $\mathbf{w} = \pm(\mathbf{v} - \varepsilon\mathbf{u})$. If $b = 0$, then $\lVert \mathbf{w} \rVert = |a| \lVert \mathbf{u} \rVert$. So no nonzero vector is shorter than $\mathbf{u}$.
:::

::: example ex:wpg-reduce (A basis reduced by hand)
Take $\mathbf{u} = (5, 3)$ and $\mathbf{v} = (8, 5)$. Then $\mathbf{u} \cdot \mathbf{v} / \lVert \mathbf{u} \rVert^2 = 55/34$, so $k = 2$ and $\mathbf{v} - 2\mathbf{u} = (-2, -1)$. This is shorter than $\mathbf{u}$, so we swap: $\mathbf{u} = (-2, -1)$, $\mathbf{v} = (5, 3)$. Now the ratio is $-13/5$, $k = -3$ and $\mathbf{v} + 3\mathbf{u} = (-1, 0)$. Swap again: $\mathbf{u} = (-1, 0)$, $\mathbf{v} = (-2, -1)$. The ratio is $2$ and $\mathbf{v} - 2\mathbf{u} = (0, -1)$, which is not shorter than $\mathbf{u}$. The reduced basis $(-1, 0)$, $(0, -1)$ shows that the lattice is $\mathbb{Z}^2$. This agrees with $\det(\mathbf{u}, \mathbf{v}) = 25 - 24 = 1$.
:::

A reduced basis tells us the group of the lattice. @fig:wpg-lattices shows the five cases.

::: theorem thm:wpg-five-lattices (The five types of plane lattices) {lean="none: the proof is long and is left to a later pass"}
Let $\mathbf{u}, \mathbf{v}$ be a reduced basis of a plane lattice $\Lambda$. Then $H(\Lambda)$ is given by the table.

| Type | Reduced basis | $H(\Lambda)$ |
| --- | --- | --- |
| oblique | $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$ and $0 < 2\lvert \mathbf{u} \cdot \mathbf{v} \rvert < \lVert \mathbf{u} \rVert^2$ | $C_2$ |
| rectangular | $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$ and $\mathbf{u} \cdot \mathbf{v} = 0$ | $D_2$ |
| centred rectangular | $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$ and $2\lvert \mathbf{u} \cdot \mathbf{v} \rvert = \lVert \mathbf{u} \rVert^2$, or $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$ and $0 < 2\lvert \mathbf{u} \cdot \mathbf{v} \rvert < \lVert \mathbf{u} \rVert^2$ | $D_2$ |
| square | $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$ and $\mathbf{u} \cdot \mathbf{v} = 0$ | $D_4$ |
| hexagonal | $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$ and $2\lvert \mathbf{u} \cdot \mathbf{v} \rvert = \lVert \mathbf{u} \rVert^2$ | $D_6$ |

In the rectangular case $\Lambda$ has a basis of vectors on the mirrors of $H(\Lambda)$. In the centred rectangular case the vectors of $\Lambda$ on the mirrors span only a subgroup of index $2$.
:::

::: proof
Each $A$ in $H(\Lambda)$ keeps lengths, so it permutes the shortest nonzero vectors. We use the list of @prop:wpg-reduced-basis.

Let $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$. The shortest vectors are $\pm\mathbf{u}$, so each $A$ in $H(\Lambda)$ keeps the line $\mathbb{R}\mathbf{u}$. Then $A$ is $\pm I$ or $\pm\sigma$, where $\sigma$ is the reflection matrix that fixes $\mathbf{u}$. Since $\sigma\mathbf{u} = \mathbf{u}$ and
$$\sigma\mathbf{v} = \frac{2\,\mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{u} \rVert^2}\, \mathbf{u} - \mathbf{v},$$
$\sigma$ is in $H(\Lambda)$ exactly when $2\mathbf{u} \cdot \mathbf{v} / \lVert \mathbf{u} \rVert^2$ is an integer, that is $0$ or $\pm 1$. This gives $C_2$ in the oblique case and $D_2$ in the other two. The mirrors are $\mathbb{R}\mathbf{u}$ and the line perpendicular to it. If $\mathbf{u} \cdot \mathbf{v} = 0$, then $\mathbf{u}$ and $\mathbf{v}$ lie on them. If $2\mathbf{u} \cdot \mathbf{v} = \varepsilon \lVert \mathbf{u} \rVert^2$, then $a\mathbf{u} + b\mathbf{v}$ is perpendicular to $\mathbf{u}$ only if $a + \varepsilon b/2 = 0$, so $b$ is even. The vectors on the mirrors then lie in $\mathbb{Z}\mathbf{u} + 2\mathbb{Z}\mathbf{v}$.

Let $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$. If $2\mathbf{u} \cdot \mathbf{v} = \varepsilon \lVert \mathbf{u} \rVert^2$, the shortest vectors are $\pm\mathbf{u}$, $\pm\mathbf{v}$ and $\pm(\mathbf{v} - \varepsilon\mathbf{u})$: six vectors at angles of $60^\circ$, the corners of a regular hexagon. Each element of $H(\Lambda)$ is a symmetry of the hexagon, so $H(\Lambda) \subseteq D_6$. Each symmetry of the hexagon maps $\mathbf{u}$ and $\mathbf{v}$ to corners, which lie in $\Lambda$, so $H(\Lambda) = D_6$. If $\mathbf{u} \cdot \mathbf{v} = 0$, the shortest vectors $\pm\mathbf{u}$, $\pm\mathbf{v}$ are the corners of a square, and in the same way $H(\Lambda) = D_4$. Otherwise the shortest vectors $\pm\mathbf{u}$, $\pm\mathbf{v}$ are the corners of a rhombus that is not a square. Its symmetries are $\pm I$ and the reflections in the lines $\mathbb{R}(\mathbf{u} + \mathbf{v})$ and $\mathbb{R}(\mathbf{u} - \mathbf{v})$, and they keep $\Lambda$, so $H(\Lambda) = D_2$. The vector $a\mathbf{u} + b\mathbf{v}$ lies on these lines only if $a = \pm b$, and these vectors span $\mathbb{Z}(\mathbf{u} + \mathbf{v}) + \mathbb{Z}(\mathbf{u} - \mathbf{v})$, of index $2$.
:::

::: figure fig:wpg-lattices {fig=g2-wpg-lattices width=1}
The five types of plane lattices. In each panel two arrows show a reduced basis, and the shaded parallelogram is the cell it spans.
:::

::: definition def:wpg-lattice-type (Lattice type) {lean="none: the definition uses the group of the symmetries of a lattice, which this library has not defined yet"}
A plane lattice $\Lambda$ is oblique if $H(\Lambda) = C_2$, square if $H(\Lambda) = D_4$ and hexagonal if $H(\Lambda) = D_6$. If $H(\Lambda) = D_2$, it is rectangular when it has a basis of vectors on the two mirrors of $H(\Lambda)$, and centred rectangular when it has none. These are the five **lattice types**.
:::

The definition uses only $\Lambda$, and @thm:wpg-five-lattices reads the type from any reduced basis. The chessboard lattice of @ex:wpg-chessboard has the reduced basis $(1, 1)$, $(1, -1)$, so it is square. The lattice with the basis $(2, 0)$, $(1, 3)$ is centred rectangular: the basis is reduced, $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$ and $2\mathbf{u} \cdot \mathbf{v} = 4 = \lVert \mathbf{u} \rVert^2$.

Now the main restriction, the **crystallographic restriction**. A regular pentagon has a rotation of order $5$, but no lattice does.

::: theorem thm:wpg-crystallographic (Crystallographic restriction) {lean="none: the proof is long and is left to a later pass"}
If a rotation matrix $R_\theta$ maps a plane lattice $\Lambda$ onto itself, then the order of $R_\theta$ is $1$, $2$, $3$, $4$ or $6$.
:::

::: proof
Let $\mathbf{u}, \mathbf{v}$ be a basis of $\Lambda$. The vectors $R_\theta\mathbf{u}$ and $R_\theta\mathbf{v}$ lie in $\Lambda$, so the matrix $M$ of the linear map $R_\theta$ in the basis $\mathbf{u}, \mathbf{v}$ has integer entries. The trace does not depend on the basis, so $\operatorname{tr} M = \operatorname{tr} R_\theta = 2\cos\theta$ is an integer. Then $2\cos\theta$ is $-2$, $-1$, $0$, $1$ or $2$, and $\theta$ is a multiple of $2\pi$ or one of $\pm 2\pi/3$, $\pm\pi/2$, $\pm\pi/3$, $\pi$ up to a multiple of $2\pi$. The orders are $1$, $3$, $4$, $6$ and $2$.
:::

A second proof is geometric. Let $\mathbf{u}$ be a shortest nonzero vector of $\Lambda$ and let $\rho = R_\theta$ keep $\Lambda$. If $0 < \theta < \pi/3$, then $\rho\mathbf{u} - \mathbf{u}$ is a nonzero vector of $\Lambda$ of length $2\sin(\theta/2)\lVert \mathbf{u} \rVert < \lVert \mathbf{u} \rVert$. So no rotation by an angle less than $60^\circ$ keeps $\Lambda$, and this excludes the orders $n \ge 7$. For $n = 5$, the vector $\mathbf{u} + \rho^2\mathbf{u}$ has the length $2|\cos 72^\circ| \lVert \mathbf{u} \rVert < \lVert \mathbf{u} \rVert$. @fig:wpg-crystallographic shows both cases.

::: figure fig:wpg-crystallographic {fig=g2-wpg-crystallographic width=0.75}
Why no lattice has a rotation of order $5$ or $8$. Here $\mathbf{u}$ is a shortest vector of the lattice. (a) If the rotation $\rho$ by $72^\circ$ kept the lattice, then $\mathbf{u} + \rho^2\mathbf{u}$ would be a shorter vector of it. (b) If the rotation by $45^\circ$ kept it, then $\rho\mathbf{u} - \mathbf{u}$ would be a shorter vector of it.
:::

::: pitfall pit:wpg-unreduced-basis
Read the type of a lattice only from a reduced basis. The basis $(1, 0)$, $(1, 1)$ makes an angle of $45^\circ$ and has two different lengths, so it looks oblique. But it spans $\mathbb{Z}^2$, which is square. The theorem gives no information about a basis that is not reduced.
:::

::: check chk:wpg-lattices
1. Is the basis $(3, 0)$, $(1, 2)$ reduced? What is the type of its lattice?
2. What is the area of the lattice with the basis $(2, 1)$, $(1, 3)$?
3. Can a rotation by $90^\circ$ keep a hexagonal lattice?
:::
