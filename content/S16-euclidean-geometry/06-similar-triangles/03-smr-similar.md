---
title: Similar triangles and the test AA
---

In S12, Chapter 6, an enlargement from a point made a figure of the same shape and a different size, and two such figures were called similar. Chapter 2 of this book defined congruent triangles by a matching of vertices, without moves of the plane. We do the same for similar triangles.

::: definition def:smr-similar (Similar triangles)
Two triangles $ABC$ and $DEF$ are similar, with the matching $A \to D$, $B \to E$, $C \to F$, if the matching angles are equal,
$$ \angle A = \angle D, \quad \angle B = \angle E, \quad \angle C = \angle F , $$
and the matching sides are in one ratio:
$$ \frac{DE}{AB} = \frac{EF}{BC} = \frac{FD}{CA} = k . $$
The number $k$ is the **similarity ratio** of $DEF$ to $ABC$. We write $\triangle ABC \sim \triangle DEF$, with the letters in the order of the matching.
:::

In @fig:smr-similar the similarity ratio of $DEF$ to $ABC$ is $\tfrac{2}{3}$, and the similarity ratio of $ABC$ to $DEF$ is $\tfrac{3}{2}$. A similarity ratio $k = 1$ means that the matching sides are equal, so similar triangles with $k = 1$ are congruent. The ratios can also be written as one chain, $AB : BC : CA = DE : EF : FD$: the sides of the two triangles are in the same proportion.

::: figure fig:smr-similar {fig=s16-smr-similar width=0.75}
The triangles $ABC$ and $DEF$ are similar with the matching $A \to D$, $B \to E$, $C \to F$. Equal marks show the matching angles, and each side of $DEF$ is $\tfrac{2}{3}$ of the matching side of $ABC$.
:::

As for congruent triangles, the order of the letters carries the matching. $\triangle ABC \sim \triangle DEF$ and $\triangle ABC \sim \triangle EDF$ say different things.

::: pitfall pit:smr-matching (The matching comes first)
Two triangles have the sides 4, 6, 8 and 9, 12, 6. Their ratios are not $9/4$, $12/6$ and $6/8$, in the order of the lists. Sort each list: 4, 6, 8 and 6, 9, 12. The ratios $6/4$, $9/6$ and $12/8$ are all $1.5$, so the shortest side goes with the shortest side, and so on. In a figure, match the vertices by the equal angles first, and only then write the ratios. The side opposite an angle matches the side opposite the equal angle.
:::

## The parallel cut

Section 1 has already given us a pair of similar triangles.

::: lemma lem:smr-parallel-similar (A parallel cut makes a similar triangle)
Let $ABC$ be a triangle, with $D$ on the side $AB$ and $E$ on the side $AC$. If $DE$ is parallel to $BC$, then $\triangle ADE \sim \triangle ABC$, with the similarity ratio $AD / AB$ of $ADE$ to $ABC$.
:::

::: proof
The angle at $A$ is common to both triangles. The angles $\angle ADE$ and $\angle ABC$ are corresponding angles at the parallels $DE$ and $BC$ cut by the line $AB$, so they are equal by @thm:pll-parallel-alternate and vertically opposite angles (@thm:prf-vertical-angles). In the same way $\angle AED = \angle ACB$. The sides are in one ratio: $AE / AC = AD / AB$ by @thm:smr-intercept, and $DE / BC = AD / AB$ by @cor:smr-intercept-third.
:::

## The test AA

To show that two triangles are similar from the definition, we must check three angles and three ratios. As for congruent triangles, fewer conditions are enough. The first test needs two angles and no sides at all.

::: theorem thm:smr-aa (The test AA)
If two angles of one triangle are equal to two angles of another triangle, $\angle A = \angle D$ and $\angle B = \angle E$, then $\triangle ABC \sim \triangle DEF$.
:::

::: proof
The third angles are equal too, $\angle C = \angle F$, by @cor:pll-angle-facts (c). So we only need the ratios of the sides.

