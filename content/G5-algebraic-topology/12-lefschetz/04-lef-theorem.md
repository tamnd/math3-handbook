---
title: The fixed point theorem
---

This section proves that a map with $L(f) \neq 0$ has a fixed point. The idea is the one of the Hopf trace formula: a map that moves every point far moves every small cell off itself, so all diagonal entries of its cellular matrices are $0$.

## The theorem

The finite simplicial complexes are CW complexes. The cells of $|\mathcal{L}|$ are its open simplices, and the characteristic map of a simplex $s$ is the affine map from a standard simplex onto $|s|$, a disc of the same dimension. The theorem holds for the retracts of these spaces: a space $X$ is such a retract if there are maps $i \colon X \to |\mathcal{K}|$ and $r \colon |\mathcal{K}| \to X$ with $r i = \mathrm{id}_X$ for a finite simplicial complex $\mathcal{K}$ (@def:htpy-retraction).

::: theorem thm:lef-lefschetz (The Lefschetz fixed point theorem) {lean="none: Mathlib has no Lefschetz fixed point theorem"}
Let $X$ be a retract of a finite simplicial complex, and let $f \colon X \to X$ be a map with $L(f) \neq 0$. Then $f$ has a fixed point.
:::

We call this the **Lefschetz fixed point theorem**. The proof assumes first that $X = |\mathcal{K}|$.

1. If $f$ moves each point by more than $\varepsilon$, subdivide until the simplices have diameter less than $\frac{\varepsilon}{2}$.
2. A simplicial approximation $g$ stays within $\frac{\varepsilon}{2}$ of $f$, so $g$ moves each simplex off itself.
3. Then the Hopf trace formula gives $L(g) = 0$, and $L(f) = L(g)$.
4. A retract reduces to $|\mathcal{K}|$ by rule 4 of @prop:lef-homotopy-invariance.

::: proof
Steps 1 to 3. Let $X = |\mathcal{K}|$, and suppose that $f(x) \neq x$ for all $x$. The function $x \mapsto |x - f(x)|$ is continuous and positive on the compact space $X$, so it has a minimum $\varepsilon > 0$. Choose $s$ with $\operatorname{mesh} \operatorname{Sd}^s \mathcal{K} < \frac{\varepsilon}{2}$, and put $\mathcal{K}' = \operatorname{Sd}^s \mathcal{K}$, a triangulation of $X$. By @thm:lef-simplicial-approximation there is a simplicial approximation $g \colon \operatorname{Sd}^r \mathcal{K}' \to \mathcal{K}'$ to $f$, homotopic to $f$. By the remark after its proof, $|f(x) - g(x)| < \frac{\varepsilon}{2}$, so $|x - g(x)| > \frac{\varepsilon}{2}$ for all $x$.

Give $X$ the CW structure whose cells are the open simplices of $\mathcal{K}'$. Its $k$-skeleton is a union of simplices of dimension at most $k$ of $\operatorname{Sd}^r \mathcal{K}'$, and $g$ maps these into the $k$-skeleton. So $g$ is cellular. Let $\sigma$ be a $k$-simplex of $\mathcal{K}'$. For $x \in |\sigma|$ we have $|x - g(x)| > \frac{\varepsilon}{2} > \operatorname{diam} |\sigma|$, so $g(x) \notin |\sigma|$. The diagonal entry of $g_k$ at $\sigma$ is the degree of the composite of $g$ on $|\sigma|$ with the quotient map onto the sphere $|\sigma| / \partial |\sigma|$ of $X^k / X^{k-1}$. That composite is constant, since $g(|\sigma|)$ misses the open simplex. So every diagonal entry is $0$, and @thm:lef-hopf-trace gives $L(g) = 0$. By @prop:lef-homotopy-invariance, $L(f) = L(g) = 0$.

