---
title: The addition formulas
---

From Chapter 2 we know the sine and the cosine of $30^\circ$, $45^\circ$ and $60^\circ$ exactly. The angle $75^\circ$ is $45^\circ + 30^\circ$. Can we find $\sin 75^\circ$ from the values for $45^\circ$ and $30^\circ$? The first guess is $\sin 45^\circ + \sin 30^\circ = \frac{\sqrt2}{2} + \frac12 \approx 1.21$. This guess is wrong, because a sine is never larger than 1. @fig:afm-opening shows the point of $75^\circ$ on the unit circle.

::: figure fig:afm-opening {fig=s19-afm-opening width=0.75}
The points of $30^\circ$, $45^\circ$ and $75^\circ$ on the unit circle. The height of the point of $75^\circ$ is $\sin 75^\circ \approx 0.966$. It is less than 1, and much less than $\sin 45^\circ + \sin 30^\circ \approx 1.21$.
:::

The sine of a sum is not the sum of the sines. But there is a rule for it, and for the cosine of a sum. These are the addition formulas. Most identities of trigonometry come from them: the formulas for double and half angles in Chapter 10, many steps in Chapter 12, and later the rules for complex numbers in S23 all come from them. In this chapter we prove the formulas from one fact: a turn about the centre of a circle does not change the length of a chord.

::: note {for=teachers}
Section 1 proves the formula for $\cos(a - b)$ for all angles at once, with the distance formula and a turn; there are no cases for the quadrants. Section 2 derives the other three formulas from it, with the values at $0$ and $\frac{\pi}{2}$, and checks the formula for $\sin(a + b)$ with a picture for acute angles. Section 3 gives the formula for $\tan(a + b)$ and the angle between two lines. Section 4 writes $a\sin x + b\cos x$ as one wave $R\sin(x + \varphi)$. The pitfall $\sin(a + b) = \sin a + \sin b$ is common; ask students to test each new formula with two angles whose values they know.
:::

## Goals

After this chapter you can:

1. prove the formula for $\cos(a - b)$ and derive from it the formulas for $\cos(a + b)$, $\sin(a + b)$ and $\sin(a - b)$;
2. find exact values such as $\sin 75^\circ$ and $\cos 15^\circ$;
3. use the formula for $\tan(a + b)$, and find the angle between two lines from their slopes;
4. write $a\sin x + b\cos x$ as $R\sin(x + \varphi)$, and find its largest and smallest values.

## What you need

From Chapter 2 you need the exact values of the sine and the cosine of $30^\circ$, $45^\circ$ and $60^\circ$. From Chapter 5 you need the point of an angle on the unit circle: the angle $\theta$ has the point $(\cos\theta, \sin\theta)$. A turn about the origin through the angle $\varphi$ takes the point of $\theta$ to the point of $\theta + \varphi$. Chapter 5 also gives the line through the origin with the angle $\theta$ the slope $\tan\theta$. From Chapter 6 you need radians, and from Chapter 8 you need $\sin^2\theta + \cos^2\theta = 1$. From S16 you need the distance formula @eq:pyt-distance, and from S12 the fact that a turn is a rigid motion, so it keeps all distances (@def:mov-rigid).
