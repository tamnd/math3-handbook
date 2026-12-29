---
title: Four points on a circle
---

The opening problem used two facts of S16 about four points on a circle. Two points on the same side of a chord see it at equal angles (@cor:cir-same-arc), and in a convex cyclic quadrilateral the opposite angles add up to $180^\circ$ (@thm:cir-cyclic). The picture decides which fact applies. In this section both facts become one equation of directed angles, together with their converses. Points are *concyclic* when one circle passes through all of them.

S16 proves the converse of @cor:cir-same-arc as an exercise. We state it as a lemma, because the next proof uses it twice.

::: lemma lem:dan-arc-converse (Equal angles on one side) {lean="none: G24 writes no Lean; the lemma is a school proof from the axioms of S16"}
Let $A \ne B$, and let $X$ and $Y$ be points on the same side of the line $AB$ with $\angle AXB = \angle AYB$. Then $Y$ lies on the circle $\Gamma$ through $A$, $B$ and $X$.
:::

::: proof
This is @exr:cir-arc-locus of S16 with $C = X$, and S16 gives its full solution. The ray from the midpoint of $AB$ through $Y$ meets $\Gamma$ at a point that sees $AB$ at the angle $\angle AXB$, and an exterior angle shows that this point is $Y$.
:::

## One theorem for both pictures

::: theorem thm:dan-concyclic (Four points on a circle) {lean="none: G24 writes no Lean; Mathlib has this as EuclideanGeometry.concyclic_of_two_zsmul_oangle_eq_of_not_collinear and EuclideanGeometry.Cospherical.two_zsmul_oangle_eq"}
Let $A \ne B$, and let $X$ and $Y$ be points that are not on the line $AB$. Then $A$, $B$, $X$ and $Y$ are concyclic exactly when
$$ \measuredangle AXB \equiv \measuredangle AYB . $$
:::

@fig:dan-two-cases shows the two pictures that the theorem joins. In the proof the two cases of S16 appear. The proof of @prop:dan-centre uses them once more. After that, this chapter does not need them.

::: figure fig:dan-two-cases {fig=g24-dan-two-cases width=0.85}
The two pictures of the theorem. In (a) $X$ and $Y$ are on the same side of $AB$, and $\angle AXB = \angle AYB$. In (b) they are on opposite sides, and $\angle AXB + \angle AYB = 180^\circ$. In both pictures $\measuredangle AXB \equiv \measuredangle AYB$.
:::

We first translate the equation into ordinary angles. Then we treat the same side and opposite sides.

::: proof
If $X = Y$ there is nothing to prove, since three points that are not collinear lie on a circle (@prop:cir-three-points). Let $X \ne Y$. By @lem:dan-orientation, $X$ and $Y$ are on the same side of $AB$ exactly when $A, X, B$ and $A, Y, B$ run in the same sense. So @prop:dan-signed gives $\measuredangle AXB \equiv s\angle AXB$ and $\measuredangle AYB \equiv \pm s\angle AYB$, with the sign $+$ on the same side and $-$ on opposite sides. Both angles lie between $0^\circ$ and $180^\circ$. So the equation of the theorem says $\angle AXB = \angle AYB$ when $X$ and $Y$ are on the same side, and $\angle AXB + \angle AYB = 180^\circ$ when they are on opposite sides.

*The same side.* If the points are concyclic, the angles are equal by @cor:cir-same-arc. If the angles are equal, the points are concyclic by @lem:dan-arc-converse.

*Opposite sides, the points concyclic.* Let $O$ be the centre. If $AB$ is a diameter, both angles are $90^\circ$ by @cor:cir-semicircle (a). Otherwise $O$ is not on $AB$, and one of $X$ and $Y$ is on the side of $O$. Then @thm:cir-inscribed (a) and (b) give the angles $\tfrac12 \angle AOB$ and $180^\circ - \tfrac12 \angle AOB$, with the sum $180^\circ$.

*Opposite sides, the sum $180^\circ$.* Let $\Gamma$ be the circle through $A$, $B$ and $X$, and let $M$ be the midpoint of $AB$. The point $M$ is inside $\Gamma$ (@lem:cir-inside), so the distance from the centre to the line $XM$ is less than the radius. So the line meets $\Gamma$ again at a point $Z$ (@prop:cir-line-distance (c)), and $M$ is between $X$ and $Z$ by @lem:cir-inside. The segment $XZ$ meets $AB$, so $Z$ is on the side of $Y$ by Axiom 3 (a) of @def:prf-axiom-plane. The previous case gives $\angle AXB + \angle AZB = 180^\circ$, so $\angle AZB = \angle AYB$. By @lem:dan-arc-converse, $Y$ lies on the circle through $A$, $B$ and $Z$, which is $\Gamma$ by @prop:cir-three-points.
:::

A line meets a circle at most twice (@cor:cir-line-twice), so no three of four different points of a circle are collinear. So the theorem applies to any choice of $A$ and $B$ among them. When $X$ lies on the line $AB$, use @cor:dan-collinear instead.

## The tangent and the centre

Let a point $C'$ of the circle through $A$, $B$ and $C$ move toward $A$. By @thm:dan-concyclic, $\measuredangle AC'B \equiv \measuredangle ACB$ for each position. The line $C'B$ comes close to $AB$, and the chord $C'A$ comes close to the tangent $t$ at $A$ (@fig:dan-tangent-limit). In the limit we expect $\measuredangle(t, AB) \equiv \measuredangle ACB$.

