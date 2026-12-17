---
title: "Why the Riemann integral is not enough"
---

There are two ways to add up the area under a graph. @fig:riem-opening shows both for the same function on $[0, 1]$. Riemann cuts the domain into short pieces and puts a bar over each piece. Lebesgue cuts the range into thin layers, and for each layer he asks how large the set of $x$ is where the graph reaches the layer. In the left panel each piece of the domain is an interval, and its size is its length. In the right panel the set where $0.6 \le f < 0.8$ is already a union of three intervals, and for a less tame function it can be a set that no list of intervals describes. To add up the layers we must know the size of such sets. This volume builds that notion of size and the integral that comes with it.

::: figure fig:riem-opening {fig=n6-riem-opening width=0.95}
The function $f(x) = \frac12 + \frac14 \sin 2\pi x + 0.17 \sin(6\pi x + \frac12)$ on $[0, 1]$. Left: Riemann cuts the domain into ten pieces and puts over each a bar as high as $f$ at its left end. Right: Lebesgue cuts the range at the levels $0.2$, $0.4$, $0.6$ and $0.8$. In each layer the shaded rectangles stand over the set where $f$ reaches the top of the layer. The thick marks on the axis are the set $\{0.6 \le f < 0.8\}$, three intervals.
:::

The Riemann integral of N1 is weak in one place: limits. N3 found the reason in Lebesgue's criterion and built the integral of Riesz, which repairs the limits on an interval, but it still measures only intervals. It does not say how large a fat Cantor set is, and it does not work on a sphere or on a space of coin tosses.

This chapter starts from the limits that the Riemann integral loses (@sec:riem-limits, @sec:riem-n3). Slicing the range (@sec:riem-slicing) leads to a wish list for a length of all subsets of $\mathbb{R}$ (@sec:riem-length), which Vitali's set (@sec:riem-vitali) and the paradox of Banach and Tarski (@sec:riem-paradoxes) show cannot be met. The way out is to measure only some sets, and @sec:riem-plan lays out the road to Lebesgue's differentiation theorem.

## Goals

After this chapter you can:

- give an increasing sequence of Riemann integrable functions whose limit is not Riemann integrable, and a Cauchy sequence for the distance $\int |f - g|$ with no Riemann integrable limit;
- prove that a countable set of reals has measure zero;
- compute a Lebesgue sum from the sizes of level sets;
- state the wish list for a length on all subsets of $\mathbb{R}$;
- build a Vitali set with the axiom of choice, and prove that no translation invariant, countably additive length is defined on all subsets of $\mathbb{R}$;
- state the Banach-Tarski paradox and draw the decomposition of the free group behind it;
- name the chapter of the volume that answers each failure.

## Prerequisites

From N1 you need the Riemann integral (@def:riemann-integrable, @thm:riemann-criterion), the Dirichlet function (@prop:ri-dirichlet) and the integral of a uniform limit (@thm:uniform-limit-integral). From N3 you need sets of measure zero (@def:leb-measure-zero, @prop:leb-countable-union, @thm:leb-interval-not-null), Lebesgue's criterion (@thm:leb-criterion), the fat Cantor set (@prop:leb-fat-cantor), the distance $d_1$ and its incompleteness (@eq:leb-d1, @prop:leb-l1-not-complete), and the integral of Riesz (@def:leb-integral). From F1 you need countable sets (@def:countable, @thm:rationals-countable) and equivalence classes, and from F3 the axiom of choice (@def:zfc-choice).
