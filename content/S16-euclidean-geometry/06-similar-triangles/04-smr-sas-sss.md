---
title: The tests SAS and SSS
---

For congruent triangles we had the tests SAS, ASA, SSS and AAS. For similar triangles, ASA and AAS turn into AA, because the sides need only a ratio and AA gives every ratio. The other two tests have versions with ratios in place of equal sides.

::: theorem thm:smr-sas (The test SAS for similar triangles)
If $\angle A = \angle D$ and
$$ \frac{DE}{AB} = \frac{DF}{AC} , $$
then $\triangle ABC \sim \triangle DEF$.
:::

::: proof
Let $k = DE / AB = DF / AC$. If $k = 1$, the triangles are congruent by SAS (@def:cgr-axiom-sas). Otherwise, as in the proof of @thm:smr-aa, we may name the triangles so that $k < 1$. Let $B'$ be the point of the side $AB$ with $AB' = DE$, and $C'$ the point of the side $AC$ with $AC' = DF$; both exist by the ruler axiom, because $DE < AB$ and $DF < AC$. Then
$$ \frac{AB'}{AB} = \frac{DE}{AB} = k = \frac{DF}{AC} = \frac{AC'}{AC} , $$
so $B'C'$ is parallel to $BC$ by the converse of the intercept theorem (@thm:smr-intercept-converse). By @lem:smr-parallel-similar, $\triangle AB'C' \sim \triangle ABC$.

The triangles $AB'C'$ and $DEF$ have $AB' = DE$, $AC' = DF$ and the equal angles at $A$ and $D$ between these sides, so $\triangle AB'C' \cong \triangle DEF$ by SAS. The triangle $DEF$ has the same angles and sides as $AB'C'$, and $AB'C'$ is similar to $ABC$, so $\triangle ABC \sim \triangle DEF$.
:::

The last step uses a small fact: if one triangle is congruent to a second, and the second is similar to a third, then the first is similar to the third. Congruent triangles have equal angles and equal sides, so the angles and ratios of the definition carry over at once. @exr:smr-equivalence asks for the full list of such facts.

::: theorem thm:smr-sss (The test SSS for similar triangles)
If
$$ \frac{DE}{AB} = \frac{EF}{BC} = \frac{FD}{CA} , $$
then $\triangle ABC \sim \triangle DEF$.
:::

::: proof
Let $k$ be the common ratio. If $k = 1$, the triangles are congruent by SSS (@thm:cgr-sss). Otherwise we may name them so that $k < 1$, and we place the points $B'$ on $AB$ and $C'$ on $AC$ with $AB' = DE$ and $AC' = DF$, as in the proof of @thm:smr-sas. Again $AB'/AB = k = AC'/AC$, so $B'C'$ is parallel to $BC$, and $\triangle AB'C' \sim \triangle ABC$ with the ratio $k$. In particular $B'C' = k \cdot BC = EF$. Now the triangles $AB'C'$ and $DEF$ have three pairs of equal sides, so they are congruent by SSS, and as before $\triangle ABC \sim \triangle DEF$.
:::

In both proofs the copy $AB'C'$ is first shown to be similar to $ABC$ by the parallel cut, and then shown to be congruent to $DEF$ by a test of Chapter 2. That is the whole method of this chapter.

::: example ex:smr-sss-test
Are the triangles with the sides 4, 6, 8 and 6, 9, 12 similar? With the sides in increasing order, the ratios are $6/4 = 9/6 = 12/8 = 1.5$, so they are similar by @thm:smr-sss, with the shortest sides matched. The triangles with the sides 4, 6, 8 and 6, 9, 13 are not similar. If they were, the matching would send the longest side to the longest side, because the longest side lies opposite the largest angle (@thm:iso-larger-side). But $13/8 \ne 1.5$.
:::

::: example ex:smr-sas-crossed
In a triangle $ABC$, $AB = 12$ and $AC = 9$. The point $D$ is on $AC$ with $AD = 4$, and $E$ is on $AB$ with $AE = 3$. The triangles $ADE$ and $ABC$ share the angle at $A$. With the matching $D \to C$, $E \to B$ the ratios of the sides at $A$ are $AD / AC = 4/9$ and $AE / AB = 3/12$, which differ. With the matching $D \to B$, $E \to C$ they are $AD / AB = 4/12 = 1/3$ and $AE / AC = 3/9 = 1/3$. The angle at $A$ is common, so $\triangle ADE \sim \triangle ABC$ by @thm:smr-sas, with the ratio $\tfrac{1}{3}$. Hence $DE = \tfrac{1}{3} BC$, although $DE$ is not parallel to $BC$. A parallel to $BC$ would cut $AC$ and $AB$ in the same ratio (@thm:smr-intercept), but $4/9$ and $3/12$ differ.
:::

## Tests that fail

Not every set of conditions is a test. For congruent triangles, two sides and an angle that is not between them do not fix the triangle (@pit:cgr-ssa). The same example breaks the version with ratios.

::: pitfall pit:smr-ssa (SSA is not a test for similar triangles)
Let $D$ be a point of $AB$ in @fig:smr-converse-fail. The triangles $ADE$ and $ADE'$ have the common side $AD$, the common angle at $A$, and $DE = DE'$. So the two sides $AD$, $DE$ and the angle at $A$, which is not between them, agree, and the ratios of these sides are 1. But $AE \ne AE'$, so the triangles are not congruent. They are not similar with the matching $A \to A$, $D \to D$, $E \to E'$ either, because that matching has the ratio $AD / AD = 1$, and similar triangles with the ratio 1 are congruent.
:::

For triangles, the angles fix the ratios of the sides (@thm:smr-aa), and the ratios fix the angles (@thm:smr-sss). For polygons with more sides, neither is true.

::: pitfall pit:smr-polygons (Equal angles do not make similar polygons)
Two polygons are similar when their vertices match so that the matching angles are equal and the matching sides are in one ratio. In @fig:smr-not-similar (a) the square and the rectangle have equal angles, but the sides of the square are $1, 1, 1, 1$ and those of the rectangle $2, 1, 2, 1$, so the ratios are not equal. In (b) the square and the rhombus have equal sides, but the angles of the rhombus are $60^\circ$ and $120^\circ$. A triangle is rigid: three rods joined at their ends make a frame that cannot change its shape. Four rods can be pushed from a square into a rhombus. This is why gates and roofs have diagonal bars.
:::

::: figure fig:smr-not-similar {fig=s16-smr-not-similar width=0.75}
(a) A square and a rectangle that is not a square have the same angles, all right angles. (b) A square and a rhombus have all four sides in one ratio, but their angles differ.
:::

::: check chk:smr-sas-sss
1. A triangle has the sides 5, 7, 10. Is it similar to the triangle with the sides 15, 21, 30? To the one with the sides 10, 14, 21?
2. In the triangles $ABC$ and $DEF$, $\angle B = \angle E$, $AB = 4$, $BC = 6$, $DE = 6$ and $EF = 9$. Are they similar? Which test applies?
3. Two rectangles are 3 by 5 and 6 by 10. Are they similar? What about 3 by 5 and 5 by 7?
4. Which test of Chapter 2 does the proof of @thm:smr-sss use?
:::
