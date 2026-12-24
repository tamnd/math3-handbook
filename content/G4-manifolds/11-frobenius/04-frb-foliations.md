---
title: Foliations
---

The Frobenius theorem gives integral manifolds near each point. The spheres about $0$ show what happens when we glue them. Each sphere is an integral manifold of the planes $p^\perp$, it cannot be enlarged, and the spheres fill $\mathbb{R}^3 \setminus \{0\}$ without overlap. @fig:frb-spheres draws them. This section studies such decompositions of a manifold.

::: figure fig:frb-spheres {fig=g4-frb-spheres width=1.0}
The foliation of $\mathbb{R}^3 \setminus \{0\}$ by spheres. (a) Three spheres about $0$, cut open, with the planes $p^\perp$ at points of the middle sphere. (b) A flat chart in longitude $u$, latitude $v$ and radius $r$: it turns a piece of the three spheres into three parallel planes.
:::

## Leaves

::: definition def:frb-foliation (Foliation) {lean="none: this library has no foliations yet"}
A **foliation** of dimension $k$ of $M$ is a family of disjoint, connected, nonempty immersed submanifolds of dimension $k$, the **leaves of the foliation**, whose union is $M$, with this property. Each point of $M$ has a chart $(U, (x^i))$ in which each leaf meets $U$ in a union of slices $x^{k+1} = c^{k+1}, \dots, x^n = c^n$.
:::

The tangent planes of the leaves of a foliation form a distribution. The charts of the definition are flat for it, so it is involutive by @thm:frb-frobenius. The converse needs the largest integral manifolds.

::: definition def:frb-leaf (Leaf of a distribution) {lean="none: this library has no leaves of distributions yet"}
Let $\mathcal{D}$ be a distribution on $M$. A leaf of $\mathcal{D}$ is a connected integral manifold of $\mathcal{D}$ that contains each connected integral manifold of $\mathcal{D}$ that it meets.
:::

::: theorem thm:frb-global-frobenius (The global Frobenius theorem) {lean="none: the proof needs the Frobenius theorem, which Mathlib does not have"}
Let $\mathcal{D}$ be an involutive distribution of rank $k$ on $M$. Through each point of $M$ passes exactly one leaf of $\mathcal{D}$. The leaves are the leaves of a foliation of dimension $k$ of $M$, whose tangent planes are $\mathcal{D}$. Each leaf meets each flat chart in at most countably many slices.
:::

We state this without proof; see [@lee2013, Theorem 19.21]. The leaf through $p$ is the set of points that a piecewise smooth curve tangent to $\mathcal{D}$ joins to $p$. The work is to give this set a topology and a smooth structure, from the slices of the flat charts. A leaf is an immersed submanifold, as in @sec:sie-immersed, and it need not be embedded. The countability comes from the second countable topology of $M$.

::: proposition prop:frb-spheres-foliation (The spheres) {lean="none: the statement uses foliations, which this library has not defined yet"}
The leaves of the planes $\mathcal{D}_p = p^\perp$ on $\mathbb{R}^3 \setminus \{0\}$ are the spheres $S_r = \{ \lvert x \rvert = r \}$, $r > 0$. They form a foliation of dimension $2$.
:::

::: proof
The function $F(x) = \lvert x \rvert$ has $dF_p(v) = p \cdot v / \lvert p \rvert$, so it is a submersion with $\ker dF_p = \mathcal{D}_p$. By @thm:sie-regular-level-set each $S_r$ is an embedded submanifold with $T_pS_r = \mathcal{D}_p$, an integral manifold, and it is connected. Let $L$ be a leaf through $p \in S_r$. The derivative of $F$ along $L$ is $0$, since $dF$ vanishes on $\mathcal{D}$, and $L$ is connected, so $F$ is constant on $L$ and $L \subseteq S_r$. Since $S_r$ is a connected integral manifold that meets $L$, also $S_r \subseteq L$. By the rank theorem $F$ is the last coordinate of a chart near each point, and that chart is flat.
:::

::: proposition prop:frb-kronecker-leaves (The Kronecker foliation) {lean="none: the statement uses the leaves of a distribution, which this library has not defined yet"}
Let $\alpha \in \mathbb{R}$, and let $\mathcal{D}$ be the distribution on $T^2$ spanned by $X = \partial/\partial u + \alpha \, \partial/\partial v$, the kernel of $dv - \alpha \, du$. Its leaves are the images of the curves @eq:vff-kronecker.

