---
title: The angle bisector as a locus
---

The perpendicular bisector is the locus of the points equally far from two points. Now we replace the two points by two lines. Which points are equally far from the two arms of an angle? The answer is the *angle bisector* (S12, and @exr:prf-bisector-unique): the ray $OD$ in the interior of $\angle AOB$ with $\angle AOD = \angle DOB$. Distances to lines are measured along perpendiculars, as in @def:iso-distance-to-line, so the proof uses right triangles, as in @fig:iso-angle-bisector.

::: figure fig:iso-angle-bisector {fig=s16-iso-angle-bisector width=0.6}
The ray $OD$ bisects $\angle AOB$. The point $P$ on it has feet $F$ on $OA$ and $G$ on $OB$. The right triangles $OFP$ and $OGP$ share the hypotenuse $OP$, so they are congruent, and $PF = PG$.
:::

::: theorem thm:iso-angle-bisector (Angle bisector theorem)
Let $\angle AOB$ be an angle, and let $P \ne O$ be a point. For the lines $OA$ and $OB$, let $F$ and $G$ be the feet of the perpendiculars from $P$.

(a) If $P$ lies on the bisector of $\angle AOB$, then $F$ lies on the ray $OA$, $G$ lies on the ray $OB$, and $PF = PG$.

(b) If $P$ lies in the interior of $\angle AOB$, the feet $F$ and $G$ lie on the rays $OA$ and $OB$ and differ from $O$, and $PF = PG$, then $P$ lies on the bisector of $\angle AOB$.
:::

::: proof
(a) Let $P$ be on the bisector, as in @fig:iso-angle-bisector. Then $\angle AOP = \frac{1}{2}\angle AOB < 90^\circ$. First we show that $F$ is on the ray $OA$ and $F \ne O$. If $F = O$, then $\angle AOP = 90^\circ$, which is false. If $F$ is on the ray opposite to $OA$, then $\angle POF = 180^\circ - \angle AOP > 90^\circ$ (a linear pair), and $\triangle POF$ has a right angle at $F$ and an obtuse angle at $O$, against the angle sum (@thm:pll-angle-sum). So $F$ is on the ray $OA$, and $\angle POF = \angle AOP$. In the same way $G$ is on the ray $OB$, and $\angle POG = \angle BOP$.

| Statement | Reason |
| --- | --- |
| 1. $\angle POF = \angle POG$ | both equal $\frac{1}{2}\angle AOB$ |
| 2. $\angle PFO = \angle PGO = 90^\circ$ | $F$ and $G$ are feet of perpendiculars |
| 3. $OP = OP$ | the same segment, opposite the right angles |
| 4. $\triangle POF \cong \triangle POG$ | 1, 2, 3 and AAS (@thm:pll-aas) |
| 5. $PF = PG$ | 4 |

(b) Now let $P$ be in the interior with $PF = PG$ and the feet on the arms.

| Statement | Reason |
| --- | --- |
| 1. $\angle PFO = \angle PGO = 90^\circ$ | $F$ and $G$ are feet of perpendiculars |
| 2. $OP = OP$, $PF = PG$ | the same hypotenuse, and given |
| 3. $\triangle OFP \cong \triangle OGP$ | 1, 2 and RHS (@thm:iso-rhs) |
| 4. $\angle FOP = \angle GOP$ | 3 |
| 5. $\angle AOP = \angle POB$ | 4, since $F$ is on the ray $OA$ and $G$ is on the ray $OB$ |
| 6. The ray $OP$ is the bisector | 5, $P$ is in the interior, and @exr:prf-bisector-unique |
:::

So, inside an angle, the bisector is the locus of the points equally far from the lines of the two arms. The proof of (b) uses that the feet fall on the arms. The next remark treats the other points.

::: remark rem:iso-feet (When do the feet fall on the arms)
The condition on the feet in (b) makes the proof short. If $\angle AOB \le 90^\circ$ and $P$ is in its interior, then both feet lie on the arms; @exr:iso-feet-on-arms asks for the proof. For an obtuse angle, take $P$ in the interior near the arm $OA$. Then its foot $F$ is on the arm $OA$, but its foot $G$ on the line $OB$ can fall on the ray opposite to $OB$, and step 5 of the proof of (b) fails.

Such a point is never equally far from the two lines, so (b) is true without the condition too. Suppose that $PF = PG$. Steps 1 to 4 still hold, and $\angle FOP = \angle GOP$. Here $\angle FOP = \angle AOP$, but $\angle GOP$ is the supplement of $\angle POB$. So $\angle AOP + \angle POB = 180^\circ$. This is false, because the sum is $\angle AOB < 180^\circ$. If $G$ is the point $O$, then $PG = OP$ is the hypotenuse of the right triangle $OFP$, so again $PG \ne PF$.
:::

If we measure distances to the whole lines $OA$ and $OB$, not to the rays, the locus is larger. Two lines that cross at $O$ make four angles, and the points equally far from both lines are the points of the two lines that bisect these four angles. These two bisecting lines are perpendicular, because half of an angle plus half of its supplement is $90^\circ$.

::: example ex:iso-bisector-distance (A point on the bisector of a 60 degree angle)
Let $\angle AOB = 60^\circ$, and let $P$ be on its bisector with $OP = 10$ cm. By (a), the feet $F$ and $G$ are on the arms, and $PF = PG$. The triangle $OFP$ has angles $30^\circ$ at $O$, $90^\circ$ at $F$ and so $60^\circ$ at $P$. It is half of an equilateral triangle with side $OP$, as in @pit:iso-proportional, so $PF = \frac{1}{2} OP = 5$ cm. So $P$ is 5 cm from each arm.
:::

::: example ex:iso-bisector-two-column (A proof with the angle bisector theorem)
In $\triangle ABC$, the bisector of $\angle A$ meets $BC$ at $D$, and $AB = AC$. Let $F$ and $G$ be the feet of the perpendiculars from $D$ to $AB$ and $AC$. We prove that $BF = CG$.

| Statement | Reason |
| --- | --- |
| 1. $DF = DG$ | $D$ is on the bisector of $\angle A$: @thm:iso-angle-bisector (a) |
| 2. $BD = CD$ | the bisector from the apex goes to the midpoint: @prop:iso-apex-line |
| 3. $\angle DFB = \angle DGC = 90^\circ$ | $F$ and $G$ are feet of perpendiculars |
| 4. $\triangle DFB \cong \triangle DGC$ | 1, 2, 3 and RHS (@thm:iso-rhs) |
| 5. $BF = CG$ | 4 |
:::

::: example ex:iso-incentre-preview (Three bisectors of a triangle)
In $\triangle ABC$, let the bisectors of $\angle B$ and $\angle C$ meet at $I$. By (a), $I$ is equally far from the lines $BA$ and $BC$, and equally far from the lines $CB$ and $CA$. So $I$ is equally far from the lines $AB$ and $AC$. Chapter 9 checks the condition on the feet and concludes with (b) that $I$ also lies on the bisector of $\angle A$. The point $I$ is the centre of the circle that touches the three sides.
:::

::: check chk:iso-angle-bisector
1. $P$ is on the bisector of $\angle AOB$ and is 4 cm from the line $OA$. How far is it from the line $OB$?
2. Inside $\angle AOB = 70^\circ$, a point $P$ is 3 cm from each arm. What is $\angle AOP$?
3. Why does the proof of (a) need the angle sum of Chapter 3?
:::
