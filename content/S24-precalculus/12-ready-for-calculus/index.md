---
title: "Ready for calculus"
---

Here are three tasks. First, sketch the graph of $y = x^2 e^{-x}$. A calculator gives $0.368$ at $x = 1$, $0.541$ at $x = 2$ and $0.448$ at $x = 3$. But it gives $3710$ at $x = -5$, and $0.000\,000\,8$ at $x = 20$. Is $0.541$ the highest point on the right, and what does the whole graph look like? Second, sketch the ellipse $\frac{x^2}{9} + \frac{y^2}{4} = 1$. Third, find the slope of the graph of $y = 2^x$ where it crosses the $y$-axis. The secant line from $(0, 1)$ to $(0.001, 2^{0.001})$ has the slope $0.6934$. Is there an exact number behind it?

::: figure fig:rfc-opening {fig=s24-rfc-opening width=1}
The three tasks of the chapter. (a) The graph of $y = x^2 e^{-x}$, with its highest point on the right at $x = 2$. (b) The ellipse $\frac{x^2}{9} + \frac{y^2}{4} = 1$. (c) The graph of $y = 2^x$ near $(0, 1)$, a secant line, and the dashed line through $(0, 1)$ that has the slope of the curve there.
:::

@fig:rfc-opening shows the answers that this chapter reaches. They are the milestone of the book, and they use almost every chapter. They need the twelve functions of Chapter 1, the ellipse of Chapter 4, the ladder of growth of Chapter 8, and the slopes and areas of Chapters 9 and 10. Along the way we solve equations like $\cos x = x$, and we see why a curve looks straight when we zoom in.

::: note {for=teachers}
@sec:rfc-sketch gives a plan for a sketch: domain, zeros and sign, symmetry, the ends, and a table. It proves that $x^2 e^{-x}$ peaks at $x = 2$, using $e^u \ge 1 + u$ and no calculus. @sec:rfc-equations solves equations such as $\cos x = x$ and $x e^x = 1$ by graphs, sign changes and the bisection method, with its halving error bound. @sec:rfc-slope-area puts the two questions of calculus side by side for $y = 2^x$. The slope at 0 is $\ln 2$, the area over $[0, 1]$ is $\frac{1}{\ln 2}$, and the slope of the area function is the height. @sec:rfc-approximation treats five linear approximations, such as $e^x \approx 1 + x$, with errors that shrink like $x^2$. @sec:rfc-review reviews the book and gives a map for self-testing. The usual mistakes are to trust one window of a graphing program, and to read a sign change across a gap in the domain as a root. Others put $h = 0$ into a secant slope, or use an approximation far from its point.
:::

## Goals

After this chapter you can:

1. sketch the graph of a function built from the twelve basic functions from its domain, zeros, sign, symmetry, ends and a table, and sketch an ellipse from its equation;
2. locate the solutions of an equation such as $\cos x = x$ with graphs and sign changes, and find them to a given accuracy with the bisection method;
3. estimate the slope of a curve at a point with secant slopes, and the area under it with sums of rectangles, and explain how the two questions undo each other;
4. use the linear approximations of $\sqrt{1 + x}$, $(1 + x)^n$, $\sin x$, $e^x$ and $\ln(1 + x)$ near 0, and bound their errors;
5. test yourself on the whole book, and say what N1 Calculus, A1 Linear Algebra and F1 Proofs add to it.

## What you need

From S9 you need [[compound-interest|compound interest]]. From S14 you need the [[slope-of-line|slope]] of a line. From S17 you need the [[natural-domain|natural domain]], [[sign-chart|sign charts]], [[even-function|even]] and [[odd-function|odd functions]], [[fixed-point-of-function|fixed points]], and the sign change rule @thm:pgr-ivt. From S18 you need the inequality of Bernoulli @prop:dbl-bernoulli, the [[number-e|number $e$]] with continuous compounding @def:enum-continuous, and the [[natural-log|natural logarithm]]. From S19 you need [[radian|radians]] and the [[small-angle-approximation|small-angle approximation]]. From S20 you need [[geometric-sequence|geometric sequences]] and their sums. From S21 you need the [[binomial-theorem-school|binomial theorem]]. From this book you need the features of @sec:twf-features, the domains of @sec:nfo-domain-hunt and the squeeze @thm:nfo-sinc. You also need the ellipse of @sec:con-ellipse, parametric curves from @sec:pmc-motion, the limits of @sec:sql-tends and the ladder of growth @prop:sql-ladder.
