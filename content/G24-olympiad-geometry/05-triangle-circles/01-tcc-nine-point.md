---
title: The nine-point circle
---

The proof of the opening fact in S16 uses the midpoint theorem, and it leaves out some special triangles. In an obtuse triangle the orthocentre is outside, and two feet of altitudes are outside the sides. A proof with vectors needs no figure. We take the circumcentre $O$ as the origin. Then all three vertices have position vectors of the same length $R$, and the orthocentre has a short formula.

In this section $ABC$ is a triangle with the circumcircle $\Gamma$, the circumcentre $O$, the circumradius $R$ and the orthocentre $H$. The midpoints of $BC$, $CA$, $AB$ are $M_a$, $M_b$, $M_c$. The feet of the altitudes from $A$, $B$, $C$ are $D$, $E$, $F$, as in Chapter 2.

## The medial triangle

::: definition def:tcc-medial (Medial triangle) {lean="none: G24 writes no Lean; the medial triangle is the triangle of the three midpoints"}
The triangle $M_a M_b M_c$ of the midpoints of the sides is the **medial triangle** of $ABC$.
:::

By @thm:pgm-midpoint, each side of the medial triangle is parallel to a side of $ABC$ and half as long. So the perpendicular from $M_a$ to $M_b M_c$ is the perpendicular bisector of $BC$. The altitudes of the medial triangle are the perpendicular bisectors of $ABC$, and $O$ is the orthocentre of the medial triangle.

## The orthocentre as a sum

::: proposition prop:tcc-ah-om (The orthocentre with the origin at $O$) {lean="none: G24 writes no Lean; the proof is a computation with dot products"}
Take $O$ as the origin, with the position vectors $\mathbf{a}$, $\mathbf{b}$, $\mathbf{c}$ of the vertices. Then the orthocentre has the position vector
$$ \mathbf{h} = \mathbf{a} + \mathbf{b} + \mathbf{c} . $$
In particular $\overrightarrow{AH} = 2\,\overrightarrow{OM_a}$, and $\lvert AH \rvert = 2 \lvert OM_a \rvert$.
:::

::: proof
Let $H'$ be the point with the position vector $\mathbf{a} + \mathbf{b} + \mathbf{c}$. Then $\overrightarrow{AH'} = \mathbf{b} + \mathbf{c}$ and $\overrightarrow{CB} = \mathbf{b} - \mathbf{c}$. By @prop:dot-self,
$$ (\mathbf{b} + \mathbf{c}) \cdot (\mathbf{b} - \mathbf{c}) = \lVert \mathbf{b} \rVert^2 - \lVert \mathbf{c} \rVert^2 = R^2 - R^2 = 0 . $$
If $H' \ne A$, then $AH' \perp BC$ by @cor:dot-perpendicular, so $H'$ is on the altitude from $A$. If $H' = A$, it is on that altitude too. In the same way $H'$ is on the altitudes from $B$ and $C$. Two altitudes are perpendicular to two sides that are not parallel, so they meet at one point only. Thus $H' = H$. By @prop:midpoint-vector, $\overrightarrow{OM_a} = \tfrac12 (\mathbf{b} + \mathbf{c})$, so $\overrightarrow{AH} = \mathbf{b} + \mathbf{c} = 2\,\overrightarrow{OM_a}$.
:::

The proof used no picture. So the formula holds in each form of the triangle. In a right triangle with the right angle at $A$, it gives $\mathbf{h} = \mathbf{a}$, because $BC$ is a diameter and $\mathbf{b} + \mathbf{c} = \mathbf{0}$. In an equilateral triangle, $O$ is also the centroid, so $\mathbf{a} + \mathbf{b} + \mathbf{c} = \mathbf{0}$ and $H = O$.

## Nine points on one circle

Let $A_1$, $B_1$, $C_1$ be the midpoints of $AH$, $BH$, $CH$.

::: theorem thm:tcc-nine-point (The nine-point circle) {lean="none: G24 writes no Lean; the proof is a computation with vectors"}
Let $N$ be the midpoint of $OH$. The nine points $M_a$, $M_b$, $M_c$, $D$, $E$, $F$, $A_1$, $B_1$, $C_1$ lie on the circle with the centre $N$ and the radius $\tfrac12 R$. The segments $M_a A_1$, $M_b B_1$, $M_c C_1$ are diameters of this circle.
:::

@fig:tcc-nine-point shows this circle for an obtuse triangle.

::: figure fig:tcc-nine-point {fig=g24-tcc-nine-point width=0.6}
An obtuse triangle. The centre $N$ of the nine-point circle is the midpoint of $OH$, and $G$ is on the same line. The dashed segment from $M_a$ to $A_1$ is a diameter, and the foot $D$ sees it at a right angle.
:::

