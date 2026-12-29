---
title: Lines and areas
---

In Chapter 4, Ceva's theorem and Menelaus's theorem needed a proof each, with a case for parallel lines. With coordinates, both become one computation. The tool is the area of a triangle whose vertices have known coordinates.

## The area formula

For three triples we use the determinant, written out along the first row:
$$ \begin{vmatrix} x_1 & y_1 & z_1 \\ x_2 & y_2 & z_2 \\ x_3 & y_3 & z_3 \end{vmatrix} = x_1 (y_2 z_3 - y_3 z_2) - y_1 (x_2 z_3 - x_3 z_2) + z_1 (x_2 y_3 - x_3 y_2) . $$
It is the sum of the six products $\pm x_i y_j z_k$, one for each order $(i, j, k)$ of $(1, 2, 3)$. The sign is plus for the orders $(1, 2, 3)$, $(2, 3, 1)$, $(3, 1, 2)$ and minus for the other three. If two rows are equal, the determinant is $0$, since the six products cancel in pairs.

::: proposition prop:bry-area-formula (Area from coordinates) {lean="none: G24 writes no Lean; the proof expands signed areas"}
Let $P_i = (x_i, y_i, z_i)$ be normalized, for $i = 1, 2, 3$. Then $[P_1 P_2 P_3]$ is the determinant of the three rows times $[ABC]$. If the triples have the sums $t_1$, $t_2$, $t_3$ instead, divide the determinant by $t_1 t_2 t_3$. In both cases $P_1$, $P_2$, $P_3$ are collinear exactly when the determinant is $0$.
:::

::: proof
For fixed $Y$ and $Z$, the function $P \mapsto [PYZ]$ is affine, by the argument for $[PBC]$ in @sec:bry-areas. By @lem:cev-signed-rules (b), $[XYZ] = [YZX] = [ZXY]$, so $[XYZ]$ is also affine in $Y$ and in $Z$. We use @eq:bry-affine at each of the three places. Then $[P_1 P_2 P_3]$ is a sum of $27$ terms $c_1 c_2 c_3 [V_1 V_2 V_3]$. Here each $V_i$ is one of $A$, $B$, $C$, and $c_i$ is the coordinate of $P_i$ at $V_i$.

A term with two equal vertices is $0$ by @lem:cev-signed-rules (a). The six other terms have $[V_1 V_2 V_3] = \pm [ABC]$ by @lem:cev-signed-rules (b), with plus for $ABC$, $BCA$, $CAB$. These six terms are the six products of the determinant. A factor $1/t_i$ comes out of row $i$. By @lem:cev-signed-rules (a), the area is $0$ exactly when the points are collinear.
:::

A row may be multiplied by any number that is not $0$, so the test for collinear points needs no normalization. Our program does it with exact fractions.

```go file=examples/G24/bary/bary.go region=det
// Det returns the determinant of the rows p, q, r, expanded along p.
// Three points are collinear exactly when it is 0.
func Det(p, q, r Triple) *big.Rat {
    d := mul(p[0], minor(q[1], q[2], r[1], r[2]))
    d.Sub(d, mul(p[1], minor(q[0], q[2], r[0], r[2])))
    return d.Add(d, mul(p[2], minor(q[0], q[1], r[0], r[1])))
}

// Collinear reports whether the points p, q, r lie on one line.
func Collinear(p, q, r Triple) bool { return Det(p, q, r).Sign() == 0 }
```

The tests of the program check the table of @prop:bry-centres on the triangle $14$, $15$, $13$, and that $G$, $H$, $O$ are collinear.

## Equations of lines

::: proposition prop:bry-line (Equations of lines) {lean="none: G24 writes no Lean; the proof uses affine functions and the normal equation of S23"}
(a) Let $p$, $q$, $r$ be numbers that are not all equal. The points $(x : y : z)$ with $px + qy + rz = 0$ form a line. If $p = q = r \ne 0$, no point satisfies the equation.

(b) Each line has an equation of this form.

(c) The line through two different points $P_1$ and $P_2$ has the equation that the determinant with the rows $(x, y, z)$, $P_1$, $P_2$ is $0$.
:::

::: proof
(a) The equation does not depend on the factor of the triple, so we take it normalized. Then $f(P) = (p[PBC] + q[APC] + r[ABP])/[ABC]$ is equal to $px + qy + rz$, by @thm:bry-areas. It is a sum of affine functions, so $f(P) = \mathbf{n} \cdot P + k$ for a vector $\mathbf{n}$ and a number $k$. Also $f(A) = p$, $f(B) = q$, $f(C) = r$. If $\mathbf{n} = \mathbf{0}$, then $f$ is constant and $p = q = r$. So $\mathbf{n} \ne \mathbf{0}$, and $\mathbf{n} \cdot P = -k$ is a line by @prop:line-normal-equation. If $p = q = r$, then $px + qy + rz = p(x + y + z) = p$.

(b) By @prop:line-normal-equation the line is $g(P) = 0$, where $g(P) = \mathbf{n} \cdot P - c$ with $\mathbf{n} \ne \mathbf{0}$. Put $p = g(A)$, $q = g(B)$, $r = g(C)$. By @eq:bry-affine, $g(P) = px + qy + rz$ for normalized $P$. If $p = q = r$, then $g$ is constant, which is false for $\mathbf{n} \ne \mathbf{0}$.

(c) By @prop:bry-area-formula, the determinant is $0$ exactly when $P$, $P_1$, $P_2$ are collinear, that is when $P$ is on the line $P_1 P_2$.
:::

