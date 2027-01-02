---
title: La Géométrie
---

Chapter 7 ended with Viète, who gave letters to given and sought magnitudes (@sec:rena-viete). Descartes uses letters for lines. To add the lines $BD$ and $GH$, he says, "I call one $a$ and the other $b$, and write $a + b$" [@smithlatham1925, p. 5]. The same page writes $ab$ for their product and $aa$ or $a^2$ for $a$ times itself. After @sec:ancl-opening we know what these signs mean: each of them is a line.

## Products and roots of lines

On p. 5 Descartes shows how to draw the new lines. The facsimile on p. 4 has two small figures, and @fig:ancl-product redraws them.

"For example, let AB be taken as unity, and let it be required to multiply BD by BC." [@smithlatham1925, p. 5]

"I have only to join the points A and C, and draw DE parallel to CA; then BE is the product of BD and BC." [@smithlatham1925, p. 5]

Division runs the other way. "If it be required to divide BE by BD, I join E and D, and draw AC parallel to DE; then BC is the result of the division." [@smithlatham1925, p. 5] For the square root of $GH$ he adds the unit $EG$ on the same line. He bisects $EH$ at $K$, draws the circle about $K$ through $E$ and $H$, and raises the perpendicular at $G$ to meet the circle at $I$. Then "GI is the required root" [@smithlatham1925, p. 5].

::: figure fig:ancl-product {fig=f12-ancl-product width=0.9}
Descartes' constructions of p. 5, drawn after the facsimile in Smith and Latham 1925, page 4. Left: the product. $AB$ is the unit, $DE$ is parallel to $AC$, and $BE = BD \cdot BC$; here $BD = 1.8$, $BC = 1.5$ and $BE = 2.7$. Right: the square root. $FG$ is the unit, $GH = 2.5$, the half circle has its center $K$, and $GI = \sqrt{2.5} = 1.5811$. The facsimile marks the end of the unit with F; the English text of p. 5 calls this point E.
:::

In the figure the numbers are ours. The unit is $AB = 1$. With $BD = 1.8$ and $BC = 1.5$ the construction gives $BE = 2.7$, and $1.8 \cdot 1.5 = 2.7$. Read backward, the same figure divides $BE = 2.7$ by $BD = 1.8$ and gives $BC = 1.5$. In the right panel $FG = 1$ and $GH = 2.5$. The radius of the circle is $1.75$, and $KG = 0.75$, so $GI^2 = 1.75^2 - 0.75^2 = 2.5$.

::: proposition prop:ancl-segment-product (Products, quotients and roots of segments) {lean="none: a statement about ruler and compass figures, proved here by similar triangles"}
Let a unit segment be given, and let $a$ and $b$ be the lengths of two given segments. Then segments of the lengths $ab$, $a/b$ and $\sqrt a$ can be constructed with ruler and compass.
:::

::: proof
The plan is to make one pair of similar triangles for the product and the quotient, and one right triangle for the root. We use only two constructions of ruler and compass: the parallel to a line through a point, and the perpendicular to a line at a point.

*The product.* Draw two rays from a point $B$ that do not lie on one line. On the first ray mark $A$ and $D$ with $BA = 1$ and $BD = a$. On the second ray mark $C$ with $BC = b$. Draw the line $AC$, and through $D$ draw the parallel to $AC$. It meets the second ray at a point $E$, since it is not parallel to that ray. The triangles $BAC$ and $BDE$ have the angle at $B$ in common, and their angles at $A$ and $D$ are equal because $AC$ and $DE$ are parallel. So the triangles are similar, and
$$ \frac{BE}{BC} = \frac{BD}{BA}, \qquad BE = \frac{BD \cdot BC}{BA} = \frac{a \cdot b}{1} = ab . $$

*The quotient.* Use the same two rays. Mark $D$ on the first ray and $E$ on the second with $BD = b$ and $BE = a$, and mark $A$ on the first ray with $BA = 1$. Through $A$ draw the parallel to $DE$. It meets the second ray at a point $C$. The triangles $BAC$ and $BDE$ are similar as before, so $BC / BE = BA / BD$, and $BC = a \cdot 1 / b = a/b$.

