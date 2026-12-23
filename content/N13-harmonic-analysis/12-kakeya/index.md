---
title: Besicovitch sets and the Kakeya problem
---

A needle of length $1$ lies in the plane. It moves until its two ends have changed places, so it points in every direction on the way. How small can the area of a region be in which it can do this?

@fig:hkk-opening shows three regions. A disc is not the best one, and a triangle is not either.

::: figure fig:hkk-opening {fig=n13-hkk-opening width=0.95}
The unit needle in a disc of diameter $1$, in an equilateral triangle of height $1$ and in the region inside a deltoid. The areas are $\frac\pi4 = 0.785$, $\frac{1}{\sqrt3} = 0.577$ and $\frac\pi8 = 0.393$.
:::

The answer is that the area can be as small as we like. There is even a set of area $0$ with a unit segment in every direction. Such sets are more than a curiosity. They show that the sharp cut of the frequencies to a disc is an unbounded operator on $L^p$ for each $p \ne 2$. This ends the question of Chapter 6 about the indicator function of a disc. In higher dimensions the question how small such sets can be leads to open problems.

## Goals

After this chapter you can:

- slide thin triangles together so that their union has a small area;
- construct a set of measure $0$ with a unit segment in every direction, and turn a needle in a small area;
- show that means over thin rectangles in all directions do not control a function;
- bound the Kakeya maximal function in the plane, and deduce that a Besicovitch set in the plane has dimension $2$;
- prove Fefferman's theorem that the ball is not a multiplier;
- find lower bounds for the dimension in $\mathbb{R}^n$, and say what is known and what is open.

## Prerequisites

You need Hausdorff measure and dimension from N6 (@def:haus-dimension, @prop:haus-countable-stability) and the box-counting dimension (@def:haus-box-dimension). From this book you need the maximal functions of Chapter 1, multipliers (@def:hml-lp-multiplier, @prop:hml-rules), the Hilbert transform (@ex:hht-half-line), and lists of functions (@thm:hlp-khinchin, @prop:hlp-marcinkiewicz-zygmund). Section 12.8 also uses the extension operator of Chapter 11.

The measure of a set $E \subseteq \mathbb{R}^n$ is $|E|$, and for $n = 2$ we call it the area. The surface measure of the unit sphere $S^{n-1}$ is $\sigma$. A direction is a unit vector $e \in S^{n-1}$, and a unit segment in the direction $e$ is a set $\{a + te : 0 \le t \le 1\}$. The indicator function of $E$ is $1_E$. The constants $c > 0$ and $C$ can change from line to line. They depend on $n$ and $p$ at most, unless the text says more.
