---
title: Ceva and Menelaus
---

The theorems of Ceva and Menelaus use only lines and ratios on lines. In this section $ABC$ is a triangle in an affine plane over a field $F$, and points are given by their barycentric coordinates with respect to $A$, $B$, $C$.

## Signed ratios on a side

For a point $P \ne C$ of the line $BC$, the signed ratio $\overline{BP} / \overline{PC}$ of @def:afg-ratio is the $\lambda$ with $P - B = \lambda (C - P)$. Over $\mathbb{R}$ it is negative when $P$ lies outside the segment.

We write $(x : y : z)$ for the point with the barycentric coordinates $(x, y, z)/(x + y + z)$, when $x + y + z \ne 0$. The point $P = (0 : p_2 : p_3)$ of the line $BC$ is $(p_2 B + p_3 C)/(p_2 + p_3)$. Then $P - B$ and $C - P$ are $p_3$ and $p_2$ times the vector $(C - B)/(p_2 + p_3)$, so
$$ \frac{\overline{BP}}{\overline{PC}} = \frac{p_3}{p_2} . $$ {#eq:afg-side-ratio}
Each value $\lambda \ne -1$ occurs, at $P = (0 : 1 : \lambda)$.

::: lemma lem:afg-collinear-det (Collinear points) {lean="none: this library has not stated it yet"}
Three points with the barycentric coordinates $(x_i : y_i : z_i)$, $i = 1, 2, 3$, are on one line exactly when
$$ \det \begin{bmatrix} x_1 & y_1 & z_1 \\ x_2 & y_2 & z_2 \\ x_3 & y_3 & z_3 \end{bmatrix} = 0 . $$
:::

::: proof
Scaling a row does not change whether the determinant is $0$, so let each row $(x_i, y_i, z_i)$ of the matrix $M$ have the sum $1$. If $cM = 0$ for a row vector $c$, the sum of the columns gives $\sum_i c_i = 0$. For weights with $\sum_i c_i = 0$, the vector $\sum_i c_i X_i$ is $(\sum_i c_i y_i)(B - A) + (\sum_i c_i z_i)(C - A)$, and $\sum_i c_i x_i = -\sum_i c_i y_i - \sum_i c_i z_i$. So $cM = 0$ with $c \ne 0$ is an affine dependence of the three points, which means that they are on one line.
:::

## The two theorems

Let $P$, $Q$, $R$ be points of the lines $BC$, $CA$, $AB$, none of them a corner of the triangle. Write
$$ P = (0 : p_2 : p_3) , \qquad Q = (q_1 : 0 : q_3) , \qquad R = (r_1 : r_2 : 0) , $$
with all six numbers nonzero. By @eq:afg-side-ratio,
$$ \frac{\overline{BP}}{\overline{PC}} \cdot \frac{\overline{CQ}}{\overline{QA}} \cdot \frac{\overline{AR}}{\overline{RB}} = \frac{p_3}{p_2} \cdot \frac{q_1}{q_3} \cdot \frac{r_2}{r_1} . $$ {#eq:afg-ratio-product}
A line through a corner and a point of the opposite side line, such as $AP$ in @fig:afg-ceva, is a [cevian]{.idx}.

::: theorem thm:afg-ceva (Ceva's theorem) {lean="none: the proof is long and is left to a later pass"}
The cevians $AP$, $BQ$, $CR$ pass through one point or are parallel exactly when the product @eq:afg-ratio-product is $1$.
:::

::: proof
The points $(1 - t) A + t P$, $t \ne 0$, of the line $AP$ are the points $(x : y : z)$ with $y : z = p_2 : p_3$. In the same way, $BQ$ holds the points with $x : z = q_1 : q_3$, and $CR$ those with $x : y = r_1 : r_2$. A vector $xA + yB + zC$ with $x + y + z = 0$ has the direction of $AP$ exactly when $y : z = p_2 : p_3$.

Suppose the product is $1$, and let $(x, y, z) = (q_1 / q_3, \ p_2 / p_3, \ 1)$. Then $y : z = p_2 : p_3$, $x : z = q_1 : q_3$, and $x : y = q_1 p_3 : q_3 p_2 = r_1 : r_2$. If $x + y + z \ne 0$, the point $(x : y : z)$ lies on the three cevians. Else $xA + yB + zC$ is their common direction.

Conversely, let the cevians meet at $X = (x : y : z)$, or be parallel with the direction $xA + yB + zC$. If $X = A$, then $A$ is on $BQ$, so $Q$ is on the lines $AB$ and $CA$, and $Q = A$, which is excluded. So $y : z = p_2 : p_3$, $x : z = q_1 : q_3$ and $x : y = r_1 : r_2$, and the product is $(z/y)(x/z)(y/x) = 1$.
:::

::: figure fig:afg-ceva {fig=g2-afg-ceva width=0.55}
Ceva's theorem for the point $X = (0.25 : 0.35 : 0.4)$. The three ratios are $0.4/0.35$, $0.25/0.4$ and $0.35/0.25$, with the product $1$.
:::

The second theorem is about a line that meets the three side lines, as in @fig:afg-menelaus.

::: theorem thm:afg-menelaus (Menelaus's theorem) {lean="none: the proof is long and is left to a later pass"}
The points $P$, $Q$, $R$ lie on one line exactly when the product @eq:afg-ratio-product is $-1$.
:::

::: proof
By @lem:afg-collinear-det, the points are on one line exactly when
$$ \det \begin{bmatrix} 0 & p_2 & p_3 \\ q_1 & 0 & q_3 \\ r_1 & r_2 & 0 \end{bmatrix} = p_2 q_3 r_1 + p_3 q_1 r_2 = 0 , $$
that is, when $p_3 q_1 r_2 / (p_2 q_3 r_1) = -1$.
:::

::: figure fig:afg-menelaus {fig=g2-afg-menelaus width=0.55}
Menelaus's theorem. The line meets $CA$ and $AB$ inside the sides and the line $BC$ outside, so one ratio is negative, and the product is $-1$.
:::

## The centroid and Varignon's theorem

::: proposition prop:afg-centroid (Centroid)
Let $F$ have a characteristic other than $2$ and $3$. The three medians of a triangle $ABC$ meet at the centroid $G = \tfrac13 (A + B + C)$. If $M$ is the midpoint of $BC$, then $\overline{AG} / \overline{GM} = 2$.
:::

::: proof
$G = \tfrac13 A + \tfrac23 M$ is on the median $AM$, and $G - A = \tfrac23 (M - A) = 2 (M - G)$. The other medians are the same.
:::

::: lean prop:afg-centroid
:::

::: proposition prop:afg-varignon (Varignon's theorem)
Let $A$, $B$, $C$, $D$ be four points in an affine space, and let $K$, $L$, $M$, $N$ be the midpoints of $AB$, $BC$, $CD$, $DA$. Then $L - K = M - N = \tfrac12 (C - A)$. So $KLMN$ is a parallelogram, or its four points lie on one line.
:::

::: proof
$L - K = \tfrac12 (B + C) - \tfrac12 (A + B) = \tfrac12 (C - A)$, and $M - N = \tfrac12 (C + D) - \tfrac12 (D + A) = \tfrac12 (C - A)$.
:::

::: lean prop:afg-varignon
:::

## Affine proofs of Euclidean theorems

The statements of this section use only lines, midpoints and ratios of parallel segments, and affine bijections keep these (@prop:afg-ratio-kept). By @thm:afg-maps-basis, each triangle in $\mathbb{R}^2$ is the image of an equilateral triangle under an affine bijection. So such a statement holds for each triangle if it holds for an equilateral one, as in @exr:afg-medians. The method fails for altitudes, since they use angles.

Menelaus of Alexandria proved his theorem about the year $100$ [@heath1921], Giovanni Ceva his in 1678 [@ceva1678] and Pierre Varignon his in 1731 [@varignon1731].

::: check chk:afg-ceva-menelaus
1. Let $P$ be the midpoint of $BC$ and $Q$ the point of $CA$ with $\overline{CQ}/\overline{QA} = 2$. Which point $R$ of $AB$ makes $AP$, $BQ$, $CR$ meet in one point?
2. For which point $R$ of the line $AB$ are $P$, $Q$, $R$ of question 1 on one line?
3. Is the point $(1 : 1 : -2)$ well defined? Is $(1 : 1 : -1)$?
:::
