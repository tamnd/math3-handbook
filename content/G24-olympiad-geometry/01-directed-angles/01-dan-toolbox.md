---
title: What the school course gives you
---

An olympiad problem in geometry does not tell you which tool it needs. You see a figure, you guess a fact, and then you must find the theorem that proves it. A proof in this volume quotes that theorem by its label, so you must know where each fact lives and what exactly it says. A theorem with a hypothesis that you forget is a wrong theorem. This section collects the facts of the school volumes S12, S14, S16, S19 and S23 that the volume uses most, in five groups. The group on the centres of a triangle adds a lemma on the feet of the altitudes and a problem that shows the facts at work.

In this volume $\lvert AB \rvert$ is the length of the segment $AB$, as in G2. The three tables quote each fact exactly as its home states it, so they write $AB$ for the length, as S12 and S16 do. Other facts, such as the axioms of S16 Chapter 1, appear in the proofs where we need them.

## Triangles and parallel lines

| Fact | Statement in its home | Label |
| --- | --- | --- |
| SAS | Let $ABC$ and $DEF$ be triangles with $AB = DE, \ AC = DF, \ \angle A = \angle D$. Then $ABC \cong DEF$. | @thm:cng-sas |
| AA | If two angles of one triangle are equal to two angles of another triangle, $\angle A = \angle D$ and $\angle B = \angle E$, then $\triangle ABC \sim \triangle DEF$. | @thm:smr-aa |
| Isosceles | A triangle has two equal sides exactly when it has two equal angles. The equal angles are opposite the equal sides. | @cor:iso-iff |
| Angle sum | In every triangle $ABC$, $\angle A + \angle B + \angle C = 180^\circ$. | @thm:asum-triangle-sum |
| Alternate angles | When a transversal crosses two parallel lines, the alternate angles are equal. | @thm:apl-alternate |
| Test for parallels | A transversal crosses two different lines. If two alternate angles are equal, then the two lines are parallel. | @thm:apl-parallel-test |

The same volumes give the tests ASA and SSS (@thm:cng-asa, @thm:cng-sss), the tests SAS and SSS for similar triangles (@thm:smr-sas, @thm:smr-sss) and the exterior angle theorem (@thm:asum-exterior). The test AA is the tool that you use most: two equal angles give three equal ratios of sides.

## Circles

| Fact | Statement in its home | Label |
| --- | --- | --- |
| Inscribed angle | Let $A$, $B$ and $C$ be three points of a circle with centre $O$, and suppose that $O$ is not on the line $AB$. (a) If $C$ and $O$ are on the same side of the line $AB$, then $\angle ACB = \tfrac{1}{2} \angle AOB$. (b) If $C$ and $O$ are on opposite sides of the line $AB$, then $\angle ACB = 180^\circ - \tfrac{1}{2} \angle AOB$. In both cases, an inscribed angle is half the measure of the arc on which it stands. | @thm:cir-inscribed |
| Same arc | Let $A$, $B$, $C$ and $D$ be four points of a circle, with $C$ and $D$ on the same side of the line $AB$. Then $\angle ACB = \angle ADB$. | @cor:cir-same-arc |
| Semicircle | (a) If $AB$ is a diameter of a circle and $C$ is another point of the circle, then $\angle ACB = 90^\circ$. (b) Conversely, if $\angle ACB = 90^\circ$, then $C$ is on the circle with diameter $AB$. | @cor:cir-semicircle |
| Cyclic quadrilateral | In a cyclic quadrilateral $ABCD$, the opposite angles add up to $180^\circ$: $\angle A + \angle C = 180^\circ$ and $\angle B + \angle D = 180^\circ$. | @thm:cir-cyclic |
| Its converse | If a convex quadrilateral $ABCD$ has $\angle A + \angle C = 180^\circ$, then it is cyclic. | @thm:cir-cyclic-converse |
| Tangent and radius | Let $P$ be a point of a circle with centre $O$, and let $\ell$ be a line through $P$. (a) If $\ell \perp OP$, then $\ell$ is a tangent to the circle at $P$. (b) If $\ell$ is a tangent to the circle at $P$, then $\ell \perp OP$. | @thm:cir-tangent-radius |
| Tangent and chord | Let $AB$ be a chord of a circle, and let $T$ be a point of the tangent at $A$ other than $A$. Let $C$ be a point of the circle on the other side of the line $AB$ from $T$. Then $\angle TAB = \angle ACB$. | @thm:cir-tangent-chord |
| Three points | Let $A$, $B$ and $C$ be three points that are not collinear. There is exactly one circle that passes through $A$, $B$ and $C$. Its centre is the point where the perpendicular bisectors of $AB$ and $BC$ meet. | @prop:cir-three-points |

S16 also proves that the perpendicular from the centre bisects a chord (@thm:cir-chord-perp), the theorem on crossing chords (@thm:cir-intersecting-chords) and the power of a point (@prop:cir-power). Read the hypotheses: @cor:cir-same-arc needs $C$ and $D$ on the same side of $AB$, and @thm:cir-cyclic-converse needs a convex quadrilateral. These conditions make the many pictures of the opening problem, and @sec:dan-circle removes them.

## Centres of a triangle

