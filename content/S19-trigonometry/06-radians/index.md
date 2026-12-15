---
title: "Radians: angles measured by arcs"
---

A pendulum has a string of length 1 m. It swings $20^\circ$ to the right of the vertical, as in @fig:rad-opening. How far does the bob travel along its path? The path is an arc of a circle with the radius 1 m, and the angle is $\frac{20}{360}$ of a full turn. So the arc is $\frac{20}{360}$ of the circumference $2\pi$ m, which is $\frac{\pi}{9} \approx 0.349$ m.

::: figure fig:rad-opening {fig=s19-rad-opening width=0.4}
A pendulum with the length 1 m swings through $20^\circ$. The bob moves along the arc $s$ of a circle with the centre at the pivot.
:::

The answer has an awkward factor $\frac{2\pi}{360}$. It comes from the 360 degrees of a full turn, an old choice with no reason in geometry. In this chapter we measure an angle by the arc that it cuts from a circle with the radius 1. With this measure the pendulum of length 1 m swings through the angle 0.349, and the bob travels 0.349 m. The new unit is the radian. It makes the formulas for arcs, sectors and speeds of turning simple. It also turns the sine and the cosine into functions of real numbers, which we can draw in Chapter 7.

::: note {for=teachers}
Section 1 defines the radian measure of an angle as the arc on the unit circle, with the sign and the number of turns of Chapter 5. It gives the rule $180^\circ = \pi$ radians. Section 2 gives the arc $r\theta$, the sector $\frac12 r^2\theta$ and the speed $r\omega$ of a point on a turning wheel. Section 3 wraps the number line round the unit circle and defines $\sin t$ and $\cos t$ for every real number $t$. Section 4 proves $\sin x < x < \tan x$ for $0 < x < \frac{\pi}{2}$ with areas, and explains why $\sin x \approx x$ for small $x$. The most common error is a calculator in the wrong mode. Ask students to predict the sign and the size of each value before they press the button.
:::

## Goals

After this chapter you can:

1. explain what an angle of 1 radian is, and convert between degrees and radians;
2. find the length of an arc and the area of a sector from the radius and the angle in radians;
3. use the angular speed of a turning wheel to find the speed of a point on it;
4. find $\sin t$, $\cos t$ and $\tan t$ for real numbers $t$ such as $\frac{5\pi}{6}$, $-\frac{\pi}{4}$ and $7\pi$;
5. prove that $\sin x < x < \tan x$ for $0 < x < \frac{\pi}{2}$, and use $\sin x \approx x$ for small angles.

## What you need

From Chapter 5 you need the [[unit-circle|unit circle]], the point $P(\theta) = (\cos\theta, \sin\theta)$ of an angle in standard position (@def:uci-sin-cos), coterminal angles, and the rules of @thm:uci-symmetry. From S7 you need the circumference $2\pi r$ of a circle (@prop:circum-formula) and the area of a sector (@prop:disc-sector).
