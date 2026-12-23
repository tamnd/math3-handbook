---
title: Families that do not jump
---

Throughout the chapter rings are commutative with $1$, and $k$ is a field. The zero ring is allowed. An $A$-module $M$ is flat when each injective map $N' \to N$ of $A$-modules gives an injective map $N' \otimes_A M \to N \otimes_A M$ (A6, @def:injf-flat). Since the tensor product is right exact, $- \otimes_A M$ then keeps every exact sequence exact.

::: definition def:flt-flat-hom (Flat ring homomorphism)
A ring map $\varphi : A \to B$ is a **flat ring homomorphism** when $B$, with $ab = \varphi(a)b$, is a flat $A$-module. We also say that $B$ is flat over $A$.
:::

::: lean def:flt-flat-hom
:::

Localizations $A \to S^{-1}A$ are flat (A6, @prop:injf-localization-exact). So is $A \to A[x_1, \dots, x_n]$, since the monomials form a basis and free modules are flat (A6, @prop:injf-projective-flat).

## A family that is flat

Let $A = k[t]$ and $B = k[x, y, t]/(xy - t)$. The fibre over the point $(t - c)$, with $c \in k$, is the ring $B \otimes_A A/(t - c) = k[x, y]/(xy - c)$ of the curve $xy = c$. In $B$ we can write $t$ as $xy$, so $B = k[x, y]$, and $k[t]$ maps into it by $t \mapsto xy$. Every monomial $x^a y^b$ is $t^b x^{a - b}$ or $t^a y^{b - a}$ in exactly one way, the first when $a \ge b$ and the second when $a < b$. So
$$ B = \bigoplus_{i \ge 0} k[t]\, x^i \oplus \bigoplus_{j \ge 1} k[t]\, y^j , $$ {#eq:flt-xy-basis}
a free $k[t]$-module. Hence $k[t] \to B$ is flat, for every field $k$ of any characteristic. The elements $x^i$ and $y^j$ give a basis of every fibre at the same time. For $c = 0$ this is the usual basis of $k[x, y]/(xy)$.

## A family that jumps

The blow-up of the plane has a chart with the ring map
$$ \varphi : A = k[x, y] \to B = k[x, u], \qquad x \mapsto x, \quad y \mapsto xu . $$ {#eq:flt-blow-up}
Over a point $(a, b)$ with $a \ne 0$ the fibre ring is $B/(x - a, xu - b) \cong k$, one point. Over the origin it is $B/(x) = k[u]$, a line (@fig:kpit-fibre).

The map is not flat. In $A$ the sequence
$$ 0 \longrightarrow A \xrightarrow{\ h \mapsto (yh, -xh)\ } A^2 \xrightarrow{\ (f, g) \mapsto xf + yg\ } A $$ {#eq:flt-koszul}
is exact: if $xf = -yg$, then $y$ divides $f$ by unique factorization. If $B$ were flat, the same sequence over $B$, with $y$ replaced by $xu$, would be exact. But $(u, -1)$ satisfies $x \cdot u + xu \cdot (-1) = 0$, and it is no multiple of $(xu, -x)$. The images $x$ and $xu$ of $x$ and $y$ satisfy a relation in $B$ that does not come from $A$. @sec:flt-equational makes this test into a theorem, and @sec:flt-going-down gives a second proof by dimension.

@fig:flt-map shows how the notions of the chapter are related.

::: figure fig:flt-map {fig=a7-flt-map width=0.95}
The implications that this chapter proves. Upper row: for a finitely presented module, projective, locally free and flat are the same. Lower row: a faithfully flat ring map is flat, and a flat map has going down. For Noetherian local rings going down gives the dimension formula. A flat local homomorphism is faithfully flat.
:::

::: check chk:flt-opening
1. Is $\mathbb{Z} \to \mathbb{Z}/n$ flat for $n \ge 2$? What about $n = 1$?
2. Write $x^2y^5 + 3x^4y$ in the basis of @eq:flt-xy-basis.
3. Find the fibre ring of @eq:flt-blow-up over the point $(0, 1)$.
:::
