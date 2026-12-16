---
title: "How much area is under a curve? Adding rectangles"
---

Draw the unit square, with corners $(0, 0)$ and $(1, 1)$, and the parabola $y = x^2$ inside it. The parabola cuts the square into two pieces. How much of the square lies under the parabola? The diagonal $y = x$ lies above the parabola, so the region under the parabola is smaller than the triangle under the diagonal, whose area is $\frac12$. But how much smaller? No formula from school gives the area of a region with a curved side, except for the circle, and even there the formula needed a limit. Archimedes answered this question more than two thousand years ago. The answer is exactly $\frac13$, and this chapter shows why.

::: figure fig:are-opening {fig=s24-are-opening width=0.42}
The parabola $y = x^2$ in the unit square. The region under it is shaded, and the dashed diagonal cuts the square in half. What is the shaded area?
:::

@fig:are-opening shows the question. The idea of the answer is old and plain: cut the region into thin strips, replace each strip by a rectangle, and add the areas of the rectangles. The sum is not the area, but it comes close, and the thinner the strips, the closer it comes. With the formulas for sums of squares and cubes from S20 and the limits of Chapter 8, we turn "comes close" into an exact value. The same sums compute a distance from a speedometer, and the number $\ln 2$.

::: note {for=teachers}
@sec:are-rectangles defines the left and right sums, shows that they enclose the area of an increasing function, and proves that their gap is $\frac{(f(b) - f(a))(b - a)}{n}$. @sec:are-sums uses the sums of squares and cubes of S20 and the squeeze of Chapter 8 to find the areas under $x^2$ and $x^3$ exactly. It proves the theorem of Archimedes on the parabolic segment and finds the area under $\frac1x$ from 1 to 2 as $\ln 2$. @sec:are-midpoint-trapezoid compares the midpoint and trapezoid sums, whose errors shrink like $\frac{1}{n^2}$. @sec:are-distance reads the area under a velocity graph as a distance and introduces signed area. @sec:are-area-function lets the right end move, and shows that the slope of the area function is the height of the curve. The chapter never uses the words "integral" or "antiderivative": that is the work of N1. We take for granted that a region bounded by a curve has an area, with the two properties of S3. The usual mistakes are to treat the left sum as a lower bound for every function and to count the ends of the trapezoid sum with full weight. Students also confuse the signed area with the total distance.
:::

## Goals

After this chapter you can:

1. compute the left and right sums of a function on an interval with $n$ strips, and bound the error of each for an increasing or a decreasing function;
2. find the exact areas under $x$, $x^2$ and $x^3$ as limits of sums, and prove the theorem of Archimedes on the area of a parabolic segment;
3. compute midpoint and trapezoid sums, and explain why their errors shrink much faster than those of the left and right sums;
4. find a distance from a velocity graph or a table, and tell the signed area from the total area;
5. describe the area function of a curve, and explain why its slope at $x$ is the height of the curve at $x$.

## What you need

From S3 you need [[area|area]], with the rule that a region inside another has no more area and that the areas of pieces add up. From S9 you need [[speed|speed]] and [[distance-time-graph|distance-time graphs]]. From S7 you need the [[trapezoid|trapezoid]] and its area, the mean of the two parallel sides times the height. From S18 you need the [[natural-log|natural logarithm]] and the law of the product @thm:logl-product. From S20 you need [[sigma-notation|sigma notation]] @def:sig-sigma, the [[telescoping-sum|telescoping sum]] @thm:sig-telescope, the sum $1 + 2 + \dots + n$ in @prop:gau-first-n, the [[square-pyramidal-number|sum of squares]] @thm:sqc-squares and the sum of cubes @thm:sqc-cubes. From Chapter 8 you need the [[limit-of-sequence-school|limit of a sequence]] @def:sql-limit, the rules @thm:sql-rules and the squeeze @thm:sql-squeeze.
