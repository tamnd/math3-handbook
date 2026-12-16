---
title: "Features that tell graphs apart"
---

This section collects the features of a graph that we use throughout the book. They are the domain and the range, the zeros, the symmetry, where the function increases, whether it stays between two lines, and what it does far out. Then it lists the features of all twelve basic functions, and uses them to name the graphs of @fig:twf-opening.

## Bounded functions

The values of $\sin x$ never leave the band between the lines $y = -1$ and $y = 1$. The values of $x^2$ leave every band, however wide.

::: definition def:twf-bounded (Bounded function)
A function $f$ is bounded above if there is a number $M$ with $f(x) \le M$ for every $x$ in its domain. It is bounded below if there is a number $m$ with $f(x) \ge m$ for every $x$ in its domain. It is a **bounded function** if it is bounded above and below, that is, if there is a number $M$ with $|f(x)| \le M$ for every $x$ in its domain.
:::

The graph of a bounded function lies in a horizontal band, between the lines $y = -M$ and $y = M$. @fig:twf-bounded shows two bounded functions and one that is not bounded.

::: figure fig:twf-bounded {fig=s24-twf-bounded width=0.95}
The sine stays in the band $-1 \le y \le 1$, and the logistic function stays in the band $0 < y < 1$. The parabola $y = x^2$ leaves the band $-3 \le y \le 3$, and every other band too.
:::

::: example ex:twf-bounded-three (Three bounded functions)
By @sec:twf-waves, $|\sin x| \le 1$ and $|\cos x| \le 1$ for all $x$. By @sec:twf-exp-log, $0 < L(x) < 1$ for all $x$. So $\sin x$, $\cos x$ and the logistic function are bounded, all with $M = 1$.
:::

To prove that a function is not bounded, we show that no number $M$ works: for each $M$, we find an $x$ with $|f(x)| > M$.

::: proposition prop:twf-square-unbounded (The square is not bounded)
The function $x^2$ is bounded below, but it is not bounded above.
:::

::: proof
Since $x^2 \ge 0$ for all $x$, the number $m = 0$ shows that $x^2$ is bounded below. Let $M$ be any number, and put $x = |M| + 1$. Then $x \ge 1$, so $x^2 \ge x = |M| + 1 > M$. So no number $M$ is larger than all the values of $x^2$.
:::

The same kind of proof shows that $x$, $x^3$, $\sqrt{x}$, $e^x$, $\ln x$, $|x|$ and $\lfloor x \rfloor$ are not bounded above, and that $\frac{1}{x}$ is neither bounded above nor below (@exr:twf-unbounded). Of the twelve basic functions, exactly three are bounded: $\sin x$, $\cos x$ and the logistic function.

::: pitfall pit:twf-growing-bounded (Growing is not the same as unbounded)
A function can increase on the whole number line and still be bounded. The logistic function grows at every step and never passes 1. And a function can be unbounded and grow slowly: $\ln x$ grows so slowly that $\ln x = 20$ needs $x = e^{20} \approx 485$ million, yet it passes every bound in the end. To decide whether a function is bounded, ask for a band, not for the direction.
:::

## End behaviour

In S17 the [[end-behaviour|end behaviour]] of a polynomial said whether its graph goes up or down at each end. For the twelve basic functions there are more possibilities. On the right, as $x$ grows without bound, a graph can do one of four things, shown in @fig:twf-ends.

1. It can grow without bound, as $x$, $x^2$, $x^3$, $\sqrt{x}$, $e^x$, $\ln x$, $|x|$ and $\lfloor x \rfloor$ do.
2. It can come close to a horizontal line $y = c$ with $c \neq 0$, as the logistic function comes close to $y = 1$.
3. It can come close to the $x$-axis, as $\frac{1}{x}$ does.
4. It can oscillate and come close to no line at all, as $\sin x$ and $\cos x$ do.

We write $f(x) \to \infty$ as $x \to \infty$ for the first case, and $f(x) \to c$ as $x \to \infty$ for the second and the third. Chapter 8 makes these words more precise for sequences, and N1 Calculus makes them exact.

::: figure fig:twf-ends {fig=s24-twf-ends width=1.0}
Four ways for a graph to end on the right: grow without bound, come close to a horizontal line, come close to the $x$-axis, or oscillate.
:::

