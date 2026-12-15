---
title: The basic constructions, with proofs
---

Each construction in this section was a drawing in S12. Here each one is a proposition: the steps, then the claim, then a proof. The proof has two parts. First, each point that the steps use must exist, and for this we use Axiom 8 or @prop:cir-line-distance. Second, the result must have the required property, and for this we use the theorems of Chapters 2 to 4.

To copy a segment $AB$ onto a ray with the end $E$, draw the circle with centre $E$ and radius $AB$. By the ruler axiom the ray has exactly one point $X$ with $EX = AB$, and this point is on the circle. So the circle meets the ray at exactly one point, and $EX = AB$.

## Copying an angle

::: proposition prop:cns-copy-angle (Copy an angle)
Let $\angle ABC$ be an angle and let $ED$ be a ray. Choose a radius $r > 0$. The circle with centre $B$ and radius $r$ meets the rays $BA$ and $BC$ at $P$ and $Q$. The circle with centre $E$ and radius $r$ meets the ray $ED$ at $X$. The circle with centre $X$ and radius $PQ$ meets the circle about $E$ at a point $Y$ on each side of the line $ED$, and
$$ \angle XEY = \angle ABC . $$
The steps are shown in @fig:cns-copy-angle.
:::

::: figure fig:cns-copy-angle {fig=s16-cns-copy-angle width=0.85}
(a) The arc about $B$ cuts the arms at $P$ and $Q$. (b) The same arc about $E$ cuts the ray $ED$ at $X$, and the arc about $X$ with the radius $PQ$ cuts it at $Y$. The triangles $BPQ$ and $EXY$ are congruent.
:::

::: proof
The points $P$, $Q$ and $X$ exist by the ruler axiom, as for a copied segment. Next we check the condition of Axiom 8 for the circle about $E$ with the radius $r$ and the circle about $X$ with the radius $PQ$. The distance of the centres is $EX = r$. The points $P$, $B$, $Q$ are not collinear, so by the triangle inequality in the triangle $BPQ$,
$$ PQ < BP + BQ = 2r . $$
So $PQ - r < r$, and also $r - PQ < r$ and $r < r + PQ$, because $PQ > 0$. This is the condition $|r - PQ| < r < r + PQ$, and Axiom 8 gives the point $Y$ on each side of $ED$.

The triangles $BPQ$ and $EXY$ have $BP = EX = r$, $BQ = EY = r$ and $PQ = XY$. By SSS (@thm:cgr-sss), $\triangle BPQ \cong \triangle EXY$, with $B \to E$, $P \to X$, $Q \to Y$. So $\angle XEY = \angle PBQ$. As $P$ is on the ray $BA$ and $Q$ on the ray $BC$, $\angle PBQ = \angle ABC$.
:::

## Bisecting a segment and an angle

::: proposition prop:cns-perp-bisector (The perpendicular bisector)
Let $AB$ be a segment. The circles with centres $A$ and $B$ and radius $AB$ meet at two points $P$ and $Q$, on different sides of the line $AB$. The line $PQ$ is the perpendicular bisector of $AB$. It meets $AB$ at the midpoint $M$ of $AB$ (@fig:cns-bisect (a)).
:::

::: figure fig:cns-bisect {fig=s16-cns-bisect width=0.85}
(a) The circles of radius $AB$ about $A$ and $B$ meet at $P$ and $Q$, and $PQ$ is the perpendicular bisector of $AB$. (b) An arc about $A$ gives $AB = AC$. The arcs of radius $BC$ about $B$ and $C$ meet at $D$ beyond $BC$, and the ray $AD$ bisects the angle.
:::

::: proof
With $d = AB$ and both radii equal to $d$, the condition $0 < d < 2d$ of Axiom 8 holds. So by @prop:cns-two-circles there are exactly two common points $P$ and $Q$, one on each side of $AB$. Each of them is as far from $A$ as from $B$: $PA = AB = PB$ and $QA = QB$. By @thm:iso-perp-bisector, both lie on the perpendicular bisector of $AB$. They are different points, so the line $PQ$ is this perpendicular bisector (@cor:iso-two-points). By definition it passes through the midpoint $M$ of $AB$.
:::

Any radius larger than $\frac12 AB$ works in the same way, because then $0 < AB < 2r$. Do not take a radius less than or equal to $\frac12 AB$: then the circles do not meet, or they touch only at $M$.

::: proposition prop:cns-angle-bisector (The bisector of an angle)
Let $\angle BAC$ be an angle with $AB = AC$. To get it, draw a circle about the vertex $A$, and let $B$ and $C$ be its points on the arms. The circles with centres $B$ and $C$ and radius $BC$ have a common point $D$ on the side of the line $BC$ that does not contain $A$. The ray $AD$ bisects $\angle BAC$.
:::

