---
title: The class algebra
---

## Class constants

For a class $C$ let $z_C = \sum_{x \in C} x$ be its class sum in $\mathbb{C}[G]$. By @prop:chor-class-sums the class sums are a basis of the center of $\mathbb{C}[G]$, and their products are integer combinations of class sums. We number the classes $C_1, \dots, C_r$, with $g_k \in C_k$, and write $z_i$ for $z_{C_i}$.

::: definition def:ctab-class-constants (Class algebra constants)
The **class algebra constant** $a_{ijk}$ is the number of pairs $(x, y) \in C_i \times C_j$ with $xy = g_k$.
:::

::: lean def:ctab-class-constants
:::

The number does not depend on the choice of $g_k$ in $C_k$. If $g_k' = hg_kh^{-1}$, then $(x, y) \mapsto (hxh^{-1}, hyh^{-1})$ is a bijection between the two sets of pairs. The coefficient of $g_k$ in $z_iz_j$ is $a_{ijk}$, and so
$$ z_iz_j = \sum_{k=1}^{r} a_{ijk}z_k . $$
These are the constants $a_{CDE}$ of @prop:chor-class-sums. Frobenius started his theory from them in 1896. The table gives them.

::: theorem thm:ctab-class-constants (Class constants from the table) {lean="none: the proof needs that the irreducible characters form a basis of the class functions, which Mathlib does not have, and is left to a later pass"}
For all classes $C_i, C_j, C_k$,
$$ a_{ijk} = \frac{|C_i|\,|C_j|}{|G|}\sum_{\chi \in \operatorname{Irr}(G)}\frac{\chi(g_i)\chi(g_j)\overline{\chi(g_k)}}{\chi(1)} . $$
:::

::: proof
Let $\omega_\chi$ be the central character of $\chi$ (@def:chor-central-character). It is a homomorphism of algebras with $\omega_\chi(z_i) = |C_i|\chi(g_i)/\chi(1)$. Apply it to $z_iz_j = \sum_l a_{ijl}z_l$:
$$ \frac{|C_i||C_j|\chi(g_i)\chi(g_j)}{\chi(1)^2} = \sum_{l} a_{ijl}\frac{|C_l|\chi(g_l)}{\chi(1)} . $$
Multiply by $\chi(1)\overline{\chi(g_k)}$ and sum over $\chi \in \operatorname{Irr}(G)$. On the right, @thm:ctab-column-orthogonality gives $\sum_\chi \chi(g_l)\overline{\chi(g_k)} = \delta_{lk}|G|/|C_k|$. So the right side becomes $a_{ijk}|G|$, and dividing by $|G|$ gives the formula.
:::

@fig:ctab-class-algebra shows the products of class sums for $S_3$, with the classes $1$, $t$ of the three transpositions, and $c$ of the two $3$-cycles.

::: figure fig:ctab-class-algebra {fig=a8-ctab-class-algebra width=0.95}
Left: the products of the class sums of $S_3$. The product $z_tz_t = 3z_1 + 3z_c$ is marked. Right: the nine products $xy$ of two transpositions. The three on the diagonal are $1$, and each $3$-cycle occurs three times.
:::

The formula checks this. The table of $S_3$ has the rows $1, 1, 1$, then $1, -1, 1$, then $2, 0, -1$. For $a_{ttc}$ the sum is $1 + 1 + 0 = 2$, and $\frac{3 \cdot 3}{6} \cdot 2 = 3$. For $a_{ccc}$ the sum is $1 + 1 + \frac{(-1)^3}{2} = \frac{3}{2}$, and $\frac{2 \cdot 2}{6} \cdot \frac{3}{2} = 1$. So $z_cz_c = 2z_1 + z_c$, since $(1\ 2\ 3)^2 = (1\ 3\ 2)$ and $(1\ 2\ 3)(1\ 3\ 2) = 1$.

In $A_5$, let $C_i = C_j$ be the class of the $15$ involutions and $C_k$ the class $K$ of $(1\ 2\ 3\ 4\ 5)$. The sum over the five rows is $1 + \frac{\varphi}{3} + \frac{1 - \varphi}{3} + 0 + 0 = \frac{4}{3}$, so
$$ a_{ijk} = \frac{15 \cdot 15}{60} \cdot \frac{4}{3} = 5 . $$
So a $5$-cycle is a product of two involutions of $A_5$ in exactly five ways. We can see the five pairs. If $s$ is an involution with $sgs^{-1} = g^{-1}$, then $(sg)^2 = 1$ and $g = s \cdot (sg)$. For $g = (1\ 2\ 3\ 4\ 5)$, the five reflections of a pentagon with the vertices $1, \dots, 5$ in order are such $s$, and they are even.

## Commuting pairs

The constants count solutions of equations in $G$. The simplest count is that of commuting pairs.

::: proposition prop:ctab-commuting-pairs (Commuting pairs)
Let $G$ have $k$ classes. The number of pairs $(x, y) \in G \times G$ with $xy = yx$ is $k|G|$.
:::

::: proof
For a fixed $x$ the number of $y$ is $|C_G(x)|$. The class $C$ of $x$ has $|G|/|C_G(x)|$ elements by @prop:act-class-size, so each class contributes $|C| \cdot |G|/|C| = |G|$. There are $k$ classes.
:::

::: lean prop:ctab-commuting-pairs
:::

The table gives a second proof. By @thm:ctab-column-orthogonality, $|C_G(x)| = \sum_\chi |\chi(x)|^2$. Summing over $x$ gives $\sum_\chi |G|\langle \chi, \chi \rangle = k|G|$. @exr:ctab-commuting-proof gives a third proof through Burnside's lemma. So $S_3$ has $18$ commuting pairs, $D_4$ and $Q_8$ have $40$ each, $S_4$ has $120$ and $A_5$ has $300$.

The quotient $k/|G|$ is the chance that two elements chosen at random commute. For $A_5$ it is $5/60 = 1/12$. For a group that is not abelian it is at most $5/8$, and $D_4$ reaches this bound.

::: check chk:ctab-class-algebra
1. Use the formula to compute $a_{tt1}$ in $S_3$, and check it by counting.
2. In $S_4$, why is $(1\ 2\ 3\ 4)$ not a product of two transpositions?
3. How many commuting pairs does $A_4$ have?
:::
