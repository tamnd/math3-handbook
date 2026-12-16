---
title: "How steep is a curve? Slopes of secant lines"
---

How steep is the graph of $y = 2^x$ at the point $(0, 1)$? A line has one slope everywhere, but this curve gets steeper as it goes to the right. The line from $(0, 1)$ to $(1, 2)$ has the slope 1, and the line from $(-1, \frac12)$ to $(0, 1)$ has the slope $\frac12$. The curve at $(0, 1)$ should be steeper than the second line and less steep than the first. Move the second point closer: the line from $(0, 1)$ to $(0.1, 2^{0.1})$ has the slope $0.7177$, and the line from $(-0.1, 2^{-0.1})$ to $(0, 1)$ has the slope $0.6697$. With $h = \pm 0.001$ the two slopes are $0.6934$ and $0.6929$. Is there one number between all of them, and can we find it without a calculator?

::: figure fig:sec-opening {fig=s24-sec-opening width=0.85}
The graph of $y = 2^x$ near $(0, 1)$, with the lines from $(0, 1)$ to the points of the graph at $x = 1$ and at $x = -1$, of slopes 1 and $\frac12$. The dashed line through $(0, 1)$ has the slope $0.693$. It lies between the two others and touches the curve at $(0, 1)$.
:::

@fig:sec-opening shows the two lines and a third line between them that touches the curve. A line through two points of a curve is a secant line, and its slope is the change in height divided by the change in $x$. The slope of the curve at a point is the number that the slopes of the secants approach as the second point comes close to the first. Chapter 8 gave this "approach" an exact meaning for sequences, and here we use it with the steps $h = \frac1n$. The same idea gives the speed of a car at one moment, the growth of a population at one time, and the steepness of every graph of @sec:twelve-functions. At the end of the chapter, each function has a second function beside it, the slope function, which tells how steep the first one is at each point.

::: note {for=teachers}
@sec:sec-average-rate defines the average rate of change of a function over an interval, and reads it as the slope of a secant line. The rate has units: metres per second for a moving car, people per year for a town. @sec:sec-shrinking shrinks the step $h$, makes tables of secant slopes from both sides, and defines the slope of a curve at a point with the limits of sequences from @sec:sequence-limits. It also shows that the graph of $|x|$ has no slope at its corner. @sec:sec-powers finds the slopes of $x^n$ with the binomial theorem of S21, and of $\frac1x$ and $\sqrt x$ with a conjugate. @sec:sec-exp-sin finds the slope of $e^x$ at 0 from the chords of S18 and the slope of $\sin x$ at 0 from @thm:nfo-sinc. It moves them to every point with the laws of exponents and the addition formulas. @sec:sec-slope-function collects the slopes into slope functions, sketches a slope function from a graph, and shows that the slope is 0 at a peak and at a valley. Two usual mistakes are to put $h = 0$ into a secant slope and get $\frac00$, and to trust a table from one side only. Two more are to average two rates instead of dividing the total change by the total time, and to work in degrees. We keep the plain word slope: N1 gives the idea its formal name, with the limits of functions. A spreadsheet makes the tables quick.
:::

## Goals

After this chapter you can:

1. compute the average rate of change of a function over an interval, give it units, and draw the secant line whose slope it is;
2. make a table of secant slopes from both sides of a point, and decide from the table and from algebra whether the curve has a slope there;
3. prove that the slope of $y = x^n$ at $x = a$ is $n a^{n-1}$, and find the slopes of $\frac1x$, $\sqrt x$ and of sums of such functions;
4. find the slopes of $e^x$, $2^x$, $\sin x$ and $\cos x$ at every point;
5. write and sketch the slope function of a function, and use the zeros of the slope function to find peaks and valleys.

## What you need

From S9 you need [[average-speed|average speed]]. From S14 you need the [[slope-of-line|slope]] of a line and its [[point-slope-form|point-slope form]]. From S15 you need the [[laws-of-exponents|laws of exponents]], the [[difference-of-squares|difference of two squares]] with [[conjugate-surd|conjugate surds]], and the tangent of a parabola with @prop:sys-tangent-slope. From S16 you need the [[secant-line|secant]] of a circle. From S17 you need the [[absolute-value-function|absolute value function]]. From S18 you need the [[natural-exponential|natural exponential function]], its chords @prop:enum-chord, the rule of order @prop:rexp-order-real and the [[natural-log|natural logarithm]]. From S19 you need [[radian|radians]] and the [[addition-formulas|addition formulas]]. From S21 you need the [[binomial-theorem-school|binomial theorem]]. From this book you need the squeeze for $\frac{\sin x}{x}$ in @thm:nfo-sinc, the velocities of @sec:pmc-speed, and from @sec:sequence-limits the limit @def:sql-limit, the rules @thm:sql-rules, the squeeze @thm:sql-squeeze and the limits inside functions @prop:sql-inside.
