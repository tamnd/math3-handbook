---
title: Path properties of Brownian motion
---

Take a Brownian path and magnify it. By the scaling $c^{-1/2} B_{ct}$ the picture has the same law at every magnification. @fig:bpth-opening zooms into a simulated path at the place where it moves fastest, and there the path climbs much more than a typical piece of the same length.

::: figure fig:bpth-opening {fig=p4-bpth-opening width=1.0 panels=3}
One simulated path with $2^{20}$ steps, from numpy seed $4$, on three windows of the lengths (a) $1$, (b) $2^{-6}$ and (c) $2^{-12}$. Each window lies inside the one before, at the grey band. The number $u$ is the part of the window that has passed, and the heights are in units of the square root of the window length. Window (c) starts at the time with the largest increment over $2^{-12}$, which is $4.55$ units. All panels have the same axes.
:::

How large is the largest increment? How far does the path go in a long time? Where are its zeros and its maxima? By @cor:bmc-holder the paths have each Hölder order below $\frac12$, and by @prop:bmc-half they do not have the order $\frac12$ on any interval. This chapter gives exact answers at this border.

Most proofs use the same three tools. The increments over disjoint intervals are independent, which gives lower bounds through the second Borel-Cantelli lemma. The Gaussian tail gives upper bounds through the first one. And an event that depends only on the first instant of the path has the probability $0$ or $1$.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go, and the figure programs use the generator of numpy. The logarithm $\log$ is the natural one.

## Goals

After this chapter you can:

- prove that a Brownian motion starts afresh at a fixed time, even if you look an instant into the future, and deduce a 0-1 law;
- state and prove Lévy's exact modulus of continuity on $[0, 1]$;
- state and prove the law of the iterated logarithm at large times, and move it to small times by time inversion;
- pass from countably many times to all times, and say where this step fails;
- show that local maxima are strict and lie dense, and that the zero set is closed, unbounded and of Lebesgue measure 0;
- explain why $\int B \, dB$ is not a Stieltjes integral of the path.

## Prerequisites

From P1 you need the two Borel-Cantelli lemmas (Chapter 2). From P3 you need independence of σ-algebras (Chapter 3), Lévy's inequality for sums (Chapter 4), and Brownian motion with its invariances and its quadratic variation (Chapter 13). From N6 you need Tonelli's theorem, and from N3 the Riemann-Stieltjes integral. Chapter 10 has the Hölder orders of the paths (@cor:bmc-holder). Some exercises also use conditional expectations (P3, Chapter 9), Lebesgue's theorem on monotone functions (N6) and the bounds of the central binomial coefficient (P1, Chapter 12).
