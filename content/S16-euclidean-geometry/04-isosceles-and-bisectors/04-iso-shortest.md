---
title: The shortest way to a line
---

You stand in a field at a point $P$, and a straight road $\ell$ runs past. Which way is the shortest to the road? Everyone walks at right angles to the road. This section proves that this choice is right, and it uses the result to define the distance from a point to a line. Then it proves a test of congruence for right triangles that we need in the rest of the chapter.

By @thm:pll-perpendicular-exists, for a point $P$ and a line $\ell$ there is exactly one line through $P$ perpendicular to $\ell$.

::: definition def:iso-foot (Foot of the perpendicular)
Let $P$ be a point not on the line $\ell$. The perpendicular to $\ell$ through $P$ meets $\ell$ at a point $F$, the **foot of the perpendicular** from $P$ to $\ell$. If $P$ is on $\ell$, its foot is $P$ itself.
:::

In @fig:iso-shortest, $F$ is the foot of the perpendicular from $P$, and $Q$ is another point of $\ell$.

::: figure fig:iso-shortest {fig=s16-iso-shortest width=0.55}
$F$ is the foot of the perpendicular from $P$ to $\ell$. For each other point $Q$ of $\ell$, the triangle $PFQ$ has a right angle at $F$, so $PQ > PF$.
:::

::: theorem thm:iso-shortest (The perpendicular is the shortest segment)
Let $P$ be a point not on the line $\ell$, and let $F$ be the foot of the perpendicular from $P$ to $\ell$. Then $PQ > PF$ for every point $Q \ne F$ of $\ell$.
:::

::: proof
Let $Q \ne F$ be a point of $\ell$, as in @fig:iso-shortest. The points $P$, $F$ and $Q$ are not collinear, because the line $PF$ meets $\ell$ only at $F$ (@thm:prf-lines-meet-once). In $\triangle PFQ$ the angle at $F$ is a right angle, so $PQ$ is the hypotenuse, and by @cor:iso-longest-side, $PQ > PF$.
:::

So among all segments from $P$ to a point of $\ell$, the segment $PF$ is the shortest, and it is the only shortest one. This justifies a definition.

::: definition def:iso-distance-to-line (Distance from a point to a line)
The **distance to a line** $\ell$ from a point $P$ is the length $PF$, where $F$ is the foot of the perpendicular from $P$ to $\ell$. We also call it the distance from $P$ to $\ell$. It is 0 when $P$ is on $\ell$.
:::

::: example ex:iso-road (The road and the field)
A house $P$ is 120 m from a straight road, measured along the perpendicular $PF$. A path from $P$ to the point $Q$ of the road 50 m from $F$ is longer than 120 m, by @thm:iso-shortest. By Pythagoras' theorem (S12) it is $\sqrt{120^2 + 50^2} = 130$ m. Chapter 7 proves Pythagoras' theorem from our axioms; here we need only that it is longer.
:::

## Right triangles with equal hypotenuses

Two sides and an angle that is not between them do not always decide a triangle: SSA is not a test of congruence, as the remark at the end of this section shows. There is one important exception. When the angle is a right angle, the side opposite it is the hypotenuse, and the data decide the triangle.

::: theorem thm:iso-rhs (Right angle, hypotenuse, side)
Let $ABC$ and $DEF$ be triangles with right angles at $C$ and $F$. If $AB = DE$ and $AC = DF$, then $\triangle ABC \cong \triangle DEF$, with $A \leftrightarrow D$, $B \leftrightarrow E$, $C \leftrightarrow F$.
:::

The test is called RHS: right angle, hypotenuse and side. @fig:iso-rhs shows the construction in its proof.

::: figure fig:iso-rhs {fig=s16-iso-rhs width=0.85}
(a) The right triangle $ABC$. (b) The right triangle $DEF$, with $DE = AB$ and $DF = AC$. The point $G$ on the ray opposite to $FE$ has $FG = CB$, so $\triangle DFG$ is a copy of $\triangle ACB$, and $\triangle DEG$ is isosceles.
:::

::: proof
On the ray opposite to $FE$ choose the point $G$ with $FG = CB$ (Axiom 2), as in @fig:iso-rhs. The angles $\angle DFE$ and $\angle DFG$ form a linear pair, and $\angle DFE = 90^\circ$, so $\angle DFG = 90^\circ$.

| Statement | Reason |
| --- | --- |
| 1. $DF = AC$, $\angle DFG = \angle ACB$, $FG = CB$ | Given, both angles are right angles, and the choice of $G$ |
| 2. $\triangle DFG \cong \triangle ACB$ | 1, and SAS (@def:cgr-axiom-sas) |
| 3. $DG = AB = DE$ | 2, and the data $AB = DE$ |
| 4. $\angle G = \angle E$ | 3, and @thm:cgr-base-angles in $\triangle DEG$ |
| 5. $\triangle DFG \cong \triangle DFE$ | 4, the right angles at $F$, and $DG = DE$: AAS (@thm:pll-aas) |
| 6. $\triangle ABC \cong \triangle DEF$ | 2 and 5, with $A \leftrightarrow D$, $C \leftrightarrow F$, $B \leftrightarrow G \leftrightarrow E$ |
:::

Row 5 uses AAS from Chapter 3: two angles, $\angle G$ and the right angle, and the side $DG$ opposite the right angle. When Chapter 7 has proved Pythagoras' theorem, there is a second proof of RHS: the third sides are $\sqrt{AB^2 - AC^2}$ and $\sqrt{DE^2 - DF^2}$, so they are equal, and SSS gives the congruence.

::: example ex:iso-rhs-use (Equal distances from a point)
Two points $F$ and $G$ of the line $\ell$ are at the same distance from a point $P$ not on $\ell$: $PF = PG$. Let $H$ be the foot of the perpendicular from $P$. Then $\triangle PHF$ and $\triangle PHG$ have right angles at $H$, equal hypotenuses $PF = PG$, and the common side $PH$. By @thm:iso-rhs they are congruent, so $HF = HG$. The foot of the perpendicular is the midpoint of $FG$.
:::

::: remark rem:iso-ssa (Why SSA fails)
Take $\triangle ABC$ with an obtuse angle at $C$, and let $H$ be the foot of the perpendicular from $B$ to the line $AC$. The foot $H$ lies beyond $C$, so $C$ is between $A$ and $H$: otherwise $\triangle BCH$ would have a right angle and an obtuse angle. Choose $C'$ on the ray opposite to $HC$ with $HC' = HC$. By SAS, $\triangle BHC \cong \triangle BHC'$, so $BC' = BC$. Now $\triangle ABC$ and $\triangle ABC'$ have $AB$ in common, $BC = BC'$ and the same angle at $A$, but $AC < AC'$. They are not congruent. In RHS this cannot happen: if the angle at $C$ were a right angle, then $C = H$ and there would be no second point $C'$.
:::

::: check chk:iso-shortest
1. A point $P$ is 5 cm from a line $\ell$. Can a segment from $P$ to a point of $\ell$ be 4 cm long? Can two different segments from $P$ to $\ell$ be 5 cm long?
2. Two right triangles have hypotenuses of 13 cm, and each has a leg of 5 cm. Are they congruent? Name the test.
3. Two right triangles have legs of 5 cm and 12 cm and of 12 cm and 5 cm. Are they congruent? Name the test.
:::
