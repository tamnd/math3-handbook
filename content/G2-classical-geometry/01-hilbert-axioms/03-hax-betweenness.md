---
title: Order
---

The second group of axioms is about one more undefined term: a point $B$ is between the points $A$ and $C$. From now on we work in an incidence geometry with such a relation.

::: definition def:hax-betweenness (Axioms of order)
The **axioms of order** are these four statements.

- B1: if $B$ is between $A$ and $C$, then $A$, $B$, $C$ are three distinct collinear points, and $B$ is also between $C$ and $A$.
- B2: for each two distinct points $A$ and $B$ there is a point $C$ such that $B$ is between $A$ and $C$.
- B3: of three distinct points of one line, exactly one is between the other two.
- B4: the axiom of Pasch, @def:hax-pasch below.
:::

::: lean def:hax-betweenness
:::

B2 says that a line goes on past each of its points, which is Euclid's second postulate. B3 rules out a line that closes up like a circle, on which each of three points is between the other two in some sense.

::: definition def:hax-segment (Segments and rays)
Let $A \ne B$. The [segment]{.idx} $AB$ is the set that holds $A$, $B$ and all points between $A$ and $B$. The [ray]{.idx} from $A$ through $B$ is the set of the points $P$ of the line $AB$ such that $A$ is not between $P$ and $B$. The point $A$ is its vertex.
:::

::: lean def:hax-segment
:::

So the ray from $A$ through $B$ holds $A$, the points of the segment $AB$, and the points $P$ such that $B$ is between $A$ and $P$. Let $A$, $B$, $C$ be three points that are not collinear. The triangle $ABC$ is the union of the segments $AB$, $BC$ and $CA$, its sides; $A$, $B$ and $C$ are its corners.

