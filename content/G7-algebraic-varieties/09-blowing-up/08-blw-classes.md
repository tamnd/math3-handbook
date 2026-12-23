---
title: Curves on the plane blown up at points
---

## The class of a curve

Let $p_1, \dots, p_r$ be different points of $\mathbb{P}^2$, and let $\sigma : S \to \mathbb{P}^2$ be the blow-up at these points, with the exceptional curves $E_1, \dots, E_r$. An irreducible curve on $S$ is one of the $E_i$ or the strict transform of an irreducible plane curve. We allow multiplicities as for plane curves. So a *curve on $S$* is a finite sum of irreducible curves with coefficients $\ge 0$, not all $0$. The strict transform of a form $F$ is the sum of the strict transforms of its irreducible factors, each as often as it occurs.

::: definition def:blw-class (Class of a curve) {lean="none: Mathlib has no strict transforms of plane curves on a blown-up plane, so their classes in Z^(r + 1) have no statement there"}
Let $F$ be a plane curve of degree $d$ with the multiplicities $m_i = m_{p_i}(F)$. The **class on a blown-up plane** of its strict transform is $(d; m_1, \dots, m_r) \in \mathbb{Z}^{r + 1}$. The class of $E_i$ is $(0; 0, \dots, -1, \dots, 0)$ with $-1$ at the place $i$. The class of a sum of curves is the sum of the classes. For two classes we set
$$ (d; m_1, \dots, m_r) \cdot (d'; m_1', \dots, m_r') = dd' - \sum_{i = 1}^r m_im_i' . $$ {#eq:blw-form}
The *self-intersection number* of a curve is the value of this product for its class with itself.
:::

This fits together, since degrees and multiplicities add in a product of forms. The class of $E_i$ is chosen such that the total transform has a simple class. It contains $E_i$ with the multiplicity $m_i$ (@exr:blw-total), so its class is
$$ (d; m_1, \dots, m_r) + \sum_i m_i(0; 0, \dots, -1, \dots, 0) = (d; 0, \dots, 0) . $$ {#eq:blw-total-class}

Near each point $q$ of $S$ a curve $C$ on $S$ has an equation $f$ in local coordinates of a plane (@cor:blw-smooth-surface). For two curves $C$ and $D$ with the equations $f$ and $g$ near $q$ we set $i_q(C, D) = \dim_k \mathcal{O}_{S, q}/(f, g)$, as in the plane.

::: theorem thm:blw-classes (Common points and classes) {lean="none: Mathlib has no curves on a blown-up plane with their intersection numbers, so the formula with the classes has no statement there"}
Let $C$ and $D$ be curves on $S$ without common components. Then
$$ \sum_{q \in S}i_q(C, D) = [C] \cdot [D] , $$ {#eq:blw-classes}
where $[C]$ and $[D]$ are the classes. In particular $[C] \cdot [D] \ge 0$, and it is $0$ exactly when $C$ and $D$ are disjoint.
:::

::: proof
Both sides are additive in $C$ and in $D$ (@thm:bzt-rules). So let $C$ and $D$ be irreducible.

*Two strict transforms.* Let $C$ and $D$ come from the forms $F$ and $G$ of degrees $d$ and $d'$. Outside the curves $E_i$ the map $\sigma$ is an isomorphism. By @eq:blw-noether-step the sum of $i_q(C, D)$ over $q \in E_i$ is $i_{p_i}(F, G) - m_im_i'$. This also holds if $m_i$ or $m_i'$ is $0$. Bézout's theorem (@thm:bzt-bezout) gives
$$ \sum_{q \in S}i_q(C, D) = \sum_{p \in \mathbb{P}^2}i_p(F, G) - \sum_i m_im_i' = dd' - \sum_i m_im_i' . $$

*A strict transform and $E_i$.* The product of the classes is $m_i$. If $m_i = 0$, the curves are disjoint. Otherwise we take $p_i$ as the origin of coordinates such that $x = 0$ is no tangent line of $F$. In the first chart $E_i$ has the equation $x = 0$. By @lem:blw-ring the sum of the numbers $\dim \mathcal{O}_q/x\mathcal{O}_q$ is $\dim \mathcal{O}_1/x\mathcal{O}_1 = m_i$.

*Two exceptional curves.* $E_i$ and $E_j$ with $i \ne j$ are disjoint, and the product of their classes is $0$.
:::

## Negative curves

The curve $E_i$ has the self-intersection number $-1$.

::: corollary cor:blw-negative (Curves that cannot move) {lean="none: Mathlib has no curves on a blown-up plane with their classes, so this corollary has no statement there"}
Let $C$ be an irreducible curve on $S$ with $[C] \cdot [C] < 0$. Then $C$ is the only curve on $S$ with the class $[C]$.
:::

::: proof
Let $D$ be a curve with $[D] = [C]$. Then $[C] \cdot [D] < 0$, so $C$ and $D$ have a common component, which is $C$. Hence $D = C + D'$, where $D'$ is $0$ or a curve with the class $0$. A curve of degree $0$ is a sum $\sum n_iE_i$ with the class $(0; -n_1, \dots, -n_r)$. So $D' = 0$.
:::

::: example ex:blw-hexagon (The hexagon)
Blow up the three coordinate points as in @prop:blw-cremona. The line $x = 0$ passes through $p_2$ and $p_3$, so $L_1$ has the class $(1; 0, 1, 1)$. In the same way $L_2$ has $(1; 1, 0, 1)$ and $L_3$ has $(1; 1, 1, 0)$. All six sides of the hexagon in @fig:blw-cremona have the self-intersection number $-1$. The product of two different sides is $1$ for neighbours, for example $L_1 \cdot E_2 = 1$, and $0$ otherwise, for example $L_1 \cdot L_2 = 1 - 1 = 0$.
:::

Take six points of the plane, no three on a line and not all on a conic. They give $27$ curves with the number $-1$: the $6$ curves $E_i$, the $15$ lines through two of the points, and the $6$ conics through five of them. In Chapter 11 they become the $27$ lines on a cubic surface.

## Beyond curves

A surface can be singular along a whole curve, so blow-ups of points are not enough for its resolution. One can also blow up along a smooth subvariety. The theorem of Hironaka [@hironaka1964] holds in all dimensions. Let $X$ be an irreducible projective variety over a field of characteristic $0$. Then there are a smooth projective variety $X'$ and a birational morphism $X' \to X$ that is an isomorphism over the smooth points of $X$. It is a composition of blow-ups along smooth subvarieties. We do not prove or use this theorem.

::: check chk:blw-classes
1. Compute the self-intersection number of the strict transform of a nodal cubic, if we blow up its node.
2. Let $r = 1$. Show that the lines through $p_1$ give disjoint curves on $S$ with self-intersection number $0$.
3. Two conics pass through the same four points $p_1, \dots, p_4$, and we blow up these points. How many common points have the strict transforms?
:::