::: proof
Take $O$ as the origin. By @prop:tcc-ah-om and @prop:midpoint-vector, $\mathbf{n} = \tfrac12 (\mathbf{a} + \mathbf{b} + \mathbf{c})$. Then
$$ \mathbf{m}_a - \mathbf{n} = \tfrac12 (\mathbf{b} + \mathbf{c}) - \mathbf{n} = -\tfrac12 \mathbf{a} , \qquad \mathbf{a}_1 - \mathbf{n} = \tfrac12 (\mathbf{a} + \mathbf{h}) - \mathbf{n} = \tfrac12 \mathbf{a} . $$
Both vectors have the length $\tfrac12 R$, and they are opposite. So $M_a$ and $A_1$ are on the circle with the centre $N$ and the radius $\tfrac12 R$, and $N$ is the midpoint of $M_a A_1$. The same computation holds for $B$ and $C$.

Now take the foot $D$. Since $\overrightarrow{M_a A_1} = \mathbf{a}$, the points $M_a$ and $A_1$ are different. The points $A$ and $H$ are on the altitude from $A$, so $A_1$ is on it too. This altitude is the line $AD$. If $D = M_a$ or $D = A_1$, then $D$ is on the circle. Otherwise the line $DM_a$ is the line $BC$, and $DA_1$ is the altitude, so $\angle M_a D A_1 = 90^\circ$. By @cor:cir-semicircle (b), $D$ is on the circle with the diameter $M_a A_1$. The same argument holds for $E$ and $F$.
:::

This circle is the [[nine-point-circle]] of S16. The vectors also give back the Euler line of @thm:ctr-euler-line. The centroid has the position vector $\mathbf{g} = \tfrac13 (\mathbf{a} + \mathbf{b} + \mathbf{c})$, so $\mathbf{g} = \tfrac13 \mathbf{h}$ and $\mathbf{n} = \tfrac12 \mathbf{h}$. Thus $O$, $G$, $N$, $H$ are on one line, with $\overrightarrow{OG} = \tfrac13 \overrightarrow{OH}$ and $\overrightarrow{ON} = \tfrac12 \overrightarrow{OH}$.

The nine points need not be different. In an isosceles triangle with $\lvert AB \rvert = \lvert AC \rvert$, the foot $D$ is the midpoint $M_a$. In an equilateral triangle, $H = O = N$, the three feet are the midpoints, and there are six points. In a triangle with the right angle at $A$, we get $H = A$. Then $A_1 = A$, $B_1 = M_c$ and $C_1 = M_b$, and the feet from $B$ and $C$ are $A$. At most five points remain: $A$, $D$, $M_a$, $M_b$, $M_c$. If also $\lvert AB \rvert = \lvert AC \rvert$, then $D = M_a$ and four remain.

## The circle halves the segments from $H$

::: example ex:tcc-half-way (Midpoints of the segments from $H$ to the circumcircle)
Let $P$ be a point of the circumcircle $\Gamma$. Prove that the midpoint of $HP$ lies on the nine-point circle.
:::

*How the figure leads to the idea.* Three cases are known: for $P = A$, $B$, $C$ the midpoints are $A_1$, $B_1$, $C_1$. In @fig:tcc-nine-point the nine-point circle looks like $\Gamma$ shrunk to half its size towards $H$. With $O$ as the origin, the vectors test this at once.

::: proof
Take $O$ as the origin, and let $Q$ be the midpoint of $HP$. By @prop:midpoint-vector, $\mathbf{q} = \tfrac12 (\mathbf{h} + \mathbf{p})$. With $\mathbf{n} = \tfrac12 \mathbf{h}$ from the proof of @thm:tcc-nine-point, $\mathbf{q} - \mathbf{n} = \tfrac12 \mathbf{p}$, and this vector has the length $\tfrac12 R$. So $Q$ is on the nine-point circle.
:::

The map that takes each point $P$ to the midpoint of $HP$ takes $\Gamma$ onto the nine-point circle. Chapter 6 calls such a map a homothety, with the centre $H$ and the factor $\tfrac12$. @sec:tcc-simson uses this map once more.

::: check chk:tcc-nine-point
1. In a triangle, $\lvert OM_a \rvert = 3$. Find $\lvert AH \rvert$. Does the answer depend on the angle at $A$?
2. Let $O = (0, 0)$, $A = (0, 5)$, $B = (-3, -4)$ and $C = (4, -3)$. Find $H$, $N$ and the radius of the nine-point circle.
3. In a triangle with the right angle at $A$, which of the nine points coincide?
:::
