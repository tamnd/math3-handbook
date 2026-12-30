---
title: Central collineations of a space
---

In Chapter 2 the figure of Desargues gave central collineations, and these gave the numbers. We go the same way in a space. A reflection in a plane is a good picture. Each point of the mirror stays, and each point $A$ goes to the point $B$ behind the mirror. The lines $AB$ all have one direction, so they meet in one point $C$ at infinity. The mirror is now a hyperplane, and one image determines everything.

A collineation of a synthetic projective space $\mathcal{P}$ is a bijection of its points that maps lines onto lines. Then it maps subspaces onto subspaces and keeps their dimensions. For a hyperplane $H$ and a point $C$ let $\Gamma(C, H)$ be the group of all collineations of $\mathcal{P}$ that fix each point of $H$ and each line through $C$.

::: definition def:vebl-central (Central collineation of a space) {lean="none: Mathlib has linear transvections and dilatransvections, but no collineations of a space with a centre; the tie waits for Math3/G25/Ch03ProjectiveSpaceAxioms.lean"}
A **central collineation of a space** $\mathcal{P}$ is a collineation $\ne 1$ in some group $\Gamma(C, H)$. The hyperplane $H$ is its axis, and $C$ is its centre. It is an elation if $C \in H$, and a homology if $C \notin H$.
:::

For a plane these are the central collineations of @def:plax-central. Let $\alpha \in \Gamma(C, H)$, and let $E$ be a plane through $C$ that is not contained in $H$. The plane $E$ is a union of lines through $C$, so $\alpha(E) = E$. The restriction of $\alpha$ to $E$ fixes the points of the line $E \cap H$ and the lines of $E$ through $C$. So it is an element of the group $\Gamma(C, E \cap H)$ of the plane $E$. In this way a central collineation of the space is made of central collineations of planes.

::: lemma lem:vebl-determined (One image is enough) {lean="none: this library has not stated it yet"}
Let $\mathcal{P}$ have dimension at least $2$. Let $H$ be a hyperplane, $C$ a point, and $A \ne C$ a point that is not in $H$. If $\alpha, \beta \in \Gamma(C, H)$ have $\alpha(A) = \beta(A)$, then $\alpha = \beta$.
:::

::: proof
The collineation $\gamma = \beta^{-1} \alpha$ is in $\Gamma(C, H)$ and fixes $A$. Let $E$ be a plane that contains the line $CA$. It is not contained in $H$. The restriction of $\gamma$ to $E$ fixes $A$, so it is $1$ by @prop:plax-determined for the line $E \cap H$. Each point is in such a plane $E$. So $\gamma = 1$.
:::

::: corollary cor:vebl-one-axis (One axis and one centre) {lean="none: this library has not stated it yet"}
Let $\mathcal{P}$ have dimension at least $2$. A central collineation of $\mathcal{P}$ has only one axis and only one centre.
:::

::: proof
Let $\alpha \in \Gamma(C, H)$ with $\alpha \ne 1$. By @lem:vebl-determined with $\beta = 1$ the map $\alpha$ fixes no point outside $H$ except possibly $C$. Let $H' \ne H$ be another hyperplane. It contains a line that is not contained in $H$, and this line has at least two points outside $H$. So $\alpha$ does not fix all points of $H'$.

Let $C' \ne C$ be a point, and suppose that $\alpha$ fixes each line through $C'$. There is a point $A$ that is not in $H$ and not on the line $CC'$. If $CC'$ is contained in $H$, this is any point outside $H$. If not, take a point $X$ of $CC'$ outside $H$ and a point $Y$ of $H$ that is not on $CC'$. Then a third point of $XY$ is such a point. The lines $CA$ and $C'A$ are different, and $\alpha$ fixes both. So $\alpha$ fixes their common point $A$. This is a contradiction.
:::

::: theorem thm:vebl-central (All central collineations exist) {lean="none: this library has not stated it yet"}
Let $\mathcal{P}$ be a synthetic projective space of dimension at least $3$. Let $H$ be a hyperplane, $C$ a point, and $A$ and $B$ two points that are on a line with $C$, different from $C$ and not in $H$. Then there is exactly one $\alpha \in \Gamma(C, H)$ with $\alpha(A) = B$.
:::

The plan:

1. Let $m$ be the line $CA$. Each point off $m$ is in one plane through $m$, and this plane has a central collineation by Chapter 2.
2. The figure of Desargues in space compares two such planes.
3. This shows that all planes give the same map on $m$.
4. It also shows that a line that does not meet $m$ goes to a line.

::: proof
There is at most one $\alpha$ by @lem:vebl-determined. If $A = B$, then $\alpha = 1$. Let $A \ne B$.

