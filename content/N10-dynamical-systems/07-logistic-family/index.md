---
title: The logistic family and period doubling
---

A population with separate generations, such as insects that breed once a year, can be modelled by a rule $x_{n+1} = \mu x_n (1 - x_n)$. Here $x_n$ is the size of generation $n$ as a fraction of the largest possible size, and $\mu$ is the rate of growth. What happens to $x_n$ in the long run? For $\mu < 3$ it settles at a fixed size. Raise $\mu$, and @fig:logi-opening shows the answer change. The fixed size splits into two sizes that alternate, then into four, eight and sixteen, at values of $\mu$ that crowd together. Beyond them the sizes fill whole bands, broken by windows in which the population returns to a cycle.

::: figure fig:logi-opening {fig=n10-logi-opening panels=1 width=1.0}
The bifurcation diagram of the logistic family $f_\mu(x) = \mu x (1 - x)$ for $2.8 \le \mu \le 4$. Above each value of $\mu$ it marks the points that the orbit of $\frac12$ visits after $1000$ steps, darker where more of $5000$ points fall. The ticks mark the flips at $\mu_1 = 3$ and $\mu_2 = 1 + \sqrt6 = 3.4495$, the limit $\mu_\infty = 3.5699$ of the cascade, and $1 + \sqrt8 = 3.8284$, where the window of period three opens.
:::

This chapter explains the picture, as far as it can be explained with the tools of a first course. Most orbits of the logistic map tend to a fixed point when $\mu \le 3$, and we prove it. The fixed point then gives way to a cycle of period $2$, and the cycles of period $2^n$ follow in a cascade. A continuous map of an interval cannot have its periods at random. Sharkovskii's theorem orders the positive integers so that every period forces all periods later in the order, and the period three, the first in the order, forces them all. The Schwarzian derivative explains why the diagram shows one cycle at a time: the logistic map has at most one attracting cycle, and the orbit of $\frac12$ finds it. Feigenbaum discovered that the cascade has the same proportions in every smooth family of this shape, measured by two universal constants. The last section codes the orbit of $\frac12$ by letters, a first step towards the symbolic dynamics of Chapter 8.

## Goals

After this chapter you can:

- derive the logistic map from the logistic equation, and prove that for $0 < \mu \le 3$ every orbit tends to a fixed point;
- follow the birth of the $2$-cycle at $\mu = 3$ and the cascade of period doublings, and compute a bifurcation diagram;
- state the Sharkovskii order, find a periodic orbit from a loop of intervals that cover each other, and prove that period three implies all periods;
- describe the window of period three and the scrambled sets of Li and Yorke;
- compute the Schwarzian derivative, and use Singer's theorem to show that the logistic map has at most one attracting cycle;
- compute the superstable parameters of the cascade by Newton's method, and estimate Feigenbaum's constants $\delta$ and $\alpha$ from them;
- compute the kneading sequence of a unimodal map and compare itineraries in its order.

## Prerequisites

From Chapter 1 you need periodic points and their prime periods (@def:orb-periodic-point, @lem:orb-prime-period), and attracting and repelling fixed points (@def:orb-attracting-point, @thm:orb-attracting, @prop:orb-repelling). You also need the derivative along a cycle (@prop:orb-cycle-derivative), the cobweb diagram (@alg:orb-cobweb), and the logistic map itself (@ex:orb-logistic-fixed, @ex:orb-logistic-two-cycle, @prop:orb-tent-logistic). From N1 you need the intermediate value theorem (@thm:intermediate-value), the mean value theorem (@thm:mean-value) and the logistic equation (@eq:ode-logistic). Chapter 5 treats the flip, the bifurcation that doubles a period, for general families; this chapter uses only the case of the logistic map, which it works out directly.