If $DE = AB$, the triangles are congruent by ASA (@thm:cgr-asa), and they are similar with $k = 1$. Otherwise one of $DE$ and $AB$ is shorter, and we may name the triangles so that $DE < AB$. This is allowed because the definition holds with the ratio $k$ in one direction exactly when it holds with $1/k$ in the other.

By the ruler axiom there is a point $B'$ on the side $AB$ with $AB' = DE$ (@fig:smr-aa). As in the proof of @thm:smr-intercept-converse, the line through $B'$ parallel to $BC$ meets the side $AC$ at a point $C'$. The angles $\angle AB'C'$ and $\angle ABC$ are corresponding angles at these parallels, so $\angle AB'C' = \angle B = \angle E$. Now the triangles $AB'C'$ and $DEF$ have $AB' = DE$, the angle at $A$ equal to the angle at $D$, and the angle at $B'$ equal to the angle at $E$. By ASA, $\triangle AB'C' \cong \triangle DEF$, so $AC' = DF$ and $B'C' = EF$.

By @lem:smr-parallel-similar, $\triangle AB'C' \sim \triangle ABC$ with the ratio $k = AB'/AB$, that is,
$$ \frac{AB'}{AB} = \frac{B'C'}{BC} = \frac{AC'}{AC} . $$
Replace $AB'$, $B'C'$ and $AC'$ by the equal lengths $DE$, $EF$ and $DF$. This gives $DE / AB = EF / BC = DF / AC$, and with the equal angles, $\triangle ABC \sim \triangle DEF$.
:::

::: figure fig:smr-aa {fig=s16-smr-aa width=0.75}
The proof of AA. The point $B'$ on $AB$ has $AB' = DE$, and $B'C'$ is parallel to $BC$. The triangle $AB'C'$ is a copy of $DEF$ inside $ABC$.
:::

The idea of the proof is to place a copy of the smaller triangle inside the larger one, at the common vertex, with one side along the matching side. The parallel cut then does the work. Section 4 proves SAS and SSS with the same idea.

::: example ex:smr-aa-lengths
In the triangles $ABC$ and $DEF$, the angles at $A$ and $D$ are equal, and so are the angles at $B$ and $E$. The sides are $AB = 6$, $BC = 5$, $DE = 9$ and $DF = 10.5$, in centimetres. By @thm:smr-aa, $\triangle ABC \sim \triangle DEF$ with the ratio $k = DE / AB = 9/6 = 1.5$ of $DEF$ to $ABC$. So $EF = 1.5 \cdot 5 = 7.5$ cm and $AC = DF / 1.5 = 7$ cm. We never needed the sizes of the angles, only that they are equal.
:::

::: example ex:smr-altitude
Let $ABC$ be a triangle with a right angle at $C$, and let $CH$ be the height from $C$ to $AB$. The triangles $ACH$ and $ABC$ both have a right angle, at $H$ and at $C$, and they share the angle at $A$. By @thm:smr-aa, $\triangle ACH \sim \triangle ABC$ with the matching $A \to A$, $C \to B$, $H \to C$. So $AC / AB = AH / AC$, that is,
$$ AC^2 = AH \cdot AB . $$
In the same way $\triangle BCH \sim \triangle BAC$ and $BC^2 = BH \cdot AB$. If $AB = 10$ and $AH = 3.6$, then $AC^2 = 36$ and $AC = 6$. Chapter 7 adds the two equations and gets the theorem of Pythagoras.
:::

::: check chk:smr-similar
1. $\triangle PQR \sim \triangle XYZ$ with the ratio 3 of $XYZ$ to $PQR$. Which angle equals $\angle Q$? If $QR = 5$, what is $YZ$?
2. A triangle has the angles $40^\circ$ and $75^\circ$. Another has the angles $75^\circ$ and $65^\circ$. Are they similar? If so, match the vertices.
3. Are two equilateral triangles always similar? Are two isosceles triangles always similar?
4. In the proof of @thm:smr-aa, which test for congruent triangles do we use, and for which triangles?
:::
