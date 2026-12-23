---
title: Preimages with boundary
---

A curve that crosses a surface with an edge can stop at the edge. If it touches the edge, it can do strange things there. So for a manifold with boundary we need a second condition, on the boundary map. @fig:trnv-boundary shows a case where it holds and a case where it fails.

::: figure fig:trnv-boundary {fig=g9-trnv-boundary width=0.95}
The half sphere $X$ with $z \geq 0$, cut by two planes. (a) The plane $x = 1/2$ is transverse to $X$ and to its edge. It cuts $X$ in a half circle whose two ends are on the edge. (b) The plane $x + z = 1$ is transverse to $X$ but not to its edge. It cuts $X$ in a whole circle, which touches the edge at $(1, 0, 0)$.
:::

## The two conditions

::: example ex:trnv-half-sphere (A half sphere and planes)
Let $X$ be the set of the points of $S^2$ with $z \geq 0$, and let $f \colon X \to \mathbb{R}^3$ be the inclusion. In @fig:trnv-boundary (a) the plane $x = 1/2$ gives the half circle $y^2 + z^2 = 3/4$, $z \geq 0$. It is a manifold with boundary, and its boundary is the set of its two points on the edge.

Now let $Z_m$ be the plane $z = m(1 - x)$ with $m \neq 0$. It meets the edge $\partial X$, the circle $x^2 + y^2 = 1$, $z = 0$, only at $p = (1, 0, 0)$. The normal vector $(m, 0, 1)$ of $Z_m$ is not a multiple of $p$, so $f$ is transverse to $Z_m$ at $p$. The tangent line of $\partial X$ at $p$ is spanned by $(0, 1, 0)$, which lies in the plane, so $\partial f$ is not transverse to $Z_m$. For $m = 1$ the preimage $f^{-1}(Z_1)$ is a whole circle. It has a point on $\partial X$, but no boundary. For $m = -1$ the plane lies below the disc $z = 0$ for $x < 1$, and $f^{-1}(Z_{-1})$ is the single point $p$. This set does not even have the dimension $1$ that the codimension of $Z_{-1}$ promises.
:::

::: theorem thm:trnv-preimage-boundary (Preimages under transverse maps, with boundary) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $X$ be a manifold with boundary and let $Z \subseteq N$ be an embedded submanifold of codimension $k$ without boundary, closed in $N$ or not. Let $f \colon X \to N$ be smooth, with $f \pitchfork Z$ and $\partial f \pitchfork Z$. Then $W = f^{-1}(Z)$ is empty or a submanifold with boundary of $X$, of codimension $k$. Its boundary is $W \cap \partial X$, and its tangent spaces are
$$ T_xW = (df_x)^{-1}(T_{f(x)}Z) . $$ {#eq:trnv-preimage-tangent}
If $Z$ is closed in $N$, then $W$ is closed in $X$, and it is compact if $X$ is compact.
:::

::: proof
Let $x \in W$. By a slice chart (@thm:sie-slice-chart) there is an open $V \ni f(x)$ in $N$ and a submersion $\Phi \colon V \to \mathbb{R}^k$ with $Z \cap V = \Phi^{-1}(\mathbf{0})$. For $q \in Z \cap V$ the kernel of $d\Phi_q$ is $T_qZ$. The set $X' = f^{-1}(V)$ is open in $X$, and $W \cap X' = (\Phi \circ f)^{-1}(\mathbf{0})$.

We check that $\mathbf{0}$ is a regular value of $\Phi \circ f$ on $X'$. Let $x' \in W \cap X'$ and $q = f(x')$. The map $d\Phi_q$ is onto and vanishes on $T_qZ$, so @eq:trnv-transverse-at gives $d\Phi_q(df_{x'}(T_{x'}X)) = d\Phi_q(T_qN) = \mathbb{R}^k$. At a point of $W \cap \partial X'$ the same computation with $\partial f$ shows that $\mathbf{0}$ is a regular value of the boundary map. By @thm:msrd-preimage-boundary the set $W \cap X'$ is a manifold with boundary $W \cap \partial X'$, of codimension $k$. Its tangent space at $x$ lies in $\ker d(\Phi \circ f)_x$, which is $(df_x)^{-1}(T_{f(x)}Z)$. Both have the dimension $\dim X - k$, so they are equal.

The sets $X'$ cover $W$. On an overlap the two smooth structures agree. In both of them a function is smooth exactly if it is locally the restriction of a smooth function on $X$. So $W$ is a submanifold with boundary. The last sentence holds since $f$ is continuous and a closed subset of a compact space is compact.
:::

Two extreme cases are allowed. If $k = 0$, then $Z$ is open in $N$ and $W$ is open in $X$. If $k = \dim X$, then $\partial X$ has too small a dimension to be transverse and to meet $Z$. So $W$ is a set of isolated points in the interior of $X$. If $X$ is compact and $Z$ is closed, this set is finite.

