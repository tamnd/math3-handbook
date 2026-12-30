---
title: "Looking back, looking ahead"
---

This book has four parts. Chapters 1 to 3 built a toolkit of functions. Chapters 4 to 7 drew curves. Chapters 8 to 10 asked the two questions of calculus. Chapter 11 chose functions to describe data and laws. This section walks through the four parts once more and ends with a map of what comes next.

## Functions

Chapter 1 collected twelve functions to know by sight: $x$, $x^2$, $x^3$, $\frac1x$, $\sqrt x$, $e^x$, $\ln x$, $\sin x$, $\cos x$, $|x|$, $\lfloor x \rfloor$ and the logistic function. Chapter 2 built new functions from them, and Chapter 3 gave the rules of inequalities and the mean inequality @thm:ieq-mean, which finds some best values with no graph at all. The sketch of $x^2 e^{-x}$ in @sec:rfc-sketch used all three chapters: its sign came from the factors, its ends from the ladder of growth, and its peak from inequalities.

## Curves

Chapters 4 and 5 met the conic sections as slices of a cone, as equations and as curves with a focus and a directrix. Chapters 6 and 7 drew curves in time and in polar coordinates. The ellipse of this chapter has a name in each language.

::: example ex:rfc-three-languages (One ellipse, four descriptions)
The ellipse with $a = 3$ and $b = 2$ has $c = \sqrt{a^2 - b^2} = \sqrt5$, and the eccentricity $e = \frac{c}{a} = \frac{\sqrt5}{3} = 0.745$.

- *An equation in $x$ and $y$*, from @thm:con-ellipse-equation: $\frac{x^2}{9} + \frac{y^2}{4} = 1$.
- *A sum of distances*: the points whose distances to $(-\sqrt5, 0)$ and $(\sqrt5, 0)$ add up to $2a = 6$.
- *A parametric curve*, as in @sec:pmc-motion: $x = 3\cos t$, $y = 2\sin t$.
- *A polar curve* with a focus at the pole, from @thm:plr-conic. With the left focus moved to the pole, $ep = \frac{b^2}{a} = \frac43$, and
$$ r = \frac{4/3}{1 - \frac{\sqrt5}{3}\cos\theta} = \frac{4}{3 - \sqrt5\cos\theta}. $$
At $\theta = 0$ this gives $r = 3 + \sqrt5$, the distance from the focus to the far vertex, and at $\theta = \pi$ it gives $r = 3 - \sqrt5$, the distance to the near vertex.
:::

The equation tests whether a point lies on the curve, the parametric form gives points with no square roots, and the polar form describes a planet around the Sun at a focus.

## Limits, slopes and areas

Chapter 8 made the limit of a sequence precise with @def:sql-limit. Chapters 9 and 10 asked how steep a curve is and how much area lies under it, and both answers are limits. The area of the ellipse needs a limit too, and a stretch turns it into a known area.

::: proposition prop:rfc-ellipse-area (The area of an ellipse)
The ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ encloses the area $\pi ab$. The ellipse of this chapter has area $6\pi = 18.85$.
:::

::: proof
The circle of radius $a$ consists of the points with $|y| \le \sqrt{a^2 - x^2}$, and the ellipse of the points with $|y| \le \frac{b}{a}\sqrt{a^2 - x^2}$. Cut both regions into $n$ vertical strips of equal width, and in each strip take the tallest rectangle that fits inside the region. Each rectangle for the ellipse has the same width as the one for the circle and $\frac{b}{a}$ times its height. So the sum for the ellipse is $\frac{b}{a}$ times the sum for the circle, for every $n$. The same holds for the smallest rectangles that cover each strip. As $n$ grows, the sums tend to the areas, as in Chapter 10, so the area of the ellipse is $\frac{b}{a}$ times the area $\pi a^2$ of the circle, that is, $\pi ab$. N1 proves that these sums tend to the area.
:::

The perimeter of an ellipse is harder: it has no formula in terms of the twelve functions.

## Models

Chapter 11 chose functions to fit data and laws: a line, an exponential, a logistic curve, a sine (@sec:fit-laws). The tools of this chapter serve the models. A sketch tells what a model predicts far ahead, bisection finds when it reaches a level, and the linear approximation gives rules like the rule of 70.

## Test yourself

Each task below uses one part of the book. If a task is hard, the chapter in the last column is the place to look.

| task | chapter |
|---|---|
| Name the graph of $\ln x$ among twelve graphs, and give its domain. | 1 |
| Find the domain of $\frac{\ln(4 - x^2)}{x - 1}$. | 2 |
| Show that $x + \frac{1}{x} \ge 2$ for $x > 0$. | 3 |
| Find the foci of $\frac{x^2}{9} + \frac{y^2}{4} = 1$. | 4 |
| Find the directrix of the parabola $y = \frac{x^2}{8}$. | 5 |
| Eliminate $t$ from $x = 3\cos t$, $y = 2\sin t$. | 6 |
| Sketch the rose $r = \cos 2\theta$. | 7 |
| Decide whether $\frac{n^{10}}{2^n}$ tends to 0. | 8 |
| Estimate the slope of $y = x^3$ at $x = 2$. | 9 |
| Estimate the area under $y = x^2$ over $[0, 2]$. | 10 |
| Fit an exponential to the data $120$, $180$, $270$. | 11 |
| Sketch $x^2 e^{-x}$, solve $x e^x = 1$, estimate $\sqrt{101}$. | 12 |

## What comes next

@fig:rfc-map shows where the parts of this book lead.

::: figure fig:rfc-map {fig=s24-rfc-map width=0.85}
The four parts of this book and the three books that follow it. The functions, the curves and the questions of slope and area lead to N1 Calculus. The models lead to A1 Linear Algebra, which fits lines by least squares, and to F1 Proofs.
:::

*N1 Calculus* goes on from Chapters 8 to 10: the slope becomes the derivative, and the area the integral. The linear approximation grows into the Taylor series, and bisection is joined by the method of Newton, which follows the tangent line to the axis. *A1 Linear Algebra* takes vectors and systems to many unknowns, and finds the best line through data by least squares. *F1 Proofs* makes the language of proof exact, such as the two quantifiers in "for every tolerance there is a point".

::: check chk:rfc-review
1. Write the circle $x^2 + y^2 = 4$ as a parametric curve and as a polar curve with its centre at the pole.
2. Find the area of the ellipse $\frac{x^2}{25} + \frac{y^2}{16} = 1$.
3. Which chapters does the task "solve $\cos x = x$ to three decimals" use?
:::
