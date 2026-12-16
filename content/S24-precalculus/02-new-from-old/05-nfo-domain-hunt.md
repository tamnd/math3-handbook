---
title: "Hunting for the domain"
---

A formula built from many parts is defined only where every part is defined. S17 called this set the [[natural-domain|natural domain]]. This section gives a method to find it, step by step.

## Three conditions

Among the twelve basic functions, only three put limits on their input: the reciprocal, the square root and the logarithm. The other nine accept every number. So, for each part of a formula, we write down a condition.

1. A fraction $\frac{p}{q}$ needs $q \neq 0$.
2. An even root $\sqrt{u}$ or $\sqrt[4]{u}$ needs $u \ge 0$.
3. A logarithm $\ln u$ needs $u > 0$.

The domain is the set of the numbers that meet all the conditions together. Each condition is an equation or an inequality in $x$, and the sign charts of S17 solve them. The answer is then the common part of several [[interval-of-numbers|intervals]].

::: example ex:nfo-milestone-domain (A logarithm over a line)
Find the domain of
$$ f(x) = \frac{\ln (4 - x^2)}{x - 1}. $$
The logarithm needs $4 - x^2 > 0$, that is, $x^2 < 4$, or $-2 < x < 2$. The fraction needs $x - 1 \neq 0$, that is, $x \neq 1$. Both together give $-2 < x < 2$ with $x \neq 1$: the two open intervals $(-2, 1)$ and $(1, 2)$. @fig:nfo-domain draws the two conditions and their common part on number lines.
:::

::: figure fig:nfo-domain {fig=s24-nfo-domain width=0.85}
The domain of $\frac{\ln (4 - x^2)}{x - 1}$ on number lines. Top: the logarithm needs $-2 < x < 2$. Middle: the fraction needs $x \neq 1$. Bottom: both together, the open intervals from $-2$ to 1 and from 1 to 2. Open circles mark the numbers that are left out.
:::

::: example ex:nfo-root-fraction (A root of a fraction)
Find the domain of $g(x) = \sqrt{\frac{x - 1}{x + 2}}$. The fraction needs $x \neq -2$, and the root needs $\frac{x - 1}{x + 2} \ge 0$. A sign chart with the numbers $-2$ and 1 gives:
$$ \begin{array}{c|ccc} & x < -2 & -2 < x < 1 & x > 1 \\ \hline x - 1 & - & - & + \\ x + 2 & - & + & + \\ \hline \frac{x - 1}{x + 2} & + & - & + \end{array} $$
The quotient is 0 at $x = 1$, which is allowed under a root. So the domain is $x < -2$ or $x \ge 1$.
:::

::: example ex:nfo-more-domains (More domains)
1. $\frac{1}{e^x - 1}$ needs $e^x \neq 1$, that is, $x \neq 0$.
2. $\sqrt{\ln x}$ needs $x > 0$ for the logarithm and $\ln x \ge 0$ for the root, so $x \ge 1$.
3. $\ln (x^2 - 5x + 6)$ needs $(x - 2)(x - 3) > 0$, so $x < 2$ or $x > 3$.
4. $\frac{\sqrt{x + 3}}{\ln x}$ needs $x \ge -3$ for the root, $x > 0$ for the logarithm, and $\ln x \neq 0$, that is, $x \neq 1$. Together: $x > 0$ with $x \neq 1$.
:::

## Do not simplify first

The domain is a property of the formula as it is written. An algebra step that is true on part of the line can change it.

::: pitfall pit:nfo-log-square (Simplifying can change the domain)
The rules of logarithms give $\ln (x^2) = 2 \ln x$, but only for $x > 0$. The left side is defined for every $x \neq 0$, and the right side only for $x > 0$. In the same way, $\ln (x(x - 1)) = \ln x + \ln (x - 1)$ holds for $x > 1$, but the left side is also defined for $x < 0$. Find the domain from the formula as it is given, and simplify only after that, on that domain.
:::

::: example ex:nfo-solve-domain (A domain check saves an equation)
Solve $\ln x + \ln (x - 2) = \ln 3$. The domain needs $x > 0$ and $x > 2$, so $x > 2$. On this domain the left side is $\ln (x(x - 2))$, so $x(x - 2) = 3$, that is, $x^2 - 2x - 3 = 0$, with the roots 3 and $-1$. Only $x = 3$ is in the domain, so it is the only solution. The root $-1$ solves $\ln (x(x - 2)) = \ln 3$, but not the equation that was asked.
:::

## Where a graph can live

The domain tells us where to look for a graph. For $f(x) = \frac{\ln (4 - x^2)}{x - 1}$, all of the graph lies between the lines $x = -2$ and $x = 2$. At $x = 0$ the value is $\frac{\ln 4}{-1} \approx -1.39$. The top $\ln (4 - x^2)$ is 0 where $4 - x^2 = 1$, at $x = \pm \sqrt{3}$, and those are the zeros of $f$. Near $x = 1$ the top is $\ln 3 \neq 0$ and the bottom is small, so $x = 1$ is a vertical asymptote. Near $x = \pm 2$ the top goes down without bound. So in a few lines the domain hunt gives most of a sketch, and Chapter 12 finishes such sketches.

::: check chk:nfo-domain-hunt
1. Find the domain of $\sqrt{9 - x^2} + \ln x$.
2. Find the domain of $\frac{1}{\sqrt{x^2 - x - 6}}$.
3. Find the domain of $\ln (\sin x)$ on the interval $0 < x < 4\pi$.
4. Are $\ln \left(\frac{x}{x - 1}\right)$ and $\ln x - \ln (x - 1)$ the same function? Compare their domains.
:::
