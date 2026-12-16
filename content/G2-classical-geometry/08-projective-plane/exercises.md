---
title: Exercises
---

::: exercise exr:rpp-join-example {level=1}
Find the line through the points $[1 : 2 : 1]$ and $[0 : 1 : 3]$ of $\mathbf{P}^2(\mathbb{R})$. Where does it meet the line at infinity $z = 0$?
:::

::: exercise exr:rpp-infinity-example {level=1}
Find the point at infinity of the line $y = 2x + 1$ of $\mathbb{R}^2$. Which other lines of $\mathbb{R}^2$ pass through it?
:::

::: exercise exr:rpp-f5-count {level=1}
How many points and lines does $\mathbf{P}^2(\mathbb{F}_5)$ have? How many points does each line have, and how many of the points are on the line $z = 0$?
:::

::: exercise exr:rpp-dual-pappus {level=2}
State the dual of @thm:rpp-pappus. Draw a picture of the dual configuration in $\mathbb{R}^2$.
:::

::: exercise exr:rpp-order-two {level=2}
Prove that each projective plane of order $2$ is isomorphic to the Fano plane. Remove one line and use @thm:rpp-affine-completion and the affine planes of order $2$ from Chapter 1.
:::

::: exercise exr:rpp-affine-minus-line {level=2}
Prove part 2 of @thm:rpp-affine-completion. Show first that two lines $m, m' \ne \ell$ are parallel after the removal exactly when they meet on $\ell$.
:::

::: exercise exr:rpp-desargues-special {level=2}
In the chart $z = 1$ of $\mathbf{P}^2(\mathbb{R})$ let $O = (0, 0)$, $A = (1, 0)$, $B = (0, 1)$, $C = (1, 1)$, and $A' = (2, 0)$, $B' = (0, 3)$, $C' = (2, 2)$. Check that the triangles are in perspective from $O$. Find the points $P$, $Q$, $R$ of @thm:rpp-desargues and the line through them.
:::

::: exercise exr:rpp-f7-pappus {level=2 compute=true}
Use the package examples/G2/projective to list the $57$ lines of $\mathbf{P}^2(\mathbb{F}_7)$ with their points. Pick two lines and three points on each, compute the three points $C_{ij}$ of @thm:rpp-pappus, and check that they are collinear. Then count the configurations on all pairs of lines.
:::

::: exercise exr:rpp-desargues-lift {level=3}
Prove @thm:rpp-desargues from @prop:rpp-desargues-space. View $\mathbf{P}^2(F)$ as the plane $w = 0$ of $\mathbf{P}^3(F)$. Choose a point $S$ off this plane, and a point $B''$ on the line $SB$ other than $S$ and $B$. Show that the line $OB''$ meets the line $SB'$ at a point $B'''$. Apply the proposition to the triangles $AB''C$ and $A'B'''C'$, and project from $S$ back to the plane.
:::

::: exercise exr:rpp-moulton-fails {level=3}
In the Moulton plane of @ex:rpp-moulton-plane let $O = (-2, 1)$, $A = (-2, 2)$, $B = (0, 5)$, $C = (1, 3)$ and $A' = (-2, 4)$, $B' = (2, 9)$, $C' = (\frac{5}{2}, 4)$. Show that the triangles are in perspective from $O$ in the Moulton plane. Find $P$, $Q$ and $R$, and show that they are not on one Moulton line.
:::

::: exercise exr:rpp-counting-axioms {level=3}
Let $n \ge 2$. A finite incidence structure has $n^2 + n + 1$ points, each line has $n + 1$ points, each point lies on $n + 1$ lines, and any two distinct points lie on exactly one line. Prove that any two distinct lines meet in exactly one point.
:::

::: exercise exr:rpp-fano-axiom {level=3}
A complete quadrangle has four vertices and six sides. Its three diagonal points are the common points of opposite sides: $AB \cap CD$, $AC \cap BD$, $AD \cap BC$. For the quadrangle with the vertices $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$, $[1 : 1 : 1]$ in $\mathbf{P}^2(F)$, prove that the diagonal points are collinear if and only if $1 + 1 = 0$ in $F$. Check the case $F = \mathbb{F}_2$ in @fig:rpp-fano.
:::

::: exercise exr:rpp-desargues-space-converse {level=4 source=field1987}
Desargues worked in space first. Let $ABC$ and $A'B'C'$ be triangles in two distinct planes of $\mathbf{P}^3(F)$, with $A \ne A'$, $B \ne B'$, $C \ne C'$. Assume that $AB$ and $A'B'$ meet, that $AC$ and $A'C'$ meet, and that $BC$ and $B'C'$ meet. Prove that the lines $AA'$, $BB'$, $CC'$ pass through one point.
:::

::: exercise exr:rpp-moulton-affine {level=4 source=moulton1902}
Prove that the Moulton plane is an affine plane. Show that two points lie on exactly one Moulton line, and that through a point off a line there is exactly one parallel. Take the slope of a bent line to be its slope above the $x$-axis.
:::

::: exercise exr:rpp-bruck-ryser {level=4 source=bruck1949}
List the numbers $n \le 30$ that are not prime powers. Which of them does the theorem of Bruck and Ryser rule out as orders of projective planes? For which of them is the question still open, given that the order $10$ is ruled out [@lam1991]?
:::

::: exercise exr:rpp-incidence-matrix {level=4 source=lam1991}
Number the points and lines of a projective plane of order $n$ from $1$ to $N = n^2 + n + 1$. The incidence matrix $M$ has the entry $1$ in row $i$ and column $j$ if the point $i$ lies on the line $j$, and $0$ otherwise. Prove that $M M^{T} = nI + J$, where $J$ is the matrix of ones. Deduce that $M$ is invertible over $\mathbb{R}$. Lam's search studied the code over $\mathbb{F}_2$ spanned by the rows of $M$ for $n = 10$.
:::

## Talk about it

- The projective plane adds points that no one can visit. Is the line at infinity a fact about space or a fact about pictures of space? Which answer does the model of lines through the origin give?
- Pappus's theorem is a statement about points and lines only, yet it decides whether multiplication commutes. What other facts about numbers could a statement about points and lines detect?
