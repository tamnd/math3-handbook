---
title: Singular homology
---

Simplicial homology needs a cut of the space into simplices, and it is not clear that two cuts give the same groups. Singular homology takes all maps of simplices into the space at once. It needs no choice, so it is an invariant of the space from the start, and continuous maps act on it. The price is size: the chain groups are free on uncountable sets, and we cannot compute with them directly.

## Singular chains

::: definition def:shom-singular (Singular homology)
Let $X$ be a space. A **singular simplex** of dimension $n$ in $X$ is a map $\sigma \colon \Delta^n \to X$. The free abelian group $C_n(X)$ with the singular $n$-simplices as a basis is the group of **singular chains** of degree $n$. The boundary of a singular simplex is
$$ \partial \sigma = \sum_{i=0}^{n} (-1)^i \, \sigma \circ \delta_i , $$ {#eq:shom-singular-boundary}
extended to chains by linearity, and $C_n(X) = 0$ for $n < 0$. The **singular homology** of $X$ is $H_n(X) = H_n(C(X))$.
:::

::: lean def:shom-singular
:::

Here a map is a continuous function, as in Chapter 1. The singular simplex need not be injective: a constant map $\Delta^n \to X$ is a singular simplex. The sets $X_n$ of singular $n$-simplices, with $d_i \sigma = \sigma \circ \delta_i$, satisfy @eq:shom-delta-identity. Indeed for $i < j$, @eq:shom-face-identity gives
$$ d_i d_j \sigma = \sigma \circ \delta_j \circ \delta_i = \sigma \circ \delta_i \circ \delta_{j-1} = d_{j-1} d_i \sigma . $$
So @prop:shom-dd gives $\partial \partial = 0$, and $C(X)$ is a chain complex.

A singular $1$-simplex is a path. We identify $\Delta^1$ with $I = [0, 1]$ by $(1 - s, s) \leftrightarrow s$. Then $\delta_0$ sends the point $\Delta^0$ to $e_1 = 1$ and $\delta_1$ sends it to $e_0 = 0$. So a path $f$ from $x$ to $y$ has the boundary $\partial f = y - x$, where we write a point for the singular $0$-simplex with that value. A loop is a $1$-cycle. A singular $2$-simplex $\tau$ has the three edges $\tau \circ \delta_0$, $\tau \circ \delta_1$ and $\tau \circ \delta_2$, which are paths from $\tau(e_1)$ to $\tau(e_2)$, from $\tau(e_0)$ to $\tau(e_2)$ and from $\tau(e_0)$ to $\tau(e_1)$.

## Induced maps

Let $f \colon X \to Y$ be a map. It sends each singular simplex $\sigma$ in $X$ to the singular simplex $f \circ \sigma$ in $Y$. Extend this by linearity to $f_\sharp \colon C_n(X) \to C_n(Y)$.

::: lemma lem:shom-functor (Maps act on homology)
The map $f_\sharp$ is a chain map. So $f$ induces homomorphisms $f_* \colon H_n(X) \to H_n(Y)$. For maps $f \colon X \to Y$ and $g \colon Y \to Z$ we have $(g \circ f)_* = g_* \circ f_*$, and $(\mathrm{id}_X)_* = \mathrm{id}$.
:::

::: proof
For a singular simplex $\sigma$,
$$ \partial f_\sharp \sigma = \sum_i (-1)^i f \circ \sigma \circ \delta_i = f_\sharp \partial \sigma . $$
So $f_\sharp$ is a chain map, and @prop:shom-chain-map-homology gives $f_*$. Also $(g \circ f)_\sharp = g_\sharp \circ f_\sharp$ and $(\mathrm{id}_X)_\sharp = \mathrm{id}$ hold on each simplex, hence on chains, and they pass to homology by @prop:shom-chain-map-homology.
:::

::: lean lem:shom-functor
:::

So homeomorphic spaces have isomorphic homology groups: if $f$ has the inverse $g$, then $g_* f_* = \mathrm{id}$ and $f_* g_* = \mathrm{id}$. In the language of categories, $H_n$ is a functor from spaces to abelian groups, as $\pi_1$ is a functor from pointed spaces to groups (@def:fgrp-induced).

## Path components

The image of a singular simplex is path connected, since $\Delta^n$ is convex. So it lies in one path component of $X$ (@def:tcon-path-component). This splits the chain complex.

::: lemma lem:shom-components (Homology splits over path components) {lean="none: this library has not stated it yet"}
Let $X_\alpha$ be the path components of $X$, and $i_\alpha \colon X_\alpha \to X$ the inclusions. Then the maps $(i_\alpha)_*$ give an isomorphism
$$ \bigoplus_\alpha H_n(X_\alpha) \cong H_n(X) . $$
:::

::: proof
Each singular simplex in $X$ lies in exactly one $X_\alpha$, so $C_n(X) = \bigoplus_\alpha C_n(X_\alpha)$. The boundary of a simplex in $X_\alpha$ is a chain in $X_\alpha$, so $\partial$ preserves the splitting. Cycles and boundaries split in the same way, and so does their quotient.
:::

::: theorem thm:shom-h0 (Homology in degree zero)
For each space $X$, $H_0(X)$ is the free abelian group with one basis element for each path component of $X$. Two points have the same class in $H_0(X)$ exactly when they lie in the same path component.
:::

::: proof
By @lem:shom-components we may assume that $X$ is path connected and not empty. Each $0$-chain is a cycle, since $C_{-1}(X) = 0$. Define $\varepsilon \colon C_0(X) \to \mathbb{Z}$ by $\varepsilon(\sum_x m_x x) = \sum_x m_x$. It is onto. For a path $f$ we get $\varepsilon(\partial f) = \varepsilon(y - x) = 0$, so $B_0(X) \subseteq \ker \varepsilon$.

Fix a point $x_0$. For each point $x$ choose a path $\gamma_x$ from $x_0$ to $x$. A chain $c = \sum_x m_x x$ in $\ker \varepsilon$ is
$$ c = \sum_x m_x x - \Big( \sum_x m_x \Big) x_0 = \sum_x m_x (x - x_0) = \partial \Big( \sum_x m_x \gamma_x \Big) . $$
So $\ker \varepsilon = B_0(X)$, and $\varepsilon$ induces an isomorphism $H_0(X) \cong \mathbb{Z}$, which sends the class of each point to $1$.
:::

::: lean thm:shom-h0
:::

For example, a set of three points with the discrete topology has three path components, so $H_0 \cong \mathbb{Z}^3$. The topologist's sine curve of G1 is connected but has two path components, so $H_0 \cong \mathbb{Z}^2$. Homology sees path components, not components.

## The homology of a point

::: theorem thm:shom-point (The homology of a point)
For a one point space $P$, $H_0(P) \cong \mathbb{Z}$ and $H_n(P) = 0$ for $n \ne 0$.
:::

::: proof
In each degree $n \ge 0$ there is exactly one singular simplex, the constant map $\sigma_n$. So $C_n(P) = \mathbb{Z} \sigma_n$. Each face of $\sigma_n$ is $\sigma_{n-1}$, so
$$ \partial \sigma_n = \sum_{i=0}^{n} (-1)^i \sigma_{n-1} = \begin{cases} \sigma_{n-1} & n \ge 2 \text{ even} , \\ 0 & n \text{ odd} . \end{cases} $$
The complex is
$$ \cdots \xrightarrow{\ 1\ } \mathbb{Z} \xrightarrow{\ 0\ } \mathbb{Z} \xrightarrow{\ 1\ } \mathbb{Z} \xrightarrow{\ 0\ } \mathbb{Z} \to 0 , $$
with $\partial_1 = 0$, $\partial_2 = 1$, $\partial_3 = 0$, and so on. For odd $n$ we get $\ker \partial_n = \mathbb{Z}$ and $\operatorname{im} \partial_{n+1} = \mathbb{Z}$, so $H_n = 0$. For even $n \ge 2$ we get $\ker \partial_n = 0$. In degree $0$, $\ker \partial_0 = \mathbb{Z}$ and $\operatorname{im} \partial_1 = 0$, so $H_0 = \mathbb{Z}$.
:::

::: lean thm:shom-point
:::

## Reduced homology

The group $\mathbb{Z}$ in degree $0$ of a point is a nuisance: a space has trivial homology in all degrees only if it is empty. Reduced homology removes it.

::: definition def:shom-reduced (Reduced homology) {lean="none: Mathlib has singular homology, but not reduced homology"}
Let $X$ be a nonempty space. The augmented chain complex $\tilde{C}(X)$ agrees with $C(X)$ in each degree $n \ne -1$, and it has $\tilde{C}_{-1}(X) = \mathbb{Z}$, with the augmentation $\varepsilon \colon C_0(X) \to \mathbb{Z}$, $\varepsilon(\sum m_x x) = \sum m_x$, as $\partial_0$. Its homology is the **reduced homology** $\tilde{H}_n(X)$ of $X$.
:::

The complex is a chain complex, since $\varepsilon \partial_1 = 0$ by the proof of @thm:shom-h0. It differs from $C(X)$ only in degrees $0$ and $-1$. So $\tilde{H}_n(X) = H_n(X)$ for $n \ge 1$, and $\tilde{H}_0(X) = \ker \varepsilon / B_0(X)$. The map $\varepsilon$ is onto, so $\tilde{H}_{-1}(X) = 0$. The sequence $0 \to \tilde{H}_0(X) \to H_0(X) \to \mathbb{Z} \to 0$ is exact, and it splits since $\mathbb{Z}$ is free: the class of one point maps to $1$. So
$$ H_0(X) \cong \tilde{H}_0(X) \oplus \mathbb{Z} . $$
By @thm:shom-h0, $\tilde{H}_0(X)$ is free of rank one less than the number of path components. By @thm:shom-point, $\tilde{H}_n(P) = 0$ for all $n$. A map $f \colon X \to Y$ has $\varepsilon \circ f_\sharp = \varepsilon$, so it induces maps on reduced homology as well.

## The singular simplicial set

The sets $X_n$ of singular simplices with the face maps $d_i$ form a Delta complex $S(X)$. They carry more structure. The map $s_i \colon \Delta^{n+1} \to \Delta^n$ that adds the coordinates at the places $i$ and $i + 1$ gives degeneracy maps $\sigma \mapsto \sigma \circ s_i$ from $X_n$ to $X_{n+1}$. Sets with face and degeneracy maps that satisfy the identities of these maps form a simplicial set, and $S(X)$ is the singular simplicial set of $X$. F6 studies simplicial sets as functors on a category of finite ordered sets.

The space $|S(X)|$ of the Delta complex $S(X)$ has one $n$-simplex for each map $\Delta^n \to X$. The maps $\sigma$ themselves define a map $|S(X)| \to X$, $[\sigma, t] \mapsto \sigma(t)$. One can show that it induces isomorphisms on all homotopy groups, so that each space is, up to such maps, the space of a Delta complex.

A second bridge between spaces and complexes is the nerve of an open cover. Let $\mathcal{U}$ be an open cover of $X$. Its nerve is the simplicial complex on the set $\mathcal{U}$ whose simplices are the finite nonempty families with a common point. For example, cover $S^1$ by three open arcs, each pair of which meets but with no common point of all three. The nerve is the boundary of a triangle, a circle. Let the cover be finite, and let $X$ be paracompact, for example a metric space. When all nonempty finite intersections of the sets of the cover are contractible, the space of the nerve has the homotopy type of $X$. This is the nerve theorem, which we quote [@hatcher2002, Corollary 4G.3]. F6 returns to nerves of categories.

::: check chk:shom-singular
1. Let $\sigma \colon \Delta^2 \to X$ be constant with the value $x$. Compute $\partial \sigma$.
2. What is $H_0$ of the subspace $\{ 0 \} \cup [1, 2] \cup \{ 1/n : n \ge 2 \}$ of $\mathbb{R}$? Give its rank as a cardinal.
3. Let $X$ be the union of two disjoint circles. What is $\tilde{H}_0(X)$?
:::
