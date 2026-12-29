---
title: When to use them
---

Coordinates turn a problem into algebra, but the algebra can grow fast. Before we start, we ask how many of the points have short coordinates. Two problems show the good case and a mixed case.

## A point on the circumcircle

::: example ex:bry-imo2014 (IMO 2014, Problem 4)
The points $P$ and $Q$ lie on the side $BC$ of an acute triangle $ABC$, with $\angle PAB = \angle BCA$ and $\angle CAQ = \angle ABC$. The points $M$ and $N$ lie on the lines $AP$ and $AQ$, so that $P$ is the midpoint of $AM$ and $Q$ is the midpoint of $AN$. Prove that the lines $BM$ and $CN$ meet on the circumcircle of $ABC$. ([@imo2014])
:::

*How the figure leads to the idea.* In @fig:bry-imo2014 all points come from $A$, $B$, $C$ by ratios on lines. $P$ and $Q$ are on $BC$, and $M$ and $N$ are reflections in them. So each point has a short triple, and the claim is one equation of @cor:bry-circles-named (a).

::: figure fig:bry-imo2014 {fig=g24-bry-imo2014 width=0.55}
The points $P$ and $Q$ on $BC$ and the reflections $M$ and $N$ of $A$ in them. The lines $BM$ and $CN$ meet at $S$ on the circumcircle and on the symmedian from $A$.
:::

::: proof
The triangles $BAP$ and $BCA$ have the angle at $B$ in common and $\angle BAP = \angle BCA$, so they are similar (@thm:smr-aa). So $\lvert BP \rvert / \lvert BA \rvert = \lvert BA \rvert / \lvert BC \rvert$, and $\lvert BP \rvert = c^2/a$. In the same way $\lvert CQ \rvert = b^2/a$. As $P$ and $Q$ lie on the side,
$$ P = (0 : a^2 - c^2 : c^2) , \qquad Q = (0 : b^2 : a^2 - b^2) . $$
Then $M = 2P - A$ and $N = 2Q - A$, with the normalized triples, give
$$ M = \bigl( -a^2 : 2(a^2 - c^2) : 2c^2 \bigr) , \qquad N = \bigl( -a^2 : 2b^2 : 2(a^2 - b^2) \bigr) . $$
By @prop:bry-line (c), the line $BM$ is $2c^2 x + a^2 z = 0$, and the line $CN$ is $2b^2 x + a^2 y = 0$. By @prop:bry-parallel (a) they meet at
$$ S = (-a^2 : 2b^2 : 2c^2) , $$
because the sum $2b^2 + 2c^2 - a^2$ is positive: $a < b + c$ gives $a^2 < (b + c)^2 \le 2(b^2 + c^2)$. Finally, $a^2 \cdot 4b^2 c^2 + b^2 \cdot 2c^2 \cdot (-a^2) + c^2 \cdot (-a^2) \cdot 2b^2 = 0$, so $S$ is on the circumcircle.
:::

The proof used only $c < a$ and $b < a$, so that $P$ and $Q$ are on the side. It holds also when $\angle A \ge 90^\circ$; for $\angle A = 90^\circ$ we have $P = Q$. It gives more than the claim: $S$ is on the line through $A$ and $(0 : b^2 : c^2)$, the symmedian from $A$.

Compare this with the solution of @exr:cyq-imo2014 in Chapter 2. There two pairs of similar triangles give the angles at $B$ and $C$, and directed angles handle the position of $S$. That proof explains why $\angle BSC = 180^\circ - \angle A$. The coordinates needed the figure only once, for the similar triangles.

## Two circles through vertices

::: example ex:bry-imo2013 (IMO 2013, Problem 4)
Let $ABC$ be an acute triangle with the orthocentre $H$, and let $W$ be a point of the side $BC$, strictly between $B$ and $C$. Let $M$ and $N$ be the feet of the altitudes from $B$ and $C$. Let $\omega_1$ be the circumcircle of $BWN$, and let $X$ be the point of $\omega_1$ with $WX$ a diameter. In the same way, $\omega_2$ is the circumcircle of $CWM$, and $WY$ is a diameter of $\omega_2$. Prove that $X$, $Y$, $H$ are collinear. ([@imo2013])
:::

*How the figure leads to the idea.* In @fig:bry-imo2013 each circle passes through two points of the side lines with known coordinates, and through one vertex. So @thm:bry-circle needs only one power. The diameter $WX$ makes a right angle at $B$, so $X$ is on the line through $B$ perpendicular to $BC$.

