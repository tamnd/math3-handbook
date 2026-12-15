---
title: "Angles of elevation and depression"
---

To find the height of a tree, stand at a known distance from it and measure one angle. In this section we name the angles that we measure, and we build a simple instrument to measure them.

## Looking up and looking down

The line from the eye of an observer to an object is the line of sight. The horizontal line through the eye is level with the ground. When the object is higher than the eye, the observer looks up. When it is lower, the observer looks down.

::: definition def:hgt-elevation (Angle of elevation and angle of depression)
Let $E$ be the eye of an observer and $T$ an object. If $T$ is above the horizontal line through $E$, the angle between this horizontal line and the line of sight $ET$ is the **angle of elevation** of $T$ from $E$. If $T$ is below the horizontal line, this angle is the **angle of depression** of $T$ from $E$.
:::

Both angles are measured from the horizontal, never from the vertical. Both are between $0^\circ$ and $90^\circ$. @fig:hgt-elevation shows both of them.

::: figure fig:hgt-elevation {fig=s19-hgt-elevation width=1}
(a) An eye 1.6 m above the ground sees the top of a tree 25 m away at the elevation $32^\circ$. (b) From the top $C$ of a cliff 80 m high, the angle of depression of a boat $B$ is $12^\circ$. From the boat, the angle of elevation of $C$ is also $12^\circ$.
:::

::: example ex:hgt-tree (The height of a tree)
A person stands 25 m from a tree on level ground and sees its top at the angle of elevation $32^\circ$. The eye of the person is 1.6 m above the ground. How tall is the tree?

Look at @fig:hgt-elevation (a). The horizontal line through the eye meets the tree 1.6 m above the ground. The right triangle above this line has the angle $32^\circ$ and the adjacent side 25 m. Its opposite side is $25 \tan 32^\circ \approx 15.62$ m. The tree is about $15.62 + 1.6 = 17.22$ m tall.
:::

::: pitfall pit:hgt-eye (The height of the eye)
The angle is measured at the eye, not at the feet. So the right triangle starts at the height of the eye, and you must add this height at the end. If you forget it in @ex:hgt-tree, the answer is 1.6 m too small.
:::

## Elevation and depression are equal

::: proposition prop:hgt-equal (Elevation and depression)
Let $A$ and $B$ be two points, with $A$ higher than $B$. The angle of depression of $B$ from $A$ equals the angle of elevation of $A$ from $B$.
:::

::: proof
The horizontal lines through $A$ and through $B$ lie in one vertical plane with the line $AB$, and they are parallel. The line $AB$ crosses both of them. The angle of depression at $A$ and the angle of elevation at $B$ are alternate angles at these parallel lines, as in @fig:hgt-elevation (b). So they are equal (@thm:pll-parallel-alternate).
:::

So when a problem gives an angle of depression from a high point, you may put the same angle at the low point, inside the right triangle.

::: example ex:hgt-cliff (A boat seen from a cliff)
From the top of a cliff 80 m above the sea, the angle of depression of a boat is $12^\circ$. How far is the boat from the foot of the cliff?

By @prop:hgt-equal, the elevation of the top of the cliff from the boat is $12^\circ$. In the right triangle with the vertical side 80 m, the side adjacent to $12^\circ$ is the distance $x$. So $\tan 12^\circ = \frac{80}{x}$, and $x = \frac{80}{\tan 12^\circ} \approx 376.4$ m.
:::

::: example ex:hgt-sun (The elevation of the sun)
A building 30 m tall casts a shadow 45 m long on level ground. The ray of the sun past the top of the building ends at the end of the shadow. So the elevation $\alpha$ of the sun has $\tan \alpha = \frac{30}{45} = \frac23$, and $\alpha \approx 33.69^\circ$.
:::

## A protractor and a thread

You can measure an angle of elevation with a protractor, a thread and a small weight. Fix the thread at the centre of the protractor, and hang the weight on it. Look along the straight edge of the protractor at the top of the tree. The thread hangs vertically. Read the angle between the thread and the $90^\circ$ mark of the protractor (@fig:hgt-clinometer). An instrument of this kind is a clinometer.

::: figure fig:hgt-clinometer {fig=s19-hgt-clinometer width=0.55}
A protractor tilted along the line of sight at the angle $\alpha$ above the horizontal. The thread hangs vertically from the centre. The thread and the $90^\circ$ mark make the same angle $\alpha$.
:::

Why does it work? The $90^\circ$ mark is perpendicular to the straight edge, and the thread is perpendicular to the horizontal. Turn the straight edge and the $90^\circ$ mark together by the angle $\alpha$ from the horizontal. The $90^\circ$ mark then makes the angle $\alpha$ with the vertical. So the angle between the thread and the mark is the elevation. On most protractors you read the number on the scale where the thread crosses it. This number is $90^\circ - \alpha$ or $90^\circ + \alpha$, so subtract $90^\circ$ or subtract it from $90^\circ$.

A hand-made clinometer measures to about one degree. Section 2 shows how such an error changes the result.

::: check chk:hgt-elevation
1. From a point 40 m from the foot of a flagpole, the elevation of its top is $27^\circ$. The eye is 1.5 m above the ground. How tall is the flagpole?
2. A pilot at the height 1200 m sees an airport at the angle of depression $8^\circ$. How far is the plane from the airport, measured along the ground?
3. The angle of elevation of the sun is $45^\circ$. How long is the shadow of a pole 3 m tall?
:::
