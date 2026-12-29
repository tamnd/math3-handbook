---
title: Olympiad problems
---

A point outside a circle and its two tangents give a polar. Ask which points of the figure are poles, and which lines are their polars.

::: example ex:plh-imo1998 (IMO 1998, Problem 5)
The problem is from the olympiad in Taipei [@imo1998]. Let $I$ be the incentre of the triangle $ABC$. Let the incircle of $ABC$ touch the sides $BC$, $CA$ and $AB$ at $K$, $L$ and $M$. The line through $B$ parallel to $MK$ meets the lines $LM$ and $LK$ at $R$ and $S$. Prove that the angle $RIS$ is acute.
:::

*How the figure leads to the idea.* The tangents from $B$ touch the incircle $\omega$ at $M$ and $K$. So $MK$ is the polar of $B$, and it is perpendicular to $IB$. Then the line $\ell = RS$ is perpendicular to $IB$ at $B$. With $I$ as the origin, a dot product along $\ell$ splits into $\lvert IB \rvert^2$ and a product of directed lengths from $B$. The power of $B$ is $\lvert BM \rvert^2$, so we try to show $\lvert BR \rvert \lvert BS \rvert = \lvert BM \rvert^2$, with $B$ between $R$ and $S$.

::: proof
Let $r$ be the radius of $\omega$, and take $I$ as the origin. By La Hire's theorem (c), $MK$ is the polar of $B$, so $MK \perp IB$, and $\ell \perp IB$. Each point of $\ell$ has the distance at least $\lvert IB \rvert > r$ from $I$, so no point of $\omega$ lies on $\ell$. The point $R$ is not $B$, since otherwise the tangent $BM$ would meet $\omega$ at $L$ too. In the same way $S \ne B$.

*Lengths.* The lines $MB$ and $KB$ are tangents, and $\ell \parallel MK$. So @prop:dan-tangent and the laws of @prop:dan-laws give
$$ \measuredangle BMR \equiv \measuredangle MKL \equiv \measuredangle BSK , \qquad \measuredangle BRM \equiv \measuredangle KML \equiv \measuredangle BKS . $$
The sine of an ordinary angle is the absolute value of the sine of the directed angle (@prop:dan-signed). So the law of sines (@thm:law-sines) in the triangles $BMR$ and $BKS$ gives $\lvert BR \rvert / \lvert BM \rvert = \lvert BK \rvert / \lvert BS \rvert$. With $\lvert BK \rvert = \lvert BM \rvert$ (@thm:cir-equal-tangents), $\lvert BR \rvert \lvert BS \rvert = \lvert BM \rvert^2$.

*Order.* The tangents from $B$ touch $\omega$ only at $M$ and $K$, so the line $LB$ meets $\omega$ again at a point $L_2 \ne L$. Let it meet $MK$ at $N$. By @thm:plh-polar-harmonic, $(L, L_2; B, N) = -1$. The point $B$ is outside $\omega$, so it is not between $L$ and $L_2$, and $N$ is. So $N$ lies inside $\omega$, and on the chord $MK$ between $M$ and $K$. The homothety with the centre $L$ that takes the line $MK$ to the parallel line $\ell$ takes $M$, $N$, $K$ to $R$, $B$, $S$. So $B$ lies between $R$ and $S$.

*The angle.* Let $\mathbf{e}$ be a unit vector along $\ell$, so that $B \cdot \mathbf{e} = 0$, $R = B + \overline{BR} \, \mathbf{e}$ and $S = B + \overline{BS} \, \mathbf{e}$. Then, with Pythagoras in the triangle $IMB$,
$$ R \cdot S = \lvert IB \rvert^2 + \overline{BR} \cdot \overline{BS} = \lvert IB \rvert^2 - \lvert BM \rvert^2 = r^2 > 0 . $$
By @thm:dot-cosine, the cosine of the angle $RIS$ is positive, so the angle is acute.
:::

The equation $R \cdot S = r^2$ says more than the problem asks. By La Hire's theorem (a), $S$ lies on the polar of $R$, and by the computation of @ex:plh-brocard-orthogonal the circle with the diameter $RS$ is orthogonal to $\omega$.

::: check chk:plh-olympiad

1. In @ex:plh-imo1998, why is the line $MK$ perpendicular to $IB$?
2. Why are $R$ and $I$ different points?
3. Which angle of the triangle $RIS$ is the angle of the problem, and what is its cosine in terms of $r$, $\lvert IR \rvert$ and $\lvert IS \rvert$?
:::
