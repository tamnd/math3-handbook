---
title: The Cartesian model
---

So far the axioms have had small models and no large one. This section checks that $\mathbb{R}^2$ is a Hilbert plane, which proves the axioms consistent if the real numbers are. Then it changes one relation to show that SAS does not follow from the other axioms.

::: theorem thm:hax-cartesian-model (The Cartesian plane) {lean="none: the proof needs a check of each axiom of a Hilbert plane in coordinates, and it is long"}
Let the points be the elements of $\mathbb{R}^2$, and the lines the sets $\{ (x, y) : ax + by = c \}$ with $(a, b) \ne (0, 0)$. Let $B$ be between $A$ and $C$ when $B = A + t(C - A)$ for some $t$ with $0 < t < 1$. Let segments be congruent when they have the same length $\lVert B - A \rVert$, and angles when they have the same measure, where $\angle BAC$ has the measure $\arccos \frac{(B - A) \cdot (C - A)}{\lVert B - A \rVert \, \lVert C - A \rVert}$ in degrees. This is a Hilbert plane, with a degree measure, in which Playfair's axiom and the axiom of Archimedes hold.
:::

::: proof
Incidence. Two distinct points lie on exactly one line: the coefficients $(a, b, c)$ solve two linear equations, and the solutions form a line through the origin of $\mathbb{R}^3$, which gives one set. A line holds infinitely many points, and $(0, 0)$, $(1, 0)$, $(0, 1)$ are not collinear.

Order. A line is the image of $s \mapsto P + s\mathbf{v}$ for a point $P$ on it and a vector $\mathbf{v} \ne \mathbf{0}$. A point is between two others exactly when its value of $s$ is between their values. So B1, B2 and B3 are facts about the order of $\mathbb{R}$. For Pasch's axiom, let $\ell$ be the line $f(x, y) = 0$ with $f(x, y) = ax + by - c$. Then
$$f(A + t(C - A)) = (1 - t) f(A) + t f(C),$$
so for $A$ and $C$ off $\ell$, the segment $AC$ meets $\ell$ exactly when $f(A)$ and $f(C)$ have opposite signs. If $\ell$ meets $AB$, then $f(A)$ and $f(B)$ have opposite signs, and $f(C) \ne 0$ has the sign of one of them and the opposite sign of the other. So $\ell$ meets $AC$ or $BC$.

Congruence. For C1, let the ray have vertex $C$ and direction the unit vector $\mathbf{u}$. Its points are $C + s\mathbf{u}$ with $s \ge 0$, at the distance $s$ from $C$, so $s = \lVert B - A \rVert$ gives the only point. C2 and C5 hold because congruence means equality of numbers. For C3, if $B = A + t(C - A)$, then $\lVert B - A \rVert = t \lVert C - A \rVert$ and $\lVert C - B \rVert = (1 - t)\lVert C - A \rVert$, so lengths add along a segment. For C4, turn the direction of the ray by the angle $+\theta$ and by $-\theta$; for $0 < \theta < 180$ exactly one of the two new rays is on the given side. For C6, the dot product gives the law of cosines
$$\lVert C - B \rVert^2 = \lVert B - A \rVert^2 + \lVert C - A \rVert^2 - 2 \lVert B - A \rVert \, \lVert C - A \rVert \cos \angle BAC.$$
So two sides and the angle between them fix the third side. The three sides then fix the cosines of the other two angles, by the same law.

The measure in the statement has the four properties of a degree measure. The parallels to $ax + by = c$ are the lines $ax + by = c'$ with $c' \ne c$, and exactly one of them passes through a given point off the line, so Playfair's axiom holds. The axiom of Archimedes holds because the real numbers have the same property.
:::

The proof has a second use. It shows how each axiom depends on the real numbers. In C1 we need the length $\lVert B - A \rVert$ as a coordinate on the ray, and this needs square roots.