| Fact | Statement in its home | Label |
| --- | --- | --- |
| Circumcentre | The perpendicular bisectors of the three sides of a triangle $ABC$ meet at one point $O$, and $OA = OB = OC$. It is the only point that is equally far from $A$, $B$ and $C$. | @thm:ctr-circumcentre |
| Incentre | The bisectors of the three angles of a triangle $ABC$ meet at one point $I$ in the interior of the triangle. The feet $X$, $Y$, $Z$ of the perpendiculars from $I$ to the lines $BC$, $CA$, $AB$ lie on the sides $BC$, $CA$, $AB$, and $IX = IY = IZ$. | @thm:ctr-incentre |
| Orthocentre | The three altitudes of a triangle $ABC$ meet at one point $H$. | @thm:ctr-orthocentre |

S16 also proves that the medians meet at the centroid $G$ (@thm:ctr-centroid) and that $O$, $G$ and $H$ lie on the Euler line (@thm:ctr-euler-line). In this chapter $O$, $H$ and $I$ have the meanings of the table.

Many proofs must know where the foot of an altitude lies. The school figure puts it on the side, but this is true only for some triangles. The next lemma tells exactly when.

::: lemma lem:dan-foot (The foot of an altitude) {lean="none: G24 writes no Lean; the lemma is a computation with two dot products"}
Let $ABC$ be a triangle, and let $D$ be the foot of the perpendicular from $A$ to the line $BC$.

(a) The point $D$ is between $B$ and $C$ exactly when the angles at $B$ and $C$ are both acute.

(b) The angle at $B$ is obtuse exactly when $B$ is between $D$ and $C$. It is a right angle exactly when $D = B$.
:::

::: proof
Take axes with the origin at $D$, the $x$-axis along the line $BC$ and the $y$-axis along the line through $D$ perpendicular to it. Then $A = (0, a)$ with $a \ne 0$, $B = (b, 0)$ and $C = (c, 0)$, and we choose the direction of the $x$-axis so that $b < c$. At $B$ the vectors $\overrightarrow{BA} = (-b, a)$ and $\overrightarrow{BC} = (c - b, 0)$ have the dot product $-b(c - b)$. At $C$ the vectors $\overrightarrow{CA} = (-c, a)$ and $\overrightarrow{CB} = (b - c, 0)$ have the dot product $c(c - b)$.

By @thm:dot-cosine each dot product has the sign of the cosine of the angle at that vertex. An angle between $0^\circ$ and $180^\circ$ is acute, right or obtuse exactly when its cosine is positive, $0$ or negative. Since $c - b > 0$, the angle at $B$ is acute when $b < 0$, right when $b = 0$ and obtuse when $b > 0$. The angle at $C$ is acute exactly when $c > 0$.

(a) The point $D = (0, 0)$ is between $B$ and $C$ exactly when $b < 0 < c$, that is, when both angles are acute.

(b) The point $B$ is between $D$ and $C$ exactly when $0 < b < c$, that is, when $b > 0$. And $D = B$ exactly when $b = 0$.
:::

The lemma with the letters changed gives the feet of the other two altitudes.

::: example ex:dan-bhc (The angle at the orthocentre)
The triangle $ABC$ has three acute angles, and $H$ is its orthocentre. Prove that $\angle BHC = 180^\circ - \angle A$.
:::

The school proof takes the feet $E$ and $F$ of the altitudes from $B$ and $C$. The quadrilateral $AFHE$ has right angles at $E$ and $F$, so its angle at $H$ is $180^\circ - \angle A$, and $\angle BHC$ is the vertical angle. The proof reads positions from the figure: $E$ is on the side $CA$, $F$ is on the side $AB$, $H$ is inside the triangle, the quadrilateral is convex. @lem:dan-foot proves the first two, but the last two need more work. For a triangle with an obtuse angle at $B$ the answer changes to $\angle BHC = \angle A$. In @sec:dan-lines we prove one equation of directed angles for every triangle, and both formulas follow from it with one fact about sides of a line (@ex:dan-orthocentre).

## Lengths and areas

S12, S16 and S19 give the theorem of Pythagoras (@thm:pyth-theorem), the law of cosines (@thm:law-cosines) and the law of sines $a / \sin A = 2R$ (@thm:law-sines-circle). They also give the areas $\tfrac12 bh$ (@thm:ara-triangle) and $\tfrac12 ab \sin C$ (@prop:law-area). A convex polygon with the perimeter $p$ and a point inside at the distance $r$ from the lines of all its sides has the area $\tfrac12 pr$ (@prop:ara-inradius).

## Coordinates

For a triangle $ABC$, put $(p, q) = B - A$ and $(u, v) = C - A$. Then the area is $\tfrac12 \lvert pv - qu \rvert$ (@prop:cop-triangle-area). The angle of inclination $\alpha$ of a line, with $0^\circ \le \alpha < 180^\circ$, is the counterclockwise turn from the positive $x$-axis to the direction of the line (@def:uci-inclination). A line that is not vertical has the slope $\tan\alpha$ (@prop:uci-slope), and slopes test parallel lines (@thm:ppl-parallel). We also use the distance formula (@thm:dist-formula) and the dot product (@thm:dot-cosine, @cor:dot-perpendicular). A directed angle will be a difference of two inclinations.

::: check chk:dan-toolbox
1. You want to say that two angles on one chord are equal. Which label do you cite, and what must you check about the two points?
2. Put $B = (0, 0)$, $C = (14, 0)$ and $A = (5, 12)$. Check that $\lvert AB \rvert = 13$, $\lvert BC \rvert = 14$ and $\lvert CA \rvert = 15$, and find the circumcentre $O$ and the orthocentre $H$ of the triangle $ABC$.
3. A triangle has the sides $5$, $12$ and $13$. Find its inradius and its circumradius.
:::