*The root.* On a line mark $F$, $G$ and $H$ in this order with $FG = 1$ and $GH = a$. Let $K$ be the midpoint of $FH$, and draw the circle with center $K$ and radius $r = (1 + a)/2$. The perpendicular to $FH$ at $G$ meets the circle at a point $I$, since $G$ lies inside the circle. The distance from $K$ to $G$ is $|r - 1| = |a - 1|/2$. The triangle $KGI$ has a right angle at $G$, so by Pythagoras
$$ GI^2 = r^2 - KG^2 = \frac{(1 + a)^2 - (a - 1)^2}{4} = \frac{4a}{4} = a . $$
So $GI = \sqrt a$. This is the same construction as @prop:cns-fourth for the product and the quotient and @prop:cns-root for the root.
:::

The proposition is one step of a chain. Repeat it a finite number of times, and you get every positive number that comes from 1 by the four operations and square roots. This is @thm:cns-field, which calls such numbers [[constructible-length|constructible lengths]]. In A5 they form a field, the [[constructible-number|constructible numbers]]. Descartes needs only the single steps. For him a problem is solved once its answer is a chain of such steps on the given lines.

## The problem of Pappus

The test case of La Géométrie is a problem that Pappus reports from the Greek geometers. Smith and Latham give its statement on p. 22. Lines are given in position. From a point $C$ we draw a line to each given line, each at a given angle. For four given lines, the rectangle of two of the drawn lines must be in a given ratio to the rectangle of the other two [@smithlatham1925, p. 22]. Which points $C$ satisfy this? Descartes writes that "Pappus says that when there are only three or four lines given, this line is one of the three conic sections" [@smithlatham1925, p. 22]. The editors add in a footnote: "It is here that the essential feature of the work of Descartes may be said to begin." [@smithlatham1925, p. 22]

Descartes takes one given line and one drawn line as the principal lines. "Call the segment of the line AB between A and B, $x$, and call BC, $y$." [@smithlatham1925, p. 29] Each other drawn line is then a sum of multiples of $x$, $y$ and given lines, because all the angles are given. So the condition of the problem becomes one equation in $x$ and $y$. In Book II he comes back to the problem. With three or four lines, he writes, "the equation which serves to determine the required points is of the second degree" [@smithlatham1925, p. 59]. So the curve belongs to his "first class", the conics.

## The four lines in modern form

