---
title: The map
---

A homothety with the centre $O$ multiplies each distance from $O$ by one factor. An inversion does something else with these distances: a point near $O$ goes far away, and a point far away comes near $O$. The product of the two distances from $O$ is fixed.

## The definition

::: definition def:ivc-inversion (Inversion) {lean="none: G24 writes no Lean; Mathlib has EuclideanGeometry.inversion in Mathlib/Geometry/Euclidean/Inversion/Basic.lean, which also sends the centre to itself"}
Let $O$ be a point, let $k > 0$, and let $\Gamma$ be the circle with the centre $O$ and the radius $k$. The *inversion* with the centre $O$ and the radius $k$ takes each point $P \ne O$ to the point $P'$ of the ray $OP$ with
$$ \lvert OP \rvert \cdot \lvert OP' \rvert = k^2 . $$ {#eq:ivc-product}
The point $O$ has no image. We call $\Gamma$ the circle of inversion, and we call $P$ and $P'$ inverse points.
:::

With $O$ as the origin and points read as position vectors (@def:coord-position-vector), the image is
$$ P' = \frac{k^2}{\lvert P \rvert^2} \, P . $$
The image $P'$ is never $O$, and its image is $P$ again, because $P$ is on the ray $OP'$. So the inversion done twice is the identity, and it is a bijection of the plane without $O$. We say "twice is once".

The points of $\Gamma$ stay where they are, and no other point stays, because $P' = P$ means $\lvert OP \rvert^2 = k^2$. A point inside $\Gamma$ goes to a point outside $\Gamma$, and a point outside goes inside: $\lvert OP \rvert < k$ exactly when $\lvert OP' \rvert > k$.

G2, Chapter 11 adds a point $\infty$ to the plane as the image of $O$. We add no point. The image of a line or a circle through $O$ means the image of it without $O$.

## The construction

Let $P \ne O$ be a point inside $\Gamma$. The line through $P$ perpendicular to $OP$ meets $\Gamma$ at a point $T$, because $\lvert OP \rvert < k$. The tangent at $T$ is perpendicular to $OT$ (@thm:cir-tangent-radius). The angle $POT$ is acute, so the tangent meets the ray $OP$ at a point $X$ (@fig:ivc-map (a)).

::: figure fig:ivc-map {fig=g24-ivc-map width=0.95}
(a) The construction of the inverse of a point $P$ inside $\Gamma$: the perpendicular at $P$, the point $T$, and the tangent at $T$. (b) The triangles $OAB$ and $OB'A'$ are similar. The equal angles have equal marks.
:::

The triangles $OPT$ and $OTX$ have the angle at $O$ in common, and they have right angles at $P$ and at $T$. By @thm:smr-aa they are similar, so $\lvert OP \rvert / \lvert OT \rvert = \lvert OT \rvert / \lvert OX \rvert$. This gives $\lvert OP \rvert \cdot \lvert OX \rvert = k^2$, so $X = P'$. For $Q$ outside $\Gamma$, run it backwards: draw a tangent $QT$, and the foot of the perpendicular from $T$ to $OQ$ is $Q'$.

## Distances and angles

::: lemma lem:ivc-similar (Similar triangles and the distance formula) {lean="none: G24 writes no Lean; Mathlib has the distance formula as EuclideanGeometry.dist_inversion_inversion in Mathlib/Geometry/Euclidean/Inversion/Basic.lean"}
Let $A'$ and $B'$ be the images of the points $A \ne O$ and $B \ne O$ under the inversion with the centre $O$ and the radius $k$.

(a) For all such $A$ and $B$, collinear with $O$ or not,
$$ \lvert A'B' \rvert = \frac{k^2 \, \lvert AB \rvert}{\lvert OA \rvert \, \lvert OB \rvert} . $$ {#eq:ivc-distance}

(b) If $O$, $A$, $B$ are not collinear, then the triangles $OAB$ and $OB'A'$ are similar, with $A$ to $B'$ and $B$ to $A'$. So $\angle OAB = \angle OB'A'$ and $\angle OBA = \angle OA'B'$. The points $O$, $A$, $B$ and $O$, $B'$, $A'$ run in opposite senses, and
$$ \measuredangle OAB \equiv -\measuredangle OB'A' . $$
:::

::: proof
Take $O$ as the origin, and put $a = \lvert A \rvert$ and $b = \lvert B \rvert$.

(a) We have $A' = (k^2/a^2) A$ and $B' = (k^2/b^2) B$. Expand the square of the length with the dot product:
$$ \lvert A' - B' \rvert^2 = k^4 \Big( \frac{1}{a^2} - \frac{2\, A \cdot B}{a^2 b^2} + \frac{1}{b^2} \Big) = \frac{k^4 \, \lvert A - B \rvert^2}{a^2 b^2} , $$
because $\lvert A - B \rvert^2 = b^2 - 2\,A \cdot B + a^2$. Take the square root.

(b) The angles $AOB$ and $B'OA'$ are equal, because $A'$ is on the ray $OA$ and $B'$ is on the ray $OB$. Also
$$ \frac{\lvert OB' \rvert}{\lvert OA \rvert} = \frac{k^2}{ab} = \frac{\lvert OA' \rvert}{\lvert OB \rvert} . $$
By @thm:smr-sas the triangle $OB'A'$ is similar to $OAB$, with $O$ to $O$, $B'$ to $A$ and $A'$ to $B$. This gives the two pairs of equal angles. For the senses, use the bracket $[U, V] = U_x V_y - U_y V_x$ of the proof of @lem:dan-orientation. The sense of $O$, $A$, $B$ is the sign of $[A, B]$ (@def:dan-orientation), and
$$ [B', A'] = \frac{k^4}{a^2 b^2} [B, A] = -\frac{k^4}{a^2 b^2} [A, B] , $$
so the two triples run in opposite senses. By @prop:dan-signed, $\measuredangle OAB \equiv \pm \angle OAB$ and $\measuredangle OB'A' \equiv \mp \angle OB'A'$, with the signs given by the two senses. The ordinary angles are equal, so the directed angles are opposite.
:::

The ratio of the similar triangles is the factor $k^2 / (\lvert OA \rvert \lvert OB \rvert)$ of @eq:ivc-distance. But (a) holds also when $O$, $A$, $B$ are on one line, where there is no triangle.

::: pitfall pit:ivc-centre (The centre of an image)
The inversion is not a similarity, and it changes the shape of a figure. In @lem:ivc-similar (b) the angle at $A$ is kept, but it moves to the vertex $B'$ of the other triangle. An angle $ABC$ with no vertex at $O$ is in general not kept. In particular, @sec:ivc-circles shows that the image of a circle is often a circle, but its centre is not the image of the centre. Never write "the centre goes to the centre".
:::

::: check chk:ivc-map
1. Let $k = 6$ and $\lvert OP \rvert = 4$. Find $\lvert OP' \rvert$. Is $P'$ inside or outside $\Gamma$?
2. Let $O$ be the origin and $k = 5$. Find the images of $(3, 4)$ and $(1, 2)$.
3. Let $\lvert OA \rvert = 2$, $\lvert OB \rvert = 8$, $\angle AOB = 90^\circ$ and $k = 4$. Find $\lvert A'B' \rvert$ from the positions of $A'$ and $B'$, and again from @eq:ivc-distance.
4. In the construction, why does the tangent at $T$ meet the ray $OP$ and not the opposite ray?
:::