A submanifold $P \subseteq N$ is transverse to $Z$ if its inclusion is. The theorem then says that $P \cap Z$ is empty or a submanifold of dimension $\dim P + \dim Z - \dim N$.

::: example ex:trnv-sphere-cylinder (A sphere and a cylinder)
Let $S^2$ be the unit sphere and let $C$ be the cylinder $(x - a)^2 + y^2 = b^2$ with $b \neq 0$. We may take $a \geq 0$, since the reflection $x \mapsto -x$ changes the sign of $a$. The normal vectors at a common point are $(x, y, z)$ and $(x - a, y, 0)$, both not $\mathbf{0}$. The surfaces are not transverse there exactly if one vector is a multiple of the other. This needs $z = 0$ and $xy - (x - a)y = ay = 0$.

- If $a \neq 0$, then $y = 0$, so $x = \pm 1$, and the point lies on $C$ exactly if $b^2 = (\pm 1 - a)^2$.
- If $a = 0$, then $z = 0$ gives $x^2 + y^2 = 1$, so $b^2 = 1$.

In both cases $|b| = |1 - a|$ or $|b| = |1 + a|$. Conversely, if one of these equations holds, then $(1, 0, 0)$ or $(-1, 0, 0)$ is a common point with parallel normal vectors. So $S^2$ and $C$ are transverse exactly if $|b| \neq |1 - a|$ and $|b| \neq |1 + a|$.

For $a = 1/2$ the two bad radii are $1/2$ and $3/2$. For $|b| < 1/2$ the axis of the cylinder pierces the sphere and the intersection is two closed curves. For $1/2 < |b| < 3/2$ it is one closed curve, and for $|b| > 3/2$ it is empty. For $|b| = 1/2$ it is a figure eight with its double point at $(1, 0, 0)$, and this curve is not a submanifold. For $|b| = 3/2$ it is the point $(-1, 0, 0)$.
:::

## Families

G4 proved that in a transverse family almost every member is transverse (@prop:pou-parametric). We need this for maps on a manifold with boundary, and for the boundary map at the same parameter.

::: theorem thm:trnv-parametric (Transversality in families, with boundary) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $X$ be a manifold with boundary, let $S$ and $N$ be manifolds without boundary, and let $Z_1, Z_2, \dots$ be finitely or countably many embedded submanifolds of $N$ without boundary. Let $F \colon X \times S \to N$ be smooth. Suppose that $F$ and its restriction $\partial F$ to $\partial X \times S$ are transverse to each $Z_i$. Then for all $s \in S$ outside a set of measure zero, both $f_s = F(\cdot, s)$ and $\partial f_s$ are transverse to each $Z_i$.
:::

::: proof
Fix $i$ first. The interior $\operatorname{Int} X$ is a manifold without boundary, and $F$ is transverse to $Z_i$ on $\operatorname{Int} X \times S$. So by @prop:pou-parametric there is a set $E_i \subseteq S$ of measure zero such that $f_s$ is transverse to $Z_i$ at all interior points for $s \notin E_i$. Its proof applies Sard's theorem (@thm:pou-sard) to the projection of $F^{-1}(Z_i)$ to $S$. The boundary $\partial X$ is a manifold without boundary too, and the same proposition for $\partial F$ gives a set $E_i'$ of measure zero such that $\partial f_s \pitchfork Z_i$ for $s \notin E_i'$.

Let $s \notin E_i \cup E_i'$ and let $x \in \partial X$ with $f_s(x) \in Z_i$. Then $d(\partial f_s)_x(T_x(\partial X))$ and $T_{f_s(x)}Z_i$ span $T_{f_s(x)}N$. Since $T_x(\partial X) \subseteq T_xX$, the map $f_s$ is transverse to $Z_i$ at $x$ as well. The countable union of all $E_i$ and $E_i'$ has measure zero.
:::

The word "almost" cannot go. For the family $F(x, s) = x + s$ on the half line $X = [0, \infty)$ and $Z = \{0\}$, the map $\partial f_s$ sends the point $0$ to $s$. For $s = 0$ it hits $Z$ and is not transverse. The hypothesis on $F$ is needed too: if $F(x, s) = x^2$ does not depend on $s$, then no $f_s$ is transverse to $\{0\}$.

::: check chk:trnv-preimages
1. Let $X = [0, 1]$, let $f(x) = x(1 - x)$, and let $Z = \{0\} \subset \mathbb{R}$. Is $f \pitchfork Z$? Is $\partial f \pitchfork Z$? What does this say about $f^{-1}(Z)$?
2. Find the intersection of the unit sphere with the cylinder $(x - 3)^2 + y^2 = b^2$ for each $b > 0$. For which $b$ is it transverse?
3. In @thm:trnv-parametric, why is $X \times S$ a manifold with boundary, and why would a boundary of $S$ cause trouble?
:::
