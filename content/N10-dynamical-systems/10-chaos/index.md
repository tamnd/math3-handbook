---
title: Chaos, topological entropy and Lyapunov exponents
---

In 1963 Lorenz ran a model of convection on a small computer and restarted it from numbers printed to three digits. The new run followed the old one for a while and then went its own way. @fig:chao-opening repeats the experiment with the Lorenz system of N4 (@eq:dep-lorenz). Two solutions start $10^{-8}$ apart. They stay together up to $t = 20$, and after $t = 33$ they swing independently. Yet both stay on the same bounded set, and both swing between the same two lobes in the same irregular way.

::: figure fig:chao-opening {fig=n10-chao-opening panels=1 width=1.0}
The coordinate $x(t)$ of two solutions of the Lorenz system with $\sigma = 10$, $\rho = 28$ and $\beta = \frac83$, from $(1, 1, 1)$ (solid) and from $(1 + 10^{-8}, 1, 1)$ (dashed), for $0 \le t \le 40$, by the Runge-Kutta method with the step $0.005$. Up to $t = 20$ they differ by less than $10^{-4}$. The vertical line marks $t = 32.5$, where they first differ by more than $1$.
:::

This chapter turns that observation into mathematics. Chapters 7 and 8 met maps with periodic points of every period, dense orbits and orbits that separate. Here these properties become a definition of chaos, and two numbers measure how much of it a map has. The number of orbits of $n$ steps that can be told apart at a fixed resolution grows like $e^{nh}$, and $h$ is the topological entropy. The Lyapunov exponent measures how fast nearby orbits separate, and it is the rate in @fig:chao-opening. Both are $\log 2$ for the tent map, and both are computed here for the logistic family. The chapter then turns to the sets on which chaotic orbits live: attracting sets, the Lorenz and Hénon attractors, and their fractional dimensions. The shadowing lemma answers a worry that the opening figure raises. If every error grows, why trust a computed orbit at all?

## Goals

After this chapter you can:

- state Devaney's definition of chaos, prove that transitivity and dense periodic points give sensitive dependence, and check the definition for the shift, the tent map and the cat map;
- define the topological entropy by separated and spanning sets, prove that conjugacy keeps it, and compute it for rotations and subshifts of finite type;
- count the laps of the iterates of an interval map, and estimate its entropy from them;
- define and compute Lyapunov exponents of maps and flows, with products of matrices and QR steps;
- find attracting sets from trapping regions, and describe the Lorenz and Hénon attractors;
- prove the shadowing lemma for the cat map, and say what it means for computed orbits;
- compute box-counting dimensions and the dimension of Kaplan and Yorke.

## Prerequisites

From Chapter 1 you need conjugacy and semiconjugacy (@def:orb-conjugacy, @thm:orb-conjugacy-keeps), the doubling map and the tent map with their conjugacy to the logistic map (@prop:orb-tent-logistic), rotations (@thm:orb-irrational-rotation) and the derivative along a cycle (@prop:orb-cycle-derivative). From Chapter 4 you need the cat map and its expansivity (@def:sst-cat-map, @prop:sst-expansive). Chapter 7 gives the logistic family and kneading (@def:logi-logistic-map, @def:logi-kneading), and Chapter 8 gives the shift and subshifts of finite type (@thm:symb-shift, @thm:symb-growth). From N4 you need sensitive dependence (@def:dep-sensitive), the Lorenz system (@prop:dep-lorenz-bounded) and trapping regions (@def:pbt-trapping), and from N3 the Cantor set (@def:cpt-cantor-set) and iterated function systems (@thm:cmap-hutchinson).