::: example ex:hax-rational-not-hilbert (The rational plane is not a Hilbert plane)
In the rational plane of @ex:hax-rational-plane, with betweenness as in $\mathbb{R}^2$, the axioms of incidence and order hold, with the same proofs. C1 fails. On the ray from $(0, 0)$ through $(1, 1)$, the point at the distance $1$ from $(0, 0)$ is $(1/\sqrt{2}, 1/\sqrt{2})$, which is not rational.
:::

Hilbert's axioms of incidence, order and congruence do not make circles meet either. There are Hilbert planes with Playfair's axiom in which a line through a point inside a circle misses the circle, and two circles that should meet do not [@greenberg2010]. Hilbert's fifth group of axioms closes these gaps. Archimedes' axiom is one of them, and the other is an axiom of completeness. It says that we cannot add new points and lines to the plane so that the larger system still satisfies the other axioms. With all five groups there is only one model.

::: theorem thm:hax-categorical (One model) {lean="none: the statement uses the axiom of completeness, which this library has not defined yet"}
Each Hilbert plane that satisfies Playfair's axiom, the axiom of Archimedes and the axiom of completeness is isomorphic to the Cartesian plane of @thm:hax-cartesian-model.
:::

We do not prove this. The proof defines a product of segments and uses it to build a field from the segments of one line [@hartshorne2000, Chapter 4]. The axiom of Archimedes makes this field a subfield of $\mathbb{R}$, and the axiom of completeness makes it all of $\mathbb{R}$.

## The taxicab plane

Keep the points, the lines, the betweenness and the congruence of angles of $\mathbb{R}^2$, and change the congruence of segments: let $AB \cong CD$ when $d_T(A, B) = d_T(C, D)$, for the [taxicab distance]{.idx}
$$d_T(P, Q) = \lvert p_1 - q_1 \rvert + \lvert p_2 - q_2 \rvert.$$
This is the distance that a taxi drives in a city of square blocks [@krause1975].

::: proposition prop:hax-taxicab-sas (SAS is independent) {lean="none: the statement uses the taxicab plane, which this library has not defined yet"}
The taxicab plane satisfies the axioms of incidence and order and the axioms C1 to C5, and it does not satisfy SAS.
:::

::: proof
Only the congruence of segments has changed, so only C1, C2 and C3 need a check. On the ray $C + s\mathbf{u}$, $s \ge 0$, the distance $d_T(C, C + s\mathbf{u}) = s (\lvert u_1 \rvert + \lvert u_2 \rvert)$ grows from $0$ in proportion to $s$, so C1 holds. C2 holds because congruence is again equality of numbers. For C3, on a segment the distance $d_T$ is also proportional to the parameter $t$, so the lengths add.

For SAS, take the triangles of @fig:hax-taxicab. In the first, $A = (0, 0)$, $B = (-1, 1)$ and $C = (1, 1)$. In the second, $A' = (0, 0)$, $B' = (0, 2)$ and $C' = (2, 0)$. Both have a right angle at $A$ and at $A'$, and $d_T(A, B) = d_T(A, C) = d_T(A', B') = d_T(A', C') = 2$. But $d_T(B, C) = 2$ and $d_T(B', C') = 4$.
:::

::: figure fig:hax-taxicab {fig=g2-hax-taxicab width=1}
SAS fails for the taxicab distance. (a) The legs of the right triangle at $A$ have the taxicab length 2, and so does the third side. (b) The legs of the right triangle at $A'$ have the length 2 as well, but the third side has the length 4.
:::

So SAS is independent of the other axioms of a Hilbert plane: it fails in the taxicab plane and holds in $\mathbb{R}^2$. This is why Hilbert made it an axiom.

::: check chk:hax-cartesian
1. Compute $d_T((1, 2), (-2, 4))$ and the Euclidean distance of the same two points.
2. Does the line $2x - y = 1$ meet the segment from $(0, 0)$ to $(2, 1)$? Use the sign test of the proof of Pasch's axiom.
3. In the taxicab plane, find the point on the ray from $(0, 0)$ through $(1, 2)$ at the taxicab distance $6$ from $(0, 0)$.
:::
