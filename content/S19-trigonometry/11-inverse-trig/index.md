---
title: Inverse trigonometric functions
---

A ladder of length 5 m leans on a wall, and its top is 4 m above the ground. What angle does it make with the ground? The sine of the angle is $\frac45 = 0.8$, so we need the angle whose sine is $0.8$. A calculator has a button for this, often with the label $\sin^{-1}$. It gives $53.13^\circ$.

But $\sin 126.87^\circ$ is also $0.8$, and so is the sine of every angle $53.13^\circ + 360^\circ k$ and $126.87^\circ + 360^\circ k$. @fig:atr-opening shows the same thing for the value $\frac12$. The line $y = \frac12$ meets the sine wave infinitely often. So the question "which angle has the sine $0.8$?" has infinitely many answers, and the calculator chooses one of them.

::: figure fig:atr-opening {fig=s19-atr-opening width=1}
The graph of $y = \sin x$ and the line $y = \frac12$. The line meets the wave at infinitely many points. Only one of them lies on the coloured part, over the interval from $-\frac{\pi}{2}$ to $\frac{\pi}{2}$: the point with $x = \frac{\pi}{6}$.
:::

In this chapter we see which answer the calculator chooses, and why. As in S17, we make a function one-to-one by cutting its domain down, and then we invert it. This gives three new functions: the arcsine, the arccosine and the arctangent. They turn a value of the sine, the cosine or the tangent back into an angle.

::: note {for=teachers}
Section 1 defines the arcsine with the restriction of S17 and introduces the principal value. Section 2 does the same for the cosine and the tangent. Section 3 proves $\arcsin x + \arccos x = \frac{\pi}{2}$ and finds compositions such as $\cos(\arcsin x)$ with a right triangle. Section 4 adds arctangents with the formula of Chapter 9 and ends with the formula of Machin for $\pi$. The book writes $\arcsin x$ and mentions $\sin^{-1}$ only as a label on calculator buttons; see the note on this error in the front matter. The rule $\arcsin(\sin x) = x$ fails outside $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$, and students should test it with $x = \frac{5\pi}{6}$.
:::

## Goals

After this chapter you can:

1. define $\arcsin$, $\arccos$ and $\arctan$, and give their domains, ranges and graphs;
2. find exact values such as $\arcsin\left(-\frac12\right)$ and $\arccos\left(-\frac{\sqrt3}{2}\right)$, and use a calculator for the others;
3. use the cancel rules with care, and find values such as $\cos\left(\arcsin\frac35\right)$ with a right triangle;
4. add two arctangents with the formula for $\tan(a + b)$, and prove that $\arctan\frac12 + \arctan\frac13 = \frac{\pi}{4}$.

## What you need

From S17 you need inverse functions (@def:finv-inverse), the cancel rules (@prop:finv-cancel), the restriction of a function to a smaller domain (@def:finv-restriction) and the mirror in the line $y = x$ (@thm:finv-mirror). From Chapter 2 you need the exact values for $30^\circ$, $45^\circ$ and $60^\circ$. From Chapters 5 and 6 you need the point $(\cos\theta, \sin\theta)$ and radians. From Chapter 7 you need the graphs of the sine, the cosine and the tangent. The sine increases on $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ (@prop:wav-increasing) and takes every value from $-1$ to 1 (@prop:wav-range). The cosine decreases on $[0, \pi]$ (@exr:wav-cos-decreasing). The tangent increases on $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ and takes every real value there (@thm:wav-tangent). From Chapter 8 you need the rule $\sin^2\theta + \cos^2\theta = 1$. From Chapter 9 you need the formula for $\tan(a + b)$ (@thm:afm-tangent), and from Chapter 10 the double angle formulas (@thm:dha-double). One example uses the law of cosines of Chapter 4.
