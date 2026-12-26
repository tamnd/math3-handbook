---
title: Homotopy invariance
---

The fundamental group does not change under homotopy (@thm:fgrp-homotopy-invariance). Homology has the same property, and it is the main tool to compute singular homology without listing singular simplices. The proof cuts a prism into simplices and turns a homotopy into a chain homotopy.

## The prism

Let $F \colon X \times I \to Y$ be a homotopy from $f$ to $g$, so that $F(x, 0) = f(x)$ and $F(x, 1) = g(x)$. A singular simplex $\sigma \colon \Delta^n \to X$ gives the map $F \circ (\sigma \times \mathrm{id}) \colon \Delta^n \times I \to Y$. Its bottom is $f \circ \sigma$ and its top is $g \circ \sigma$. The prism $\Delta^n \times I$ is not a simplex, but it is a union of $n + 1$ simplices of dimension $n + 1$ (@fig:shom-prism).

Put $v_i = (e_i, 0)$ and $w_i = (e_i, 1)$ in $\mathbb{R}^{n+1} \times \mathbb{R}$, the vertices of the bottom and the top. For $0 \le i \le n$ the affine map $[v_0, \ldots, v_i, w_i, \ldots, w_n] \colon \Delta^{n+1} \to \Delta^n \times I$ climbs from the bottom to the top along the vertical edge over $e_i$. Its image lies in the prism, since the prism is convex.

::: figure fig:shom-prism {fig=g5-shom-prism width=0.9}
The prisms $\Delta^1 \times I$ and $\Delta^2 \times I$ cut into simplices. On the left the two triangles $[v_0, w_0, w_1]$ and $[v_0, v_1, w_1]$. On the right the three tetrahedra $[v_0, w_0, w_1, w_2]$, $[v_0, v_1, w_1, w_2]$ and $[v_0, v_1, v_2, w_2]$, each shaded in its own copy of the prism.
:::

