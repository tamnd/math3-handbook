---
title: The tangent space
---

## Linear parts

Let $p = (p_1, \dots, p_n) \in \mathbb{A}^n$ and $f \in k[x_1, \dots, x_n]$. The [[formal-derivative|formal derivatives]] of $f$ at $p$ give a linear form on $k^n$, the linear part of $f$ at $p$:
$$ d_pf(v) = \sum_{i = 1}^n \frac{\partial f}{\partial x_i}(p) \, v_i , \qquad f(p + tv) = f(p) + t \, d_pf(v) + t^2(\dots) . $$ {#eq:tspc-linear-part}
The second formula holds in every characteristic. It is enough to check it for monomials, where it is the product rule (A5, @prop:sepn-derivative-rules). It also gives $d_p(fg) = f(p) \, d_pg + g(p) \, d_pf$.

::: definition def:tspc-tangent (Tangent space)
Let $X \subseteq \mathbb{A}^n$ be an affine variety and $p \in X$. The **Zariski tangent space** of $X$ at $p$ is the vector space
$$ T_pX = \{ v \in k^n : d_pf(v) = 0 \text{ for all } f \in I(X) \} . $$
:::

::: lean def:tspc-tangent
:::

So $v \in T_pX$ says that every equation of $X$ has at least a double zero at $t = 0$ on the line $p + tv$. We draw $T_pX$ as the affine subspace $p + T_pX$, but it is a vector space with the origin at $p$. We say *tangent space* for short.

Let $f_1, \dots, f_m$ generate $I(X)$. For $f = \sum_j g_jf_j$ the product rule gives $d_pf = \sum_j g_j(p) \, d_pf_j$, since $f_j(p) = 0$. So the equations $d_pf_j(v) = 0$ of the generators are enough, and
$$ T_pX = \ker J(p) , \quad \dim T_pX = n - \operatorname{rank} J(p) , \quad J = \left( \frac{\partial f_j}{\partial x_i} \right) . $$ {#eq:tspc-kernel}

::: pitfall pit:tspc-generators (Equations that cut out only the set)
The line $y = 0$ meets the parabola $y = x^2$ only at the origin. So $X = V(y, \, y - x^2) = \{ 0 \}$. The linear parts of both polynomials at $0$ are $y$, and they leave the line $k \times \{ 0 \}$. But a point has the ideal $(x, y)$, and $T_0X = 0$. The two polynomials generate $(y, x^2)$, which is smaller than $I(X)$. Before you use @eq:tspc-kernel, check that your polynomials generate $I(X)$.
:::

For a hypersurface $X = V(f)$ with an irreducible $f$ we have $I(X) = (f)$ (@prop:avar-hypersurface). So $T_pX$ is the hyperplane $d_pf = 0$, or all of $k^n$ if all partial derivatives of $f$ vanish at $p$.

::: example ex:tspc-sl (Trace zero)
Let $X = \mathrm{SL}_n(k) \subseteq \mathbb{A}^{n^2}$, the zero set of $\det - 1$, and let $p$ be the identity matrix $E$. In the expansion of $\det(E + tA)$ only the product of the diagonal has terms of degree $1$ in $t$. Every other product has at least two factors outside the diagonal. So
$$ \det(E + tA) = 1 + t \, \operatorname{tr} A + t^2(\dots) , \qquad d_E(\det - 1) = \operatorname{tr} . $$
Hence $T_EX \subseteq \{ A : \operatorname{tr} A = 0 \}$, a space of dimension $n^2 - 1$. We do not need to know that $\det - 1$ generates $I(X)$. Every component of $X$ has dimension $n^2 - 1$ (@exr:vdim-sl), and by @eq:tspc-dim-bound below a tangent space is never smaller than the variety. So $T_E \mathrm{SL}_n(k)$ is the space of the matrices with trace $0$, in every characteristic.
:::

## No coordinates

The definition uses the embedding in $\mathbb{A}^n$. A7 has a space without coordinates: the [[zariski-cotangent-space|cotangent space]] $\mathfrak{m}_p/\mathfrak{m}_p^2$ of the local ring $\mathcal{O}_{X,p}$, the functions that vanish at $p$ up to the products of two such functions (@fig:tspc-cotangent). Its elements should be the linear forms on $T_pX$.

::: figure fig:tspc-cotangent {fig=g7-tspc-cotangent width=0.95}
Level lines near $p$ on a curve $X$ in the plane. Left: a function in $\mathfrak{m}_p$ with a linear part that is not zero on $T_pX$. It changes at first order along $X$. Right: a polynomial without a linear part at $p$, so its class lies in $\mathfrak{m}_p^2$. Along $X$ it changes only at second order.
:::

A *derivation at $p$* is a $k$-linear map $D : \mathcal{O}_{X,p} \to k$ with $D(fg) = f(p)D(g) + g(p)D(f)$. Derivations at $p$ form a vector space. An example is the derivative in a direction $v$.

::: theorem thm:tspc-cotangent (Tangent vectors without coordinates) {lean="none: Mathlib has the cotangent space of a local ring, but no local ring of a variety at a point to compare with the tangent space of the Lean files"}
Let $X \subseteq \mathbb{A}^n$ be an affine variety, $p \in X$, and let $\mathfrak{m}_p$ be the maximal ideal of $\mathcal{O}_{X,p}$.

1. The linear parts define an isomorphism $\mathfrak{m}_p/\mathfrak{m}_p^2 \to (T_pX)^*$, $g/h \mapsto d_pg/h(p)$. In particular $\dim T_pX = \dim \mathfrak{m}_p/\mathfrak{m}_p^2$, the embedding dimension $\operatorname{edim} \mathcal{O}_{X,p}$ of A7 (@def:rlr-edim).
2. For $v \in T_pX$ the map $D_v(g/h) = d_p g(v)/h(p) - g(p) \, d_ph(v)/h(p)^2$ is a derivation at $p$. The map $v \mapsto D_v$ is an isomorphism of $T_pX$ onto the space of the derivations at $p$.
:::

::: proof
Here $g$ and $h$ are polynomials with $h(p) \ne 0$, and $\mathcal{O}_{X,p}$ is the localization of $k[X]$ at the maximal ideal of $p$ (@prop:mrat-local-ring). Let $W = \{ d_pf : f \in I(X) \} \subseteq (k^n)^*$. It is a linear subspace, and $T_pX$ is the set of the common zeros of $W$.

*Part 1, the map.* Let $g/h = g'/h'$ in $\mathcal{O}_{X,p}$ with $g(p) = g'(p) = 0$. Then there is a polynomial $e$ with $e(p) \ne 0$ and $e(gh' - g'h) \in I(X)$. The linear part of this polynomial at $p$ is $e(p)(h'(p) \, d_pg - h(p) \, d_pg')$, and it vanishes on $T_pX$. So $d_pg/h(p)$ and $d_pg'/h'(p)$ agree on $T_pX$, and the map $\mathfrak{m}_p \to (T_pX)^*$ is well defined. It is linear. By the product rule it is $0$ on products of two elements of $\mathfrak{m}_p$, so it is $0$ on $\mathfrak{m}_p^2$.

*Part 1, surjective.* The function $x_i - p_i$ goes to the $i$-th coordinate of $k^n$, restricted to $T_pX$. Every linear form on the subspace $T_pX$ is a combination of these.

*Part 1, injective.* Let $g/h$ go to $0$. Then $d_pg$ vanishes on $T_pX$. A linear form that vanishes on the common zeros of $W$ lies in $W$ (A2, @prop:dual-annihilator-match). So $d_pg = d_pf$ for some $f \in I(X)$. The polynomial $g - f$ has no constant and no linear term at $p$. So it is a sum of products of two polynomials that vanish at $p$. Since $f = 0$ in $\mathcal{O}_{X,p}$, we get $g/h \in \mathfrak{m}_p^2$.

*Part 2.* The formula for $D_v$ is the quotient rule. Another way to write it is $D_v(\varphi) = \ell_v(\varphi - \varphi(p))$ for $\varphi \in \mathcal{O}_{X,p}$, where $\ell_v$ is the value of the linear form of part 1 at $v$. So $D_v$ is well defined and linear. Write $\varphi = \varphi(p) + \alpha$ and $\psi = \psi(p) + \beta$ with $\alpha, \beta \in \mathfrak{m}_p$. Then $\varphi\psi - \varphi(p)\psi(p) = \varphi(p)\beta + \psi(p)\alpha + \alpha\beta$, and $\ell_v(\alpha\beta) = 0$. This is the rule for a derivation.

Conversely let $D$ be a derivation at $p$. From $1 = 1 \cdot 1$ we get $D(1) = 2D(1)$, so $D$ is $0$ on constants. The product rule gives $D = 0$ on $\mathfrak{m}_p^2$. So $D(\varphi) = \ell(\varphi - \varphi(p))$ for exactly one linear form $\ell$ on $\mathfrak{m}_p/\mathfrak{m}_p^2$. By part 1, $\mathfrak{m}_p/\mathfrak{m}_p^2$ is the dual space of $T_pX$. A finite-dimensional space is its own double dual, so $\ell = \ell_v$ for exactly one $v \in T_pX$.
:::

For the vertex of the cone, $I(X)$ is generated by $xz - y^2$, so $T_oX = k^3$, and the classes of $x, y, z$ are a basis of $\mathfrak{m}_o/\mathfrak{m}_o^2$. A7 found the same in @ex:rlr-cone.

The space $\mathfrak{m}_p/\mathfrak{m}_p^2$ depends only on the local ring. So we can now define the tangent space of a quasi-projective variety $X$ at $p$ as the dual space of $\mathfrak{m}_p/\mathfrak{m}_p^2$, or as the space of the derivations at $p$. A point has an affine open neighbourhood $U$ in $X$ (@prop:mrat-affine-basis), and $\mathcal{O}_{U,p} = \mathcal{O}_{X,p}$. So for each embedding of $U$ in an affine space, $T_pX$ is the space of @def:tspc-tangent. An isomorphism $X \to Y$ with $p \mapsto q$ gives $T_pX \cong T_qY$. If $Y \subseteq X$ is closed and $p \in Y$, then more equations hold on $Y$, and so $T_pY \subseteq T_pX$.

The Krull dimension of $\mathcal{O}_{X,p}$ is the largest dimension of a component of $X$ through $p$. In fact the chains of primes of $\mathcal{O}_{X,p}$ are the chains of irreducible closed subsets that contain $p$. By @thm:vdim-trdeg each component $Z$ through $p$ has a chain of length $\dim Z$ that ends in $p$. We write $\dim_p X$ for this number, the dimension of $X$ at $p$. For a Noetherian local ring $\dim \le \operatorname{edim}$ (A7, @prop:rlr-dim-edim), so
$$ \dim T_pX \ge \dim_p X \qquad \text{for every } p \in X . $$ {#eq:tspc-dim-bound}

::: check chk:tspc-tangent
1. Find the tangent spaces of $V(xy)$ at $(0, 0)$ and at $(1, 0)$.
2. Let $X = \mathbb{A}^n$. Which derivation at $p$ belongs to $e_i$, and which class in $\mathfrak{m}_p/\mathfrak{m}_p^2$ is dual to it?
3. The three coordinate axes in $\mathbb{A}^3$ and three lines through $0$ in $\mathbb{A}^2$ both look like three lines through a point. Show with tangent spaces that these two varieties are not isomorphic.
:::
