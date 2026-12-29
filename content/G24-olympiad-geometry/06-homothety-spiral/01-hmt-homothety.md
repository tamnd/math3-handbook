---
title: Homotheties
---

S12 enlarges a figure from a centre $O$ with a positive scale factor $k$ (@def:simf-enlargement). By @prop:simf-any-centre, the image of $X$ is $O + k(X - O)$, with points read as position vectors (@def:coord-position-vector). The formula makes sense for a negative $k$ too. Then $X$ moves to the ray opposite to $OX$.

## The definition

::: definition def:hmt-homothety (Homothety) {lean="none: G24 writes no Lean; Mathlib has AffineMap.homothety in Mathlib/LinearAlgebra/AffineSpace/AffineMap.lean"}
Let $O$ be a point and $k \ne 0$ a real number. The *homothety* with the centre $O$ and the factor $k$ takes each point $X$ to the point
$$ X' = O + k(X - O) . $$
:::

G2 calls this map a dilation (@def:ipl-dilation). For $k > 0$ it is the enlargement of S12, for $k = 1$ it is the identity, and for $k = -1$ it is the half turn $X \mapsto 2O - X$. The centre stays. If $k \ne 1$, no other point stays, because $X' = X$ means $(k - 1)(X - O) = 0$. The homothety with the centre $O$ and the factor $1/k$ takes $X'$ back to $X$. The factor $0$ is excluded, because that map takes every point to $O$. @fig:hmt-homothety (a) shows the images of a triangle for $k = 2$ and $k = -\tfrac12$.

::: figure fig:hmt-homothety {fig=g24-hmt-homothety width=0.95}
(a) The images $A'B'C'$ and $A''B''C''$ of the triangle $ABC$ under the homotheties with the centre $O$ and the factors $2$ and $-\tfrac12$. (b) Two triangles with parallel sides. The lines $AA'$, $BB'$, $CC'$ meet at the centre $O$ of the homothety that takes one triangle to the other.
:::

## Images of lines and circles

::: proposition prop:hmt-image (Images under a homothety) {lean="none: G24 writes no Lean; each part is a computation with vectors"}
Let $h$ be the homothety with the centre $O$ and the factor $k$, and write $X'$ for the image of $X$.

(a) $Y' - X' = k(Y - X)$ for all points $X$ and $Y$, so $\lvert X'Y' \rvert = \lvert k \rvert \, \lvert XY \rvert$.

(b) The image of a line $\ell$ is a line parallel to $\ell$ or equal to it. If $O$ is on $\ell$, the image is $\ell$, and $\overline{OX'} = k\,\overline{OX}$ for each point $X$ of $\ell$. If $k \ne 1$ and $O$ is not on $\ell$, the image is not $\ell$.

(c) The image of the circle with the centre $P$ and the radius $\rho$ is the circle with the centre $P'$ and the radius $\lvert k \rvert \rho$.

(d) If $X$, $Y$, $Z$ are not collinear, then $X'$, $Y'$, $Z'$ are not collinear and run in the same sense as $X$, $Y$, $Z$. Also $\measuredangle X'Y'Z' \equiv \measuredangle XYZ$ and $\angle X'Y'Z' = \angle XYZ$.
:::

::: proof
(a) Subtract the two formulas.

(b) Let $\ell$ be the line of the points $Q + sw$, with $w$ a unit vector (@lem:dan-direction (a)). As in the proof of @lem:cev-area-ratio, $s$ is a ruler on $\ell$, and $Y - X = \overline{XY}\,w$. By (a) the image of $Q + sw$ is $Q' + ksw$, so the image of $\ell$ is the line through $Q'$ along $w$. If $O$ is on $\ell$, take $Q = O = Q'$; then $X' - O = k\,\overline{OX}\,w$. If $k \ne 1$ and the image is $\ell$, then $Q' - Q = (k - 1)(Q - O)$ is a multiple of $w$, and $O = Q - (Q' - Q)/(k - 1)$ is on $\ell$.

(c) By (a), $\lvert P'X' \rvert = \lvert k \rvert \rho$ exactly when $\lvert PX \rvert = \rho$, and every point is an image.

(d) By (a), the bracket of @lem:dan-orientation gives $[Y' - X', Z' - X'] = k^2 [Y - X, Z - X]$, and $k^2 > 0$. By (b) and @thm:ppl-parallel, the lines $Y'X'$ and $Y'Z'$ have the inclinations of $YX$ and $YZ$. The sides are proportional by (a), so @thm:smr-sss gives the equal angles.
:::

By (d), the factor $-1$ turns a triangle through a half turn and does not reflect it.

## Two homotheties in a row

A translation by a vector $v$ takes each $X$ to $X + v$. It keeps the direction of every line too.

