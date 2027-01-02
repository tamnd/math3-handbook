---
title: One centre and one axis
---

By @prop:plax-determined a central collineation is determined by its centre, its axis and the image of one point. The construction in the proof gives an image for each other point. Is the result always a collineation? In Moulton's plane it is not. We now show that it is one if and only if some figures of Desargues close. These are the figures with the same centre and with two of the points $X$, $Y$, $Z$ on the axis.

For a point $C$ and a line $l$ let $\Gamma(C, l)$ be the set of all collineations that fix each point of $l$ and each line through $C$. It is a group. Its elements $\ne 1$ are the central collineations with the centre $C$ and the axis $l$ (@def:plax-central). They are elations if $C$ is on $l$, and homologies if it is not.

::: definition def:dsrg-transitive (Transitive and Desarguesian for a centre and an axis) {lean="none: Mathlib has no central collineations of a plane; the tie waits for Math3/G25/Ch02DesarguesCoordinates.lean"}
Let $C$ be a point and $l$ a line of a plane $\Pi$.

1. $\Pi$ is **$(C, l)$-transitive** if for each line $m \ne l$ through $C$, and any two points $P$ and $P'$ of $m$ that are not $C$ and not on $l$, some $\alpha \in \Gamma(C, l)$ has $\alpha(P) = P'$.
2. $\Pi$ is $(C, l)$-Desarguesian if the following holds for each two triangles $PQR$ and $P'Q'R'$ in perspective from $C$. If two of the points $X$, $Y$, $Z$ of @eq:dsrg-meets lie on $l$, then all three lie on $l$.
:::

The element $\alpha$ in part 1 is unique by @prop:plax-determined. So in a $(C, l)$-transitive plane the number of elements of $\Gamma(C, l)$ is the number of the points of $m$ that are not $C$ and not on $l$. In a plane of order $n$ this is $n$ if $C$ is on $l$, and $n - 1$ if it is not.

::: example ex:dsrg-gamma-three (The groups over $\mathbb{F}_3$)
Let $l$ be the line $z = 0$ of $\mathbf{P}^2(\mathbb{F}_3)$. For $C = [1 : 0 : 0]$ the maps $[x : y : z] \mapsto [x + sz : y : z]$ with $s \in \mathbb{F}_3$ are in $\Gamma(C, l)$. These are three maps, and there cannot be more. So $\Gamma(C, l)$ is a group with three elements. For $C = [0 : 0 : 1]$ the group consists of $1$ and $[x : y : z] \mapsto [x : y : 2z]$. It has two elements. In both cases the numbers show that the plane is $(C, l)$-transitive.
:::

