---
title: Infinitely near points
---

## Points over a point

::: definition def:blw-near (Infinitely near points) {lean="none: Mathlib has no blow-ups of surfaces at points with their exceptional curves, so infinitely near points have no statement there"}
Let $p$ be a smooth point of a surface $S$. An **infinitely near point** of $p$ is a point $q_n$, $n \ge 1$, at the end of a chain $q_0 = p, q_1, \dots, q_n$. Here $S_0 = S$, the surface $S_{i + 1}$ is the blow-up of $S_i$ at $q_i$, and $q_{i + 1}$ is a point of the exceptional curve of this blow-up.
:::

Let $F$ be a nonzero form, with repeated factors allowed. We carry the equation of $F$ along the chain. In coordinates with $q_i$ as the origin we divide by the power of $x$ or of $y$, as in @eq:blw-strict. The *multiplicity* $m_q(F)$ at an infinitely near point $q$ is the multiplicity there of the last strict transform. We say that $q$ *lies on* $F$ if $m_q(F) \ge 1$. By @prop:blw-strict, $m_{q_1}(F) \le m_p(F)$, so the multiplicities do not increase along a chain.

## Noether's formula

By @prop:bzt-multiplicities, $i_p(F, G)$ is at least $m_p(F)m_p(G)$. The infinitely near points give the exact difference.

::: theorem thm:blw-noether (Noether's formula) {lean="none: Mathlib has no infinitely near points and no Bezout's theorem, so Noether's formula has no statement there"}
Let $F$ and $G$ be nonzero forms in $k[x, y, z]$, and let $p \in \mathbb{P}^2$ be a point through which they have no common component. Then
$$ i_p(F, G) = \sum_q m_q(F)\,m_q(G) , $$ {#eq:blw-noether}
where $q$ runs through $p$ and its infinitely near points. Only finitely many terms are not $0$.
:::

::: proof
Let $p$ be the origin of an affine plane, let $f, g$ be the equations and $m, m'$ their multiplicities at $p$. If $m = 0$, then $p$ and its infinitely near points do not lie on $F$, and both sides are $0$. The same holds for $m' = 0$. Let $m, m' \ge 1$. We may suppose that $x = 0$ is no tangent line of $f$, and use @lem:blw-ring, which allows repeated factors. Since $f$ and $g$ have no common factor through $p$, the class of $g$ is no zero divisor in $\mathcal{O} = R/(f)$. In $\mathcal{O}_1$ we have $g = x^{m'}g_1$ by @eq:blw-strict. Multiplication by $x$ is injective on $\mathcal{O}_1$, so
$$ i_p(f, g) = \dim \mathcal{O}_1/g\mathcal{O}_1 = \dim \mathcal{O}_1/x^{m'}\mathcal{O}_1 + \dim \mathcal{O}_1/g_1\mathcal{O}_1 . $$
The first term is $m'm$ by part 3 of the lemma. The second is the sum over the points $q$ over $p$ of the numbers $\dim \mathcal{O}_q/g_1\mathcal{O}_q = i_q(f_1, g_1)$. Hence
$$ i_p(f, g) = mm' + \sum_{q \in E}i_q(f_1, g_1) . $$ {#eq:blw-noether-step}
Since $mm' \ge 1$, all numbers $i_q(f_1, g_1)$ are smaller than $i_p(f, g)$. So $f_1$ and $g_1$ have no common factor through $q$, only finitely many of these numbers are not $0$, and the theorem follows by induction on $i_p(f, g)$.
:::

In particular $i_p(F, G) = m_p(F)m_p(G)$ exactly when no point of $E$ lies on both strict transforms. By @prop:blw-strict this means that $F$ and $G$ have no common tangent line at $p$. Two curves that are smooth at $p$ have $n$ common points in one chain, $p$ included, exactly when $i_p(F, G) = n$.

::: example ex:blw-two-cusps (Two cusps)
Let $\operatorname{char} k \ne 2$. The cusps $y^2 = x^3$ and $y^2 = 2x^3$ have the intersection number $6$ at the origin, because $(y^2 - x^3, y^2 - 2x^3) = (y^2, x^3)$. The multiplicities show where this number comes from (@fig:blw-noether). At the origin we have $2 \cdot 2$. In the chart $y = xy_1$ the strict transforms are the parabolas $x = y_1^2$ and $2x = y_1^2$. They touch $E$ and each other in one point $q_1$, where both have multiplicity $1$. We blow up $q_1$ with $x = x_1y_1$ and get the lines $y_1 = x_1$ and $y_1 = 2x_1$. They cross in one more common point $q_2$ and have different directions there. So $6 = 2 \cdot 2 + 1 \cdot 1 + 1 \cdot 1$.
:::

::: figure fig:blw-noether {fig=g7-blw-noether width=0.95}
The two cusps of @ex:blw-two-cusps, their strict transforms after one blow-up, and after two. The numbers are the products of the multiplicities at the common points $p$, $q_1$ and $q_2$. The thick lines are exceptional curves: one in the second picture, and both axes in the last.
:::

::: check chk:blw-noether
1. Find the common infinitely near points of the cusp $y^2 = x^3$ and the line $y = 0$, and check @eq:blw-noether.
2. The curves $y = x^2$ and $y = x^2 + x^5$ meet at the origin. How many common points do they have in the sense of this section?
3. Let $F$ and $G$ have ordinary $m$-fold points at $p$ with the same $m$ tangent lines, and let $i_p(F, G)$ be finite. Show that $i_p(F, G) \ge m^2 + m$.
:::
