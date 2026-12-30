---
title: Axis and centre
---

A translation of the affine plane fixes each point at infinity. It also fixes each line in its own direction. So it fixes all points of one line, and all lines through one point. A scaling with the centre $0$ fixes each point at infinity too, and each line through $0$. This section shows that the two properties always come together.

Let $\alpha \ne 1$ be a collineation of a projective plane. An axis of $\alpha$ is a line whose points are all fixed by $\alpha$. A centre of $\alpha$ is a point such that all lines through it are fixed. A fixed line is mapped onto itself, but its points can move. We use often that the line through two different fixed points is fixed, and so is the common point of two different fixed lines.

::: theorem thm:plax-axis-centre (Axis and centre) {lean="none: this library has not stated it yet"}
Let $\alpha \ne 1$ be a collineation of a projective plane. Then $\alpha$ has an axis if and only if it has a centre. In this case the axis $l$ and the centre $C$ are unique. Each fixed point is $C$ or lies on $l$, and each fixed line is $l$ or goes through $C$.
:::

::: proof
*An axis gives a centre.* Let $l$ be an axis. A line $m \ne l$ through a fixed point that is not on $l$ contains two fixed points, this one and $m \cap l$. So $m$ is fixed. If $\alpha$ has a fixed point $C$ that is not on $l$, then all lines through $C$ are fixed, and $C$ is a centre.

Suppose that $\alpha$ has no fixed point off $l$. Let $P$ be a point off $l$ and $P' = \alpha(P)$. Then $P' \ne P$, and $P'$ is not on $l$. Let $X = PP' \cap l$. The line $PX$ is mapped to the line $P'X$, and both are $PP'$. So $PP'$ is a fixed line, for each $P$ off $l$. Choose one such $P$ and let $C = PP' \cap l$. Let $Q$ be any point off $l$, and $Q' = \alpha(Q)$. If $QQ' \ne PP'$, then the common point of these two fixed lines is a fixed point, so it lies on $l$, and it is $C$. So $QQ'$ goes through $C$ in all cases. Now let $m \ne l$ be a line through $C$, and take $Q \ne C$ on it. Then $m = CQ = QQ'$ is fixed. The line $l$ is fixed as well. So $C$ is a centre.

*A centre gives an axis.* A collineation of a plane is a collineation of the dual plane, where a centre is an axis and an axis is a centre. So this is the dual of the first part.

*Fixed points.* Let $l$ be an axis and $C$ a centre. Let $R$ be a fixed point that is not on $l$ and not $C$. Each line through $R$ is fixed, as we saw. A point $P$ that is not on the line $CR$ is the common point of the fixed lines $CP$ and $RP$, so $P$ is fixed. Now let $P$ be on $CR$, and take a line $m \ne CR$ through $P$. It contains two points that are not on $CR$, so $m$ is fixed, and $P = m \cap CR$ is fixed, because $CR$ is a fixed line. So $\alpha = 1$, which is a contradiction. So each fixed point is $C$ or lies on $l$. Dually each fixed line is $l$ or goes through $C$.

*Uniqueness.* Let $l'$ be an axis with $l' \ne l$. It has at least three points. One is on $l$, and the others are fixed points off $l$. But there is at most one of these, and this is a contradiction. Dually the centre is unique.
:::

