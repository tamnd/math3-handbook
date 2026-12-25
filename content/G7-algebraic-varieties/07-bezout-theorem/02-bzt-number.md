---
title: The intersection number
---

## The definition

Near a common point $p$ two curves $f = 0$ and $g = 0$ have a ring of their own: the local ring of the plane at $p$, modulo $f$ and $g$. For the parabola $f = y - x^2$ and the line $g = y$ this ring is $k[x]/(x^2)$, of dimension $2$ over $k$. For $g = y - x$ it is $k$, of dimension $1$. We take this dimension as the number.

Let $\mathcal{O}_p = \mathcal{O}_{\mathbb{P}^2, p}$ be the local ring of the plane at $p$. A form $F$ of degree $d$ is not a function, but $F/L^d$ lies in $\mathcal{O}_p$ if $L$ is a linear form with $L(p) \ne 0$. Another choice $L'$ multiplies $F/L^d$ by the unit $(L/L')^d$. So for nonzero forms $F$ and $G$ of degrees $d$ and $e$ the ideal
$$ (F, G)_p = \left( \frac{F}{L^d}, \frac{G}{L^e} \right) \subseteq \mathcal{O}_p $$
does not depend on $L$.

::: definition def:bzt-number (Intersection number)
Let $F$ and $G$ be nonzero forms in $k[x, y, z]$ and $p \in \mathbb{P}^2$. Repeated factors and common factors are allowed. The **intersection number of two plane curves** $F$ and $G$ at $p$ is
$$ i_p(F, G) = \dim_k \mathcal{O}_p/(F, G)_p , $$
an integer $\ge 0$ or $\infty$. For nonzero polynomials $f, g \in k[x, y]$ and $p \in \mathbb{A}^2$ we put $i_p(f, g) = \dim_k \mathcal{O}_{\mathbb{A}^2, p}/(f, g)$.
:::

::: lean def:bzt-number
:::

The two versions agree. If $p = [a : b : 1]$, take $L = z$. Then $\mathcal{O}_p$ is the localization of $k[x, y]$ at the maximal ideal of $(a, b)$ (@prop:mrat-local-ring), and $F/z^d$ is the dehomogenization $f = F(x, y, 1)$. So $i_p(F, G) = i_{(a, b)}(f, g)$, and the same holds in the other affine parts. A change of coordinates $T$ of $\mathbb{P}^2$ gives an isomorphism $\mathcal{O}_{T(p)} \to \mathcal{O}_p$, $u \mapsto u \circ T$. It carries $(F, G)_{T(p)}$ to $(F \circ T, G \circ T)_p$. So the number does not depend on coordinates.

