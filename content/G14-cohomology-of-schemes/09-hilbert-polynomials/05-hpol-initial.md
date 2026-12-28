---
title: Initial ideals
---

## A weight in place of an order

The Hilbert function of a homogeneous ideal $I$ is the Hilbert function of its [[initial-ideal|initial ideal]] (@prop:grob-macaulay). In A7 this is an equality of two counts. It has a geometric reason: the subscheme of $\operatorname{in}(I)$ is a flat limit of the subscheme of $I$. The parameter of the family comes from a weight that agrees with the monomial order where we need it.

Let $S = k[x_0, \dots, x_n]$ over a field $k$, with a monomial order. For $\omega, \alpha \in \mathbb{Z}^{n+1}$ let $\omega \cdot \alpha = \sum_i \omega_i\alpha_i$.

::: lemma lem:hpol-weight (A weight for finitely many comparisons) {lean="none: the proof uses convex sets of rational vectors, and this library has not stated the lemma yet"}
Let $x^{\alpha_1} > x^{\beta_1}, \dots, x^{\alpha_N} > x^{\beta_N}$ be finitely many true comparisons of monomials of $S$. There is a vector $\omega \in \mathbb{Z}^{n+1}$ with $\omega \cdot \alpha_j > \omega \cdot \beta_j$ for all $j$.
:::

::: proof
For $N = 0$ take $\omega = 0$. Let $N \geq 1$. Put $v_j = \alpha_j - \beta_j$, and let $C \subset \mathbb{R}^{n+1}$ be the convex hull of $v_1, \dots, v_N$. Suppose that $0 \in C$. Then $\sum_{j \in J} c_jv_j = 0$ for a nonempty set $J$ and real numbers $c_j > 0$. This linear system has rational coefficients, so its rational solutions are dense in its real solutions. Hence there is a solution with positive rational numbers, and after multiplication with positive integers $c_j$. But then
$$ \prod_{j \in J} (x^{\alpha_j})^{c_j} = \prod_{j \in J} (x^{\beta_j})^{c_j} , $$
while the order gives $>$. So $0 \notin C$.

Let $\omega$ be the point of the compact convex set $C$ that is nearest to $0$. For $v \in C$ and small $s > 0$ the point $\omega + s(v - \omega)$ of $C$ is not nearer to $0$. This gives $\omega \cdot (v - \omega) \geq 0$, so $\omega \cdot v \geq \lvert\omega\rvert^2 > 0$. The finitely many conditions $\omega \cdot v_j > 0$ remain true for a rational vector near $\omega$, and we multiply it with a common denominator.
:::

## The family

::: theorem thm:hpol-initial (The initial ideal is a flat limit) {lean="none: this library has not stated flat families of closed subschemes yet"}
Let $X \subseteq \mathbb{P}^n_k$ be the closed subscheme of the homogeneous ideal $I \subseteq S$. Fix a monomial order, and let $X_0$ be the closed subscheme of $\operatorname{in}(I)$. There are a closed subscheme $\mathcal{X} \subseteq \mathbb{P}^n_k \times \mathbb{A}^1_k$ and integers $\omega_0, \dots, \omega_n$ with these properties:

1. $\mathcal{X}$ is flat over $\mathbb{A}^1_k$.
2. The fibre over $0$ is $X_0$.
3. For $c \in k^\times$ the change of coordinates $x_i \mapsto c^{\omega_i}x_i$ carries the ideal of the fibre over $c$ to $I$. So this fibre is isomorphic to $X$.

In particular $P_X = P_{X_0}$. For large $m$ the number $P_X(m)$ is the number of standard monomials of $I$ of degree $m$.
:::

