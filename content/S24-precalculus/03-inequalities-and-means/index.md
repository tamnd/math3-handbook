---
title: "Inequalities: absolute values and the mean inequality"
---

A rope of length 20 metres marks out a rectangle on the ground. If the sides are 1 and 9, the area is 9 square metres. With the sides 2 and 8 it is 16, with 3 and 7 it is 21, with 4 and 6 it is 24, and with 5 and 5 it is 25. The areas grow toward the square. But the sides need not be whole numbers. Could the sides 4.9 and 5.1, or some sides that nobody has tried, give more than 25? A table cannot settle this, because there are infinitely many rectangles. We need a proof that holds for all of them at once.

::: figure fig:ieq-opening {fig=s24-ieq-opening width=0.95}
Rectangles with the perimeter 20. Left: the rectangles 2 by 8, 5 by 5 and 8 by 2 drawn from one corner. Their far corners lie on the line $x + y = 10$, and the square (shaded) has the area 25. Right: the area $A = x(10 - x)$ against the side $x$. The dots are the rectangles with whole sides, and the top of the curve is at $(5, 25)$.
:::

@fig:ieq-opening shows the question in two ways. This chapter proves that no rectangle with the perimeter 20 beats the square, and it proves much more. An inequality is a statement about infinitely many numbers at once, and this chapter collects the tools that prove such statements: the rules of order, absolute values, the triangle inequality and the mean inequality. In Chapters 8 to 12 these tools say how close a number is to its target, and that is the language of calculus.

::: note {for=teachers}
@sec:ieq-rules proves the rules of order from one idea, that $a < b$ means $b - a > 0$, and uses them to estimate sums, differences, products and quotients. @sec:ieq-absolute reads $|x - a| < r$ as a distance and solves the inequalities with one or two absolute values. @sec:ieq-triangle proves $|a + b| \le |a| + |b|$ and uses it to bound $|x^2 - 4|$ when $x$ is close to 2, the first estimate of the kind that limits need. @sec:ieq-am-gm proves the mean inequality for two, three and four numbers, with two pictures. @sec:ieq-optimize finds the largest box, the cheapest can and the shortest fence without a graph. The usual mistakes are to subtract two inequalities and to multiply by an expression of unknown sign. Students also write $-2 > x + 1 > 2$ for an inequality that splits into two parts, and use the mean inequality when the product is not constant. Ask students for the equality case each time: it shows whether a bound can be reached.
:::

## Goals

After this chapter you can:

1. prove the rules for adding, multiplying, squaring and inverting inequalities, and use them to estimate an expression;
2. solve inequalities with one or two absolute values, and write an interval as $|x - c| \le r$;
3. prove the triangle inequality $|a + b| \le |a| + |b|$ and its reverse form, and use them to bound an expression near a point;
4. prove the mean inequality for two, three and four numbers, and say when equality holds;
5. find the largest or the smallest value of a quantity with the mean inequality, without a graph.

## What you need

From S11 you need [[inequality|inequalities]], the [[linear-inequality|linear inequalities]] and the [[double-inequality|double inequalities]]. From S10 you need the [[absolute-value-as-distance|absolute value]] as a distance, and from S12 the [[square-root|square root]] and the [[triangle-inequality|triangle inequality]] for the sides of a triangle. From S15 you need the fence problems of @sec:mm-fences. From S17 you need the [[absolute-value-function|absolute value function]], [[interval-of-numbers|intervals]], [[sign-chart|sign charts]], [[equivalent-inequalities|equivalent inequalities]] and the [[geometric-mean|geometric mean]]. From @sec:new-from-old you need the sum $x + \frac{1}{x}$ of @sec:nfo-sums-products.