1. If $\alpha$ is rational, each leaf is an embedded circle.
2. If $\alpha$ is irrational, each leaf is dense in $T^2$. It is the image of an injective immersion of $\mathbb{R}$, and it is not an embedded submanifold.
:::

::: proof
The image $L$ of a maximal integral curve $\gamma$ of $X$ is a connected integral manifold. Let $S$ be a connected integral manifold that meets $L$. The field $X$ is tangent to $S$, so it is a field on $S$ with no zero, and its integral curves in $S$ are integral curves of $X$ on $T^2$. So the set of points of $S$ on $L$ is open in $S$, and so is its complement. Since $S$ is connected, $S \subseteq L$. So $L$ is a leaf. If $\alpha = a/b$ in lowest terms, $\gamma$ has period $2\pi b$ and gives an injective immersion of the circle $\mathbb{R}/2\pi b\mathbb{Z}$. Its domain is compact, so it is an embedding. The rest is @prop:vff-kronecker, together with @prop:sie-dense-line after the change of scale $t \mapsto 2\pi t$.
:::

For an irrational slope the leaf through $p$ comes back near $p$ infinitely often. A flat chart at $p$ meets it in infinitely many slices, a countable set, as @thm:frb-global-frobenius allows.

## The Reeb foliation

On the solid cylinder $\{ x^2 + y^2 \le 1 \} \times \mathbb{R}$, with $r^2 = x^2 + y^2$, take the $1$-form
$$ \theta = (1 - r^2)^2 \, dz - 2 (x \, dx + y \, dy) . $$ {#eq:frb-reeb-form}
It has no zero: at $r = 1$ the second term is $-2r \, dr \ne 0$. With $d\theta = -4(1 - r^2)(x \, dx + y \, dy) \wedge dz$, each term of $\theta \wedge d\theta$ repeats $dz$ or $x \, dx + y \, dy$, so $\theta \wedge d\theta = 0$, and $\ker\theta$ is involutive. Inside the cylinder $\theta$ is a multiple of $dz - d\big( 1/(1 - r^2) \big)$. So the leaves inside are the graphs
$$ z = \frac{1}{1 - r^2} + c , \qquad r < 1 , $$ {#eq:frb-reeb-leaves}
cups that rise without bound near the wall. On the wall, $\ker\theta$ is the tangent plane of the cylinder, which is a leaf.

The form does not change under $z \mapsto z + 1$, so it passes to the solid torus $D^2 \times S^1$, with $z$ modulo $1$. This is the **Reeb foliation** of the solid torus. The boundary torus is one leaf. Each other leaf is a copy of the open disc, a plane, that winds around the torus infinitely often as it approaches the boundary leaf. @fig:frb-reeb draws the leaves.

::: figure fig:frb-reeb {fig=g4-frb-reeb width=1.0}
The Reeb foliation. (a) The section $y = 0$ of the solid cylinder: the curves $z = 1/(1 - x^2) + c$ for several $c$, and the two lines of the wall, which is a leaf. (b) Two leaves @eq:frb-reeb-leaves as surfaces in the solid cylinder, cut in half, with the wall drawn as a grid. The heights are drawn at a reduced scale. In the solid torus the cups wind around and approach the boundary torus.
:::

The sphere $S^3$ is the union of the two solid tori $\lvert z_1 \rvert \le \lvert z_2 \rvert$ and $\lvert z_1 \rvert \ge \lvert z_2 \rvert$ in $\mathbb{C}^2$, glued along the torus $\lvert z_1 \rvert = \lvert z_2 \rvert$. A Reeb foliation on each, with a suitable choice of the function $1/(1 - r^2)$, glues to a smooth foliation of $S^3$ by surfaces. Reeb found it in his thesis [@reeb1952]. Its leaves are one torus and planes.

::: check chk:frb-foliations
1. What are the leaves of $\ker dz$ on $\mathbb{R}^3 \setminus \{0\}$?
2. For $\alpha = 1/2$, how many times does a leaf of @prop:frb-kronecker-leaves go around in the direction of $u$ before it closes?
3. Check that $\theta$ of @eq:frb-reeb-form annihilates the fields $-y \, \partial/\partial x + x \, \partial/\partial y$ and $\partial/\partial z$ on the wall $r = 1$.
:::
