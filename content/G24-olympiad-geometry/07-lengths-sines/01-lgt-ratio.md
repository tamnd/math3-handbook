---
title: The ratio lemma
---

The cevian $AD$ cuts the side $BC$ in a ratio, and it cuts the angle at $A$ into two angles. In the opening problem we know the angles and want a ratio. The lemma of this section connects the two, for every point $D$ of the line $BC$.

## The lemma

::: lemma lem:lgt-ratio (The ratio lemma) {lean="none: G24 writes no Lean; the proof compares two areas"}
Let $ABC$ be a triangle, and let $D$ be a point of the line $BC$ with $D \ne B$ and $D \ne C$. Then
$$ \frac{\lvert BD \rvert}{\lvert DC \rvert} = \frac{\lvert AB \rvert \sin \angle BAD}{\lvert AC \rvert \sin \angle DAC} . $$ {#eq:lgt-ratio}
The point $D$ is between $B$ and $C$ exactly when $\angle BAD + \angle DAC = \angle BAC$.
:::

@fig:lgt-ratio shows the two positions of $D$.

::: figure fig:lgt-ratio {fig=g24-lgt-ratio width=0.9}
The ratio lemma. (a) The point $D$ is inside the side $BC$, and the two angles at $A$ add up to $\angle BAC$. (b) The point $D$ is beyond $C$, and $\angle BAD = \angle BAC + \angle CAD$. In both cases the triangles $ABD$ and $ADC$ have the same height $h$ from $A$.
:::

::: proof
The triangles $ABD$ and $ADC$ have their bases $BD$ and $DC$ on the line $BC$. They have the same height $h$, the distance from $A$ to this line. By @thm:ara-triangle their areas are $\tfrac12 h \lvert BD \rvert$ and $\tfrac12 h \lvert DC \rvert$. By @prop:law-area the same areas are $\tfrac12 \lvert AB \rvert \lvert AD \rvert \sin \angle BAD$ and $\tfrac12 \lvert AD \rvert \lvert AC \rvert \sin \angle DAC$. Divide the first two areas and the last two, and cancel $\tfrac12 h$ and $\tfrac12 \lvert AD \rvert$.

If $D$ is between $B$ and $C$, the ray $AD$ lies inside the angle $BAC$, and the two angles add up to $\angle BAC$. If $D$ is beyond $C$, the ray $AC$ lies inside the angle $BAD$, so $\angle BAD = \angle BAC + \angle CAD > \angle BAC$. If $D$ is beyond $B$, in the same way $\angle DAC > \angle BAC$.
:::

Both sides of @eq:lgt-ratio are positive, so the lemma does not see on which side of $B$ or $C$ the point $D$ lies. The last sentence tells it. With the directed lengths of Chapter 3, the quotient $\overline{BD}/\overline{DC}$ is the right side of @eq:lgt-ratio when $\angle BAD + \angle DAC = \angle BAC$, and minus the right side otherwise (@prop:rax-signed-ratio). The vertices are excluded: for $D = C$ the left side has no meaning.

## The bisector and the median

For the bisector, $\angle BAD = \angle DAC$, and the lemma gives $\lvert BD \rvert / \lvert DC \rvert = \lvert AB \rvert / \lvert AC \rvert$, the angle bisector theorem of S16 (@thm:smr-angle-bisector). For the median the lengths are equal, and the lemma gives the angles.

::: example ex:lgt-median-angles (The median cuts the angle)
Let $M$ be the midpoint of $BC$. Prove that $\sin \angle BAM / \sin \angle MAC = \lvert AC \rvert / \lvert AB \rvert$.
:::

*How the figure leads to the idea.* In @fig:lgt-ratio (a), put $D = M$. The left side of @eq:lgt-ratio is $1$.

::: proof
By @lem:lgt-ratio with $D = M$, $1 = \lvert AB \rvert \sin \angle BAM / (\lvert AC \rvert \sin \angle MAC)$. Solve for the quotient of the two sines.
:::

::: check chk:lgt-ratio
1. In the triangle $ABC$, $\lvert AB \rvert = 6$, $\lvert AC \rvert = 4$, and the point $D$ of the side $BC$ has $\angle BAD = 30^\circ$ and $\angle DAC = 90^\circ$. Find $\lvert BD \rvert / \lvert DC \rvert$.
2. Let $\lvert AB \rvert > \lvert AC \rvert$. The bisector of the exterior angle at $A$ meets the line $BC$ at a point $E$ beyond $C$. Use the lemma to find $\lvert BE \rvert / \lvert EC \rvert$.
3. Why does the lemma exclude $D = B$?
:::