::: proof
The homogeneous parts of an element of $I$ lie in $I$, and one of them has the same leading monomial. So there are homogeneous $g_1, \dots, g_r \in I$ with leading coefficient $1$ whose leading monomials generate $\operatorname{in}(I)$. They generate $I$ (@prop:grob-exists). Write
$$ g_j = x^{\alpha_j} + \sum_\beta c_{j\beta}x^\beta , \qquad x^{\alpha_j} > x^\beta \text{ if } c_{j\beta} \neq 0 . $$
By @lem:hpol-weight there is a vector $\omega$ with $\omega \cdot \alpha_j > \omega \cdot \beta$ for all pairs with $c_{j\beta} \neq 0$. Let $u$ be the coordinate of $\mathbb{A}^1_k$. Put
$$ \tilde g_j = x^{\alpha_j} + \sum_\beta c_{j\beta} \, u^{\omega \cdot \alpha_j - \omega \cdot \beta} x^\beta \in S[u] , \qquad \tilde I = (\tilde g_1, \dots, \tilde g_r) , $$ {#eq:hpol-weight-family}
and let $\mathcal{X}$ be the closed subscheme of $\tilde I$.

*The fibres.* For $u = 0$ the forms are the $x^{\alpha_j}$, and they generate $\operatorname{in}(I)$. Let $\theta$ be the automorphism $x_i \mapsto u^{\omega_i}x_i$ of $S[u, u^{-1}]$. It multiplies $x^\beta$ by $u^{\omega \cdot \beta}$, so
$$ \theta(\tilde g_j) = u^{\omega \cdot \alpha_j}g_j . $$ {#eq:hpol-theta}
With $u = c$ this is claim 3.

*The ring $S[u]/\tilde I$ is free over $k[u]$, and the standard monomials of $I$ are a basis.* If a monomial is not standard, then some $x^{\alpha_j}$ divides it. Modulo $\tilde g_j$ it is a combination of smaller monomials of the same degree with coefficients in $k[u]$. There are finitely many monomials of each degree, so after finitely many steps only standard monomials remain. Hence they span. They are linearly independent over $k[u, u^{-1}]$: by @eq:hpol-theta the map $\theta$ carries $\tilde I$ to $I$ and each monomial to a unit times itself, and the standard monomials of $I$ are linearly independent modulo $I$ (@prop:grob-macaulay).

*Flatness.* Let $R_m$ be the part of degree $m$ of $S[u]/\tilde I$. The functions on the open set $x_i \neq 0$ of $\mathcal{X}$ are the direct limit of the free modules $R_m$ with the multiplications by $x_i$ as maps. So they are flat over $k[u]$.

Now all fibres have the same Hilbert polynomial, and $H_I(m) = \dim_k(S/I)_m$ is the number of standard monomials of degree $m$.
:::

The passage from $X$ to $X_0$ is a **Gröbner degeneration**. It replaces $X$ by a scheme that is a union of coordinate subspaces, perhaps with nilpotent functions. Dimension, degree and all numbers $\chi(\mathcal{O}_X(m))$ remain the same, so $p_a(X_0) = p_a(X)$. Other properties are lost. $X_0$ can have many components, and the groups $H^i$ of the limit can be larger.

::: example ex:hpol-twisted-initial (The twisted cubic becomes three lines)
Let $C$ be the twisted cubic with the points $(s^3 : s^2t : st^2 : t^3)$ and the ideal
$$ I = (xz - y^2, \ xw - yz, \ yw - z^2) . $$
We take the lexicographic order with $x > y > z > w$. The leading monomials are $xz$, $xw$ and $yw$. In degree $m$ the monomials that none of them divides are
$$ x^iy^{m-i} , \quad y^iz^{m-i} , \quad z^iw^{m-i} , $$ {#eq:hpol-staircase}
with $3(m + 1) - 2 = 3m + 1$ different ones, since $y^m$ and $z^m$ occur twice. This is $H_C(m)$. So the three monomials generate $\operatorname{in}(I)$, since a larger initial ideal would have fewer standard monomials. Now
$$ \operatorname{in}(I) = (xz, xw, yw) = (x, y) \cap (x, w) \cap (z, w) . $$
The limit is a chain of three lines, and each line meets the next one in a coordinate point. The weight $\omega = (3, 1, 0, 0)$ satisfies the three conditions, and the family is
$$ xz = uy^2 , \qquad xw = u^2yz , \qquad yw = uz^2 . $$ {#eq:hpol-chain-family}
For $u \neq 0$ this is a twisted cubic, for $u = 0$ the chain. The standard monomials @eq:hpol-staircase are lattice points on three edges of a tetrahedron (@fig:hpol-staircase).
:::

::: figure fig:hpol-staircase {fig=g14-hpol-staircase width=0.95}
The limit of the twisted cubic for $u \to 0$. Left: the $35$ monomials of degree $4$ in $x, y, z, w$ as lattice points of a tetrahedron. The $13 = 3 \cdot 4 + 1$ standard monomials lie on the edges $xy$, $yz$ and $zw$. Right: the $3m + 1$ standard monomials of degree $m$ on the path of three edges, for $m = 1, \dots, 4$.
:::

::: example ex:hpol-initial-points (The limit of three points)
Let $\operatorname{char} k \neq 2$, and let $X \subset \mathbb{P}^2$ consist of the points $(0 : 0 : 1)$, $(1 : 1 : 1)$ and $(1 : -1 : 1)$. They are not on a line. Its ideal is
$$ I = (xz - y^2, \ xy - yz, \ x^2 - xz) , \qquad H_I(m) = 1, 3, 3, 3, \dots $$
For the lexicographic order with $x > y > z$ the ideal contains
$$ y(xz - y^2) - z(xy - yz) = -(y^3 - yz^2) , $$
and $\operatorname{in}(I) = (xz, xy, x^2, y^3)$, because this ideal also has $1, 3, 3, 3, \dots$ standard monomials. But $x$ times each variable lies in $\operatorname{in}(I)$. So the subscheme $X_0$ is defined by $(x, y^3)$, a point of length $3$ on the line $x = 0$, with the Hilbert function $1, 2, 3, 3, \dots$ So the initial ideal of a saturated ideal need not be saturated. The number $h^0(\mathcal{I}_X(1))$ jumps from $0$ to $1$ in the limit, and with it $h^1(\mathcal{I}_X(1))$. The Hilbert polynomial $3$ remains.
:::

If the initial ideal is generated by monomials without squares, then counting its standard monomials means counting lattice points. They lie in a union of faces of the simplex $\alpha_0 + \dots + \alpha_n = m$. Each face of dimension $r$ has $\binom{m + r}{r}$ lattice points, and the inclusion-exclusion sum is a polynomial in $m$. In general there are also shifted faces, which come from the powers. This is the count of @thm:hsam-hilbert for a monomial ideal, and the package `examples/G14/hilbert` computes the polynomial.

::: check chk:hpol-initial

1. The quadric $xw - yz$ in $\mathbb{P}^3$ has two possible initial ideals. Find the two limits, and compute the Hilbert polynomial from one of them.
2. Why must the $g_j$ in the proof be homogeneous?
3. Put $u = 1$ and $u = 0$ in @eq:hpol-chain-family. Which numbers of the two fibres must agree, and which one can differ: $\deg$, $p_a$, the number of irreducible components?
:::
