---
title: The converse and dividing a segment
---

Chapter 1 promised to state the converse of each main theorem and to say whether it is true. The converse of the intercept theorem says that equal ratios on two sides make a parallel. It is true, and its proof uses one more fact about ratios on a segment.

## One point for each ratio

::: lemma lem:smr-one-point (One point for each ratio)
Let $r$ be a number with $0 < r < 1$. On a segment $AC$ there is exactly one point $E$ with $AE / AC = r$.
:::

::: proof
The condition says $AE = r \cdot AC$, a length between 0 and $AC$. By the ruler axiom (@def:prf-axiom-ruler), on the ray $AC$ there is exactly one point at each distance from $A$, and the point at the distance $r \cdot AC$ lies between $A$ and $C$ because $r \cdot AC < AC$.
:::

## The converse

::: theorem thm:smr-intercept-converse (The converse of the intercept theorem)
Let $ABC$ be a triangle, let $D$ be a point of the side $AB$ and $E$ a point of the side $AC$, other than the vertices. If
$$ \frac{AD}{AB} = \frac{AE}{AC} , $$
then $DE$ is parallel to $BC$.
:::

::: proof
Let $r = AD / AB$, so $0 < r < 1$. Through $D$ there is a line parallel to $BC$ (@cor:pll-parallel-exists). This line does not pass through $B$ or $C$, because it is parallel to $BC$, and not through $A$, because the only line through $A$ and $D$ is the line $AB$, which meets $BC$. It meets the side $AB$ at $D$, so by the theorem of Pasch (@exr:prf-pasch) it meets the side $AC$ or the side $BC$. It cannot meet $BC$, because it is parallel to $BC$, so it meets the side $AC$ at a point $E'$. Now $DE'$ is parallel to $BC$, and @thm:smr-intercept gives $AE' / AC = AD / AB = r$. By the hypothesis also $AE / AC = r$. By @lem:smr-one-point there is only one such point on $AC$, so $E' = E$, and $DE = DE'$ is parallel to $BC$.
:::

This proof has a pattern that comes back in Section 4. We do not prove the parallel directly. We draw the parallel that we know exists, show that it ends at a point with the same property as $E$, and then show that only one point has that property.

The converse also holds in the form $AD / DB = AE / EC$, because each form follows from the other by the algebra at the end of the proof of @thm:smr-intercept.

::: example ex:smr-converse-test
In a triangle $ABC$, $AB = 12$, $AC = 9$, $AD = 8$ on $AB$ and $AE = 6$ on $AC$. Then $AD / AB = 8/12 = 2/3$ and $AE / AC = 6/9 = 2/3$, so $DE$ is parallel to $BC$ by @thm:smr-intercept-converse. If instead $AE = 5$, then $5/9 \ne 2/3$, and $DE$ is not parallel to $BC$: if it were, @thm:smr-intercept would give $AE / AC = 2/3$.
:::

::: pitfall pit:smr-converse-sides (A ratio with the third side is not enough)
Suppose that $AD / AB = DE / BC$. Is $DE$ parallel to $BC$? Not always. In @fig:smr-converse-fail the circle about $D$ through $E$ meets $AC$ at a second point $E'$, and $DE' = DE$. So $AD / AB = DE' / BC$ too, but $DE'$ is not parallel to $BC$. The converse needs the ratios on the two sides that the line cuts, not the ratio of the line itself.
:::

::: figure fig:smr-converse-fail {fig=s16-smr-converse-fail width=0.53}
The segment $DE$ is parallel to $BC$, and $DE' = DE$. Both give $AD / AB = DE / BC$, and only one of them is parallel to $BC$.
:::

## Dividing a segment in a given ratio

The intercept theorem gives a construction with a ruler and compasses that needs no scale on the ruler. We divide a segment $AB$ at a point $X$ with $AX : XB = 2 : 3$ (@fig:smr-divide).

1. Draw any ray from $A$ that is not on the line $AB$.
2. With the compasses, mark 5 equal steps on it from $A$: the points $P_1, P_2, \dots, P_5$.
3. Draw the segment $P_5 B$.
4. Draw the line through $P_2$ parallel to $P_5 B$. It meets $AB$ at $X$.

::: figure fig:smr-divide {fig=s16-smr-divide width=0.64}
Five equal steps on a ray from $A$ and the parallels to $P_5 B$ cut $AB$ into five equal parts. The point $X$ divides $AB$ in the ratio $2 : 3$.
:::

Why is $X$ the right point? In the triangle $A P_5 B$ the line $P_2 X$ is parallel to the side $P_5 B$, so by @thm:smr-intercept, $AX / XB = A P_2 / P_2 P_5 = 2 / 3$. The parallel through a point can be drawn with a ruler and compasses by copying an angle, as in S12, Chapter 3; Chapter 11 says more about these constructions.

The same steps with $m + n$ equal steps divide a segment in any ratio $m : n$ of whole numbers. Draw all the parallels, and the segment $AB$ falls into $m + n$ equal parts.

::: example ex:smr-divide-numbers
A board 1.2 m long must be cut in the ratio $3 : 5$. The pieces are $\tfrac{3}{8} \cdot 1.2 = 0.45$ m and $\tfrac{5}{8} \cdot 1.2 = 0.75$ m. With the construction above you mark 8 equal steps and draw the parallel through the third step, and you need no arithmetic. This matters when the length is not a round number on your ruler.
:::

::: check chk:smr-converse
1. In a triangle $ABC$, $AB = 10$, $AD = 4$, $AC = 15$ and $AE = 6$. Is $DE$ parallel to $BC$?
2. In the same triangle, which length $AE$ makes $DE$ parallel to $BC$ when $AD = 3$?
3. To divide a segment in the ratio $4 : 3$, how many equal steps do you mark, and through which step do you draw the parallel?
4. Which step of the proof of @thm:smr-intercept-converse uses @lem:smr-one-point?
:::
