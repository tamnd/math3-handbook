---
title: "Hausdorff measure and dimension"
---

Lebesgue measure gives the Cantor set and a circle in the plane the measure $0$. But these sets are not empty: the circle has a length, and the Cantor set has more points than any countable set. How can we measure such thin sets? Cover the set by small sets and add up a power of their diameters. @fig:haus-opening does this for a curve, the Cantor set and a square. Each set has one power for which the sums stay bounded and do not tend to $0$, and this power is its dimension.

::: figure fig:haus-opening {fig=n6-haus-opening width=0.95}
Three sets covered by small sets. Left: a quarter of the unit circle in $12$ discs of diameter $d = 2 \sin(\pi/48)$, with $\sum d_j \approx 1.570$, close to the length $\pi/2$. Middle: the stages $C_0, \dots, C_3$ of the Cantor set and the $8$ intervals of $C_3$, with $\sum d_j^{\,s} = 1$ for $s = \log 2/\log 3$. Right: the unit square in $16$ discs of diameter $\sqrt2/4$, with $\sum d_j^{\,2} = 2$.
:::

The sums need a measure that works in any metric space, so we start with Carathéodory's test for metric outer measures (@sec:haus-metric-outer). The Hausdorff measures $\mathcal{H}^s$ follow (@sec:haus-measure), and with them the Hausdorff dimension (@sec:haus-dimension). For self-similar sets the dimension is the root of one equation (@sec:haus-self-similar). The box-counting dimension is easier to compute, and a computer can estimate it from points (@sec:haus-box). The last section looks back at the volume (@sec:haus-next).

## Goals

After this chapter you can:

- define the Hausdorff measures and say why their Borel sets are measurable;
- compare $\mathcal{H}^s$ with counting measure and with Lebesgue measure, and say which constant appears;
- find the Hausdorff dimension of countable sets, open sets, curves and self-similar sets;
- prove lower bounds with the mass distribution principle;
- compute the box-counting dimension of a set from its points.

## Prerequisites

From Chapter 3 you need outer measures, Carathéodory's theorem, the uniqueness of Lebesgue measure and the Cantor measure $\mu_c$ (@def:omeas-outer-measure, @thm:omeas-caratheodory, @thm:omeas-translation-unique, @prop:omeas-cantor-measure). From N3 you need metric spaces, the Cantor set, iterated function systems and their attractors (@def:cpt-cantor-set, @def:cmap-ifs, @thm:cmap-hutchinson).