*The map in one plane.* Let $E$ be a plane that contains $m$. It is not contained in $H$, so $h_E = E \cap H$ is a line, and $h_E \ne m$. By @thm:vebl-desargues the plane $E$ is Desarguesian. By @cor:dsrg-all there is a collineation $\alpha_E \in \Gamma(C, h_E)$ of $E$ with $\alpha_E(A) = B$. Its only fixed points are $C$ and the points of $h_E$. Let $Q$ and $R$ be two points of $E$ that are not $C$ and not in $H$. Then
$$ QR \cap H = \alpha_E(Q) \alpha_E(R) \cap H , $$ {#eq:vebl-same-point}
since the point of $QR$ on $h_E$ is fixed by $\alpha_E$.

A point $Q$ that is not on $m$ is in exactly one plane $E$ that contains $m$. We put $Q' = \alpha_E(Q)$. We also write $A' = B$.

*Two planes.* Let $E \ne F$ be two planes that contain $m$. Then $E \cap F = m$. Let $Q \in E$ and $R \in F$ be points that are not on $m$ and not in $H$. We claim that $QR$ and $Q'R'$ meet $H$ in the same point. The points $A, Q, R$ are not on one line, since the line $AQ$ is in $E$ and $R$ is not. In the same way $B, Q', R'$ are not on one line. The triangles $AQR$ and $BQ'R'$ are in perspective from $C$. Indeed, no vertex is $C$, each vertex is moved, and the lines $CA$, $CQ$, $CR$ are different. Let $X$ be the common point of $AQ$ and $BQ'$, and $Y$ that of $AR$ and $BR'$. By @eq:vebl-same-point for $E$ and for $F$ both are in $H$. If $X = Y$, then the lines $AQ$ and $AR$ both contain $A$ and $X$, so they are equal, which is false. By @thm:vebl-desargues the common point $Z$ of $QR$ and $Q'R'$ is on the line $XY$, and this line is contained in $H$. This is the claim. @fig:vebl-central shows the points.

*The map on $m$.* Let $S$ be a point of $m$ that is not $C$ and not in $H$. We show that $\alpha_E(S) = \alpha_F(S)$. Take $Q \in E$ and $R \in F$ as before, and let $S' = \alpha_E(S)$. As before, the triangles $SQR$ and $S'Q'R'$ are in perspective from $C$. The lines $SQ$ and $S'Q'$ meet in a point $X_1$ of $H$ by @eq:vebl-same-point. The lines $QR$ and $Q'R'$ meet in the point $Z$ of $H$ by the claim. If $X_1 = Z$, then $SQ$ and $QR$ are the same line, which is false. So by @thm:vebl-desargues the lines $SR$ and $S'R'$ meet in a point $Y_1$ of $H$. So $S'$ is the common point of $m$ and the line $R' Y_1$, where $Y_1 = SR \cap H$. By @eq:vebl-same-point for $F$ the point $\alpha_F(S)$ is on the same two lines. These are different, since $R'$ is not on $m$. So $\alpha_F(S) = S'$.

*The collineation.* So all maps $\alpha_E$ together define one map $\alpha$ on the points of $\mathcal{P}$. It fixes the points of $H$, since they are in the lines $h_E$. It maps each plane $E$ that contains $m$ onto itself. It is a bijection, and its inverse comes from the same construction with $B$ and $A$ exchanged. Each line through $C$ is in a plane that contains $m$, so it is fixed. Let $k$ be any line that is not contained in $H$. If $k$ meets $m$, then $k$ is in a plane that contains $m$, and $\alpha(k)$ is a line. Suppose that $k$ does not meet $m$. Let $W$ be the point of $k$ in $H$, and let $Q \ne W$ be a point of $k$. Let $R$ be a third point of $k$. Then $Q$ and $R$ are not in one plane with $m$, since otherwise $k$ meets $m$. So by the claim the line $Q'R'$ contains the point $QR \cap H = W$. So $\alpha$ maps the points of $k$ into the line $Q'W$. The inverse map has the same property. So $\alpha(k)$ is the line $Q'W$. So $\alpha$ is a collineation in $\Gamma(C, H)$, and $\alpha(A) = B$.
:::

::: figure fig:vebl-central {fig=g25-vebl-central width=0.85}
Two planes through the line $m = CA$, seen as two pages of a book. The left page gives $Q'$ from $Q$, and the right page gives $R'$ from $R$. The three sides of the triangle $AQR$ meet the sides of $BQ'R'$ in points $X$, $Y$, $Z$ of $H$. This is a figure of Desargues in space.
:::

::: example ex:vebl-central-three (How many there are)
In $\mathbf{P}^3(\mathbb{F}_q)$ a line $m$ through $C$ that is not in $H$ has $q$ points that are not $C$ and not in $H$ if $C \in H$, and $q - 1$ if $C \notin H$. So $\Gamma(C, H)$ has $q$ or $q - 1$ elements. The program builds the maps of the proof for $q = 2$ and $q = 3$ and checks all lines. Over $\mathbb{F}_2$ there are no homologies. There are $15 \cdot 7$ pairs of a plane $H$ and a point $C$ of $H$, so there are $105$ elations. An elation with axis $w = 0$ and centre $[s : t : u : 0]$ is the map
$$ [x : y : z : w] \mapsto [x + sw : y + tw : z + uw : w] . $$
:::

::: check chk:vebl-central
1. Let $H$ be the plane $w = 0$ of $\mathbf{P}^3(\mathbb{R})$ and $C = [0 : 0 : 0 : 1]$. Describe $\Gamma(C, H)$ in the chart $w = 1$.
2. In the claim of the proof, why is the line $CQ$ different from $CR$?
3. Does @thm:vebl-central hold in a projective plane?
:::