::: proposition prop:shom-prism (The prism operator) {lean="none: Mathlib has the chain homotopy of a homotopy, but not its formula by the prism operator"}
Let $F \colon X \times I \to Y$ be a homotopy from $f$ to $g$. For a singular simplex $\sigma \colon \Delta^n \to X$ put
$$ P \sigma = \sum_{i=0}^{n} (-1)^i \, F \circ (\sigma \times \mathrm{id}) \circ [v_0, \ldots, v_i, w_i, \ldots, w_n] , $$ {#eq:shom-prism}
and extend $P$ to chains by linearity. Then $P \colon C_n(X) \to C_{n+1}(Y)$ satisfies
$$ \partial P + P \partial = g_\sharp - f_\sharp . $$
So $P$ is a chain homotopy from $f_\sharp$ to $g_\sharp$.
:::

::: proof
Fix $\sigma$, and write $[u_0, \ldots, u_k]$ for the singular simplex $F \circ (\sigma \times \mathrm{id}) \circ [u_0, \ldots, u_k]$. The simplex $[v_0, \ldots, v_i, w_i, \ldots, w_n]$ has $n + 2$ vertices. Leaving out $v_j$ with $j \le i$ is the face number $j$, and leaving out $w_j$ with $j \ge i$ is the face number $j + 1$. So
$$ \partial P \sigma = \sum_{j \le i} (-1)^{i+j} [v_0, \ldots, \hat{v}_j, \ldots, v_i, w_i, \ldots, w_n] + \sum_{j \ge i} (-1)^{i+j+1} [v_0, \ldots, v_i, w_i, \ldots, \hat{w}_j, \ldots, w_n] . $$
First take the terms with $j = i$. The first sum gives $[v_0, \ldots, v_{i-1}, w_i, \ldots, w_n]$ with the sign $+1$, and the second gives $[v_0, \ldots, v_i, w_{i+1}, \ldots, w_n]$ with the sign $-1$. The term of the first sum with the index $i \ge 1$ cancels the term of the second sum with the index $i - 1$. Two terms remain: $[w_0, \ldots, w_n] = g \circ \sigma$ for $i = 0$, and $-[v_0, \ldots, v_n] = -f \circ \sigma$ for $i = n$.

Now compute $P \partial \sigma = \sum_j (-1)^j P(\sigma \circ \delta_j)$. The map $\delta_j \times \mathrm{id}$ sends the vertices of $\Delta^{n-1} \times I$ to those of $\Delta^n \times I$ other than $v_j$ and $w_j$. So $P(\sigma \circ \delta_j)$ is the sum over $k$ of $(-1)^k$ times $[v_0, \ldots, v_k, w_k, \ldots, \hat{w}_j, \ldots, w_n]$ for $k < j$, and $[v_0, \ldots, \hat{v}_j, \ldots, v_{k+1}, w_{k+1}, \ldots, w_n]$ for $k \ge j$. With $i = k$ in the first case and $i = k + 1$ in the second,
$$ P \partial \sigma = \sum_{i < j} (-1)^{i+j} [v_0, \ldots, v_i, w_i, \ldots, \hat{w}_j, \ldots, w_n] + \sum_{j < i} (-1)^{i+j-1} [v_0, \ldots, \hat{v}_j, \ldots, v_i, w_i, \ldots, w_n] . $$
These are the terms of $\partial P \sigma$ with $j \ne i$, each with the opposite sign. So $\partial P \sigma = g \circ \sigma - f \circ \sigma - P \partial \sigma$.
:::

In low degrees the formula is visible. For a point $x$, a singular $0$-simplex, $P x$ is the path $t \mapsto F(x, t)$ from $f(x)$ to $g(x)$, and $\partial P x = g(x) - f(x)$. For a path $\sigma$, $P \sigma$ is the square $F \circ (\sigma \times \mathrm{id})$ cut into the triangles $[v_0, w_0, w_1]$ and $[v_0, v_1, w_1]$, with the signs $+1$ and $-1$. Its boundary is the top $g \circ \sigma$, minus the bottom $f \circ \sigma$, plus the left side $[v_0, w_0]$, minus the right side $[v_1, w_1]$. The diagonals cancel. The two vertical sides give $[v_0, w_0] - [v_1, w_1] = -P(\partial \sigma)$.

## Homotopic maps

::: theorem thm:shom-homotopy-invariance (Homotopy invariance)
If $f, g \colon X \to Y$ are homotopic, then $f_* = g_* \colon H_n(X) \to H_n(Y)$ for each $n$, and the same holds for reduced homology. If $f \colon X \to Y$ is a homotopy equivalence, then $f_* \colon H_n(X) \to H_n(Y)$ is an isomorphism for each $n$, and so is $f_* \colon \tilde{H}_n(X) \to \tilde{H}_n(Y)$.
:::

::: proof
By @prop:shom-prism the chain maps $f_\sharp$ and $g_\sharp$ are chain homotopic, so $f_* = g_*$ by @prop:shom-chain-homotopy. For reduced homology, use $P$ in the degrees $n \ge 0$ and the zero map $\tilde{C}_{-1}(X) \to C_0(Y)$ in degree $-1$. In degree $-1$ both $f_\sharp$ and $g_\sharp$ are the identity of $\mathbb{Z}$, and both sides of the identity are $0$. In degree $0$ the identity reads $\partial P x = g(x) - f(x)$, which holds.

Let $g \colon Y \to X$ be a homotopy inverse of $f$ (@def:htpy-equivalence). Then $g \circ f \simeq \mathrm{id}_X$ and $f \circ g \simeq \mathrm{id}_Y$. By the first part and @lem:shom-functor, $g_* f_* = (g \circ f)_* = \mathrm{id}$ and $f_* g_* = \mathrm{id}$. So $f_*$ is an isomorphism with the inverse $g_*$. The maps on reduced homology are functorial as well, since $(g \circ f)_\sharp = g_\sharp f_\sharp$ on the augmented complexes. So the same argument, with the first part for reduced homology, gives the isomorphism on $\tilde{H}_n$.
:::

::: lean thm:shom-homotopy-invariance
:::

::: corollary cor:shom-contractible (Contractible spaces)
If $X$ is contractible, then $\tilde{H}_n(X) = 0$ for all $n$. So $H_0(X) \cong \mathbb{Z}$ and $H_n(X) = 0$ for $n \ge 1$.
:::

::: proof
A contractible space is homotopy equivalent to a point $P$ (@def:htpy-contractible). By @thm:shom-homotopy-invariance its reduced homology is that of $P$, which is $0$ by @thm:shom-point.
:::

::: lean cor:shom-contractible
:::

## Examples

Each nonempty convex subset of $\mathbb{R}^n$ is contractible by @prop:htpy-convex. So $\mathbb{R}^n$, the disc $D^n$ and the simplex $\Delta^n$ have the homology of a point. So does each cone $C X$ (@prop:htpy-cone-contractible), and so does the infinite sphere $S^\infty$ (@prop:cw-s-infinity), though it contains all spheres $S^n$.

A deformation retraction is a homotopy equivalence (@lem:htpy-deformation-equivalence). The punctured space $\mathbb{R}^n \setminus \{ 0 \}$ retracts onto $S^{n-1}$ (@prop:htpy-punctured-space), so $H_k(\mathbb{R}^n \setminus \{ 0 \}) \cong H_k(S^{n-1})$ for each $k$. The Möbius band retracts onto its middle circle (@ex:htpy-mobius), so it has the homology of $S^1$. The theta graph and the figure eight have the same homotopy type (@prop:htpy-theta), so they have the same homology, which @sec:shom-examples found for the theta graph. The mapping cylinder of a map $f \colon X \to Y$ retracts onto $Y$ (@thm:htpy-mapping-cylinder), so it has the homology of $Y$.

The theorem gives a test for homotopy type. Two spaces with different homology groups have different homotopy types, and in particular they are not homeomorphic. We do not yet know the singular homology of $S^1$ or $S^2$. Section 6.6 gives $H_1(S^1) \cong \mathbb{Z}$ from $\pi_1$. Chapter 7 computes $H_n(S^k)$ for all $n$ and $k$ by excision, and finds that $\tilde{H}_n(S^k)$ is $\mathbb{Z}$ for $n = k$ and $0$ otherwise. Then no two spheres have the same homotopy type, and no sphere is contractible.

::: check chk:shom-invariance
1. For a point $x$ and a homotopy $F$, what is $P x$, and what is $\partial P x$?
2. Write $P \sigma$ for a singular $1$-simplex $\sigma$ as a sum of two singular $2$-simplices with signs.
3. Use @cor:shom-contractible to find the homology of the cone on the circle.
:::
