---
title: Products and coverings
---

The torus is $S^1 \times S^1$, and the line $\mathbb{R}$ covers each factor. A map of a cube into the torus is a pair of maps into circles, and a map of a cube into a circle lifts to the line, which is contractible. So we expect $\pi_n(T^2) = 0$ for $n \ge 2$. This section proves the two facts behind this: homotopy groups take products to products, and a covering does not change $\pi_n$ for $n \ge 2$.

## Products

Let $(X_\alpha, x_\alpha)$ be a family of spaces with points, let $X = \prod_\alpha X_\alpha$ have the product topology and the point $x = (x_\alpha)$, and let $p_\alpha \colon X \to X_\alpha$ be the projections.

::: proposition prop:hhgp-product (Products) {lean="none: math3-lean has no tie to this label yet; Exercise exr:hhgp-lean-product builds the map in Lean"}
For $n \ge 1$ the map $a \mapsto (p_{\alpha *} a)_\alpha$ is an isomorphism $\pi_n(X, x) \to \prod_\alpha \pi_n(X_\alpha, x_\alpha)$. For $n = 0$ it is a bijection.
:::

::: proof
The map is a homomorphism by @prop:hhgp-induced. By @thm:spq-product-universal a map $f \colon I^n \to X$ is continuous exactly when each $p_\alpha \circ f$ is, and the same holds for a homotopy $I^n \times I \to X$. So a map of cubes into $X$ is a family of maps of cubes into the $X_\alpha$, and a homotopy is a family of homotopies. Onto: for classes $[f_\alpha]$ the map $f = (f_\alpha)$ is continuous, and it sends $\partial I^n$ to $x$. Injective: if each $p_\alpha \circ f$ is homotopic to the constant map by a homotopy $F_\alpha$, then $(F_\alpha)$ is a homotopy from $f$ to the constant map. For $n = 0$ the same argument with paths shows that the path components of $X$ are the products of path components.
:::

For $n = 1$ this is @prop:fgrp-product.

## Coverings

::: proposition prop:hhgp-covering (Coverings) {lean="none: math3-lean has no tie to this label yet"}
Let $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ be a covering map. For $n \ge 2$, $p_* \colon \pi_n(\tilde{X}, \tilde{x}_0) \to \pi_n(X, x_0)$ is an isomorphism.
:::

::: proof
The cube $I^n$ is convex, so it is simply connected and locally path-connected. Its boundary $\partial I^n$ is homeomorphic to $S^{n-1}$ by the radial projection from the center, so it is connected for $n \ge 2$. The fibre $p^{-1}(x_0)$ is discrete.

Onto: let $f \colon (I^n, \partial I^n) \to (X, x_0)$. By @cor:covr-simply-connected-lift, $f$ has a lift $\tilde{f}$ with $\tilde{f}(0) = \tilde{x}_0$. The map $\tilde{f}$ sends the connected set $\partial I^n$ into the discrete fibre, so $\tilde{f}(\partial I^n) = \tilde{x}_0$. So $\tilde{f}$ is a map of cubes, and $p_*[\tilde{f}] = [f]$.

Injective: let $p \circ \tilde{f} \simeq c$ by a homotopy $F$ of maps of cubes. By @thm:covr-homotopy-lifting, $F$ has a lift $\tilde{F}$ with $\tilde{F}_0 = \tilde{f}$. On the connected set $\partial I^n \times I$ the lift takes values in the fibre, so it is constant with the value $\tilde{x}_0$. The map $\tilde{F}_1$ lifts the constant map, so it is constant on the connected set $I^n$, with the value $\tilde{x}_0$. So $\tilde{F}$ is a homotopy of maps of cubes from $\tilde{f}$ to $c$.
:::

The proof of injectivity works for $n = 1$ as well, so $p_*$ is injective on $\pi_1$. It need not be onto, since $\partial I^1$ is two points.

::: example ex:hhgp-circle-torus-rp (The circle, the torus and projective spaces)
1. The map $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ is a covering $\mathbb{R} \to S^1$, and $\mathbb{R}$ is contractible. So $\pi_n(S^1) \cong \pi_n(\mathbb{R}) = 0$ for $n \ge 2$, by @prop:hhgp-covering and @prop:hhgp-homotopy-invariance.
2. By @prop:hhgp-product, $\pi_n(T^2) \cong \pi_n(S^1) \times \pi_n(S^1) = 0$ for $n \ge 2$. The same holds for the torus $T^k$ of each dimension $k$.
3. For $m \ge 2$ the quotient map $S^m \to \mathbb{R}P^m$ is a covering (@cor:covr-rpn). So $\pi_n(\mathbb{R}P^m) \cong \pi_n(S^m)$ for $n \ge 2$. In particular $\pi_n(\mathbb{R}P^m) = 0$ for $2 \le n < m$, by @prop:hhgp-spheres.
:::

## The action of the fundamental group

A covering also shows how $\pi_1$ acts. For a based map $g \colon (I^n, \partial I^n) \to (S^n, y)$ we write $\deg [g]$ for the degree of the map $\hat{g} \colon S^n \to S^n$ with $\hat{g} \circ \varphi_n = g$, as in Section 1.2, at any base point $y$.

::: example ex:hhgp-rp2-action (The projective plane is not abelian)
Let $p \colon S^2 \to \mathbb{R}P^2$ be the quotient map, $\sigma$ the antipodal map, and $x_0 = p(s_0)$. Let $\lambda$ be a path in $S^2$ from $s_0$ to $- s_0$. Then $\gamma = p \circ \lambda$ is a loop at $x_0$ that generates $\pi_1(\mathbb{R}P^2) \cong \mathbb{Z}/2$, by @cor:covr-rpn.

