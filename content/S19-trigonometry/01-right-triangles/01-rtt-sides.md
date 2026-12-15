---
title: "The sides of a right triangle, seen from an angle"
---

A stick 1.5 m tall stands upright on flat ground, and its shadow is 2 m long. At the same moment, a tree near it casts a shadow 12 m long. How tall is the tree? The rays of the sun are parallel, so the stick and the tree see the sun under the same angle. In this section we prove that two right triangles with an equal acute angle have the same ratios of sides, and we use this to answer such questions.

## Opposite and adjacent

In a right triangle, the longest side lies opposite the right angle. This is the [[hypotenuse]]. The other two sides are the legs. When we look at one of the two acute angles, the two legs play different parts.

::: definition def:rtt-sides (Opposite side and adjacent side)
Let $ABC$ be a triangle with a right angle at $C$. For the acute angle $A$, the leg $BC$ that does not touch $A$ is the **opposite side** of $A$. The leg $AC$, which is a side of the angle $A$, is the **adjacent side** of $A$.
:::

We use the usual letters: $a = BC$, $b = CA$ and $c = AB$, so each side has the small letter of the vertex opposite to it. Then, for the angle $A$, the opposite side is $a$, the adjacent side is $b$ and the hypotenuse is $c$. For the angle $B$ the two legs change parts: the opposite side is $b$ and the adjacent side is $a$. @fig:rtt-sides shows both views.

::: figure fig:rtt-sides {fig=s19-rtt-sides width=1}
(a) Seen from the angle $A$, the leg $a$ is opposite and the leg $b$ is adjacent. (b) Seen from the angle $B$, the leg $b$ is opposite and the leg $a$ is adjacent. The hypotenuse $c$ is the same in both views.
:::

::: pitfall pit:rtt-which-angle (Name the sides from the angle)
"Opposite" and "adjacent" have no meaning until you say which angle you look at. The opposite side of $A$ is the adjacent side of $B$. Before you write a ratio, mark the angle in the figure, and then mark its opposite side and its adjacent side. Only the hypotenuse keeps its name for both angles.
:::

## The ratios depend only on the angle

Draw two right triangles with an acute angle of $35^\circ$, one small and one large. They do not have the same sides, but they have the same shape. The next theorem says that the ratios of their sides are equal.

::: theorem thm:rtt-ratios (The ratios depend only on the angle)
Let $ABC$ and $A'B'C'$ be triangles with right angles at $C$ and $C'$, and let $\angle A = \angle A'$. Then
$$ \frac{BC}{AB} = \frac{B'C'}{A'B'}, \qquad \frac{AC}{AB} = \frac{A'C'}{A'B'}, \qquad \frac{BC}{AC} = \frac{B'C'}{A'C'} . $$
:::

::: proof
The triangles have $\angle A = \angle A'$ and $\angle C = \angle C' = 90^\circ$. By the test AA (@thm:smr-aa), $\triangle ABC \sim \triangle A'B'C'$, with $A \to A'$, $B \to B'$ and $C \to C'$. By @def:smr-similar there is a number $k > 0$ with
$$ A'B' = k \cdot AB, \qquad B'C' = k \cdot BC, \qquad C'A' = k \cdot CA . $$
So $\frac{B'C'}{A'B'} = \frac{k \cdot BC}{k \cdot AB} = \frac{BC}{AB}$. The factor $k$ cancels in the same way in the other two ratios.
:::

In words: the ratio of the opposite side to the hypotenuse is the same in all right triangles with the angle $A$. The same holds for the adjacent side over the hypotenuse, and for the opposite side over the adjacent side. These ratios belong to the angle, not to the triangle.

::: example ex:rtt-measure (Measuring the ratios of $35^\circ$)
Draw a ray from a point $A$, and a second ray from $A$ at the angle $35^\circ$ to it. At the distances 2 cm, 4 cm and 6 cm from $A$ on the first ray, draw perpendiculars up to the second ray, as in @fig:rtt-similar. A careful drawing gives the heights 1.4 cm, 2.8 cm and 4.2 cm. In each of the three right triangles,
$$ \frac{\text{opposite}}{\text{adjacent}} = \frac{1.4}{2} = \frac{2.8}{4} = \frac{4.2}{6} = 0.70 . $$
By @thm:rtt-ratios, this equality is not a lucky accident of the drawing. Every right triangle with the angle $35^\circ$ has this ratio, about 0.70.
:::

::: figure fig:rtt-similar {fig=s19-rtt-similar width=0.9}
Three right triangles with the angle $35^\circ$ at $A$. The adjacent sides are 2, 4 and 6, and the opposite sides are about 1.4, 2.8 and 4.2. Each opposite side is about 0.70 times its adjacent side.
:::

A drawing gives a ratio to one or two digits. In the next section the calculator gives it to many digits, but the idea is the same.

## Heights from shadows

The rays of the sun are parallel. So at one moment the sun makes the same angle with the ground everywhere near us: the angles are corresponding angles at the parallel rays. An upright stick and its shadow make a right triangle with this angle, and so does a tree and its shadow.

::: example ex:rtt-shadow (The height of a tree)
We answer the question at the start of the section. In @fig:rtt-shadow, the stick and its shadow make a right triangle with the angle $\alpha$ of the sun at the end of the shadow. The tree and its shadow make another right triangle with the same angle $\alpha$. For the angle $\alpha$, the height is the opposite side and the shadow is the adjacent side. By @thm:rtt-ratios,
$$ \frac{h}{12} = \frac{1.5}{2} = 0.75, \qquad \text{so} \qquad h = 0.75 \cdot 12 = 9 . $$
The tree is 9 m tall. We did not need to know the angle $\alpha$. We only needed to know that it is the same in both triangles.
:::

::: figure fig:rtt-shadow {fig=s19-rtt-shadow width=1}
A stick 1.5 m tall casts a shadow 2 m long. A tree casts a shadow 12 m long at the same moment. The parallel rays of the sun make the same angle $\alpha$ with the ground in both right triangles.
:::

Thales of Miletus is said to have measured the height of a pyramid in this way, more than 2,500 years ago. The notes at the end of the chapter tell the story.

::: check chk:rtt-sides
1. The triangle $PQR$ has a right angle at $Q$. Name its hypotenuse, the side opposite the angle $P$, and the side adjacent to the angle $R$.
2. A pole 2 m tall casts a shadow 3 m long. At the same moment a building casts a shadow 27 m long. How tall is the building?
3. Two right triangles have an equal acute angle $A$. In the first, the side opposite $A$ is 3 and the hypotenuse is 4. In the second, the hypotenuse is 10. Find the side opposite $A$ in the second triangle.
:::
