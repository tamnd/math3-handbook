---
title: "Two angles and one distance"
---

In @ex:hgt-tree we could walk to the foot of the tree and measure the distance. The tower of @fig:hgt-opening stands across a river, so its foot is out of reach. One angle is not enough then: a low tower near the river and a tall tower far from it can give the same angle. We need a second measurement.

## Walking back along a line

Measure the elevation of the top from two points $A$ and $B$ on one line with the foot, and measure the distance $AB$ (@fig:hgt-two-angles). The nearer point $B$ gives the larger angle.

::: figure fig:hgt-two-angles {fig=s19-hgt-two-angles width=0.85}
The top $P$ of a height $h$, with the foot $F$ on level ground. The points $A$ and $B$ are on one line with $F$, and $AB = d$. From $A$ the elevation of $P$ is $\alpha$, and from $B$ it is $\beta$, with $\alpha < \beta$.
:::

::: proposition prop:hgt-two-angles (A height from two angles)
In @fig:hgt-two-angles, with $0^\circ < \alpha < \beta < 90^\circ$,
$$ h = \frac{d \tan \alpha \tan \beta}{\tan \beta - \tan \alpha} . $$ {#eq:hgt-two-angles}
:::

::: proof
The triangles $AFP$ and $BFP$ have the right angle at $F$ and the common side $FP = h$. In $BFP$, $\tan \beta = \frac{h}{FB}$, so $FB = \frac{h}{\tan \beta}$. In $AFP$, $FA = \frac{h}{\tan \alpha}$ in the same way. Since $B$ is between $A$ and $F$, $FA - FB = d$:
$$ \frac{h}{\tan \alpha} - \frac{h}{\tan \beta} = d, \qquad h \cdot \frac{\tan \beta - \tan \alpha}{\tan \alpha \tan \beta} = d . $$
Since $\alpha < \beta$, $\tan \alpha < \tan \beta$ (@prop:rtt-increasing), so we may divide by $\tan \beta - \tan \alpha$. This gives the formula.
:::

You do not need to remember @eq:hgt-two-angles. In a problem, write the two equations $FA = \frac{h}{\tan \alpha}$ and $FB = \frac{h}{\tan \beta}$, and solve them. The proof shows the way.

::: example ex:hgt-thirty (The angles 30° and 60°)
From $A$ the elevation of the top of a tower is $30^\circ$. After a walk of 20 m toward the tower, it is $60^\circ$. Then
$$ h = \frac{20 \cdot \frac{\sqrt3}{3} \cdot \sqrt3}{\sqrt3 - \frac{\sqrt3}{3}} = \frac{20}{\frac{2\sqrt3}{3}} = 10\sqrt3 \approx 17.32 \text{ m}. $$
This is @ex:spa-two-angles of Chapter 2, where we found the same answer with an isosceles triangle.
:::

::: example ex:hgt-river (The width of a river)
A tree stands on the far bank of a river. From a point $B$ on the near bank, opposite the tree, the elevation of its top is $40^\circ$. From a point $A$ 15 m farther from the river, on the same line, it is $28^\circ$. Find the height of the tree and the width of the river.

By @eq:hgt-two-angles with $d = 15$, $\alpha = 28^\circ$ and $\beta = 40^\circ$,
$$ h = \frac{15 \tan 28^\circ \tan 40^\circ}{\tan 40^\circ - \tan 28^\circ} \approx \frac{15 \cdot 0.5317 \cdot 0.8391}{0.3074} \approx 21.77 \text{ m}. $$
The width of the river is $FB = \frac{h}{\tan 40^\circ} \approx 25.95$ m. We used the whole value of $h$ in this step, not the rounded one.
:::

## Two angles from one point

Sometimes the two angles are measured from one point, at two objects one above the other.

::: example ex:hgt-flagpole (A flagpole on a building)
A flagpole stands on the roof of a building. From a point 40 m from the building, the elevation of the top of the building is $35^\circ$, and the elevation of the top of the flagpole is $41^\circ$. How long is the flagpole?

Both tops are above the same foot, at the horizontal distance 40 m. The top of the building is $40 \tan 35^\circ$ above the eye, and the top of the pole is $40 \tan 41^\circ$ above the eye. The pole is the difference:
$$ 40 (\tan 41^\circ - \tan 35^\circ) \approx 40 (0.8693 - 0.7002) \approx 6.76 \text{ m}. $$
The height of the eye does not matter here, since it cancels.
:::

## How errors in the angles spread

A clinometer measures an angle to about one degree. How large is the error in the height? Take @ex:hgt-river and change only the angle at $A$.

| $\alpha$ | $27^\circ$ | $28^\circ$ | $29^\circ$ |
|---|---|---|---|
| $h$ (m) | 19.46 | 21.77 | 24.50 |

An error of one degree changes the height by more than 10 %. The reason is in the denominator of @eq:hgt-two-angles. The difference $\tan \beta - \tan \alpha$ is small when the two angles are close, and a small error in a small number is a large error in its quotient.

::: pitfall pit:hgt-close-angles (Points too close together)
If $A$ and $B$ are close together, the two angles are almost equal, and the result is unreliable. Choose the points so that the angles differ by $10^\circ$ or more. Measure each angle several times and use the mean.
:::

::: check chk:hgt-two-angles
1. From $A$ the elevation of a cliff top is $20^\circ$, and from $B$, 50 m nearer, it is $35^\circ$. Find the height of the cliff.
2. In @fig:hgt-two-angles, find the distance $AF$ with $d$, $\alpha$ and $\beta$.
3. A statue 3 m tall stands on a column. From a point on the ground, the elevation of the top of the statue is $50^\circ$ and the elevation of its foot is $45^\circ$. How far is the point from the column?
:::