::: definition def:hax-pasch (Pasch's axiom)
**Pasch's axiom** is the statement B4: let $ABC$ be a triangle and $\ell$ a line that passes through none of $A$, $B$, $C$. If $\ell$ meets the segment $AB$, then $\ell$ also meets the segment $AC$ or the segment $BC$.
:::

::: lean def:hax-pasch
:::

@fig:hax-pasch shows the axiom. A line that enters a triangle through one side must leave it through another. Moritz Pasch stated this axiom in 1882 [@pasch1882]. Euclid uses it many times without a word.

::: figure fig:hax-pasch {fig=g2-hax-pasch width=0.55}
Pasch's axiom. The line $\ell$ meets the side $AB$ at $D$ and passes through no corner, so it meets one of the other two sides; here it meets $AC$ at $E$.
:::

::: lemma lem:hax-pasch-two-sides (A line meets zero or two sides) {lean="none: the proof is long and is left to a later pass"}
Let $ABC$ be a triangle and $\ell$ a line that passes through none of its corners. Then $\ell$ meets either none of the three sides or exactly two of them.
:::

::: proof
By Pasch's axiom, if $\ell$ meets one side, it meets a second one. Suppose that $\ell$ meets all three: at $D$ on $AB$, at $E$ on $BC$ and at $F$ on $CA$. These points are distinct. For example, $D = E$ would be a common point of the lines $AB$ and $BC$, which meet only at $B$, and $\ell$ misses $B$. By B3 one of $D$, $E$, $F$ is between the other two. Rename the corners so that $E$ is between $D$ and $F$; the other cases are the same.

The points $A$, $D$, $F$ are not collinear, since the lines $AB$ and $AC$ meet only at $A$. The line $BC$ passes through none of $A$, $D$, $F$, and it meets the segment $DF$ at $E$. By Pasch's axiom for the triangle $ADF$, the line $BC$ meets the segment $AD$ or the segment $AF$. The line $BC$ meets the line $AB$ only at $B$, so in the first case $B$ is between $A$ and $D$. But $D$ is between $A$ and $B$, and B3 allows only one of these. In the same way the second case puts $C$ between $A$ and $F$, while $F$ is between $A$ and $C$. Both cases are impossible.
:::

## The two sides of a line

Let $\ell$ be a line. Two points $A$ and $B$ not on $\ell$ are on the same side of $\ell$ when $A = B$ or the segment $AB$ does not meet $\ell$.

::: theorem thm:hax-plane-separation (Plane separation) {lean="none: the proof is long and is left to a later pass"}
Let $\ell$ be a line. "On the same side of $\ell$" is an equivalence relation on the points not on $\ell$, and it has exactly two classes.
:::

::: definition def:hax-side (The sides of a line)
The two classes of @thm:hax-plane-separation are the **sides of the line** $\ell$. Two points not on $\ell$ are on opposite sides when they are in different classes, that is, when the segment between them meets $\ell$.
:::

::: proof
Write $A \sim B$ when $A$ and $B$ are on the same side. The relation is reflexive and symmetric by its definition.

Transitivity. Let $A \sim B$ and $B \sim C$, with $A$, $B$, $C$ distinct; the other cases are trivial. If $A$, $B$, $C$ are not collinear and $\ell$ met the segment $AC$, then Pasch's axiom would make $\ell$ meet $AB$ or $BC$. So $A \sim C$. Now let $A$, $B$, $C$ lie on a line $m$. The line $m$ is not $\ell$, so it meets $\ell$ in at most one point, and by I2 there is a point $D$ of $\ell$ that is not on $m$. By B2 there is a point $E$ with $A$ between $D$ and $E$. The line $AE$ meets $\ell$ only at $D$, so $E$ is not on $\ell$. By B3, $D$ is not in the segment $AE$, so $A \sim E$. The point $E$ is not on $m$, since the line $AE$ is not $m$ and meets $m$ only at $A$. Now $A$, $B$, $E$ are not collinear, so the first case gives $E \sim B$ from $E \sim A$ and $A \sim B$. Then $B$, $C$, $E$ are not collinear, and the first case gives $E \sim C$. Last, $A \sim E$ and $E \sim C$ give $A \sim C$, again by the first case.

At least two classes. By I3 some point $A$ is not on $\ell$. Let $D$ be a point of $\ell$; by B2 there is a point $E$ such that $D$ is between $A$ and $E$. The point $E$ is not on $\ell$, since the line $AE$ meets $\ell$ only at $D$. The segment $AE$ meets $\ell$ at $D$, so $A$ and $E$ are in different classes.

At most two classes. Let $A \not\sim B$ and $B \not\sim C$; we show $A \sim C$. If $A$, $B$, $C$ are not collinear, $\ell$ meets the sides $AB$ and $BC$ of the triangle $ABC$, so by @lem:hax-pasch-two-sides it does not meet $AC$. The case of three collinear points is @exr:hax-separation-collinear. So a point not on $\ell$ is in the class of $A$ or in the class of $E$, which are the only classes.
:::

::: lean def:hax-side
:::

## Angles and the crossbar theorem

An [angle]{.idx} is the union of two rays with a common vertex that do not lie on one line. For three points $A$, $B$, $C$ that are not collinear, $\angle BAC$ is the union of the ray from $A$ through $B$ and the ray from $A$ through $C$. A point $D$ is in the interior of $\angle BAC$ when two conditions hold, as in @fig:hax-crossbar. The point $D$ is on the same side of the line $AB$ as $C$, and on the same side of the line $AC$ as $B$.

::: theorem thm:hax-crossbar (Crossbar theorem) {lean="none: the proof needs plane separation, which this library has not stated yet"}
If $D$ is in the interior of $\angle BAC$, then the ray from $A$ through $D$ meets the segment $BC$ at a point between $B$ and $C$.
:::

::: figure fig:hax-crossbar {fig=g2-hax-crossbar width=0.55}
The crossbar theorem. The point $D$ lies in the shaded interior of $\angle BAC$, and the ray from $A$ through $D$ meets the segment $BC$, the crossbar, at $F$.
:::

The name **crossbar theorem** comes from the picture, in which the segment $BC$ is a bar across the angle. The picture makes the theorem look like a fact that needs no proof. Its proof uses Pasch's axiom for a triangle with one corner on the far side of $A$, and it is @exr:hax-crossbar-proof. We use the crossbar theorem in @sec:hax-neutral to make a ray meet a line.

::: check chk:hax-betweenness
1. In $\mathbb{R}^2$, $B$ is between $A$ and $C$ when $B = A + t(C - A)$ with $0 < t < 1$. Which of $(1, 1)$, $(3, 3)$, $(-1, -1)$ lie on the ray from $(0, 0)$ through $(2, 2)$?
2. Find a triangle and a line that meets all three of its sides. Why does this not contradict @lem:hax-pasch-two-sides?
3. Points $A$ and $B$ are on opposite sides of $\ell$, and so are $B$ and $C$. What can you say about $A$ and $C$?
:::