::: theorem thm:dsrg-baer (Baer's theorem on centre and axis) {lean="none: this library has not stated it yet"}
Let $C$ be a point and $l$ a line of a projective plane $\Pi$. Then $\Pi$ is $(C, l)$-transitive if and only if it is $(C, l)$-Desarguesian.
:::

This is **Baer's theorem on centre and axis** [@baer1942]. The plan, with the letters of @fig:dsrg-baer:

1. A collineation in $\Gamma(C, l)$ that moves $P$ to $P'$ moves $Q$ to $Q'$ and $R$ to $R'$. This gives one half.
2. For the other half we define the map by the construction of @prop:plax-determined, first for the points that are not on $CP$.
3. The figure of Desargues shows that each pair $Q, Q'$ of the map gives the same map as the pair $P, P'$.
4. This gives the map on $CP$, and it shows that lines go to lines.

::: proof
*Transitive gives Desarguesian.* Let two triangles be in perspective from $C$, with two of the points $X$, $Y$, $Z$ on $l$. We may name the vertices so that $X$ and $Y$ are on $l$. By @lem:dsrg-position no vertex is on $l$. So there is an $\alpha \in \Gamma(C, l)$ with $\alpha(P) = P'$. The point $Q$ is not on $CP$. So @eq:plax-image gives $\alpha(Q) = CQ \cap P'X$, and this is $Q'$. In the same way $\alpha(R) = R'$. So $\alpha$ maps the line $QR$ to $Q'R'$. The point where $QR$ meets $l$ is fixed by $\alpha$, so it is on both lines, and it is $Z$. So $Z$ is on $l$.

*The map off one line.* Now let $\Pi$ be $(C, l)$-Desarguesian. Let $m \ne l$ be a line through $C$, and let $P \ne P'$ be points of $m$ that are not $C$ and not on $l$. Let $\mathcal{E}$ be the set of the points that are not on $m$ and not on $l$. For $Q \in \mathcal{E}$ let
$$ \alpha(Q) = CQ \cap P'X \qquad \text{with } X = PQ \cap l . $$ {#eq:dsrg-alpha}
The point $X$ is not on $m$. Otherwise the line $PX$ is $m$, and $Q$ is on it. So $P'X$ is a line that meets $m$ only in $P'$. In particular $P'X \ne CQ$, and $\alpha(Q)$ is a point that is not $C$. It is on $CQ$, so it is not on $m$. If it is on $l$, then it is $P'X \cap l = X$. Then $CQ$ and $PQ$ both contain $X$ and $Q$, and these are different points, so $CQ = PQ$. This is false. So $\alpha(Q) \in \mathcal{E}$. Also $\alpha(Q) \ne Q$. Otherwise $Q$ is on $PX$ and on $P'X$, so $Q = X$, but $Q$ is not on $l$.

Let $Q' = \alpha(Q)$. Then $P'Q'$ is the line $P'X$. So the construction with $P'$ and $P$ exchanged maps $Q'$ to $CQ \cap PX = Q$. This shows that $\alpha$ is a bijection from $\mathcal{E}$ to $\mathcal{E}$, and its inverse is the same construction for the pair $P', P$.

*Each pair gives the same map.* Let $Q, R \in \mathcal{E}$ be two points with $CQ \ne CR$, and let $Q' = \alpha(Q)$ and $R' = \alpha(R)$. We claim that $QR$ and $Q'R'$ meet $l$ in the same point. Let $X = PQ \cap l$ and $Y = PR \cap l$. If $X = Y$, then $QR = PX$ and $Q'R' = P'X$, and both meet $l$ in $X$. Let $X \ne Y$. Then $P$, $Q$, $R$ are not on one line, and $P'$, $Q'$, $R'$ are not on one line. The two triangles are in perspective from $C$, and $PQ \cap P'Q' = X$ and $PR \cap P'R' = Y$ are on $l$. By hypothesis $QR \cap Q'R'$ is on $l$. This is the claim.

Write $\alpha_{Q}$ for the construction @eq:dsrg-alpha with the pair $Q, Q'$ in place of $P, P'$. The claim says that $\alpha_Q(R) = R'$. So $\alpha_Q$ and $\alpha$ agree at each point where both are defined.

*The map on $m$.* Let $S$ be a point of $m$ that is not $C$ and not on $l$. We want to put $\alpha(S) = \alpha_Q(S)$ with some $Q \in \mathcal{E}$, and we must show that the choice of $Q$ does not matter. Let $Q_1, Q_2 \in \mathcal{E}$. If $CQ_1 \ne CQ_2$, then $\alpha_{Q_1}$ maps $Q_2$ to $\alpha(Q_2)$. So we can apply the last step to $\alpha_{Q_1}$ in place of $\alpha$. It says that the map of the pair $Q_2, \alpha(Q_2)$ agrees with $\alpha_{Q_1}$ off the lines $CQ_1$ and $CQ_2$. In particular $\alpha_{Q_1}(S) = \alpha_{Q_2}(S)$. If $CQ_1 = CQ_2$, we compare both with a point $Q_3 \in \mathcal{E}$ on another line through $C$. If there is no such line, then each line through $C$ is one of $m$, $CQ_1$ and $l$, because any other line through $C$ contains points of $\mathcal{E}$. At least three lines contain $C$, so $C$ is on $l$ and on exactly three lines, and the order is $2$. Then $m$ has only two points that are not on $l$, and both choices give the one that is not $S$.

So $\alpha$ is defined on $m$, and $\alpha(P) = P'$, because $PQ$ and $P'Q'$ meet $l$ in the same point. We put $\alpha(C) = C$ and $\alpha(X) = X$ for each point $X$ of $l$. Then $\alpha$ is a bijection on the points, and its inverse is the same construction for the pair $P', P$. On $m$ we see this as follows. Let $Q' = \alpha(Q)$ and $W = QS \cap l$. Then $\alpha(S) = m \cap Q'W$, and the construction for the pair $Q', Q$ maps this point to $m \cap QW = S$.

*Lines go to lines.* By construction $\alpha$ maps each line through $C$ onto itself, and also $l$. Let $k \ne l$ be a line that does not contain $C$, and let $W = k \cap l$. The line $k$ has a point $R \in \mathcal{E}$, since it has at least three points, one on $l$ and at most one more on $m$. Let $S$ be a point of $k$ that is not $R$ and not $W$. If $S$ is in $\mathcal{E}$, then the claim says that $\alpha(R) \alpha(S)$ contains $W$. If $S$ is on $m$, then $\alpha(S) = \alpha_R(S)$ is on the line $\alpha(R) W$ by definition. So $\alpha$ maps the points of $k$ into the line $\alpha(R) W$. The inverse map has the same property. So $\alpha$ maps lines onto lines. It is a collineation, it is in $\Gamma(C, l)$, and it maps $P$ to $P'$.
:::

::: figure fig:dsrg-baer {fig=g25-dsrg-baer width=0.8}
A central collineation with the centre $C$ and the axis $l$ moves $P, Q, R$ to $P', Q', R'$. Each side meets its image on the axis, in $X$, $Y$ and $Z$. So a central collineation closes the figure of Desargues, and a figure that always closes makes the collineation.
:::

::: corollary cor:dsrg-all (All centres and axes) {lean="none: this library has not stated it yet"}
A projective plane is Desarguesian if and only if it is $(C, l)$-transitive for each point $C$ and each line $l$.
:::

::: proof
Let the plane be Desarguesian, and let two of the points $X$, $Y$, $Z$ of a figure with centre $C$ lie on $l$. They are different by @lem:dsrg-position, so $l$ is the line through them. The figure closes, so the third point is on $l$. So the plane is $(C, l)$-Desarguesian for all $C$ and $l$. So it is $(C, l)$-transitive for all $C$ and $l$ by @thm:dsrg-baer.

Conversely, let the plane be $(C, l)$-transitive for all $C$ and $l$. By @thm:dsrg-baer it is $(C, l)$-Desarguesian for all $C$ and $l$. Take two triangles in perspective from $C$, and let $l = XY$. Then $Z$ is on $l$, and the figure closes.
:::

In Moulton's plane each figure with all its points above the $x$-axis closes. The theorem says that one must look at a centre and an axis, and ask for all figures that belong to them. For the axis $l$ at infinity and the centre $C$ of the horizontal lines, all of them close, since the shifts $(x, y) \mapsto (x + s, y)$ are transitive on each horizontal line. For the centre of the vertical lines they do not. If they did, the plane would have a translation along the $y$-axis with $O \mapsto A$, and the sum in @ex:dsrg-moulton-sum would not depend on the helping point.

::: check chk:dsrg-baer
1. How many elements has $\Gamma(C, l)$ in $\mathbf{P}^2(\mathbb{F}_4)$ if $C$ is on $l$? And if $C$ is not on $l$?
2. In the first part of the proof, where is it used that $P$ is not on $l$?
3. A plane of order $3$ is $(C, l)$-transitive for one point $C$ that is not on $l$. Which order has the nontrivial element of $\Gamma(C, l)$?
:::