We take perpendicular distances, so each given angle is a right angle. Other angles multiply each distance by a constant factor, and the factors go into the ratio. Write each given line as $\ell_i : u_i(x, y) = 0$, where $u_i = \alpha_i x + \beta_i y + \gamma_i$ with $\alpha_i^2 + \beta_i^2 = 1$. Then $d_i = u_i(x, y)$ is the signed distance of the point $(x, y)$ from $\ell_i$. Its absolute value is the distance, and its sign tells on which side of $\ell_i$ the point lies. For a number $\lambda$ put
$$ Q_\lambda(x, y) = d_1 d_2 - \lambda \, d_3 d_4 . $$ {#eq:ancl-pappus}
Each $d_i$ has degree 1, so $Q_\lambda$ is a polynomial of degree at most 2 in $x$ and $y$. It is not the zero polynomial, since $d_1 d_2$ and $\lambda d_3 d_4$ are products of different linear factors. So its set of zeros is a [[conic-section|conic]], possibly a degenerate one.

Call the four points $\ell_1 \cap \ell_3$, $\ell_1 \cap \ell_4$, $\ell_2 \cap \ell_3$ and $\ell_2 \cap \ell_4$ the *corners*. At a corner one factor of $d_1 d_2$ and one factor of $d_3 d_4$ vanish. So every conic $Q_\lambda = 0$ passes through the four corners, for every $\lambda$.

Assume that each of $\ell_1$, $\ell_2$ meets each of $\ell_3$, $\ell_4$, and that no three of the four lines pass through one point. Then the corners are four different points, and no three of them lie on one line. Indeed, any three corners contain two on $\ell_1$ or two on $\ell_2$. A third corner on that line would be a point on three of the given lines.

Now take a point $P_0$ that lies on none of the four lines. Exactly one $\lambda$ gives $Q_\lambda(P_0) = 0$, namely $\lambda = d_1 d_2 (P_0) / d_3 d_4 (P_0)$. Among the five points, the four corners and $P_0$, any four contain three corners, so no four lie on one line. By @thm:cnq-five-points the conic through the five points is unique up to a factor. Hence the locus of Pappus through $P_0$ is the conic through the corners and $P_0$. As $\lambda$ runs through the numbers, the conics $Q_\lambda = 0$ form the [[pencil-of-conics|pencil of conics]] through the four corners.

Pappus speaks of lengths, not of signed distances. The condition $|d_1 d_2| = \lambda |d_3 d_4|$ with $\lambda > 0$ holds on $Q_\lambda = 0$ and on $Q_{-\lambda} = 0$. So the locus for lengths is the union of two conics of the pencil.

For three lines the condition is $d_1 d_2 = \lambda d_3^2$, and the same argument gives a conic through the two points $\ell_1 \cap \ell_3$ and $\ell_2 \cap \ell_3$.

## One example

@fig:ancl-pappus shows the lines $\ell_1 : y = 0$, $\ell_2 : x = 0$, $\ell_3 : x + y = 4$ and $\ell_4 : 2x + y + 2 = 0$. The signed distances are
$$ d_1 = y, \quad d_2 = x, \quad d_3 = \frac{4 - x - y}{\sqrt 2}, \quad d_4 = \frac{2x + y + 2}{\sqrt 5} . $$
The corners are $(4, 0)$, $(-1, 0)$, $(0, 4)$ and $(0, -2)$. Expand $(4 - x - y)(2x + y + 2) = -2x^2 - 3xy - y^2 + 6x + 2y + 8$. Then $d_1 d_2 = -\sqrt{10} \, d_3 d_4$ reads $xy = 2x^2 + 3xy + y^2 - 6x - 2y - 8$, that is
$$ 2x^2 + 2xy + y^2 - 6x - 2y - 8 = 0 . $$ {#eq:ancl-pappus-ellipse}
The quadratic part $2x^2 + 2xy + y^2 = x^2 + (x + y)^2$ is positive for $(x, y) \ne (0, 0)$. The symmetric matrix of the conic has the determinant
$$ \det \begin{pmatrix} 2 & 1 & -3 \\ 1 & 1 & -1 \\ -3 & -1 & -8 \end{pmatrix} = -13 \ne 0 , $$
so the conic is not degenerate. Its center is $(2, -1)$, where the left side has the value $-13 < 0$. So the conic is a real ellipse around its center. The other sign, $d_1 d_2 = +\sqrt{10} \, d_3 d_4$, gives
$$ 2x^2 + 4xy + y^2 - 6x - 2y - 8 = 0 , $$
whose quadratic part has the discriminant $4^2 - 4 \cdot 2 \cdot 1 = 8 > 0$. Its matrix has the determinant 17, so it is a hyperbola. Both conics pass through the four corners. For every point of either conic, the product of its distances to $\ell_1$ and $\ell_2$ is $\sqrt{10}$ times the product of its distances to $\ell_3$ and $\ell_4$.

::: figure fig:ancl-pappus {fig=f12-ancl-pappus width=0.55}
The problem of Pappus for the four lines $\ell_1 : y = 0$, $\ell_2 : x = 0$, $\ell_3 : x + y = 4$ and $\ell_4 : 2x + y + 2 = 0$. The ellipse @eq:ancl-pappus-ellipse passes through the four corners, marked with dots. For its point $P$ the dashed perpendiculars satisfy $d_1 d_2 = \sqrt{10} \, d_3 d_4$ in length.
:::

*What the restatement loses.* Descartes has no fixed pair of axes at right angles. His $x$ lies on one of the given lines, and his $y$ is one of the drawn lines, at the angle that the problem gives [@smithlatham1925, p. 29]. The frame belongs to the problem, not to the plane. His classes of curves are not our degrees either. The first class holds the curves whose equation has no term above "the rectangle of two unknown quantities, or the square of one" [@smithlatham1925, p. 48]. Terms of the third or fourth degree put a curve in the second class, and terms of the fifth or sixth degree in the third [@smithlatham1925, p. 48]. He groups the degrees in pairs because there is "a general rule for reducing to a cubic any equation of the fourth degree" [@smithlatham1925, p. 56]. He admits a curve only if it is "geometric", that is, if its points "admit of precise and exact measurement" [@smithlatham1925, p. 48]. And he shows that such curves have equations, "no matter how we conceive a curve to be described" [@smithlatham1925, p. 56]. Our statement starts from the equation. His starts from the way a curve is drawn.

::: check chk:ancl-descartes

1. In the left panel of @fig:ancl-product, take $BD = 2$ and $BC = 0.5$. How long is $BE$?
2. Which corners of the example lie on $\ell_3$?
3. Check that $(4, 0)$ satisfies @eq:ancl-pappus-ellipse.
:::
