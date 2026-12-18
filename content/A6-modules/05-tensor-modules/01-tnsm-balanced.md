---
title: Balanced maps
---

## From vector spaces to modules

A2, Chapter 11 built the [[tensor-product|tensor product]] $V \otimes W$ of two vector spaces over a field $F$. Each bilinear map $\beta : V \times W \to U$ factors through exactly one linear map $\tilde\beta : V \otimes W \to U$, with $\tilde\beta(v \otimes w) = \beta(v, w)$ (@def:tp-tensor-product). If $V$ and $W$ have bases $e_1, \dots, e_m$ and $f_1, \dots, f_n$, the $mn$ tensors $e_i \otimes f_j$ are a basis of $V \otimes W$ (@thm:tp-basis).

A module usually has no basis, and its tensor product can be far smaller. For a case over $\mathbb{Z}$, let $\beta : \mathbb{Z}/4 \times \mathbb{Z}/6 \to A$ be a map into an abelian group $A$ that is additive in each variable, and put $g = \beta(1, 1)$. Additivity gives $\beta(a, b) = ab\, g$. Also $4g = \beta(4, 1) = \beta(0, 1) = 0$ and $6g = \beta(1, 6) = \beta(1, 0) = 0$, so $2g = 6g - 4g = 0$. Thus $\beta(a, b)$ depends only on $ab \bmod 2$.

The map $\mu(a, b) = ab \bmod 2$ from $\mathbb{Z}/4 \times \mathbb{Z}/6$ to $\mathbb{Z}/2$ is well defined, since a change of $a$ by a multiple of $4$, or of $b$ by a multiple of $6$, changes $ab$ by an even number. It is additive in each variable. Each $\beta$ is $h \circ \mu$, where $h : \mathbb{Z}/2 \to A$ is the homomorphism with $h(1) = g$, which exists since $2g = 0$. So $\mu$ is the most general map of its kind, and the tensor product of $\mathbb{Z}/4$ and $\mathbb{Z}/6$ will be $\mathbb{Z}/2$, although $4 \cdot 6 = 24$ (@prop:tnsm-cyclic-groups in @sec:tnsm-over-z).

This chapter carries the construction of A2 over to modules over a ring $R$. Two things change. First, the maps on $M \times N$ move a scalar from one factor to the other, but their values lie in an abelian group. Second, when $R$ is not commutative, $R$ must act on $M$ from the right and on $N$ from the left. @fig:tnsm-opening shows the shape of the universal property that @sec:tnsm-construction proves.


## Balanced maps

A right $R$-module $M$, written $M_R$, has an action $M \times R \to M$ with $m(rs) = (mr)s$ (@def:lmod-right-module).

::: definition def:tnsm-balanced-map (Balanced map)
Let $R$ be a ring, $M$ a right $R$-module, $N$ a left $R$-module and $A$ an abelian group. A map $\beta : M \times N \to A$ is a **balanced map**, or an $R$-balanced map, when for all $m, m' \in M$, $n, n' \in N$ and $r \in R$:

1. $\beta(m + m', n) = \beta(m, n) + \beta(m', n)$;
2. $\beta(m, n + n') = \beta(m, n) + \beta(m, n')$;
3. $\beta(mr, n) = \beta(m, rn)$.
:::

Rules 1 and 2 say that $\beta$ is additive in each variable. They give $\beta(0, n) = \beta(m, 0) = 0$ and $\beta(km, n) = k\, \beta(m, n) = \beta(m, kn)$ for each integer $k$. Rule 3 moves a scalar across the comma, and in both places the scalar stands between the two arguments.