For example, the line $BC$ is $x = 0$, and the line through $A$ and $(0 : y_0 : z_0)$ is $z_0 y - y_0 z = 0$.

## Meeting points and parallel lines

A displacement $\mathbf{d} = d_1 A + d_2 B + d_3 C$ with $d_1 + d_2 + d_3 = 0$ is *along* the line $f(P) = px + qy + rz = 0$ if $f$ is constant in the direction $\mathbf{d}$. For a normalized point $P = (x, y, z)$, the point $P + \mathbf{d}$ has the normalized triple $(x + d_1, y + d_2, z + d_3)$. So $f(P + \mathbf{d}) - f(P) = p d_1 + q d_2 + r d_3$, and $\mathbf{d}$ is along the line exactly when this is $0$.

::: proposition prop:bry-parallel (Two lines) {lean="none: G24 writes no Lean; the proof is a computation with determinants"}
Let $p_1 x + q_1 y + r_1 z = 0$ and $p_2 x + q_2 y + r_2 z = 0$ be two different lines, and put
$$ \mathbf{w} = (q_1 r_2 - q_2 r_1 ,\; r_1 p_2 - r_2 p_1 ,\; p_1 q_2 - p_2 q_1) . $$
(a) The sum of $\mathbf{w}$ is the determinant with the rows $(1, 1, 1)$, $(p_1, q_1, r_1)$, $(p_2, q_2, r_2)$. If this sum is not $0$, the lines meet at the point $\mathbf{w}$. If it is $0$, the lines are parallel.

(b) A third line $p_3 x + q_3 y + r_3 z = 0$ passes through the meeting point, or is parallel to the two lines, exactly when the determinant with the rows $(p_i, q_i, r_i)$ for $i = 3, 1, 2$ is $0$.
:::

::: proof
(a) The value $p_1 w_1 + q_1 w_2 + r_1 w_3$ is the determinant with the rows $(p_1, q_1, r_1)$, $(p_1, q_1, r_1)$, $(p_2, q_2, r_2)$, so it is $0$. In the same way $\mathbf{w}$ satisfies the second equation. The sum of $\mathbf{w}$ is the expansion of the determinant along the row $(1, 1, 1)$.

If $\mathbf{w}$ were $(0, 0, 0)$, the triples would be proportional. Some entry of the second triple is not $0$, say $p_2$. Put $\lambda = p_1/p_2$; then $p_1 q_2 = p_2 q_1$ gives $q_1 = \lambda q_2$, and $r_1 = \lambda r_2$ in the same way. Then the lines would be the same. So $\mathbf{w} \ne \mathbf{0}$.

If the sum is not $0$, then $\mathbf{w}$ is a point on both lines. Two different lines have at most one common point, so it is the meeting point. If the sum is $0$, then $\mathbf{w}$ is a displacement along both lines. If the lines met at $P$, both would contain each point $P + t\mathbf{w}$, so they would be the same. Thus they are parallel.

(b) The expansion along the row $(p_3, q_3, r_3)$ gives $p_3 w_1 + q_3 w_2 + r_3 w_3$. If the sum of $\mathbf{w}$ is not $0$, this is $0$ exactly when the point $\mathbf{w}$ is on the third line. Otherwise it is $0$ exactly when the displacement $\mathbf{w}$ is along the third line, that is when the third line is parallel to the two others.
:::

::: example ex:bry-ceva-menelaus (Ceva and Menelaus by determinants)
Let $D = (0 : 1 : d)$, $E = (e : 0 : 1)$ and $F = (1 : f : 0)$ be points of the lines $BC$, $CA$, $AB$, none of them a vertex. The directed ratios $\overline{BD}/\overline{DC}$, $\overline{CE}/\overline{EA}$, $\overline{AF}/\overline{FB}$ are $d$, $e$, $f$, by the rule of @eq:bry-foot on each side. Every point of a side line other than the vertices has this form. Prove Ceva's theorem and Menelaus's theorem.
:::

*How the figure leads to the idea.* Each theorem asks whether three lines meet or three points lie on a line. With coordinates, each question is a determinant, and the vertices give rows with two zeros.

::: proof
By @prop:bry-line (c), the line $AD$ is $-dy + z = 0$, the line $BE$ is $x - ez = 0$, and the line $CF$ is $-fx + y = 0$. The lines $AD$ and $BE$ are different, because a common line would contain $A$ and $B$, and then $D = B$. By @prop:bry-parallel (b), the three lines pass through one point or are parallel exactly when
$$ \begin{vmatrix} 0 & -d & 1 \\ 1 & 0 & -e \\ -f & 1 & 0 \end{vmatrix} = 0 + d(0 - ef) + 1 \cdot (1 - 0) = 1 - def $$
is $0$. This is @thm:cev-ceva. When $def = 1$, the common point is $(ed : 1 : d)$, unless $ed + 1 + d = 0$ and the lines are parallel.

For Menelaus, the determinant of the rows $D$, $E$, $F$ is $0 \cdot (0 - f) - 1 \cdot (0 - 1) + d(ef - 0) = 1 + def$. By @prop:bry-area-formula the three points are collinear exactly when $def = -1$. This is @thm:cev-menelaus (a).
:::

::: check chk:bry-lines
1. Find the equation of the line through the centroid $G$ and the incentre $I$ of a triangle that is not equilateral.
2. Where do the lines $x = y$ and $y = 2z$ meet?
3. Find the area of the triangle with the vertices $(0, \tfrac12, \tfrac12)$, $(\tfrac12, 0, \tfrac12)$, $(\tfrac12, \tfrac12, 0)$.
:::