For a line we know the number already. Let $f = y$ and $p = (a, 0)$. Then $\mathcal{O}_p/(y, g)$ is the quotient of $k[x]_{(x - a)}$ by $g(x, 0)$, and therefore
$$ i_{(a, 0)}(y, g) = \text{the order of the zero of } g(x, 0) \text{ at } x = a , $$ {#eq:bzt-line}
which is $\infty$ if $g(x, 0) = 0$. After a change of coordinates this is the number of @prop:pcrv-lines for an arbitrary line.

::: proposition prop:bzt-finite (When the number is zero or infinite) {lean="none: the Lean files define the intersection number as a dimension over k, but its finiteness needs the Nullstellensatz for the ideal (f, g) in the local ring, which Mathlib does not give as a short proof"}
Let $F$ and $G$ be nonzero forms in $k[x, y, z]$ and $p \in \mathbb{P}^2$.

1. $i_p(F, G) = 0$ if and only if $F(p) \ne 0$ or $G(p) \ne 0$.
2. $i_p(F, G)$ is finite if and only if $F$ and $G$ have no common irreducible factor that vanishes at $p$.
:::

::: proof
Let $p$ be the origin of an affine part, with $f$ and $g$ the dehomogenizations. Let $\mathcal{O} = k[x, y]_{(x, y)}$ with the maximal ideal $\mathfrak{m} = (x, y)\mathcal{O}$. An irreducible factor of $F$ that vanishes at $p$ becomes an irreducible factor of $f$ that vanishes at the origin, and conversely (@lem:pvar-homogenization).

*Part 1.* The quotient is $0$ exactly when $(f, g) = \mathcal{O}$. In a local ring this means that $f$ or $g$ is a unit, that is, not $0$ at the origin.

*Part 2, a common factor.* Let $h$ be a common irreducible factor with $h(0, 0) = 0$, and suppose that $\mathcal{O}/(f, g)$ has finite dimension $N$. Then its quotient $M = \mathcal{O}/(h)$ has dimension at most $N$. By Nakayama's lemma (@thm:jrad-nakayama) the chain $M \supseteq \mathfrak{m}M \supseteq \mathfrak{m}^2M \supseteq \cdots$ is strict until it reaches $0$. So $\mathfrak{m}^NM = 0$, and $x^N$ and $y^N$ lie in $h\mathcal{O}$. Clear the denominators: $ux^N = ha$ with polynomials $u$ and $a$, and $u(0, 0) \ne 0$. The irreducible $h$ does not divide $u$, so it divides $x$. In the same way it divides $y$. This is impossible.

*Part 2, no common factor.* Write $f = cf_1$ and $g = cg_1$, where $c$ is a greatest common divisor of $f$ and $g$. By assumption $c(0, 0) \neq 0$. So $c$ is a unit of $\mathcal{O}$ and $(f, g)\mathcal{O} = (f_1, g_1)\mathcal{O}$. The set $V(f_1, g_1)$ is finite (@prop:avar-plane-closed). Choose a polynomial $u$ with $u(0, 0) \neq 0$ that vanishes at the points of $V(f_1, g_1)$ other than the origin. Then $ux$ and $uy$ vanish on $V(f_1, g_1)$. By the Nullstellensatz (@thm:avar-dictionary) there is $N$ with $(ux)^N, (uy)^N \in (f_1, g_1)$. Since $u$ is a unit of $\mathcal{O}$, both $x^N$ and $y^N$ lie in $(f, g)\mathcal{O}$.

So $\mathcal{O}/(f, g)$ is a quotient of $\mathcal{O}/(x^N, y^N)$. In $k[x, y]/(x^N, y^N)$ each polynomial with nonzero constant term is invertible, because it is a constant plus a nilpotent element. Hence this ring is already $\mathcal{O}/(x^N, y^N)$. Its dimension is $N^2$.
:::

## Counting monomials

::: example ex:bzt-cusp-node (A cusp and a node)
Let $F = y^2z - x^3$ and $G = y^2z - x^3 - x^2z$. At the origin we have $g - f = -x^2$, so the ideal is
$$ (y^2 - x^3, x^2) = (y^2, x^2) . $$
The quotient has the basis $1, x, y, xy$, and the number is $4$.

At a common point $x^2z = 0$. If $z = 0$, then $x = 0$ by $F = 0$. So the only other common point is $q = [0 : 1 : 0]$. In the part $y = 1$ the equations are $z = x^3$ and $z = x^3 + x^2z$. The ideal is $(z - x^3, x^2z) = (z - x^3, x^5)$, and the quotient is $k[x]/(x^5)$. So $i_q(F, G) = 5$, and $4 + 5 = 9 = 3 \cdot 3$. This holds in every characteristic (@fig:bzt-cusp-node).
:::

::: figure fig:bzt-cusp-node {fig=g7-bzt-cusp-node width=0.95}
The cusp $y^2 = x^3$ and the node $y^2 = x^3 + x^2$ (dashed) in two affine parts of the plane. Left the part $z = 1$ with the number $4$ at the origin, right the part $y = 1$ with the number $5$ at the point $[0 : 1 : 0]$. Neither part shows both points.
:::

In general a basis of monomials looks like a staircase. A second pair at the origin shows it: $f = y^2 - x^3$ and $g = x^2y$. Here $y^2$ equals $x^3$, and $x^5 = x^2y^2 = 0$ and $y^3 = x^3y = 0$. So the seven monomials
$$ 1, \; x, \; x^2, \; x^3, \; x^4, \; y, \; xy $$
span the quotient. We shall see in @sec:bzt-rules that the number is $7$, so they are a basis (@fig:bzt-stairs).

::: figure fig:bzt-stairs {fig=g7-bzt-stairs width=0.85}
The box in column $a$ and row $b$ stands for $x^ay^b$. The filled boxes give a basis of $\mathcal{O}/(f, g)$, left for $(y^2 - x^3, x^2)$ and right for $(y^2 - x^3, x^2y)$. The other monomials are $0$ in the quotient or equal to one in the basis, such as $y^2 = x^3$ on the right.
:::

::: check chk:bzt-number
1. Compute $i_p(y - x^2, y - x^3)$ at $p = (0, 0)$ and at $p = (1, 1)$.
2. For which points $p$ is $i_p(xy, xz)$ infinite?
:::
