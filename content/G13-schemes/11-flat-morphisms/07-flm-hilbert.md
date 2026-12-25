---
title: Numbers that do not change
---

## The Hilbert polynomial of a fibre

Let $K$ be a field and $Z \subseteq \mathbb{P}^n_K$ a closed subscheme, defined by a homogeneous ideal $I$. For large $m$ the number $\dim_K(K[x_0, \dots, x_n]/I)_m$ is the value of a polynomial $P_Z(m)$ (@thm:hsam-hilbert). It does not depend on the choice of $I$ (@thm:prj-saturation). This is the [[hilbert-polynomial|Hilbert polynomial]] of $Z$. Its degree is the dimension of $Z$, and its leading coefficient gives the degree of $Z$ (@sec:bzt-degree).

For a family $Z \subseteq \mathbb{P}^n_S$ the fibre over $s$ is a closed subscheme of $\mathbb{P}^n_{\kappa(s)}$, and we count dimensions over $K = \kappa(s)$.

::: proposition prop:flm-limit-hilbert (The limit has the same Hilbert polynomial) {lean="none: the proof is long and is left to a later pass"}
Let $A$ be a discrete valuation ring with the field of fractions $K$, and let $J$ and $J_o$ be as in @cor:flm-limit-ideal. Then for each $m \ge 0$
$$ \dim_K\bigl(K[x_0, \dots, x_n]/JK[x_0, \dots, x_n]\bigr)_m = \dim_{\kappa(o)}\bigl(\kappa(o)[x_0, \dots, x_n]/J_o\bigr)_m . $$ {#eq:flm-limit-hilbert}
So $Z^\ast$ and its flat limit have the same Hilbert polynomial.
:::

::: proof
If $\pi F \in J$, then $F \in J$, by @eq:flm-saturation. So $A[x_0, \dots, x_n]/J$ is torsion-free, and it is flat over $A$ (@prop:flt-pid). Now @prop:flt-hilbert applies.
:::

For any curve $C$ we use this with $A = \mathcal{O}_{C,o}$: a localization changes neither the generic fibre nor the limit.

For the twisted cubic of @ex:flm-cubic both sides are $3m + 1$. The plane nodal cubic has the Hilbert polynomial $3m$ (@fig:flm-hilbert). So the embedded point is necessary: it adds the missing $1$.

::: figure fig:flm-hilbert {fig=g13-flm-hilbert width=0.95}
The number of standard monomials of degree $m$, counted by a program. Left: the twisted cubic and its flat limit have the same values $3m + 1$, and the plane cubic has fewer. Right: two skew lines and their flat limit have the same values for $m \ge 1$, and two crossing lines in a plane have fewer.
:::

The general statement needs no curve.

::: theorem thm:flm-hilbert (Hilbert polynomials in flat families) {lean="none: stated here, not proved"}
Let $S$ be a connected locally Noetherian scheme and $Z$ a closed subscheme of $\mathbb{P}^n_S$ that is flat over $S$. Then the Hilbert polynomials of all fibres $Z_s \subseteq \mathbb{P}^n_{\kappa(s)}$ are equal.
:::

For $S = \operatorname{Spec} A$ with a Noetherian domain $A$ this is one half of @thm:flt-hilbert-polynomial, which A7 states without proof [@hartshorne1977, Theorem III.9.9]. There the converse holds too: if the Hilbert polynomials are equal, then the family is flat. The general case follows from the case of a domain. If $s'$ lies in the closure of $s$, then we restrict the family to this closure with the reduced structure, near $s'$. So the polynomial is constant on each irreducible component of $S$. A Noetherian open set has finitely many components, so the polynomial is locally constant on $S$.

So the dimension and the degree of the fibres are constant in a flat projective family over a connected base. For curves also the constant term of $P_Z$ is constant, and this number is related to the genus.

## Two skew lines that meet

::: example ex:flm-lines (Two lines and an embedded point)
In space let $L$ be the line $x = z = 0$, the $y$-axis. Let $L_t$ be the line $y = z - t = 0$, parallel to the $x$-axis at the height $t$. For $t \neq 0$ they do not meet. For $t = 0$ they cross at the origin. We work in $\mathbb{P}^3$ over a field $k$ with the coordinates $w, x, y, z$, where $L$ is $x = z = 0$ and $L_t$ is $y = z - tw = 0$. The products of the equations are
$$ xy, \quad x(z - tw), \quad yz, \quad z(z - tw) . $$ {#eq:flm-lines}
Let $J$ be the ideal of these forms in $k[t][w, x, y, z]$. As in @ex:flm-cubic the rules for $xy$, $xz$, $yz$ and $z^2$ show that the quotient $T$ is spanned over $k[t]$ in degree $m \ge 1$ by
$$ w^{m - j}x^j \ (0 \le j \le m), \quad w^{m - j}y^j \ (1 \le j \le m), \quad w^{m - 1}z . $$
These are $2m + 2$ monomials. Suppose that $F = \sum a_jw^{m - j}x^j + \sum b_jw^{m - j}y^j + cw^{m - 1}z$ with $a_j, b_j, c \in k[t]$ is $0$ on both lines. On $L$ we get $a_0w^m + \sum b_jw^{m - j}y^j = 0$, so $a_0 = 0$ and all $b_j = 0$. On $L_t$ we get $a_0 + ct = 0$ and $a_j = 0$ for $j \ge 1$. So $F = 0$. Hence $T$ is free over $k[t]$, and $J$ is the ideal of all forms that vanish on both lines. The flat limit is defined by
$$ J_0 = (xy,\ xz,\ yz,\ z^2) . $$ {#eq:flm-lines-limit}
Both Hilbert polynomials are $2m + 2$, twice the polynomial $m + 1$ of one line.
:::

The limit consists of the two crossing lines in the plane $z = 0$ and an embedded point at the origin (@fig:flm-lines). The plane curve $xy = 0$ has the polynomial $2m + 1$. A tangent vector of the limit at the origin is a morphism from $\operatorname{Spec} k[\varepsilon]$, given by $x = \alpha\varepsilon$, $y = \beta\varepsilon$, $z = \gamma\varepsilon$ with $\alpha, \beta, \gamma \in k$ (@def:aff-thickening). The equations have no linear part, so all three numbers are free. Also the direction of $z$ is tangent, along which the lines came together.

::: figure fig:flm-lines {fig=g13-flm-lines width=0.95}
Left: the line $L$ and the line $L_t$ at the height $t$. Right: the flat limit for $t \to 0$. The lines cross, and the arrow at the crossing point is a tangent direction that points out of their plane.
:::

## The blow-up again

The blow-up of $\mathbb{A}^2_k$ at the origin is the closed subscheme $xv = yu$ of $\mathbb{A}^2_k \times \mathbb{P}^1_k$, where $u, v$ are the coordinates on $\mathbb{P}^1$. So it is a projective family over the connected scheme $\mathbb{A}^2_k$. Over a point $(a, b) \neq (0, 0)$ the fibre is given by one linear form $av - bu \ne 0$, and its Hilbert polynomial is $1$. Over the origin the fibre is $\mathbb{P}^1$ with the polynomial $m + 1$. So the family is not flat.

::: check chk:flm-hilbert
1. A flat family over $\mathbb{A}^1_k$ has as general member a smooth conic in $\mathbb{P}^3$. Can the fibre over $0$ be a union of two skew lines? Can it be the double line $z = x^2 = 0$?
2. What is the Hilbert polynomial of $r$ different points of $\mathbb{P}^n(k)$? What does @thm:flm-hilbert say for a flat family of points?
3. Let $Z^\ast$ be the three points $(1 : 0 : 0)$, $(0 : 1 : 0)$ and $(1 : 1 : t)$ of $\mathbb{P}^2$ with $t \neq 0$. How many independent linear forms vanish on the three points for $t \neq 0$, and how many on the flat limit? Does this contradict @eq:flm-limit-hilbert?
4. Is $\{(x : y), t : tx = 0\} \subseteq \mathbb{P}^1_k \times \mathbb{A}^1_k$ flat over the $t$-line? Give the Hilbert polynomials of the fibres.
:::