::: figure fig:dan-tangent-limit {fig=g24-dan-tangent-limit width=0.85}
The tangent as a limit. The chords $AC'$ come close to the tangent $t$ at $A$ as $C'$ moves toward $A$. The directed angle from $t$ to $AB$ equals $\measuredangle ACB$.
:::

::: proposition prop:dan-tangent (The tangent) {lean="none: G24 writes no Lean; the proposition is the school theorem on the tangent and the chord with signs"}
Let $A$, $B$ and $C$ be three different points of a circle, and let $t$ be a line through $A$. Then $t$ is the tangent at $A$ exactly when $\measuredangle(t, AB) \equiv \measuredangle ACB$.
:::

::: proof
Let $t$ be the tangent. It meets the circle only at $A$, so $t \ne AB$, and $t$ has points on both sides of $AB$. Let $T$ be a point of $t$ on the side away from $C$. By @thm:cir-tangent-chord, $\angle TAB = \angle ACB$. The triple $T, A, B$ runs in the sense of $A, B, T$, which is opposite to the sense of $A, B, C$ by @lem:dan-orientation (b), and so equal to the sense of $A, C, B$. By @prop:dan-signed, $\measuredangle(t, AB) = \measuredangle TAB \equiv \measuredangle ACB$.

Conversely, let $\measuredangle(t, AB) \equiv \measuredangle ACB$. The tangent $t_0$ at $A$ exists by @thm:cir-tangent-radius (a), and the first part gives $\measuredangle(t_0, AB) \equiv \measuredangle ACB$. So $\measuredangle(t_0, t) \equiv 0$ by laws (i) and (ii), and $t_0 = t$ by law (iii), because both lines pass through $A$.
:::

::: proposition prop:dan-centre (The angle at the centre) {lean="none: G24 writes no Lean; the proposition is the inscribed angle theorem with signs"}
Let $A$, $B$ and $C$ be three different points of a circle with centre $O$. Then $\measuredangle AOB \equiv 2\measuredangle ACB$.
:::

::: proof
The right side has a meaning: if $x \equiv y$, then $2x \equiv 2y$. If $AB$ is a diameter, the lines $OA$ and $OB$ are equal, so $\measuredangle AOB \equiv 0$, and $2\measuredangle ACB \equiv 2 \cdot 90^\circ \equiv 0$ by @cor:cir-semicircle (a). Otherwise let $\measuredangle AOB \equiv s\angle AOB$ as in @prop:dan-signed. If $C$ is on the side of $O$, the triples $A, C, B$ and $A, O, B$ run in the same sense, and @thm:cir-inscribed (a) gives $2\measuredangle ACB \equiv 2s \cdot \tfrac12\angle AOB = s\angle AOB$. If $C$ is on the other side, the senses differ, and @thm:cir-inscribed (b) gives $2\measuredangle ACB \equiv -2s(180^\circ - \tfrac12\angle AOB) \equiv s\angle AOB$.
:::

::: pitfall pit:dan-halving (Never divide by 2)
From $\measuredangle AOB \equiv 2\measuredangle ACB$ it is tempting to write $\measuredangle ACB \equiv \tfrac12 \measuredangle AOB$. This is wrong. The congruence $2x \equiv 2y$ says that $2x - 2y$ is a multiple of $180^\circ$, so $x - y$ is a multiple of $90^\circ$: either $x \equiv y$ or $x \equiv y + 90^\circ$. For a diameter $AB$, $\measuredangle AOB \equiv 0$, and half of it would give $\measuredangle ACB \equiv 0$, but the true value is $90^\circ$. Keep the factor 2 on both sides, or find the right half with @prop:dan-signed.
:::

## The reflection of the orthocentre

::: example ex:dan-reflected-orthocentre (The reflection of the orthocentre)
Let $ABC$ be a triangle with no right angle, with orthocentre $H$. Prove that the reflection $H'$ of $H$ in the line $BC$ lies on the circle through $A$, $B$ and $C$.
:::

For an acute triangle the figure shows $H'$ on the arc $BC$ away from $A$. The school proof finds $\angle BH'C = \angle BHC = 180^\circ - \angle A$ and then needs opposite sides. For an obtuse angle at $B$ the point $H'$ lands on the other arc, and the proof must change. In directed angles the reflection changes the sign (@prop:dan-reflection), and @ex:dan-orthocentre gives the angle at $H$, so one line of computation is enough.

::: proof
By @ex:dan-orthocentre, $H \ne B$ and $H \ne C$. Also $H$ is not on $BC$. Otherwise $H$ is the foot of the altitude from $A$ and also lies on the altitude from $B$, which meets $BC$ only at $B$. Let $\sigma$ be the reflection in $BC$. It fixes $B$ and $C$, so it maps the lines $HB$ and $HC$ to $H'B$ and $H'C$, and $H'$ is not on $BC$. By @prop:dan-reflection (b), @ex:dan-orthocentre and law (i),
$$ \measuredangle BH'C \equiv -\measuredangle BHC \equiv -\measuredangle CAB \equiv \measuredangle BAC . $$
By @thm:dan-concyclic, with the chord $BC$ and the points $H'$ and $A$ off it, the points $B$, $C$, $H'$ and $A$ are concyclic.
:::

::: check chk:dan-circle
1. The points $A$, $X$, $B$ run clockwise and $\angle AXB = 70^\circ$. The point $Y$ is on the circle $ABX$, on the other side of $AB$. Find $\measuredangle AYB$ and $\angle AYB$.
2. What does $2\measuredangle(\ell, m) \equiv 0$ say about the lines $\ell$ and $m$?
3. The tangent at $A$ to the circle through $A$, $B$ and $C$ is parallel to $BC$. What can you say about the triangle $ABC$?
:::
