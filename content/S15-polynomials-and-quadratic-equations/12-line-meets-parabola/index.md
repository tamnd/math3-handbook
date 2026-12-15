---
title: "A line meets a parabola: systems with a quadratic"
---

A ball leaves a hand at the height 2 m. It flies along the path $y = 2 + x - 0.1x^2$, where $x$ is the distance along the ground and $y$ is the height, both in metres. A straight ramp starts at the foot of the thrower and rises along the line $y = 0.4x + 0.4$. Where does the ball hit the ramp?

At the point of impact, the ball and the ramp have the same height for the same $x$. So we need the numbers $x$ and $y$ that satisfy both equations together:
$$ 2 + x - 0.1x^2 = 0.4x + 0.4. $$
Multiply by $-10$ and collect all terms on one side: $x^2 - 6x - 16 = 0$, that is, $(x - 8)(x + 2) = 0$. The roots are $8$ and $-2$. The ramp starts at $x = 0$, so the root $-2$ is not a point of the ramp. The ball hits the ramp at $x = 8$, at the height $0.4 \cdot 8 + 0.4 = 3.6$ m (@fig:sys-opening).

::: figure fig:sys-opening {fig=s15-sys-opening width=0.8}
The path $y = 2 + x - 0.1x^2$ of the ball and the ramp $y = 0.4x + 0.4$ for $x \ge 0$. They meet at $(8, 3.6)$. The dashed parts continue both graphs to the left. There they meet a second time, at $(-2, -0.4)$, but this point is not on the ramp.
:::

In S14 you solved systems of two linear equations. Each equation was a line, and the solution was the point where the lines meet. In this chapter one of the two equations is quadratic. The method of substitution of S14 still works, and it gives a quadratic equation. The discriminant of this equation tells how many points the line and the parabola have in common. When there is exactly one point, the line touches the parabola: it is a tangent. With Vieta's formulas of Chapter 11 we also solve systems such as $x + y = 5$, $xy = 6$.

::: note {for=teachers}
Section 1 solves systems with one linear and one quadratic equation by substitution. Section 2 counts the common points of a line and a parabola with the discriminant. Section 3 defines the tangent of a parabola as a line with exactly one common point, not parallel to the axis, and finds its slope from the double root. Section 4 solves symmetric systems with the sum and the product. Section 5 intersects two parabolas. The chapter uses all the tools of the volume, so it is also a review. The common errors are to find $x$ and forget $y$, to compute $y$ from the wrong equation, and to lose the second solution $(y, x)$ of a symmetric system. The tangent prepares the derivative of N1; we find it here with algebra only.
:::

## Goals

After this chapter you can:

1. solve a system of one linear and one quadratic equation by substitution, and check the solutions in both equations;
2. tell with the discriminant whether a line meets a parabola in two points, in one point or in no point;
3. find the tangent of a parabola at a given point, and the tangents through a given point;
4. solve symmetric systems in $x + y$ and $xy$ with Vieta's formulas;
5. find the common points of two parabolas, and of a line and a circle $x^2 + y^2 = r^2$.

## What you need

From S14 you need lines $y = mx + n$ with the slope $m$, and the method of substitution for a system of two linear equations (S14, Chapters 3 and 7). From Chapter 6 you need the zero-product property (@thm:zp-zero-product) and the fact that a quadratic equation has at most two roots (@prop:zp-at-most-two). From Chapter 8 you need the discriminant and the number of roots (@thm:qf-discriminant) and the double root (@def:qf-double-root). From Chapter 9 you need the parabola (@def:par-parabola). From Chapter 11 you need the numbers with a given sum and product (@prop:vieta-converse).