Step 4. Let $r i = \mathrm{id}_X$ with $i \colon X \to |\mathcal{K}|$, and let $F = i f r \colon |\mathcal{K}| \to |\mathcal{K}|$. By rule 4 of @prop:lef-homotopy-invariance, $L(F) = L((i f) r) = L(r (i f)) = L(f) \neq 0$. By steps 1 to 3, $F(y) = y$ for some $y$. Then $y \in i(X)$, say $y = i(x)$ with $x = r(y)$, and $i(f(x)) = i f r (y) = y = i(x)$. Since $r i = \mathrm{id}$, the map $i$ is injective, so $f(x) = x$.
:::

The theorem needs only rational homology, but it says nothing when $L(f) = 0$. The reflection of $S^2$ in Section 12.1 has $L = 0$ and a circle of fixed points.

Each compact manifold, and each finite CW complex, is a retract of a finite simplicial complex [@hatcher2002, Section 2.C]. We use this fact without proof. It covers the spheres, the projective spaces and the surfaces.

## Spaces with the fixed point property

A space $X$ has the **fixed point property** if each map $X \to X$ has a fixed point.

::: proposition prop:lef-brouwer (Brouwer's theorem again) {lean="none: the proof needs the Lefschetz fixed point theorem, which Mathlib does not have"}
Let $X$ be a retract of a finite simplicial complex with $H_0(X; \mathbb{Q}) \cong \mathbb{Q}$ and $H_k(X; \mathbb{Q}) = 0$ for $k > 0$. Then $X$ has the fixed point property. In particular, this holds when $X$ is contractible, as the disc $D^n$ is.
:::

::: proof
The space $X$ is path-connected, so $f_*$ sends the class of a point to the class of a point, the same generator of $H_0(X; \mathbb{Q})$. So $L(f) = 1$, and @thm:lef-lefschetz applies. A contractible space has the homology of a point (@def:htpy-contractible, @thm:shom-homotopy-invariance). The disc $D^n$ is homeomorphic to a closed simplex, which is a finite simplicial complex.
:::

This is the third proof of Brouwer's theorem in this book, after @thm:fgrp-brouwer and @cor:exc-brouwer. It also applies to spaces such as the cone on a finite simplicial complex, or a finite tree.

Compactness cannot be dropped. The line $\mathbb{R}$ and the open interval $(0, 1)$ are contractible, but $x \mapsto x + 1$ and $x \mapsto x^2$ move every point of them. A retract of a finite simplicial complex is compact, as the image of a compact space under the retraction, so @prop:lef-brouwer does not apply to them.

The fixed point property passes to retracts. Let $r \colon X \to A$ be a retraction onto a subspace $A$ (@def:htpy-retraction), and let $f \colon A \to A$ be a map. If $X$ has the fixed point property, then $f r \colon X \to X$ fixes some $x$. This $x = f(r(x))$ lies in $A$, so $r(x) = x$ and $f(x) = x$. The circle lacks the property, since $z \mapsto -z$ moves every point. So $S^1$ is not a retract of $D^2$, which is @cor:fgrp-no-retraction once more.

::: proposition prop:lef-even-projective (Even projective spaces) {lean="none: the proof needs the Lefschetz fixed point theorem, which Mathlib does not have"}
Let $n \ge 1$. The spaces $\mathbb{R}P^{2n}$ and $\mathbb{C}P^{2n}$ have the fixed point property. The spaces $\mathbb{R}P^{2n-1}$ and $\mathbb{C}P^{2n-1}$ do not.
:::

::: proof
By @prop:cell-rpn the groups $H_k(\mathbb{R}P^{2n})$ with $k > 0$ are finite. So $H_k(\mathbb{R}P^{2n}; \mathbb{Q}) = 0$ for $k > 0$, and @prop:lef-brouwer applies.

Let $f$ be a map of $\mathbb{C}P^{2n}$, and $\alpha$ a generator of $H^2(\mathbb{C}P^{2n})$. Then $f^* \alpha = d \alpha$ for an integer $d$, and $f^*(\alpha^k) = d^k \alpha^k$, since $f^*$ is a ring map. By @thm:cup-projective, $\alpha^k$ generates $H^{2k}$. By @prop:coh-free-case, $H^{2k} \cong \operatorname{Hom}(H_{2k}, \mathbb{Z})$, and $f^*$ is the dual of $f_*$. So $f_*$ multiplies $H_{2k} \cong \mathbb{Z}$ by $d^k$ too, and
$$ L(f) = 1 + d + d^2 + \cdots + d^{2n} . $$
For $d = 1$ this is $2n + 1$. Otherwise it is $(d^{2n+1} - 1)/(d - 1)$, and $d^{2n+1} \neq 1$ for an integer $d \neq 1$. So $L(f) \neq 0$.

For the odd spaces, the linear map $(x_1, x_2, \ldots, x_{2n-1}, x_{2n}) \mapsto (-x_2, x_1, \ldots, -x_{2n}, x_{2n-1})$ of $\mathbb{R}^{2n}$ has no real eigenvector, so the map it induces on $\mathbb{R}P^{2n-1}$ fixes no line. On $\mathbb{C}P^{2n-1}$ use $[z_1 : z_2 : \cdots] \mapsto [-\bar{z}_2 : \bar{z}_1 : \cdots]$, with the same rule on each pair. A fixed point would give $-\bar{z}_2 = \lambda z_1$ and $\bar{z}_1 = \lambda z_2$ for some $\lambda \in \mathbb{C}$. Then $-\bar{z}_2 = \lambda \bar{\lambda} \bar{z}_2$, so $z_2 = 0$ and $z_1 = 0$, for each pair.
:::

On $\mathbb{R}P^2$ an invertible linear map of $\mathbb{R}^3$ with exactly one real eigenline induces a map with exactly one fixed point (@fig:lef-rp2). For a map that does not come from a matrix, the fixed point is still there, but there is no formula for it.

::: figure fig:lef-rp2 {fig=g5-lef-rp2 width=0.55}
The projective plane as the disc $x^2 + y^2 \le 1$, a point $(x, y)$ standing for the line through $(x, y, \sqrt{1 - x^2 - y^2})$, with opposite boundary points identified. The arrows show the map induced by $M = \begin{pmatrix} \cos \theta & -\sin \theta & 0 \\ \sin \theta & \cos \theta & 0 \\ 0 & 0 & 2 \end{pmatrix}$ with $\theta = \frac{\pi}{6}$. Its one fixed point is the centre, the line of the eigenvector $e_3$.
:::

## Maps of spheres

::: proposition prop:lef-sphere-degree (Maps of spheres) {lean="none: the proof needs the Lefschetz fixed point theorem, which Mathlib does not have"}
Let $n \ge 1$, and let $f \colon S^n \to S^n$ be a map with $\deg f \neq (-1)^{n+1}$. Then $f$ has a fixed point. If $n$ is even, then each map $f$ of $S^n$ has a point $x$ with $f(x) = x$ or $f(x) = -x$.
:::

::: proof
By @eq:lef-sphere, $L(f) = 1 + (-1)^n \deg f$, which is $0$ only for $\deg f = (-1)^{n+1}$. The sphere is the boundary of a simplex, so @thm:lef-lefschetz applies. For even $n$ the condition is $\deg f \neq -1$. If $\deg f = -1$, then $a f$ has the degree $(-1)(-1) = 1$ by @prop:cell-antipodal and @thm:cell-degree-properties. So $a f$ has a fixed point $x$, and $f(x) = -x$.
:::

Part 2 of @prop:cell-antipodal proved the first statement in another way: a map without fixed points is homotopic to the antipodal map. The second statement says that a tangent field on $S^{2n}$ must vanish somewhere. Indeed, if $v(x) \perp x$ and $v(x) \neq 0$ everywhere, then $f(x) = v(x) / |v(x)|$ satisfies $f(x) \neq \pm x$. This is @prop:cell-hairy-ball again.

::: check chk:lef-theorem
1. Show that the circle does not have the fixed point property, and compute $L$ of a rotation.
2. Let $X$ be the wedge of two circles. Find a map $X \to X$ without fixed points, and compute its Lefschetz number.
3. Which maps $f \colon S^3 \to S^3$ are not covered by @prop:lef-sphere-degree? Give one without a fixed point.
:::