::: example ex:tnsm-balanced (Four balanced maps)
1. The action. Let $R$ act on itself from the right, and let $N$ be a left $R$-module. The map $R \times N \to N$, $(r, n) \mapsto rn$, is balanced: rules 1 and 2 are the distributive laws of $N$, and rule 3 is $(rs)n = r(sn)$.
2. Rows and columns. Let $M = R^{1 \times k}$ be the row vectors over $R$, a right module by $(x_1, \dots, x_k)r = (x_1 r, \dots, x_k r)$, and let $N = R^{k \times 1}$ be the column vectors, a left module. The product $\beta(x, y) = \sum_i x_i y_i$ is balanced, since $\sum_i (x_i r) y_i = \sum_i x_i (r y_i)$. This holds over any ring, such as the quaternions $\mathbb{H}$.
3. Over $\mathbb{Z}$. Rule 3 for $r = k$ follows from rules 1 and 2. So a $\mathbb{Z}$-balanced map is a map that is additive in each variable, such as $\mu$ above.
4. A target with no action. The map $\beta : \mathbb{C} \times \mathbb{C} \to \mathbb{R}$, $\beta(z, w) = \operatorname{Re}(zw)$, is $\mathbb{C}$-balanced, since $\operatorname{Re}((zr)w) = \operatorname{Re}(z(rw))$. But no factor $i$ comes out: $\beta(i, 1) = 0$, while $i\,\beta(1, 1) = i$.
:::

When $R$ is commutative, a [[bilinear-map|bilinear map]] $\beta : M \times N \to P$ into an $R$-module $P$ is balanced, because $\beta(mr, n) = r\beta(m, n) = \beta(m, rn)$. Case 4 shows that the converse fails. Over a commutative ring the tensor product is still an $R$-module with the universal property of A2 (@sec:tnsm-construction).

## Why the sides matter

Over a commutative ring a left module is also a right module, with $mr = rm$. Otherwise this rule fails: $m(rs) = (rs)m$ and $(mr)s = s(rm) = (sr)m$ differ when $rs \neq sr$. A right $R$-module is a left module over the opposite ring $R^{\mathrm{op}}$ (@def:lmod-opposite-ring, @prop:lmod-right-is-left).

Why not take two left modules and ask for $\beta(rm, n) = \beta(m, rn)$? Let $\beta$ be additive in each variable with this rule, and move $r$ and then $s$ across the comma:
$$ \beta((rs)m, n) = \beta(r(sm), n) = \beta(sm, rn) = \beta(m, s(rn)) = \beta(m, (sr)n). $$
The rule applied once to $rs$ gives $\beta((rs)m, n) = \beta(m, (rs)n)$. Subtract: $\beta(m, (rs - sr)n) = 0$ for all $m$, $n$, $r$ and $s$. In the quaternions, $ij - ji = 2k$ is invertible, so each $n$ is $(ij - ji)n'$ with $n' = (2k)^{-1} n$, and $\beta(m, n) = 0$. So over $\mathbb{H}$, with both modules on the left, the only such map is $0$.

With $M$ on the right, the same computation gives no condition:
$$ \beta(m(rs), n) = \beta((mr)s, n) = \beta(mr, sn) = \beta(m, r(sn)) = \beta(m, (rs)n), $$
which is rule 3 for the scalar $rs$. Write $\beta(m, n)$ as a product $m \cdot n$. Then rule 3 is the associative law $(m r) n = m (r n)$, as for row times column in case 2. The tensor product $M \otimes_R N$ is where these products live.

For $R$ not commutative, $m \cdot n$ has in general no scalar multiple from the outside, so the target is an abelian group. An $(S, R)$-bimodule $M$ (@def:lmod-bimodule) lets $S$ act on the left (@sec:tnsm-construction).

::: check chk:tnsm-balanced
1. Is the map $\mathbb{Z}/4 \times \mathbb{Z}/6 \to \mathbb{Z}/3$, $(a, b) \mapsto ab \bmod 3$, well defined?
2. Show that $\beta(m, n) = m + n$ on $\mathbb{Z} \times \mathbb{Z}$ is not balanced, and that $\beta(m, n) = 5mn$ is.
3. Let $R = M_2(\mathbb{R})$, let $M = \mathbb{R}^{1 \times 2}$ with the action $x \mapsto xB$ for $B \in R$, and let $N = \mathbb{R}^{2 \times 1}$ with $y \mapsto By$. Show that $(x, y) \mapsto xy$ is $R$-balanced.
4. Show that each map $\mathbb{Z}/2 \times \mathbb{Z}/3 \to A$ that is additive in each variable is $0$.
:::
