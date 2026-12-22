---
title: The construction of Brownian motion
---

A computer draws a Brownian path at finitely many times and joins the points. @fig:bmc-opening shows one simulated path at $16$, at $256$ and at $65\,536$ steps. The finer the grid, the more detail appears, and the steps become smaller. The pictures suggest a continuous curve in the limit.

::: figure fig:bmc-opening {fig=p4-bmc-opening width=1.0 panels=3}
One simulated Brownian path on three grids, from numpy seed $2$. The path is drawn at the times $k 2^{-n}$ for (a) $n = 4$, (b) $n = 8$ and (c) $n = 16$. The values at the coarse times are the same in the three panels.
:::

A picture on a grid is no proof. The laws of the values at finitely many times do not decide whether the paths are continuous. Chapter 1 left us there: its process has the right laws, and of its paths we know nothing.

This chapter closes the gap. The main tool is a theorem of Kolmogorov and Chentsov: if the increments of a process are small enough on average, the process can be changed on null sets so that its paths are continuous. With Chapter 1 it gives Brownian motion, and it says how rough the paths can be. A random series of sines gives Brownian motion once more. The same method works in several dimensions, for random surfaces and for other Gaussian processes.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy.

## Goals

After this chapter you can:

- say when two processes are modifications of each other and when they are indistinguishable, and use continuous paths to pass from the first to the second;
- check the moment condition of the Kolmogorov-Chentsov theorem and read off the Hölder orders of the paths;
- construct Brownian motion from its finite-dimensional laws, and from a random sine series;
- show that the paths are Hölder continuous of each order below $\frac12$, and on no interval of an order above $\frac12$;
- work with Brownian motion in $\mathbb{R}^d$ and with the Borel sets of the space of continuous paths;
- find continuous modifications of Gaussian fields such as the Brownian sheet.

## Prerequisites

From P1 you need the first Borel-Cantelli lemma (Chapter 2). From P3 you need Brownian motion, Lévy's construction and the quadratic variation (Chapter 13), and Gaussian vectors (Chapter 7). From Chapter 1 of this volume you need the extension theorem and the limits of the product σ-algebra. From N3 you need uniform convergence, the extension of uniformly continuous maps and the density of the trigonometric polynomials. @exr:bmc-chentsov1956 uses tightness and Prokhorov's theorem (P3, Chapter 5).