::: proof
The point $D$ exists by Axiom 8, with the radii equal to $BC$, as in @prop:cns-perp-bisector. Then $DB = DC = BC$ and $AB = AC$. The points $A$ and $D$ are on different sides of $BC$, so $A \ne D$, and by @cor:iso-two-points the line $AD$ is the perpendicular bisector of $BC$. So the line $AD$ meets the line $BC$ at the midpoint $M$ of $BC$, and only there (@thm:prf-lines-meet-once).

The segment $AD$ meets the line $BC$, by Axiom 3, because $A$ and $D$ are on different sides. This common point is on both lines, so it is $M$. So $M$ is between $A$ and $D$, and the ray $AD$ is the ray $AM$. By @cor:cgr-isosceles-half, $AM$ bisects $\angle BAC$ in the isosceles triangle $ABC$.
:::

This proof also settles @exr:cgr-bisect-construction of Chapter 2, which had to assume that two circles meet. Taking $D$ beyond $BC$ is a choice that makes the proof short. The point $D$ on the side of $A$ works too, if it differs from $A$ (@exr:cns-same-side).

## Perpendiculars and parallels

::: proposition prop:cns-perpendiculars (Perpendiculars)
Let $\ell$ be a line and $P$ a point.

(a) If $P$ is on $\ell$, choose a point $A \ne P$ of $\ell$. The circle with centre $P$ through $A$ meets $\ell$ again at a point $B$. The perpendicular bisector of $AB$ is the perpendicular to $\ell$ at $P$.

(b) If $P$ is not on $\ell$, choose a point $X$ of $\ell$ and a radius $r > PX$. The circle with centre $P$ and radius $r$ meets $\ell$ at two points $A$ and $B$. The perpendicular bisector of $AB$ is the perpendicular from $P$ to $\ell$ (@fig:cns-perp-parallel (a)).
:::

::: figure fig:cns-perp-parallel {fig=s16-cns-perp-parallel width=0.85}
(a) The circle about $P$ cuts $\ell$ at $A$ and $B$, and the perpendicular bisector $PQ$ of $AB$ is the perpendicular from $P$ to $\ell$. (b) The line $m$ is perpendicular to $\ell$, and $n$ is perpendicular to $m$ at $P$. Then $n$ is parallel to $\ell$.
:::

::: proof
(a) By the ruler axiom, the ray opposite to the ray $PA$ has a point $B$ with $PB = PA$. So $P$ is the midpoint of $AB$. The perpendicular bisector of $AB$ passes through $P$ and is perpendicular to $AB$, that is, to $\ell$. By @thm:prf-perpendicular-unique it is the perpendicular to $\ell$ at $P$.

(b) The point $X$ of $\ell$ is inside the circle, because $PX < r$. So by @prop:cir-line-distance the line $\ell$ meets the circle at two points $A$ and $B$ (@fig:cns-perp-parallel (a)). Then $PA = PB = r$, so $P$ lies on the perpendicular bisector of $AB$ (@thm:iso-perp-bisector). This line passes through $P$ and is perpendicular to $\ell$. By @thm:pll-perpendicular-exists it is the perpendicular from $P$ to $\ell$.
:::

In (b) we construct the perpendicular bisector of $AB$ with @prop:cns-perp-bisector. One of its two points $P$ and $Q$ may happen to be the given point $P$; the line is the same.

::: proposition prop:cns-parallel (A parallel through a point)
Let $\ell$ be a line and $P$ a point not on $\ell$. Construct the perpendicular $m$ from $P$ to $\ell$ by @prop:cns-perpendiculars (b), and then the perpendicular $n$ to $m$ at $P$ by @prop:cns-perpendiculars (a). Then $n$ is the parallel to $\ell$ through $P$.
:::

::: proof
The line $m$ is a transversal of $\ell$ and $n$, and it makes right angles with both (@fig:cns-perp-parallel (b)). So the alternate angles at $m$ are both $90^\circ$, and they are equal. By @thm:pll-alternate-parallel, $n$ is parallel to $\ell$. By the parallel axiom it is the only parallel to $\ell$ through $P$.
:::

S12 drew the parallel in another way: copy the angle that a line through $P$ makes with $\ell$, so that the two lines make equal corresponding angles. Its proof is the same test for parallel lines (@cor:pll-corresponding-parallel), with @prop:cns-copy-angle in place of the perpendiculars.

::: check chk:cns-basic
1. In @prop:cns-copy-angle, which theorem shows that the copied angle has the same size?
2. To bisect a segment of 6 cm, can you use circles of radius 3 cm? Of radius 4 cm?
3. Why is the line $n$ of @prop:cns-parallel parallel to $\ell$, and why is there no other parallel through $P$?
:::
