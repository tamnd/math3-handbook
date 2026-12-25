---
title: The tangent bundle
---

Each point of $M$ has its own tangent space. A vector field, the subject of Chapter 5, picks one tangent vector at each point, and we want to say when it does so smoothly. For this we gather all the tangent spaces into one manifold, the tangent bundle.

## The set and its charts

::: definition def:tgt-tangent-bundle (Tangent bundle)
The **tangent bundle** of a smooth manifold $M$ is the disjoint union of its tangent spaces,
$$ TM = \bigsqcup_{p \in M} T_pM = \{ (p, v) : p \in M , \ v \in T_pM \} , $$
with the projection $\pi \colon TM \to M$, $\pi(p, v) = p$. The fibre $\pi^{-1}(p)$ is the tangent space $T_pM$.
:::

::: lean def:tgt-tangent-bundle
:::

We often write $v$ for $(p, v)$ when $p$ is clear. A chart gives coordinates on the part of $TM$ above it. Let $(U, \varphi) = (x^i)$ be a smooth chart of $M$. Each $v \in T_pM$ with $p \in U$ has the components $v^i = v(x^i)$ of @eq:tgt-components. Define
$$ \tilde{\varphi} \colon \pi^{-1}(U) \to \varphi(U) \times \mathbb{R}^n , \qquad \tilde{\varphi}\Big( p, \sum_{i=1}^n v^i \frac{\partial}{\partial x^i}\Big|_p \Big) = \big( x^1(p), \dots, x^n(p), v^1, \dots, v^n \big) . $$ {#eq:tgt-natural-chart}
This is the natural chart of $TM$ for the chart $(U, \varphi)$. It is a bijection, since the coordinate tangent vectors form a basis of each $T_pM$.

::: theorem thm:tgt-tangent-bundle (The tangent bundle is a manifold)
Let $M$ be a smooth $n$-manifold. Then $TM$ has exactly one topology and smooth structure in which the natural charts @eq:tgt-natural-chart are smooth charts. With them $TM$ is a smooth manifold of dimension $2n$, and $\pi \colon TM \to M$ is smooth.
:::

::: proof
We check the conditions of the chart lemma (@thm:smf-chart-lemma) for the natural charts of all smooth charts of $M$.

1. Each $\tilde{\varphi}$ is one to one, with the open image $\varphi(U) \times \mathbb{R}^n$ in $\mathbb{R}^{2n}$.
2. For two charts, $\tilde{\varphi}\big( \pi^{-1}(U) \cap \pi^{-1}(V) \big) = \varphi(U \cap V) \times \mathbb{R}^n$, which is open.
3. Let $\tau = \psi \circ \varphi^{-1}$ be the transition map of two charts $(x^i)$ and $(\tilde{x}^j)$. By @eq:tgt-change-components the components change by the Jacobian matrix of $\tau$, so
$$ \tilde{\psi} \circ \tilde{\varphi}^{-1}(\mathbf{x}, \mathbf{v}) = \big( \tau(\mathbf{x}), \, D\tau(\mathbf{x}) \mathbf{v} \big) . $$ {#eq:tgt-bundle-transition}
The entries of $D\tau(\mathbf{x})$ are smooth in $\mathbf{x}$, so this map is smooth.
4. $M$ is covered by countably many chart domains, since it is second countable, and their preimages cover $TM$.
5. Let $\xi \ne \eta$ in $TM$. If $\pi(\xi) = \pi(\eta)$, one chart domain contains both. If not, $M$ is Hausdorff, so $\pi(\xi)$ and $\pi(\eta)$ lie in disjoint chart domains $U$ and $V$, and then $\pi^{-1}(U)$ and $\pi^{-1}(V)$ are disjoint.

So $TM$ is a topological $2n$-manifold, and the natural charts form a smooth atlas. In the natural chart and $\varphi$, the local representative of $\pi$ is $(\mathbf{x}, \mathbf{v}) \mapsto \mathbf{x}$, which is smooth.
:::

::: lean thm:tgt-tangent-bundle
:::

The transition map @eq:tgt-bundle-transition is linear on each fibre. It moves the base point by $\tau$ and the vector by the matrix $D\tau(\mathbf{x})$. This is the pattern of a vector bundle, which Chapter 6 defines in general.

For an open set $U \subseteq \mathbb{R}^n$, the identity chart gives one natural chart, and $TU = U \times \mathbb{R}^n$. A point of $TU$ is a base point with an arrow at it.

## Circles and spheres

::: example ex:tgt-circle-bundle (The tangent bundle of the circle)
$TS^1$ is diffeomorphic to the cylinder $S^1 \times \mathbb{R}$. For $p = (\cos\theta, \sin\theta)$, let $\partial_\theta|_p$ be the velocity at $0$ of the curve $t \mapsto (\cos(\theta + t), \sin(\theta + t))$. It does not depend on the choice of $\theta$. In an angle chart, the inverse of $\theta \mapsto (\cos\theta, \sin\theta)$ on an open interval of length less than $2\pi$, this vector is the coordinate tangent vector $\partial/\partial\theta$. Define
$$ F \colon S^1 \times \mathbb{R} \to TS^1 , \qquad F(p, t) = \big( p, \, t \, \partial_\theta|_p \big) . $$
In an angle chart on $S^1$ and its natural chart on $TS^1$, the local representative of $F$ is $(\theta, t) \mapsto (\theta, t)$. So $F$ and its inverse are smooth, and $F$ is a diffeomorphism.
:::

@fig:tgt-tangent-bundle shows the picture. The tangent lines of the circle in the plane cross each other. In $TS^1$ they are disjoint, and turning each one to stand upright at its point makes them the rulings of a cylinder.

::: figure fig:tgt-tangent-bundle {fig=g4-tgt-tangent-bundle width=1.0}
The tangent bundle of the circle. (a) The circle in the plane with its tangent lines at twelve points, each marked with the vector $\partial_\theta$; the lines cross each other in the plane. (b) The same lines turned upright, as the fibres of $TS^1 = S^1 \times \mathbb{R}$. The points of each fibre carry the vectors $t \, \partial_\theta$, at the height $t$, and one vector field is drawn as a curve on the cylinder.
:::

For $S^2$ there is no such product picture. By @prop:tgt-level-set, $TS^2$ is the set of pairs $(\mathbf{p}, \mathbf{v}) \in \mathbb{R}^3 \times \mathbb{R}^3$ with $\lVert \mathbf{p} \rVert = 1$ and $\mathbf{p} \cdot \mathbf{v} = 0$, a $4$-manifold in $\mathbb{R}^6$. A diffeomorphism $S^2 \times \mathbb{R}^2 \to TS^2$ that is linear on the fibres would give two vector fields on $S^2$ that are independent at each point. Chapter 10 proves that every vector field on $S^2$ vanishes somewhere, so there is no such map. The tangent bundle of $S^2$ is twisted in a way that the tangent bundle of $S^1$ is not.

## The global differential

The differentials of a smooth map at all points fit together.

::: proposition prop:tgt-global-differential (The global differential)
Let $F \colon M \to N$ be smooth. The map $dF \colon TM \to TN$, $dF(p, v) = \big( F(p), dF_p(v) \big)$, is smooth, and $d(G \circ F) = dG \circ dF$ for smooth $G \colon N \to P$.
:::

::: proof
In natural charts, by @eq:tgt-differential-coordinates, the local representative of $dF$ is
$$ (\mathbf{x}, \mathbf{v}) \mapsto \big( \hat{F}(\mathbf{x}), \, D\hat{F}(\mathbf{x}) \mathbf{v} \big) , $$
which is smooth, since the entries of $D\hat{F}(\mathbf{x})$ are smooth. The composite rule is @thm:tgt-chain-rule at each point.
:::

::: lean prop:tgt-global-differential
:::

For example, the differential of the inclusion $\iota \colon S^2 \to \mathbb{R}^3$ is the map $TS^2 \to T\mathbb{R}^3 = \mathbb{R}^3 \times \mathbb{R}^3$ that sends $(\mathbf{p}, v)$ to $(\mathbf{p}, d\iota_{\mathbf{p}}(v))$. Its image is the set of pairs above, and this is the sense in which $TS^2$ is a set of $\mathbb{R}^6$. The differential of a rotation $A$ of $S^2$ is $(\mathbf{p}, \mathbf{v}) \mapsto (A\mathbf{p}, A\mathbf{v})$.

The tangent bundle of a manifold of dimension $n$ has dimension $2n$, and we can only draw it for $n = 1$. For $n = 2$ we draw a plane at each point, as in @fig:tgt-opening, and remember that the planes do not meet in $TM$.

::: check chk:tgt-tangent-bundle
1. Write the transition map @eq:tgt-bundle-transition of $T\mathbb{R}^2$ for the Cartesian chart and the polar chart, at the point with $r = 2$, $\theta = 0$.
2. Is the zero section $p \mapsto (p, 0)$ a smooth map $M \to TM$? Use a natural chart.
3. What is the dimension of $T(TM)$?
:::
