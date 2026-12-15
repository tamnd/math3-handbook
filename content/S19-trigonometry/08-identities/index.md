---
title: '$\sin^2 x + \cos^2 x = 1$ and other identities'
---

Take any real number $t$, for example $t = 2.4$. A calculator gives $\sin 2.4 \approx 0.6755$ and $\cos 2.4 \approx -0.7374$. The squares are about $0.4563$ and $0.5437$, and their sum is 1. Try $t = 100$ or $t = -7.3$, and the sum of the squares is 1 again. @fig:idn-opening shows why. The point $P(t) = (\cos t, \sin t)$ lies on the unit circle, so its distance from the origin is 1.

::: figure fig:idn-opening {fig=s19-idn-opening width=0.45}
The point $P(t)$ on the unit circle and the right triangle with the legs $|\cos t|$ and $|\sin t|$ and the hypotenuse 1.
:::

In Chapter 1 we proved $\sin^2 A + \cos^2 A = 1$ for acute angles with the theorem of Pythagoras. In this chapter we prove it for every real number, and we use it. From one of the values $\sin t$, $\cos t$ and $\tan t$ and the quadrant we find the other two. We learn what an identity is, how to prove one, and how a few numbers can show that an equation is not an identity. Then we simplify expressions, find the range of $\sin^4 x + \cos^4 x$, and remove the parameter from a curve.

::: note {for=teachers}
Section 1 proves the Pythagorean identity from the distance formula and derives $1 + \tan^2 t = \frac{1}{\cos^2 t}$. Section 2 finds the other values from one value and the quadrant. Section 3 defines a trigonometric identity with its domain, and contrasts a proof with a check of values. Section 4 uses identities to simplify, to find ranges and to eliminate a parameter. The most common error is to start from the equation to be proved and reach a true statement. Ask students to write each proof as a chain of equal expressions from one side to the other.
:::

## Goals

After this chapter you can:

1. prove $\sin^2 t + \cos^2 t = 1$ and $1 + \tan^2 t = \frac{1}{\cos^2 t}$ for all real numbers $t$ where they are defined;
2. find $\cos t$ and $\tan t$ from $\sin t$ and the quadrant of $t$, and the same for any one of the three values;
3. explain what a trigonometric identity is, including its domain;
4. prove an identity by a chain of equal expressions, and disprove an equation with one value;
5. simplify trigonometric expressions and remove the parameter $t$ from $x = a\cos t$, $y = b\sin t$.

## What you need

From Chapter 6 you need the sine, the cosine and the tangent of a real number (@def:rad-trig) and the symmetry rules of @prop:rad-symmetry. From Chapter 5 you need the signs of the sine and the cosine in the four quadrants. From Chapter 7 you need the graphs of the sine and the cosine. From Chapter 1 you need the convention $\sin^2 t = (\sin t)^2$. From S16 you need the distance formula @eq:pyt-distance, and from S11 the meaning of an [[identity]] (@def:how-identity).