On the left, as $x$ goes far into the negative numbers, the same four cases occur. There $x$, $x^3$ and $\lfloor x \rfloor$ fall without bound, $x^2$ and $|x|$ grow without bound, $e^x$ and the logistic function come close to 0, $\frac{1}{x}$ comes close to 0 from below, and the waves keep oscillating. The functions $\sqrt{x}$ and $\ln x$ have no left end, since they are not defined for negative $x$. For $\ln x$, the interesting place is near the edge of its domain: as $x$ comes close to 0 from the right, $\ln x$ falls without bound.

## The table of features

The table lists the features of all twelve basic functions. The column "as $x \to \infty$" gives the end behaviour on the right.

| $f(x)$ | domain | range | zeros | symmetry | bounded | as $x \to \infty$ |
| --- | --- | --- | --- | --- | --- | --- |
| $x$ | all $x$ | all $y$ | 0 | odd | no | $\to \infty$ |
| $x^2$ | all $x$ | $y \ge 0$ | 0 | even | no | $\to \infty$ |
| $x^3$ | all $x$ | all $y$ | 0 | odd | no | $\to \infty$ |
| $\frac{1}{x}$ | $x \neq 0$ | $y \neq 0$ | none | odd | no | $\to 0$ |
| $\sqrt{x}$ | $x \ge 0$ | $y \ge 0$ | 0 | neither | no | $\to \infty$ |
| $e^x$ | all $x$ | $y > 0$ | none | neither | no | $\to \infty$ |
| $\ln x$ | $x > 0$ | all $y$ | 1 | neither | no | $\to \infty$ |
| $\sin x$ | all $x$ | $-1 \le y \le 1$ | $k\pi$ | odd | yes | oscillates |
| $\cos x$ | all $x$ | $-1 \le y \le 1$ | $\frac{\pi}{2} + k\pi$ | even | yes | oscillates |
| $\lvert x \rvert$ | all $x$ | $y \ge 0$ | 0 | even | no | $\to \infty$ |
| $\lfloor x \rfloor$ | all $x$ | whole numbers | $0 \le x < 1$ | neither | no | $\to \infty$ |
| $L(x)$ | all $x$ | $0 < y < 1$ | none | neither | yes | $\to 1$ |

Read the symmetry column. The odd functions are $x$, $x^3$, $\frac{1}{x}$ and $\sin x$. The even functions are $x^2$, $\cos x$ and $|x|$. The other five are neither, although the logistic function has the half-turn symmetry of @prop:twf-logistic.

Six of the functions increase on their whole domain: $x$, $x^3$, $\sqrt{x}$, $e^x$, $\ln x$ and $L(x)$. The functions $x^2$ and $|x|$ decrease for $x \le 0$ and increase for $x \ge 0$. The reciprocal decreases on each of its two branches. The floor never decreases. The waves go up and down forever.

## Naming a graph

To name a graph, look for the features that only one of the twelve has. Some questions do the work quickly:

1. Is the graph defined only on one side of the $y$-axis? Then it is $\sqrt{x}$ or $\ln x$, and $\ln x$ takes negative values.
2. Does the graph jump, or has it two branches? Then it is $\lfloor x \rfloor$ or $\frac{1}{x}$.
3. Does it oscillate? Then it is $\sin x$ or $\cos x$, and the value at 0 tells which.
4. Does it stay in a band and increase? Then it is the logistic function.
5. For the rest, use the symmetry, the corner and the shape near the origin.

::: example ex:twf-opening (The twelve graphs of the opening)
In @fig:twf-opening, graphs (a) and (k) oscillate. Graph (a) passes through the origin, so it is $\sin x$, and (k) has its top on the $y$-axis, so it is $\cos x$. Graphs (c) and (j) live on the right of the $y$-axis only. Graph (c) takes negative values and crosses the $x$-axis away from the origin, so it is $\ln x$, and (j) is $\sqrt{x}$. Graph (h) jumps, so it is $\lfloor x \rfloor$, and (e) has two branches, so it is $\frac{1}{x}$. Graph (f) increases and stays between 0 and 1: it is the logistic function. Graph (i) increases, stays above the $x$-axis and crosses the $y$-axis at 1: it is $e^x$. Graph (d) has a corner, so it is $|x|$. Of the last three, (g) is even, so it is $x^2$. Graphs (b) and (l) are odd. Graph (b) is flat at the origin, so it is $x^3$, and (l) is the line $y = x$.
:::

::: check chk:twf-features
1. Which of the twelve basic functions are bounded below but not bounded above?
2. Which of the twelve take every real value?
3. Name the basic function with these features: its domain is all $x$, it is even, it is not bounded, and its graph has a corner.
4. Is the function $\frac{1}{1 + x^2}$ bounded? Give a band that contains its graph.
:::
