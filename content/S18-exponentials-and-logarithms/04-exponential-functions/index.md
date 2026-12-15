---
title: "Exponential functions and their graphs"
---

Draw the curves $y = x^2$ and $y = 2^x$ on one set of axes. At $x = 2$ both give 4, and at $x = 4$ both give 16. Between these points the parabola is higher, and on the left the two curves cross a third time. Which curve is higher far to the right? Does the curve $y = 2^x$ ever reach the $x$-axis on the left? And how can we tell an exponential curve from a parabola when we see only a few of its points?

::: figure fig:expf-opening {fig=s18-expf-opening width=0.85}
The curves $y = x^2$ and $y = 2^x$ for $-2.5 \le x \le 5$. They cross at about $x = -0.767$, at $x = 2$ and at $x = 4$. On the left the curve $2^x$ runs close to the $x$-axis.
:::

Chapter 3 gave a meaning to $b^x$ for every base $b > 0$ and every real exponent $x$. So $x \mapsto b^x$ is a function on all real numbers. In this chapter we study it as a function, with the tools of S17: its domain and range, its graph, its moves and its inverse. We prove that the graph never meets the axis, that it reaches every positive height exactly once, and that it beats every parabola in the end. We also fit exponential curves to data.

::: note {for=teachers}
@sec:expf-definition defines the exponential function and turns the points of Chapter 1 into a curve. @sec:expf-properties proves the shape of the graph. The proof that the range is all positive numbers halves an interval again and again and uses the completeness of the real numbers from Chapter 3; it prepares the logarithm of Chapter 7. @sec:expf-moving shows that a shift of $b^x$ is a stretch and that all bases give one shape; the pitfall about the asymptote is the most common error here. @sec:expf-two-points fits $a \cdot b^x$ through two points and compares linear and exponential models. @sec:expf-vs-powers proves $2^x > x^2$ for $x \ge 5$ and that every exponential function with base above 1 beats every power. The part on the real line in @sec:expf-vs-powers can be skipped on a first reading.
:::

## Goals

After this chapter you can:

1. recognize an exponential function, and draw its graph from a table;
2. state and prove the domain, the range, the order and the asymptote of $y = b^x$, for $b > 1$ and for $0 < b < 1$;
3. move the graph of $y = b^x$, with the new asymptote, the range and the intercepts;
4. find the curve $y = a \cdot b^x$ through two points, and decide between a linear and an exponential model;
5. prove that $2^n > n^2$ for $n \ge 5$, and that every exponential function with a base above 1 beats every power of $x$.

## What you need

From Chapter 1 you need the [[growth-factor]], the [[initial-value]], the inequality of Bernoulli (@prop:dbl-bernoulli) and the race of @prop:dbl-wins. From Chapter 2 you need the [[rational-exponent|fractional exponents]], such as $2^{3/2} = 2\sqrt{2}$. From Chapter 3 you need the [[real-exponent|real exponents]], their laws (@thm:rexp-laws) and the rule of order (@prop:rexp-order-real). From S17 you need the [[function-domain|domain]] and the [[function-range|range]] of a function (Chapter 1), the moves of graphs (Chapter 2), one-to-one functions (Chapter 6) and asymptotes (Chapter 11).
