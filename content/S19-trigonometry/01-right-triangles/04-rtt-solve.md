---
title: "Solving a right triangle"
---

We can now answer the question of the ladder. The ladder is the hypotenuse, 5 m long, and the height on the wall is the side opposite the angle $70^\circ$. So the height is $5 \sin 70^\circ$. In this section we find all the parts of a right triangle in this way, and we also go backwards: from the sides to the angles.

## What it means to solve a triangle

A triangle has six parts: three sides and three angles. To **solve a triangle** is to find all six parts from the parts that are given. For a right triangle, one angle is $90^\circ$. Two more parts fix the triangle if at least one of them is a side:

1. one side and one acute angle, or
2. two sides.

Two acute angles do not fix a right triangle. All right triangles with the angles $40^\circ$ and $50^\circ$ are similar, but they can have any size.

## A side and an angle

When an acute angle $A$ is given, the other acute angle is $90^\circ - A$. For the sides we use the rules of Section 2: the opposite side is $c \sin A$, the adjacent side is $c \cos A$, and the opposite side is the adjacent side times $\tan A$.

::: example ex:rtt-ladder (The ladder)
A ladder 5 m long makes the angle $70^\circ$ with the ground, as in @fig:rtt-opening. The hypotenuse is $c = 5$. The height on the wall is the side opposite $70^\circ$, and the distance from the wall to the foot of the ladder is the adjacent side:
$$ h = 5 \sin 70^\circ \approx 5 \cdot 0.9397 \approx 4.70 \text{ m}, \qquad d = 5 \cos 70^\circ \approx 1.71 \text{ m} . $$
The angle at the top of the ladder is $90^\circ - 70^\circ = 20^\circ$. Check with the theorem of Pythagoras: $4.698^2 + 1.710^2 \approx 22.07 + 2.92 = 24.99 \approx 25 = 5^2$.
:::

Choose the ratio that contains the side you know and the side you want. If you know the adjacent side and want the opposite side, use the tangent. If you know the hypotenuse, use the sine or the cosine.

::: example ex:rtt-roof (A roof)
A roof rises at the angle $32^\circ$, and its horizontal half-width is 4.5 m. How high is the ridge above the top of the walls, and how long is a rafter?

The half-width is the side adjacent to $32^\circ$. The height is opposite, so $h = 4.5 \tan 32^\circ \approx 4.5 \cdot 0.6249 \approx 2.81$ m. The rafter is the hypotenuse $c$, with $4.5 = c \cos 32^\circ$, so $c = \frac{4.5}{\cos 32^\circ} \approx \frac{4.5}{0.8480} \approx 5.31$ m.
:::

## Two sides: finding an angle

When two sides are given, the third side comes from the theorem of Pythagoras, and a ratio of two sides gives the sine, the cosine or the tangent of an angle. Then we need the angle itself. By @cor:rtt-one-angle there is exactly one acute angle with a given sine between 0 and 1, so the question has one answer.

The calculator finds this angle with the second function of the sin button. In the same way, the second functions of the cos and tan buttons give the acute angle with a given cosine or tangent. The labels on these buttons use a notation that Chapter 11 explains. Here we use the buttons only to go from a ratio back to an angle.

::: example ex:rtt-ramp (A ramp)
A ramp for wheelchairs rises 0.5 m over a horizontal run of 6 m, as in @fig:rtt-ramp. Find its angle and its length.

The rise is opposite the angle $A$ of the ramp, and the run is adjacent. So $\tan A = \frac{0.5}{6} \approx 0.08333$. The second function of tan gives $A \approx 4.76^\circ$. The length is $\sqrt{6^2 + 0.5^2} = \sqrt{36.25} \approx 6.02$ m. Many building rules ask for a rise of at most 1 in 12, and this ramp has exactly this rise: $\frac{0.5}{6} = \frac{1}{12}$.
:::

::: figure fig:rtt-ramp {fig=s19-rtt-ramp width=0.9}
A ramp rises 0.5 m over a horizontal run of 6 m. Its angle $A$ has $\tan A = \frac{1}{12}$, so $A \approx 4.76^\circ$. The vertical scale is the same as the horizontal scale.
:::

::: example ex:rtt-isosceles (The angles of an isosceles triangle)
A triangle has the sides 10, 10 and 12. Find its angles and its area.

The height from the vertex between the two equal sides cuts the triangle into two right triangles with the hypotenuse 10 and a leg 6. The base angle $A$ has the adjacent side 6, so $\cos A = \frac{6}{10} = 0.6$ and $A \approx 53.13^\circ$. The angle at the top is $180^\circ - 2A \approx 73.74^\circ$. The height is $\sqrt{100 - 36} = 8$, so the area is $\frac12 \cdot 12 \cdot 8 = 48$.
:::

## Two pitfalls with the calculator

::: pitfall pit:rtt-mode (Degrees or radians)
A calculator measures angles in degrees or in radians, a unit of Chapter 6. In radian mode, the buttons sin and then 70 give about 0.774, not 0.940. The calculator gives no warning. Before each computation, check the mode with a value that you know: in degree mode, $\sin 30^\circ = 0.5$.
:::

::: pitfall pit:rtt-rounding (Round at the end)
Keep the full value in the calculator until the last step, and round only the answer. In @ex:rtt-ramp, the angle rounded to $4.8^\circ$ gives back the rise $6 \tan 4.8^\circ \approx 0.504$ m, not 0.5 m. A small error in an angle can make a large error in a long side.
:::

::: check chk:rtt-solve
1. A right triangle has the hypotenuse 20 and an acute angle $35^\circ$. Find its legs.
2. A right triangle has the legs 7 and 9. Find its acute angles.
3. A kite flies on a straight string 60 m long, at the angle $50^\circ$ to the ground. The hand that holds the string is 1.5 m above the ground. How high is the kite?
:::
