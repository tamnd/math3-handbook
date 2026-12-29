---
title: Spiral similarity
---

A homothety keeps the direction of each line. To turn a segment into one that is not parallel to it, we follow a rotation by a homothety with the same centre, and we use complex numbers.

We identify the point $(x, y)$ with the complex number $x + iy$, as in S23. The complex number of a point has the small letter of the point: $a$ for $A$, $o$ for $O$. We measure angles in degrees, as in Chapter 1, so an argument of a complex number is fixed modulo $360^\circ$ (@prop:polar-equal).

## The definition

::: definition def:hmt-spiral (Spiral similarity) {lean="none: G24 writes no Lean; the map is a rotation followed by AffineMap.homothety with the same centre"}
Let $O$ be a point, $k > 0$ a real number and $\theta$ an angle, and put $w = k(\cos\theta + i\sin\theta)$. Suppose that $w \ne 1$. The *spiral similarity* with the centre $O$, the ratio $k$ and the angle $\theta$ takes each point $Z$ to the point $Z'$ with
$$ z' = o + w(z - o) . $$
:::

By @prop:polar-rotate-about, this map is the rotation about $O$ through $\theta$, followed by the homothety with the centre $O$ and the factor $k$. G2 uses the name only for $k \ne 1$, in the text after @thm:ipl-similarity-fixed-point. We allow $k = 1$, so rotations other than the identity count too. For $\theta = 0^\circ$ and $\theta = 180^\circ$ we get the homotheties with the factors $k$ and $-k$. The centre is the only point that stays, because $z' = z$ means $(w - 1)(z - o) = 0$.

From the formula, $z' - y' = w(z - y)$ for all points $Y$ and $Z$. So the map multiplies each length by $k$ and turns each segment through $\theta$.

