---
title: Two equal angles
---

To show that two triangles are similar, we do not need to find the enlargement and the moves. As for congruence in Chapter 5, a short test is enough. For similar triangles the test needs only two angles.

## The AA test

::: theorem thm:simf-aa (The AA test)
Let $ABC$ and $DEF$ be triangles with
$$
\angle A = \angle D, \qquad \angle B = \angle E.
$$
Then $ABC \sim DEF$. So $\angle C = \angle F$, and
$$
\frac{DE}{AB} = \frac{EF}{BC} = \frac{FD}{CA}.
$$
:::

The name AA means "angle, angle". The statement of @thm:simf-aa is the **AA test**. @fig:simf-aa-proof shows the two steps of the proof: first an enlargement to the right size, and then the ASA test of Chapter 5.

::: figure fig:simf-aa-proof {fig=s12-simf-aa-proof width=0.85}
The proof of the AA test. The enlargement from $A$ with the scale factor $k = DE \div AB$ takes $ABC$ to $AB_1C_1$, with $AB_1 = DE$. Then $AB_1C_1$ and $DEF$ have a side and the two angles at its ends equal, so they are congruent.
:::

::: proof
Let $k = DE \div AB$. The enlargement from $A$ with the scale factor $k$ takes $B$ to $B_1$ and $C$ to $C_1$. Then $AB_1 = k \times AB = DE$.

The angle of $AB_1C_1$ at $A$ has the same arms as the angle of $ABC$ at $A$, because $B_1$ is on the ray $AB$ and $C_1$ is on the ray $AC$. So it is equal to $\angle A$, and so to $\angle D$. The angle at $B_1$ is equal to $\angle B$, by @prop:simf-basic, and so to $\angle E$.

So $AB_1C_1$ and $DEF$ have $AB_1 = DE$ and the angles at the ends of these sides equal. By @thm:cng-asa, $AB_1C_1 \cong DEF$. A chain of slides, flips and turns takes $AB_1C_1$ onto $DEF$. The enlargement and then this chain take $ABC$ onto $DEF$, so $ABC \sim DEF$. The rest follows from @prop:simf-parts.
:::

The angle sum of Chapter 2 explains why two angles are enough. If two angles of one triangle are equal to two angles of another, the third angles are equal too, by @cor:asum-third-angle. So the AA test says: triangles with the same three angles are similar. For two right triangles, one more pair of equal angles is enough.

Compare this with @sec:simf-similar. For quadrilaterals, equal angles did not give similar figures. For triangles they do. A triangle cannot change its shape while it keeps its angles, as a square changes into a rectangle.

## Heights from shadows

The sun is far away, so its rays are parallel. At one moment they make the same angle with flat ground everywhere. @fig:simf-shadow shows a tree and a stick in the sun.

::: figure fig:simf-shadow {fig=s12-simf-shadow width=0.85}
A tree and a stick on flat ground at the same moment. The stick is 1.5 m high and its shadow is 2 m long. The shadow of the tree is 12 m long. The rays of the sun are parallel, so the two right triangles have the same angles.
:::

::: example ex:simf-shadow (The height of a tree)
A stick of 1.5 m stands upright and casts a shadow of 2 m. At the same moment the shadow of a tree is 12 m long. How high is the tree?

Step 1. The stick and the tree stand upright, so each makes a right angle with the ground.

Step 2. The rays of the sun are parallel, and the ground is a transversal. So the angles between the rays and the ground are corresponding angles, and they are equal by @prop:apl-corresponding.

Step 3. By @thm:simf-aa, the triangle of the tree and the triangle of the stick are similar. The shadows match, so the scale factor is $k = 12 \div 2 = 6$.

Step 4. The height of the tree is $6 \times 1.5 = 9$ m.
:::

You can also write the answer as one equation of ratios. If $h$ is the height of the tree, then
$$
\frac{h}{1.5} = \frac{12}{2}, \qquad h = 1.5 \times 6 = 9.
$$

## The width of the river

Now we come back to Mai and the river of the opening. @fig:simf-river shows her four sticks.

::: figure fig:simf-river {fig=s12-simf-river width=0.55}
Mai's sticks seen from above. The angles at $A$ and $C$ are right angles, and the two angles at $B$ are vertically opposite. So the triangles $ABT$ and $CBD$ are similar, and $AT \div CD = AB \div CB$.
:::

::: example ex:simf-river (Across the river)
The stick $A$ is opposite the tree $T$. Mai measures $AB = 12$ m, $BC = 4$ m and $CD = 5$ m. The angles at $A$ and $C$ are right angles, and $T$, $B$ and $D$ are on one line. How wide is the river?

Step 1. The angles $ABT$ and $CBD$ are vertically opposite, so they are equal by @thm:apl-vertically-opposite.

Step 2. The angles at $A$ and $C$ are right angles. By @thm:simf-aa, $ABT \sim CBD$.

Step 3. The side $AB$ matches $CB$, so the scale factor from $CBD$ to $ABT$ is $12 \div 4 = 3$.

Step 4. The side $AT$ matches $CD$, so $AT = 3 \times 5 = 15$ m. The river is 15 m wide.
:::

In Chapter 5 a surveyor found the width of a river with two congruent triangles. That method needed a walk away from the river as long as the river is wide. Mai walks only 5 m away from the river, because she can make $BC$ short and multiply by the scale factor.

::: check chk:simf-two-angles
1. One triangle has the angles $50^\circ$ and $60^\circ$. Another has the angles $60^\circ$ and $70^\circ$. Are they similar?
2. A pole of 2 m casts a shadow of 3 m. At the same moment a building casts a shadow of 18 m. How high is the building?
3. Two right triangles each have an angle of $30^\circ$. Are they similar? Why?
:::