::: proposition prop:hmt-composition (Two homotheties in a row) {lean="none: G24 writes no Lean; the proof is one computation"}
Let $h_1$ and $h_2$ be the homotheties with the centres $O_1$, $O_2$ and the factors $k_1$, $k_2$, and let $f(X) = h_2(h_1(X))$.

(a) If $k_1 k_2 \ne 1$, then $f$ is the homothety with the factor $k_1 k_2$ and the centre
$$ O = \frac{k_2 (1 - k_1)\,O_1 + (1 - k_2)\,O_2}{1 - k_1 k_2} . $$ {#eq:hmt-centre}
It lies on the line $O_1 O_2$ if $O_1 \ne O_2$, and $O = O_1$ if $O_1 = O_2$.

(b) If $k_1 k_2 = 1$, then $f$ is the translation by $(1 - k_2)(O_2 - O_1)$. It is the identity exactly when $k_1 = 1$ or $O_1 = O_2$.
:::

::: proof
Expand: $f(X) = O_2 + k_2\big(O_1 + k_1(X - O_1) - O_2\big) = k_1 k_2 X + k_2(1 - k_1)\,O_1 + (1 - k_2)\,O_2$.

(a) The two weights in @eq:hmt-centre add up to $1 - k_1 k_2$, so $f(X) = O + k_1 k_2 (X - O)$. Also $O - O_1 = (1 - k_2)(O_2 - O_1)/(1 - k_1 k_2)$, and @lem:dan-direction (a) puts $O$ on the line $O_1 O_2$.

(b) Now $k_2(1 - k_1) = k_2 - 1$, so $f(X) = X + (1 - k_2)(O_2 - O_1)$, and $k_2 = 1$ exactly when $k_1 = 1$.
:::

For example, two half turns about $O_1$ and $O_2$ give the translation by $2(O_2 - O_1)$. @exr:hmt-monge-again uses (a) for three circles.

## Two triangles with parallel sides

A homothety or a translation takes a triangle to a triangle with parallel sides. The converse holds with no exception.

::: theorem thm:hmt-parallel-triangles (Triangles with parallel sides) {lean="none: G24 writes no Lean; the proof is linear algebra in the plane"}
Let $ABC$ and $A'B'C'$ be triangles, and let each side line $A'B'$, $B'C'$, $C'A'$ be parallel to or equal to the side line $AB$, $BC$, $CA$. Then there is a number $k \ne 0$ with
$$ B' - A' = k(B - A), \qquad C' - B' = k(C - B), \qquad A' - C' = k(A - C) , $$
and exactly one homothety or translation $f$ takes $A$, $B$, $C$ to $A'$, $B'$, $C'$.

(a) If $k = 1$, then $f$ is the translation by $A' - A$.

(b) If $k \ne 1$, then $f$ is the homothety with the factor $k$ and the centre $O = (A' - kA)/(1 - k)$. If $A \ne A'$, the line $AA'$ passes through $O$; if $A = A'$, then $A = O$. The same holds for $B$ and $C$.
:::

::: proof
By @thm:ppl-parallel and @lem:dan-direction (a), $B' - A' = \lambda (B - A)$, $C' - B' = \mu (C - B)$ and $A' - C' = \nu (A - C)$, with $\lambda$, $\mu$, $\nu$ not $0$. Add the three equations and put $u = B - A$, $v = C - A$:
$$ 0 = \lambda u + \mu (v - u) - \nu v = (\lambda - \mu)\,u + (\mu - \nu)\,v . $$
As $ABC$ is a triangle, $u$ and $v$ are not parallel, so $\lambda = \mu = \nu = k$.

Let $f(X) = A' + k(X - A)$. Then $f(A) = A'$, $f(B) = B'$ and $f(C) = A' - (A' - C') = C'$. For $k = 1$ this is (a). For $k \ne 1$, $(1 - k)O + kX = f(X)$, so $f$ is the homothety of (b), and $X' - O = k(X - O)$ puts $O$ on the line $XX'$. A homothety or a translation has the form $X \mapsto kX + c$; the images of $A$ and $B$ fix $k$ and then $c = A' - kA$. So $f$ is unique.
:::

No special position needs a separate proof. If $A = A'$, the centre is $A$. If $A'$ and $B'$ are on the line $AB$, the lines $AB$ and $A'B'$ are equal, and the proof does not change.

::: check chk:hmt-homothety
1. The homothety with the centre $(1, 0)$ and the factor $-2$ takes $(2, 3)$ to which point?
2. Find the result of the half turn about $O_1$ followed by the homothety with the centre $O_2$ and the factor $2$.
3. Let $A'B'C'$ be the medial triangle of $ABC$ (@def:tcc-medial), with $A'$ the midpoint of $BC$. Find $k$ and the centre in @thm:hmt-parallel-triangles.
:::
