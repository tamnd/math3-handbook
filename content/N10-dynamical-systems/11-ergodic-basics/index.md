---
title: Ergodic basics
---

Follow an orbit of a map for a long time and record the average of a function along it. @fig:erg-opening does this for $\varphi(x) = \cos 2\pi x$ along three orbits. For the rotation by the golden number the averages settle at $0$ within a hundred steps. For the doubling map they wander and drift towards $0$. For the logistic map $L(x) = 4x(1 - x)$ they settle near $0.304$, a number that no formula of the map shows at first sight.

::: figure fig:erg-opening {fig=n10-erg-opening panels=1 width=1.0}
The averages $A_n = \frac1n \sum_{k < n} \cos(2\pi x_k)$ against $n$ on a logarithmic scale, along three orbits. They are the rotation $x \mapsto x + \alpha \bmod 1$ with $\alpha = \frac{\sqrt5 - 1}{2}$ from $x_0 = 0$ (in the accent), the doubling map from $x_0 = \sqrt2 - 1$ in exact arithmetic (dotted), and $L$ from $x_0 = 0.3$ (solid). The dashed line is at $0.30424$. At $n = 10^4$ the averages are below $10^{-4}$, $0.0103$ and $0.3010$.
:::

Ergodic theory asks when such a time average exists, what it is, and whether it depends on the start. The subject takes its name from Boltzmann's hypothesis that the time average of a gas equals an average over all its states. This chapter works with continuous maps of compact metric spaces, and with integrals in place of measures. An invariant integral is a way of averaging that the map does not change. Every map has one. When it has only one, every time average converges to it, uniformly. The irrational rotations are the first example, and they give Weyl's equidistribution of $n\alpha$ and the leading digits of $2^n$. The last sections turn from averages to returns. The Link section states the ergodic theorems of Birkhoff and von Neumann.

## Goals

After this chapter you can:

- compute Birkhoff averages with compensated summation, and recognize when they depend on the start;
- define invariant integrals, find them at periodic orbits and for the logistic map, and prove that every continuous map of a compact metric space has one;
- prove that a uniquely ergodic map has uniformly convergent averages, and that irrational rotations are uniquely ergodic;
- state and prove Weyl's criterion, compute the discrepancy of a finite sequence by sorting, and use both on $n\alpha$, $n^2\alpha$ and $\sqrt n$;
- derive Benford's law for the leading digits of $2^n$, and explain why a circle homeomorphism with an irrational rotation number is uniquely ergodic;
- find minimal sets, prove Birkhoff's recurrence theorem by Zorn's lemma, and state Kac's lemma for Markov chains.

## Prerequisites

From Chapter 1 you need orbits, $\omega$-limit sets and their properties (@def:orb-forward-orbit, @def:orb-omega-limit, @eq:orb-omega-intersection), the doubling map, the rotations of the circle (@thm:orb-irrational-rotation) and the conjugacy of the tent map with $L$ (@prop:orb-tent-logistic). From Chapter 6 you need the rotation number and Poincaré's semiconjugacy (@def:rotn-rotation-number, @thm:rotn-poincare), and from Chapter 8 the shift (@def:symb-shift). N3, Chapter 14 gives the density of the trigonometric polynomials and the separability of $C(X)$ (@cor:sw-trigonometric, @cor:sw-separable). A2, Chapter 1 gives Zorn's lemma (@thm:fld-zorn), and A1, Chapter 9 gives Markov chains and their steady states (@def:stochastic-matrix, @def:steady-state).