::: definition def:plax-central (Central collineation, elation, homology) {lean="none: Mathlib has no central collineations of a plane; the tie waits for Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
A **central collineation** is a collineation $\alpha \ne 1$ with an axis $l$ and a centre $C$. It is an **elation** if $C$ lies on $l$, and a **homology** if $C$ does not lie on $l$.
:::

::: lean def:plax-central
:::

The identity is neither an elation nor a homology. We say so each time when a group needs it. The word homology has another meaning in topology, and the two have nothing to do with each other.

::: example ex:plax-elation-three (Elations and homologies over $\mathbb{F}_3$)
Let $\alpha$ be the map $[x : y : z] \mapsto [x + z : y : z]$ of $\mathbf{P}^2(\mathbb{F}_3)$. It fixes each point with $z = 0$, so the line $z = 0$ is its axis. A line $by + cz = 0$ through $[1 : 0 : 0]$ is mapped to itself, since $y$ and $z$ do not change. So $[1 : 0 : 0]$ is the centre. It is on the axis, so $\alpha$ is an elation. Its powers are $\alpha^2 \colon [x : y : z] \mapsto [x + 2z : y : z]$ and $\alpha^3 = 1$.

The maps $[x : y : z] \mapsto [x + sz : y + tz : z]$ with $s, t \in \mathbb{F}_3$ all fix the line $z = 0$ point by point. For $(s, t) \ne (0, 0)$ such a map has the centre $[s : t : 0]$. They form a group of nine elements. It has eight elations, and each of the four points of the axis is the centre of two of them.

The map $[x : y : z] \mapsto [x : y : 2z]$ has the same axis. It fixes each line through $[0 : 0 : 1]$. So it is a homology with the centre $[0 : 0 : 1]$, and its order is $2$.
:::

::: example ex:plax-moulton-elations (Translations of Moulton's plane)
For $s \in \mathbb{R}$ with $s \ne 0$ the map $(x, y) \mapsto (x + s, y)$ maps each line of Moulton's plane onto a line of the same slope. A bent line with the bend $(a, 0)$ goes to the one with the bend $(a + s, 0)$. So the map extends to the extended plane, and it fixes each point at infinity. The horizontal lines are fixed. So this is an elation. Its axis is the line at infinity, and its centre is the point at infinity of the horizontal lines. The map $(x, y) \mapsto (x, y + s)$ is no collineation, since it moves the bend of a bent line away from the axis.
:::

## One image is enough

::: proposition prop:plax-determined (A central collineation is determined by one image) {lean="none: this library has not stated it yet"}
Let $l$ be a line, $C$ a point, and $P$ a point with $P \ne C$ that is not on $l$. Let $P'$ be a point on $CP$ with $P' \ne C$ that is not on $l$. Then there is at most one collineation $\alpha$ that fixes each point of $l$ and each line through $C$ and has $\alpha(P) = P'$. For each point $Q$ that is not on $l$ and not on $CP$,
$$ \alpha(Q) = CQ \cap P'X \qquad \text{with } X = PQ \cap l . $$ {#eq:plax-image}
:::

::: proof
The point $Q$ is on the line $PX$, and $\alpha$ maps this line to $P'X$, since $X$ is fixed. The line $CQ$ is fixed. So $\alpha(Q)$ lies on $CQ$ and on $P'X$. These lines are different: $C$ and $P'$ are different points of $CP$, so a line that contains both is $CP$, and $Q$ is not on $CP$. This proves @eq:plax-image.

So $\alpha$ is known at all points off $CP$ and at the points of $l$. The point $C$ is fixed, because it is the common point of two fixed lines. Let $R$ be a point on $CP$ that is not $C$ and not on $l$. Take $Q$ as above, and let $Q' = \alpha(Q)$. Then @eq:plax-image with $Q, Q'$ in place of $P, P'$ gives $\alpha(R)$, since $R$ is not on $CQ$. So $\alpha$ is determined.
:::

@fig:plax-elation shows the construction. You can always draw $Q'$ from $C$, $l$, $P$ and $P'$. But the map that you get need not be a collineation. If it is one for each choice of $C$, $l$, $P$ and $P'$, then the plane is Desarguesian, and the converse holds. Chapter 2 proves this.

::: figure fig:plax-elation {fig=g25-plax-elation width=0.75}
Centre $C$, axis $l$ and one image $P'$ of $P$ determine the image $Q'$ of each other point $Q$. The line $PQ$ meets the axis in $X$, and $X$ is fixed. So $Q'$ is on the line $P'X$ and on the fixed line $CQ$. Here $C$ lies on $l$, and the map is an elation.
:::

## The group of elations

::: theorem thm:plax-elation-group (Elations with one axis) {lean="none: this library has not stated it yet"}
Let $l$ be a line of a projective plane.

1. The elations with axis $l$ form a group $E$ together with $1$. For each point $C$ of $l$, those with centre $C$ form a subgroup $E_C$ together with $1$.
2. Suppose that $E$ contains two elations with different centres. Then $E$ is abelian. Either all elements of $E$ except $1$ have infinite order, or there is a prime $p$ such that they all have the order $p$.
:::

::: proof
*Part 1.* The inverse of an elation with axis $l$ and centre $C$ fixes the same points and lines, so it is also one. Let $\alpha, \beta \in E$ and $\alpha \beta \ne 1$. The product fixes each point of $l$, so it has a centre. Suppose that the centre is not on $l$. It is a fixed point $R$ of $\alpha \beta$, so $\beta(R) = \alpha^{-1}(R)$. Call this point $R'$. If $R' = R$, then $\alpha$ and $\beta$ have a fixed point off $l$. By @thm:plax-axis-centre an elation has none, so $\alpha = \beta = 1$, which is excluded. So $R' \ne R$. The line $RR'$ is fixed by $\beta$: we saw in the proof of @thm:plax-axis-centre that $R \beta(R)$ is a fixed line. So the centre of $\beta$ is $RR' \cap l$. The same holds for $\alpha^{-1}$. By @prop:plax-determined, $\beta = \alpha^{-1}$ and $\alpha \beta = 1$. This is a contradiction. So $\alpha \beta \in E$.

If $\alpha$ and $\beta$ have the centre $C$, then $\alpha \beta$ fixes each line through $C$. So $\alpha \beta$ is $1$ or has the centre $C$.

*Part 2, the group is abelian.* Let $\alpha \in E_C$ and $\beta \in E_D$ with $C \ne D$, both not $1$. The collineation $\alpha \beta \alpha^{-1}$ has the axis $\alpha(l) = l$ and the centre $\alpha(D) = D$. So it is in $E_D$, and $\gamma = (\alpha \beta \alpha^{-1}) \beta^{-1}$ is in $E_D$. In the same way $\gamma = \alpha (\beta \alpha^{-1} \beta^{-1})$ is in $E_C$. A collineation $\ne 1$ has only one centre, so $\gamma = 1$, and $\alpha$ and $\beta$ commute.

Let $\alpha, \alpha'$ be two elements of $E_C$ that are not $1$. By the hypothesis there is an elation $\beta \in E$ with a centre $D \ne C$. Then $\alpha \beta$ is not in $E_C$, since otherwise $\beta$ would be. So $\alpha \beta$ is an elation with a centre different from $C$, and $\alpha'$ commutes with $\alpha \beta$ and with $\beta$. So it commutes with $\alpha = (\alpha \beta) \beta^{-1}$. This shows that $E$ is abelian.

*Part 2, the orders.* Suppose that some element of $E$ except $1$ has a finite order. A power of it has a prime order $p$. Call this power $\alpha$ and let $C$ be its centre. Let $\beta \in E$ have a centre $D \ne C$. The product $\alpha \beta$ is not in $E_C$ and not in $E_D$, so it is an elation with a third centre $G$. Since $E$ is abelian,
$$ (\alpha \beta)^p = \alpha^p \beta^p = \beta^p . $$
The left side is in $E_G$ and the right side is in $E_D$. So $\beta^p = 1$. This holds for each $\beta$ in $E$ whose centre is not $C$, and such a $\beta \ne 1$ exists. Now let $\alpha' \ne 1$ be any element of $E_C$. The same argument with $\beta$ in place of $\alpha$ gives $\alpha'^p = 1$. So each element of $E$ except $1$ has the order $p$.
:::

In a finite plane all elements of $E$ have finite order. So if two elations with axis $l$ have different centres, then $E$ is an abelian group in which each element except $1$ has the same prime order $p$. For $\mathbf{P}^2(\mathbb{F}_3)$ we saw the group with nine elements and $p = 3$. For the extended plane $\mathbf{P}^2(\mathbb{R})$ all elations have infinite order.

::: check chk:plax-central
1. Find the axis and the centre of the collineation $[x : y : z] \mapsto [2x : y : z]$ of $\mathbf{P}^2(\mathbb{F}_5)$. Is it an elation or a homology?
2. A collineation fixes each point of a line $l$ and two points that are not on $l$. What is it?
3. In the plane of order $2$, how many elations have a given axis?
:::
