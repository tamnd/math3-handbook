---
title: Smooth maps
---

Chapter 1 gave a manifold its charts so that we can do calculus on it. The first use is to say when a function on a manifold is smooth, and when a map between two manifolds is smooth. The rule is the same in both cases: look at the map through charts, and ask whether the result is smooth in the sense of N2.

## Smooth maps in charts

Let $M$ be a smooth $m$-manifold and $N$ a smooth $n$-manifold. A map $F \colon M \to N$ is a set of points with no formula. A pair of charts $(U, \varphi)$ of $M$ and $(V, \psi)$ of $N$ turns it into a map between open sets of $\mathbb{R}^m$ and $\mathbb{R}^n$, which we can differentiate.

::: definition def:tgt-smooth-map (Smooth map)
Let $M$ and $N$ be smooth manifolds, of dimensions $m$ and $n$. A map $F \colon M \to N$ is a **smooth map** when each point $p \in M$ has a smooth chart $(U, \varphi)$ at $p$ and a smooth chart $(V, \psi)$ at $F(p)$ with $F(U) \subseteq V$ such that the local representative
$$ \hat{F} = \psi \circ F \circ \varphi^{-1} \colon \varphi(U) \to \psi(V) $$ {#eq:tgt-local-rep}
is smooth as a map between open sets of $\mathbb{R}^m$ and $\mathbb{R}^n$. A smooth map $f \colon M \to \mathbb{R}$, where $\mathbb{R}$ has the chart $\mathrm{id}$, is a **smooth function on a manifold**. The smooth functions on $M$ form the set $C^\infty(M)$.
:::

::: lean def:tgt-smooth-map
:::

@fig:tgt-smooth-in-charts draws the square of maps in @eq:tgt-local-rep. The map $F$ goes across the top, the charts go down, and $\hat{F}$ goes across the bottom. For a function $f$ the chart of $\mathbb{R}$ is the identity, and the local representative is $\hat{f} = f \circ \varphi^{-1}$.

::: figure fig:tgt-smooth-in-charts {fig=g4-tgt-smooth-in-charts width=1.0}
A smooth map in charts. (a) A patch $U$ about a point $p$ of $S^2$, with a grid of curves. (b) Its image $\varphi(U)$ in the stereographic chart $\varphi_N$. (c) The image of the grid under the local representative $\hat{F} = \psi \circ F \circ \varphi^{-1}$, for the rotation $F$ of $S^2$ by $\pi/3$ about the $x$-axis and $\psi = \varphi_N$. (d) The image $F(U)$ on the sphere. The map $F$ is smooth because the map from (b) to (c) is smooth.
:::

The definition asks for one pair of charts at each point. Does the answer depend on the pair? It does not, and the reason is the compatibility of the charts. Let $(U', \varphi')$ and $(V', \psi')$ be two other smooth charts at $p$ and $F(p)$ with $F(U') \subseteq V'$. Near $\varphi'(p)$,
$$ \psi' \circ F \circ \varphi'^{-1} = (\psi' \circ \psi^{-1}) \circ (\psi \circ F \circ \varphi^{-1}) \circ (\varphi \circ \varphi'^{-1}) . $$
The two outer maps are transition maps of smooth charts, and they are smooth. A composite of smooth maps between open sets of Euclidean spaces is smooth, by the [[chain-rule|chain rule]] of N2. So the local representative is smooth in one pair of charts at $p$ exactly when it is smooth in every pair. This is why Chapter 1 insisted on smoothly compatible charts.

The condition $F(U) \subseteq V$ asks for some care. If $F$ is continuous, we can shrink $U$ to $U \cap F^{-1}(V)$, an open set, and the condition holds. A smooth map is continuous: near $p$ it is $\psi^{-1} \circ \hat{F} \circ \varphi$, a composite of continuous maps. In practice we check that $F$ is continuous first, and then test the local representatives.

::: proposition prop:tgt-composition (Composites of smooth maps)
Let $F \colon M \to N$ and $G \colon N \to P$ be smooth maps. Then $G \circ F$ is smooth. The identity of $M$ is smooth, and each smooth chart $\varphi \colon U \to \varphi(U)$ is a smooth map with a smooth inverse.
:::

::: proof
Let $p \in M$. Take a chart $(W, \chi)$ at $G(F(p))$, a chart $(V, \psi)$ at $F(p)$ with $G(V) \subseteq W$, and a chart $(U, \varphi)$ at $p$ with $F(U) \subseteq V$. These exist by continuity, as above. Then
$$ \chi \circ (G \circ F) \circ \varphi^{-1} = (\chi \circ G \circ \psi^{-1}) \circ (\psi \circ F \circ \varphi^{-1}) $$
is a composite of smooth maps between open sets of Euclidean spaces, so it is smooth. For the identity, the local representative in the charts $\varphi$ and $\varphi$ is the identity of $\varphi(U)$. For a chart $\varphi$, give $U$ the chart $\varphi$ and $\varphi(U)$ the chart $\mathrm{id}$. Both local representatives of $\varphi$ and $\varphi^{-1}$ are then the identity of $\varphi(U)$.
:::

::: lean prop:tgt-composition
:::

The last statement says that, in the new language, a smooth chart is a smooth map with a smooth inverse. We now test the definition on the spaces of Chapter 1.

## Four examples

::: example ex:tgt-height (The height function of the sphere)
The height function $h(x, y, z) = z$ on $S^2$ is smooth. In the stereographic chart $\varphi_N$, with $\varphi_N^{-1}(\mathbf{u}) = \big( 2\mathbf{u}, s - 1 \big)/(s + 1)$ and $s = \lVert \mathbf{u} \rVert^2$ (@ex:smf-stereographic), the local representative is
$$ \hat{h}(\mathbf{u}) = h \circ \varphi_N^{-1}(\mathbf{u}) = \frac{s - 1}{s + 1} . $$ {#eq:tgt-height-north}
This is a quotient of polynomials with a denominator at least $1$, so it is smooth on $\mathbb{R}^2$. The chart $\varphi_N$ misses the north pole $N$. In $\varphi_S$, with $\varphi_S^{-1}(\mathbf{u}) = (2\mathbf{u}, 1 - s)/(1 + s)$, we get $\hat{h}(\mathbf{u}) = (1 - s)/(1 + s)$, which is smooth near $\mathbf{0} = \varphi_S(N)$.
:::

The level sets of $\hat{h}$ in @eq:tgt-height-north are the circles $s = \text{const}$: the circles of latitude seen in the plane. The same argument works for every polynomial $f(x, y, z)$, or more generally for every smooth function $f$ on an open set of $\mathbb{R}^3$ that contains $S^2$. The local representative $f \circ \varphi^{-1}$ is the composite of $f$ with the smooth map $\varphi^{-1}$ into $\mathbb{R}^3$. So the restriction of a smooth function of $\mathbb{R}^3$ to $S^2$ is smooth. The same holds for $S^n$, for $SO(3)$ in the space of matrices, and for each manifold whose charts have inverses that are smooth into the space around it.

::: example ex:tgt-inclusion (The inclusion of the sphere)
The inclusion $\iota \colon S^2 \to \mathbb{R}^3$ is smooth. With the chart $\mathrm{id}$ of $\mathbb{R}^3$, its local representative in $\varphi_N$ is $\varphi_N^{-1}$ itself, which is smooth. Its image is not open, so $\iota$ is not a diffeomorphism onto anything open. Chapter 3 calls such a map an embedding.
:::

::: example ex:tgt-quotient (The quotient map of the projective plane)
Let $\pi \colon S^2 \to \mathbb{R}P^2$, $\pi(\mathbf{x}) = [\mathbf{x}]$, be the quotient map of @def:smf-real-projective-space. It is smooth. Take the affine chart $\varphi_3[x : y : z] = (x/z, y/z)$ on $U_3 = \{ z \ne 0 \}$ (@eq:smf-affine-chart), and the chart $\varphi_N$ of $S^2$. On the open set $\{ s \ne 1 \}$, where $z \ne 0$,
$$ \hat{\pi}(\mathbf{u}) = \varphi_3 \circ \pi \circ \varphi_N^{-1}(\mathbf{u}) = \frac{2\mathbf{u}}{s - 1} . $$ {#eq:tgt-quotient-local}
This is smooth where $s \ne 1$. In general, $\varphi_i \circ \pi$ is the restriction to $S^2$ of the smooth map $\mathbf{x} \mapsto (x^j/x^i)_{j \ne i}$ on $\{ x^i \ne 0 \}$, so each local representative of $\pi$ is smooth.
:::

::: example ex:tgt-column (The rotation group acting on the north pole)
Let $F \colon SO(3) \to S^2$, $F(A) = A\mathbf{e}_3$, the image of the north pole. Its third column is a unit vector, so $F$ lands in $S^2$. It is the restriction of a linear map of the matrices. In a Cayley chart $c$ of $SO(3)$ (@prop:smf-cayley), $F \circ c^{-1}(\mathbf{w}) = (I - \hat{\mathbf{w}})(I + \hat{\mathbf{w}})^{-1}\mathbf{e}_3$ is smooth into $\mathbb{R}^3$, since the inverse of a matrix is a smooth function of its entries. Following it with a stereographic chart gives a smooth local representative. So $F$ is smooth. @sec:tgt-differential computes its differential at $I$.
:::

## Diffeomorphisms

::: definition def:tgt-diffeomorphism (Diffeomorphism)
A **diffeomorphism of manifolds** is a smooth map $F \colon M \to N$ that is a bijection and whose inverse $F^{-1} \colon N \to M$ is smooth. Two manifolds are **diffeomorphic** when there is a diffeomorphism between them.
:::

::: lean def:tgt-diffeomorphism
:::

For open sets of $\mathbb{R}^n$ with their identity charts, this is the [[diffeomorphism|diffeomorphism]] of N2. Diffeomorphic manifolds are the same for calculus. A diffeomorphism is a homeomorphism, and @prop:tgt-composition shows that the composite of two diffeomorphisms and the inverse of a diffeomorphism are diffeomorphisms. Each smooth chart $\varphi \colon U \to \varphi(U)$ is a diffeomorphism, by @prop:tgt-composition.

Here are some first examples. The rotations of $S^2$ are diffeomorphisms of $S^2$, since a rotation $A$ and its inverse $A^{\mathsf T}$ are linear maps of $\mathbb{R}^3$. The antipodal map $\mathbf{x} \mapsto -\mathbf{x}$ is a diffeomorphism of $S^2$ for the same reason. In stereographic charts it reads $\varphi_S \circ (-\mathrm{id}) \circ \varphi_N^{-1}(\mathbf{u}) = -\mathbf{u}$. The torus $S^1 \times S^1 \subseteq \mathbb{R}^4$ and the torus of revolution in $\mathbb{R}^3$ are diffeomorphic, by the map that sends the two angles of one to the two angles of the other.

Chapter 1 left a question about the line. The charts $\varphi(t) = t$ and $\psi(t) = t^3$ give two different maximal atlases on the set $\mathbb{R}$ (@prop:smf-cube-root). Let $\mathbb{R}_\psi$ be the line with the atlas of $\psi$, and $\mathbb{R}$ the line with the usual atlas.

::: proposition prop:tgt-cube-root (The two lines are diffeomorphic) {lean="none: this library has not stated it yet"}
The map $F \colon \mathbb{R}_\psi \to \mathbb{R}$, $F(t) = t^3$, is a diffeomorphism. So two different smooth structures on one set can give diffeomorphic manifolds.
:::

::: proof
The map $F$ is a bijection with the inverse $F^{-1}(t) = t^{1/3}$. In the charts $\psi$ and $\mathrm{id}$, its local representative is $\mathrm{id} \circ F \circ \psi^{-1}(s) = (s^{1/3})^3 = s$. The local representative of $F^{-1}$ in the charts $\mathrm{id}$ and $\psi$ is $\psi \circ F^{-1}(t) = (t^{1/3})^3 = t$. Both are the identity of $\mathbb{R}$, which is smooth.
:::

Note that $F$ is not the identity map of the set $\mathbb{R}$. The identity map $\mathbb{R}_\psi \to \mathbb{R}$ has the local representative $s \mapsto s^{1/3}$, which is not smooth at $0$. So the identity is a homeomorphism but not a diffeomorphism, while the map $t \mapsto t^3$ is a diffeomorphism. The two atlases are different, but the manifolds have the same properties.

Is every pair of smooth structures on one space diffeomorphic in this way? In low dimensions the answer is often yes. Milnor showed in 1956 that the answer is no in general [@milnor1956]. He built smooth $7$-manifolds that are homeomorphic to $S^7$ but not diffeomorphic to it, the first exotic spheres. Kervaire found in 1960 a topological manifold of dimension $10$ that has no smooth structure at all [@kervaire1960]. So a topological manifold may carry no smooth structure, one, or several that are not diffeomorphic. These results need tools far beyond this book, and we only state them.

::: check chk:tgt-smooth-maps
1. Write the height function $h(x, y, z) = z$ in the stereographic chart $\varphi_S$, and find the points where its gradient vanishes.
2. Is the map $\mathbb{R}_\psi \to \mathbb{R}_\psi$, $t \mapsto 2t$, smooth? Use the chart $\psi(t) = t^3$ on both sides.
3. Why is the map $S^2 \to \mathbb{R}P^2$ continuous? Use the topology of @def:smf-real-projective-space.
:::