Directed angles come from quotients. Let $Y \ne Z$ and $U \ne V$, and let $\varphi$ be an argument of $(v - u)/(z - y)$. Then
$$ \measuredangle(YZ, UV) \equiv \varphi . $$ {#eq:hmt-arg}
Indeed, let $\alpha$ and $\beta$ be arguments of $z - y$ and $v - u$. The line $YZ$ contains $y$ and $y + \cos\alpha + i\sin\alpha$, so its inclination is congruent to $\alpha$ by @lem:dan-direction (a). In the same way that of $UV$ is congruent to $\beta$, and $\beta - \alpha$ is an argument of the quotient (@prop:polar-quotient). So the quotient is real exactly when the lines are parallel or equal (@prop:dan-laws (iii)).

## The centre for two segments

::: theorem thm:hmt-spiral-centre (The centre of a spiral similarity) {lean="none: G24 writes no Lean; Mathlib does not have the centre of a spiral similarity"}
Let $A \ne B$ and $C \ne D$ be points such that the lines $AB$ and $CD$ are neither parallel nor equal, and let them meet at $X$.

(a) Exactly one spiral similarity $f$ takes $A$ to $C$ and $B$ to $D$. Its ratio is $\lvert CD \rvert / \lvert AB \rvert$, and its angle is an argument of $(d - c)/(b - a)$.

(b) Suppose that $A \ne C$ and $B \ne D$. Let $\Gamma_A$ be the circle $XAC$ if $X$ is not $A$ or $C$. If $X = A$, let $\Gamma_A$ be the circle through $A$ and $C$ that touches $AB$ at $A$, and if $X = C$, the circle through $A$ and $C$ that touches $CD$ at $C$. Define $\Gamma_B$ from $B$ and $D$ in the same way. Then the centre $O$ of $f$ lies on $\Gamma_A$ and on $\Gamma_B$. If these circles meet at two points, then $O$ is the one that is not $X$. If they touch, then $O = X$.

(c) If $A = C$, the centre is $A$. If $B = D$, the centre is $B$.
:::

::: proof
(a) A spiral similarity is a map $z \mapsto wz + v$ with $v = (1 - w)o$. It takes $A$ to $C$ and $B$ to $D$ exactly when $wa + v = c$ and $wb + v = d$. Subtraction gives $w = (d - c)/(b - a)$, and then $v = c - wa$. So there is at most one such map. By @eq:hmt-arg this $w$ is not real, because $AB$ and $CD$ are neither parallel nor equal. So $w \ne 0, 1$, and the map with $o = v/(1 - w)$ is a spiral similarity with $f(A) = C$ and $f(B) = D$. Its ratio is $\lvert w \rvert = \lvert CD \rvert / \lvert AB \rvert$, and its angle is an argument of $w$.

(c) If $A = C$, then $f$ keeps $A$, and the centre is the only point that $f$ keeps. The same holds for $B$.

(b) Let $\theta$ be the angle of $f$, so $\measuredangle(AB, CD) \equiv \theta$ by @eq:hmt-arg. *The centre is not one of the four points.* If $O = A$, then $C = f(A) = A$. If $O = C$, then $f(C) = C = f(A)$, and $A = C$ because $f$ is one to one. In the same way $O \ne B, D$.

*The centre is on $\Gamma_A$.* We have $c - o = w(a - o)$ with $w$ not real. So $O$ is not on the line $AC$, and $\measuredangle AOC \equiv \theta$ by @eq:hmt-arg. First let $X \ne A, C$. Then $X$ is not on $AC$: otherwise the line $XA = AB$ contains $C$, and $C = X$. Also $\measuredangle AXC = \measuredangle(AB, CD) \equiv \theta \equiv \measuredangle AOC$, so $O$ is on the circle $XAC$ by @thm:dan-concyclic. Next let $X = A$. Then $CD = CA$, so $\measuredangle(AB, AC) \equiv \theta \equiv \measuredangle AOC$. By @prop:dan-tangent, the line $AB$ touches the circle $AOC$ at $A$. Only one circle through $C$ touches $AB$ at $A$: its centre lies on the perpendicular to $AB$ at $A$ (@thm:cir-tangent-radius) and on the perpendicular bisector of $AC$. So the circle $AOC$ is $\Gamma_A$. The case $X = C$ is the same with $\measuredangle(CD, CA) \equiv -\theta \equiv \measuredangle COA$. Since $d - o = w(b - o)$, the same steps put $O$ on $\Gamma_B$.

*The two circles.* Both circles pass through $X$. The circle $\Gamma_A$ meets the line $AB$ only at $A$ and $X$, because a line meets a circle at most twice (@cor:cir-line-twice), and a tangent meets it once. In the same way $\Gamma_B$ meets $AB$ only at $B$ and $X$. If $\Gamma_A = \Gamma_B$, then $\{A, X\} = \{B, X\}$, so $A = X = B$, which is false. So the circles are different and have at most two common points. If $O \ne X$, these are $X$ and $O$.

Now let $O = X$. Then $X$ is not $A$, $B$, $C$ or $D$, so $\Gamma_A$ is the circle $OAC$ and $\Gamma_B$ is $OBD$. From $c - o = w(a - o)$ we get $(a - c)/(o - c) = (w - 1)/w$. The quotient $(b - d)/(o - d)$ is the same, so $\measuredangle OCA \equiv \measuredangle ODB$ by @eq:hmt-arg. Also $OA = AB = OB$ as lines. So by @prop:dan-tangent, a line $t$ through $O$ touches $\Gamma_A$ exactly when it touches $\Gamma_B$. The centres of both circles lie on the perpendicular to this common tangent $t$ at $O$. If they had a second common point $Z$, both centres would also lie on the perpendicular bisector of $OZ$. This line does not pass through $O$, so it meets the perpendicular to $t$ at $O$ at most once. Then the two centres are equal, and the two circles through $O$ are equal, which is false. So the circles touch at $O$. Hence they meet twice exactly when $O \ne X$, and (b) is proved.
:::

The theorem gives a construction with ruler and compasses: draw $X$ and the two circles, and take their second common point (@fig:hmt-spiral). Touching circles do occur, as @exr:hmt-spiral-numbers shows.

::: figure fig:hmt-spiral {fig=g24-hmt-spiral width=0.6}
The spiral similarity that takes $A$ to $C$ and $B$ to $D$. The lines $AB$ and $CD$ meet at $X$. The circles $XAC$ and $XBD$ meet again at the centre $O$, and the triangles $OAB$ and $OCD$ are similar.
:::

## A second spiral similarity

::: proposition prop:hmt-second-spiral (The second spiral similarity) {lean="none: G24 writes no Lean; the proof is a computation with complex numbers"}
Let $f$ be a spiral similarity with the centre $O$, and let $f(A) = C$ and $f(B) = D$, where $A \ne B$ and $O$ is not $A$ or $B$.

(a) A spiral similarity $g$ with the centre $O$ takes $A$ to $B$ and $C$ to $D$. If $O$, $A$, $B$ are not collinear, the triangles $OAB$ and $OCD$ are similar. If $O$, $A$, $C$ are not collinear, the triangles $OAC$ and $OBD$ are similar.

(b) If $O$ is on the line $AB$, then $g$ is a homothety, and the lines $AC$ and $BD$ are parallel or equal. Otherwise the lines $AC$ and $BD$ meet at one point $Y$, and $O$ lies on the circles of @thm:hmt-spiral-centre (b) for $g$. When $Y$ is not one of the four points, these are the circles $YAB$ and $YCD$.
:::

::: proof
(a) Let $f$ have the number $w$, so that $c - o = w(a - o)$ and $d - o = w(b - o)$. Put $u = (b - o)/(a - o)$. Then $d - o = wu(a - o) = u(c - o)$. Here $u \ne 0$ because $B \ne O$, and $u \ne 1$ because $A \ne B$. So $g(z) = o + u(z - o)$ is a spiral similarity with $g(A) = B$ and $g(C) = D$. The map $f$ takes $O$, $A$, $B$ to $O$, $C$, $D$ and multiplies each length by its ratio. So the triangles $OAB$ and $OCD$ are similar by @thm:smr-sss. The map $g$ does the same for $OAC$ and $OBD$.

(b) The number $u$ is real exactly when $O$, $A$, $B$ are collinear. Then $g$ is a homothety with the factor $u$, and it takes the line $AC$ to the line $BD$, so these lines are parallel or equal (@prop:hmt-image (b)). Now let $u$ be not real. We have $A \ne C$, because $A \ne O$ and $f$ keeps only $O$, and also $B \ne D$. Since $d - b = u(c - a)$, the lines $AC$ and $BD$ are neither parallel nor equal by @eq:hmt-arg. Also $A \ne B$ and $C \ne D$, because $f$ is one to one. Now apply @thm:hmt-spiral-centre (b) to $g$ and the segments $AC$ and $BD$.
:::

## The Miquel point as a centre

@fig:hmt-miquel shows four points, the four lines through them, and their Miquel point.

::: figure fig:hmt-miquel {fig=g24-hmt-miquel width=0.6}
The Miquel point $M$ of the lines $AB$, $CD$, $AC$, $BD$ lies on the circles $XAC$, $XBD$, $YAB$, $YCD$. It is the centre of both spiral similarities.
:::

::: proposition prop:hmt-miquel-spiral (The Miquel point is the centre) {lean="none: G24 writes no Lean; Miquel's theorem is not in Mathlib"}
Let $A$, $B$, $C$, $D$ be four points, no three of them on a line. Let the lines $AB$ and $CD$ meet at $X$, and let the lines $AC$ and $BD$ meet at $Y$. Then the lines $AB$, $CD$, $AC$, $BD$ form a complete quadrilateral. Its Miquel point $M$ is the centre of two spiral similarities. One takes $A$ to $C$ and $B$ to $D$, and the other takes $A$ to $B$ and $C$ to $D$.
:::

::: proof
Two of the lines meet at $X$, two at $Y$, and each other pair at one of $A$, $B$, $C$, $D$. No three of the lines pass through one point, because no three of $A$, $B$, $C$, $D$ are collinear. So the lines form a complete quadrilateral, with the triangles $XAC$, $XBD$, $YAB$, $YCD$. By @thm:cyq-miquel, $M$ is on their four circumcircles and is not a vertex. The point $X$ is not one of $A$, $B$, $C$, $D$, so @thm:hmt-spiral-centre (b) applies with the circles $XAC$ and $XBD$. These circles meet at $X$ and at $M \ne X$, so they do not touch, and the centre is $M$. The same argument with $Y$ and the circles $YAB$ and $YCD$ gives the second spiral similarity.
:::

::: check chk:hmt-spiral
1. Let $A = 0$, $B = 2$, $C = 4 + 2i$, $D = 4 + 6i$. Find the number $w$ and the centre $O$ of the spiral similarity that takes $A$ to $C$ and $B$ to $D$.
2. In question 1, find $X$, and check that $O$ lies on the circles $XAC$ and $XBD$.
3. Let $A \ne B$ and $C \ne D$ with $AB \parallel CD$. Which map $z \mapsto wz + v$ takes $A$ to $C$ and $B$ to $D$? When is it a spiral similarity?
:::