::: figure fig:bry-imo2013 {fig=g24-bry-imo2013 width=0.6}
The circles $\omega_1$ through $B$, $W$, $N$ and $\omega_2$ through $C$, $W$, $M$, the diameters $WX$ and $WY$, and the line $XY$ through the orthocentre $H$.
:::

::: proof
Put $W = (0, 1 - t, t)$ with $0 < t < 1$, and $\sigma = S_A S_B + S_B S_C + S_C S_A$. By @ex:bry-feet-circle, $N = (S_B : S_A : 0)$ and $M = (S_C : 0 : S_A)$. For $\omega_1$ the power of $B$ is $0$. The power of $A$ is $S_A$, since $\omega_1$ and the circle on the diameter $BC$ meet the line $AB$ at $B$ and $N$ (@prop:rax-power). The power of $C$ comes from $W$: $w t = a^2 (1 - t) t$. So $\omega_1$ is $(S_A, 0, (1 - t) a^2)$, and $\omega_2$ is $(S_A, t a^2, 0)$ in the same way.

As $W$ is not $B$, $\angle WBX = 90^\circ$ or $X = B$ (@cor:cir-semicircle (a)). If $X = B$, then $\angle WNB = 90^\circ$, so $W$ would be on the altitude $CN$ and $W = C$. So $X \ne B$ is on the line through $B$ parallel to the altitude from $A$. By @sec:bry-distance this altitude has the direction $(a^2, -S_C, -S_B)$, so
$$ X = (a^2 k ,\; 1 - S_C k ,\; -S_B k) $$
for a number $k \ne 0$. With @eq:bry-conway, the equation of $\omega_1$ at $X$ becomes $a^2 k (\sigma k - (1 - t) S_B) = 0$. So $\sigma k = (1 - t) S_B$. With $H$ from @prop:bry-centres, a computation gives
$$ \sigma (X - H) = S_B\, \mathbf{v} , \qquad \mathbf{v} = \bigl( (1 - t) S_B - t S_C ,\; S_A + t S_C ,\; -S_A - (1 - t) S_B \bigr) . $$
The exchange of $B$ and $C$ and of $t$ and $1 - t$ maps $\mathbf{v}$ to $-\mathbf{v}$, so $\sigma (Y - H) = -S_C\, \mathbf{v}$. Thus $S_C (X - H) + S_B (Y - H) = \mathbf{0}$, and
$$ H = \frac{S_C X + S_B Y}{S_B + S_C} . $$
As $S_B$ and $S_C$ are positive, $H$ lies on the segment $XY$, with $\lvert XH \rvert : \lvert HY \rvert = S_B : S_C$.
:::

The coordinates gave the ratio $S_B : S_C$, which does not depend on $W$. A synthetic proof is shorter. The difference of the powers, $a^2 \bigl( (1 - t) z - t y \bigr)$, is not constant, so by @cor:bry-radical-axis the radical axis of the two circles is $(1 - t) z = t y$, the line $AW$. So the second common point $Z$ of the circles is on $AW$. With the foot $L$ of the altitude from $A$, the powers give $\lvert AH \rvert \lvert AL \rvert = \lvert AN \rvert \lvert AB \rvert = \lvert AZ \rvert \lvert AW \rvert$. So $H$, $L$, $W$, $Z$ are concyclic, and $\angle HZW = 90^\circ$. The diameters give $\angle XZW = \angle YZW = 90^\circ$, so $X$, $Y$, $H$ are on one line through $Z$. That proof must treat the case of circles that touch at $W$; the coordinates have no cases.

## Signs for the choice

Coordinates are a good choice when:

- most points are vertices, centres of the triangle, or points on the side lines with known ratios;
- the circles pass through vertices, so that two or three powers are $0$ or known;
- the claim is a line, a point of three lines, or a point on a circle.

They are a bad choice when the points come from angles that do not belong to the triangle. Many circles through no vertex and inequalities are also bad signs. Then the triples reach degree four or more. A test on the triangle $13$, $14$, $15$ with exact fractions finds an error fast.

::: check chk:bry-choice
1. In @ex:bry-imo2014, find the normalized triple of $S$ for $a = 14$, $b = 15$, $c = 13$.
2. In @ex:bry-imo2014, where does the line $BM$ meet the line $AC$? When are the two lines parallel?
:::