Let $f \colon (I^2, \partial I^2) \to (S^2, s_0)$. Since $p \circ \sigma = p$, @eq:hhgp-drag gives $p \circ (\lambda (\sigma \circ f)) = \gamma (p \circ f)$. So
$$ \gamma \cdot p_*[f] = p_*[\lambda (\sigma \circ f)] . $$
The homotopy $\Phi^{\lambda, \sigma \circ f}$ of @eq:hhgp-standard-drag is a free homotopy from $\sigma \circ f$ to $\lambda(\sigma \circ f)$, so the two have the same degree by part 2 of @thm:cell-degree-properties. By @prop:cell-antipodal the antipodal map of $S^2$ has degree $-1$, so $\deg [\lambda(\sigma \circ f)] = - \deg [f]$.

So under the isomorphism $p_*$ the generator of $\pi_1$ changes the sign of the degree. By @prop:hhgp-spheres some class of $\pi_2(S^2)$ has degree $1$, and it goes to a class of degree $-1$. So the action is not the identity, and $\mathbb{R}P^2$ is not an abelian space. The same argument works for $\mathbb{R}P^m$ with $m$ even, since then the antipodal map of $S^m$ has degree $-1$.
:::

The next example has a free module where $\mathbb{R}P^2$ had a sign.

::: example ex:hhgp-wedge-pi2 (The second group of a circle with a sphere)
Let $X = S^1 \vee S^2$, with the wedge point $x_0$. Let $\tilde{X}$ be the real line with a copy $S^2_k$ of $S^2$ attached at each integer $k$ by its base point. The map $p \colon \tilde{X} \to X$ that is $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ on the line and the identity from each $S^2_k$ to $S^2$ is a covering. Take a small arc of $S^1$ about $x_0$ and a small cap of $S^2$ about $x_0$. Their union is evenly covered. Its preimage is the union of disjoint sets, one for each $k$, made of a small interval about $k$ and the cap in $S^2_k$. So $p_* \colon \pi_2(\tilde{X}, 0) \to \pi_2(X, x_0)$ is an isomorphism by @prop:hhgp-covering.

Let $r_k \colon \tilde{X} \to S^2$ send $S^2_k$ to $S^2$ by the identity and the rest to the base point. It is continuous by @lem:cw-topology, for the cell structure with the integers as $0$-cells. For $a = [f] \in \pi_2(\tilde{X}, 0)$ put
$$ D(a) = \sum_{k \in \mathbb{Z}} \deg [r_k \circ f] \, t^k . $$
The image of $f$ is compact, so it meets only finitely many cells by @thm:cw-compact-finite. If it misses the open $2$-cell of $S^2_k$, then $r_k \circ f$ is constant. So the sum is finite, and $D \colon \pi_2(\tilde{X}, 0) \to \mathbb{Z}[t, t^{-1}]$ is a homomorphism by @prop:hhgp-induced and @prop:hhgp-spheres.

Let $\tau \colon \tilde{X} \to \tilde{X}$ be the shift $x \mapsto x + 1$ on the line and the identity $S^2_k \to S^2_{k+1}$, and let $\sigma_k$ be the path $u \mapsto k u$ in the line from $0$ to $k$. Put $T a = \beta_{\sigma_1} \tau_* a$. Since $p \circ \tau = p$, the drag formula gives $p_*(T a) = \gamma \cdot p_* a$ for the loop $\gamma = p \circ \sigma_1$, which generates $\pi_1(X) \cong \mathbb{Z}$. The path $r_k \circ \sigma_1$ is constant and $r_k \circ \tau = r_{k-1}$, so $\deg [r_k \circ (\sigma_1 (\tau \circ f))] = \deg [r_{k-1} \circ f]$. So
$$ D(T a) = t \, D(a) . $$
Let $i_k \colon (I^2, \partial I^2) \to (\tilde{X}, k)$ be $\varphi_2$ followed by the inclusion of $S^2_k$, and let $e_k = \beta_{\sigma_k} [i_k]$. In the same way $D(e_k) = t^k$, since $r_j \circ i_k$ has degree $1$ for $j = k$ and is constant for $j \ne k$. So $D$ is onto.

With the generator of $\pi_1(X)$ acting as $t$, the group $\pi_2(X)$ is a module over $\mathbb{Z}[t, t^{-1}]$, and $D \circ (p_*)^{-1}$ is a map of modules from $\pi_2(S^1 \vee S^2)$ onto the free module on one generator. In Section 3.5, the result on wedges of spheres shows that this map is an isomorphism. Already now, $\mathbb{Z}[t, t^{-1}]$ is not finitely generated as an abelian group, so neither is $\pi_2(S^1 \vee S^2)$, although $S^1 \vee S^2$ is a finite CW complex.
:::

::: check chk:hhgp-products-coverings
1. Compute $\pi_n(S^1 \times S^2)$ for $n \ge 2$ in terms of $\pi_n(S^2)$.
2. The lens space $L(m, r)$ is covered by $S^3$ (@prop:covr-lens). Find $\pi_2(L(m, r))$, and show that $\pi_3(L(m, r)) \cong \pi_3(S^3)$.
3. In @ex:hhgp-wedge-pi2, find $D(e_2 - 3 e_{-1})$, and a class $a$ with $D(a) = 1 + t$.
:::
