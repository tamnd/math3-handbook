---
title: The proof with similar triangles
---

In the whole chapter, $ABC$ is a triangle with a right angle at $C$. Its legs are $a = BC$ and $b = CA$, and its hypotenuse is $c = AB$. The letter of each side is the small letter of the vertex opposite it.

::: theorem thm:pyt-similar (Pythagoras)
In a triangle $ABC$ with a right angle at $C$,
$$ a^2 + b^2 = c^2 . $$ {#eq:pyt-main}
:::

The first proof draws the height from the vertex of the right angle. It cuts the triangle into two smaller triangles, and both are similar to the whole triangle. Before we use this, we must know where the foot of the height lies.

::: lemma lem:pyt-foot-between (The foot lies on the hypotenuse)
Let $H$ be the foot of the perpendicular from $C$ to the line $AB$. Then $H$ lies between $A$ and $B$, so $AH + HB = AB$.
:::

::: proof
The angles at $A$ and $B$ are acute, because they add up to $90^\circ$ (@cor:pll-angle-facts). First, $H \ne A$: if $H = A$, the triangle $ABC$ has right angles at $A$ and at $C$, and their sum is already $180^\circ$. In the same way $H \ne B$. Now suppose that $A$ lies between $H$ and $B$. Then $\angle CAH$ and $\angle CAB$ form a linear pair, so $\angle CAH = 180^\circ - \angle CAB$ is obtuse. But the triangle $CAH$ has a right angle at $H$, and its angles would add up to more than $180^\circ$. So $A$ is not between $H$ and $B$, and in the same way $B$ is not between $H$ and $A$. So $H$ lies between $A$ and $B$ (@cor:prf-one-between).
:::

In @fig:pyt-similar (a), we write $h = CH$ for the height, $p = BH$ and $q = AH$ for the two pieces of the hypotenuse. By @lem:pyt-foot-between, $p + q = c$.

::: figure fig:pyt-similar {fig=s16-pyt-similar width=0.95}
(a) The height $CH$ cuts the right triangle $ABC$ into the triangles $ACH$ and $CBH$. The pieces of the hypotenuse are $q = AH$ and $p = BH$. (b) The triangles $ACH$ and $CBH$, drawn apart. Marks of one colour show equal angles: each small triangle has both acute angles of $ABC$.
:::

::: proof (of @thm:pyt-similar)
The triangles $ACH$ and $ABC$ have right angles at $H$ and at $C$, and they share the angle at $A$. By the test AA (@thm:smr-aa), they are similar, with the matching $A \to A$, $H \to C$, $C \to B$. Matching sides are in one ratio (@def:smr-similar), so
$$ \frac{AH}{AC} = \frac{AC}{AB}, \quad\text{that is,}\quad b^2 = q \cdot c . $$
In the same way the triangles $BCH$ and $BAC$ have right angles at $H$ and at $C$, and they share the angle at $B$. They are similar with the matching $B \to B$, $H \to C$, $C \to A$, so $BH / BC = BC / BA$, that is, $a^2 = p \cdot c$. We add the two equations and use $p + q = c$:
$$ a^2 + b^2 = p \cdot c + q \cdot c = (p + q) \cdot c = c \cdot c = c^2 . $$
:::

This is the proof that @ex:smr-altitude prepared. It is short because Chapter 6 did the hard work: the test AA rests on the intercept theorem. The proof gives more than the theorem. It also gives the two equations $a^2 = pc$ and $b^2 = qc$, and a third one follows from the two small triangles.

::: theorem thm:pyt-altitude (The height to the hypotenuse)
Let $CH$ be the height of the right triangle $ABC$ to the hypotenuse, with $h = CH$, $p = BH$ and $q = AH$. Then
$$ h^2 = p \cdot q, \qquad a^2 = p \cdot c, \qquad b^2 = q \cdot c . $$
:::

::: proof
The last two equations are in the proof of @thm:pyt-similar. For the first, compare the two small triangles $AHC$ and $CHB$. Both have a right angle at $H$. In the right triangle $AHC$, $\angle ACH = 90^\circ - \angle A$ (@cor:pll-angle-facts). In the right triangle $ABC$, $\angle B = 90^\circ - \angle A$ too. So $\angle ACH = \angle CBH$, and by AA the triangles are similar with the matching $A \to C$, $H \to H$, $C \to B$. Then $AH / CH = CH / BH$, that is, $h^2 = q \cdot p$.
:::

The equation $h^2 = pq$ says that $h$ is the geometric mean of $p$ and $q$. In the same way $a$ is the geometric mean of $p$ and $c$, and $b$ the geometric mean of $q$ and $c$. Euclid uses the first fact in Book VI to construct the geometric mean of two given lengths $p$ and $q$ [@heath1908]. Put them on one line, one after the other, and find the point $C$ on the perpendicular at $H$ that sees $AB$ at a right angle. Chapter 8 shows that $C$ lies on the circle with diameter $AB$.

::: example ex:pyt-numbers (All the lengths from two of them)
A right triangle has the legs $a = 15$ and $b = 20$, in centimetres. By @thm:pyt-similar, $c^2 = 225 + 400 = 625$, so $c = 25$. By @thm:pyt-altitude, $p = a^2 / c = 225 / 25 = 9$ and $q = b^2 / c = 400 / 25 = 16$. Then $h^2 = pq = 144$, so $h = 12$. Check with areas: half the product of the legs is $\tfrac12 \cdot 15 \cdot 20 = 150$, and half the hypotenuse times the height is $\tfrac12 \cdot 25 \cdot 12 = 150$. In general $ab = ch$, because both are twice the area of the triangle.
:::

::: example ex:pyt-leg (A missing leg)
A right triangle has the hypotenuse 13 cm and one leg 5 cm. The other leg $x$ has $5^2 + x^2 = 13^2$, so $x^2 = 169 - 25 = 144$ and $x = 12$ cm. Lengths are positive, so we take the positive root.
:::

::: pitfall pit:pyt-which-side (The square of the wrong side)
The equation $a^2 + b^2 = c^2$ holds when $c$ is the hypotenuse, the side opposite the right angle. A student who reads @ex:pyt-leg as "the sides are 5 and 13, so the third side is $\sqrt{5^2 + 13^2} = \sqrt{194}$" has used 13 as a leg. Before you use the theorem, find the right angle and name the side opposite it. The hypotenuse is the longest side (@cor:iso-longest-side), so the answer for a missing leg is always shorter than the hypotenuse.
:::

::: remark rem:pyt-parallel (Where the parallel axiom enters)
Every proof of the theorem of Pythagoras needs the parallel axiom (@def:pll-axiom-parallel). The proof above uses it through the test AA, which needs the angle sum, and through the intercept theorem. Without the axiom the theorem is false. On the surface of a sphere, with great circles as lines, take the north pole and two points on the equator a quarter of the equator apart. The triangle they form has three right angles and three equal sides, so $a^2 + b^2 = 2c^2$, not $c^2$. On a sphere other axioms fail too: many great circles pass through two opposite points, against Axiom 1 (@rem:pll-sphere). In the hyperbolic geometry of the notes to Chapter 3, only the parallel axiom fails. There $a^2 + b^2 < c^2$ in every right triangle; we do not prove this here. Chapter 3 showed that Axioms 1 to 5 cannot prove the angle sum. They cannot prove the theorem of Pythagoras either.
:::

::: check chk:pyt-similar
1. A right triangle has the legs 6 cm and 8 cm. Find the hypotenuse, the height to the hypotenuse and the two pieces of the hypotenuse.
2. In a right triangle, the height to the hypotenuse cuts it into pieces of 1 cm and 4 cm. Find the height.
3. Why can the foot of the height from the right angle not lie outside the hypotenuse?
:::
