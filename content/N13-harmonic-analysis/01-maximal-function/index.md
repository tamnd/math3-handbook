---
title: "The Hardy-Littlewood maximal function"
---

Take the block $f = 1_{[0, 1]}$ and a point $x$ of the line. Which interval around $x$ has the largest mean of $f$? For $x = 2$ the interval must reach back to the block, and the best one with center $2$ is $(0, 4)$. Its mean is $\frac14$. If $x$ may lie anywhere in the interval, then $(0, 2)$ is better, and the mean is $\frac12$. @fig:hmx-opening shows both largest means for each $x$.

::: figure fig:hmx-opening {fig=n13-hmx-opening width=0.95}
The block $f = 1_{[0, 1]}$, shaded, and its largest means. Left: over intervals with center $x$. The set where the largest mean is above $\alpha = \frac14$ is $(-1, 2)$, of length $3$. Right: over all intervals that hold $x$. The set is $(-3, 4)$, of length $7$.
:::

N6 proved two facts about the largest mean over balls. It is above $\alpha$ only on a set of measure at most $3^n \lVert f \rVert_1 / \alpha$, and for $1 < p \le \infty$ its $L^p$ norm is at most a constant times the norm of $f$. There these facts served one purpose, the theorem of Lebesgue on derivatives. In this book they are the first step of most proofs, and those proofs need more. They need cubes in the place of balls, other measures in the place of Lebesgue measure, rectangles, weights, and the exact loss at $p = 1$.

## Goals

After this chapter you can:

- choose the largest dyadic cubes on which a mean is above a height, and read a weak bound with the constant $1$ from them;
- measure a function by the size of the sets where it is large, and use the space weak $L^p$;
- compare means over balls, over cubes and over dyadic cubes;
- prove the covering theorem of Besicovitch, and differentiate one Radon measure by another;
- decide when $Mf$ is integrable on a ball, and prove a bound for $Mf$ with a weight;
- prove $L^p$ bounds for means over rectangles, and say where they fail;
- control a convolution by $Mf$, and prove that a Poisson extension has nontangential limits;
- compute maximal functions of a table in linear time.

## Prerequisites

From N6 you need the maximal function (@def:ldiff-maximal) with its two bounds (@thm:ldiff-maximal-inequality, @prop:ldiff-maximal-lp), and Lebesgue's theorem (@thm:ldiff-lebesgue-differentiation). You also need the layer-cake formula (@prop:fub-layer-cake), Tonelli's theorem (@thm:fub-tonelli), Hölder's inequality (@thm:lsp-holder) and polar coordinates (@thm:cvar-polar). Section 1.5 uses Radon measures (@def:rmk-radon, @thm:rmk-regular) and the Lebesgue decomposition (@thm:radn-lebesgue-decomposition). Section 1.8 uses the transform of the Gaussian from N8 (@thm:ftr-gaussian).

As in the front matter, $|E|$ is the Lebesgue measure of $E$, $B_r(x)$ is the open ball with center $x$ and radius $r$, and $\omega_n = |B_1(0)|$. The means of $f$ are means of $|f|$, so $f$ may be real or complex. A height is a number $\alpha > 0$.
