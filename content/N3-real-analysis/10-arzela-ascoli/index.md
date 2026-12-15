---
title: Equicontinuity and the Arzelà-Ascoli theorem
---

A bounded sequence of real numbers has a convergent subsequence. A bounded sequence of continuous functions need not have a uniformly convergent subsequence. @fig:asc-opening shows two sequences of functions with values in $[-1, 1]$. The functions $\sin nx$ grow steeper, and no subsequence converges uniformly. The functions $\sin(x + n)$ all have slopes at most $1$, and some of them lie close to $\sin x$. A subsequence converges uniformly. The difference is a bound on the slopes, or more generally a common modulus of continuity.

::: figure fig:asc-opening {fig=n3-asc-opening width=1}
Two sequences of functions with values in $[-1, 1]$. (a) The functions $\sin nx$ on $[0, \pi]$ for $n = 1, 2, 4, 8$. They grow steeper with $n$, and no subsequence converges uniformly. (b) The functions $\sin(x + n)$ on $[0, 2\pi]$ for $n = 6, 19, 25, 44$, with $\sin x$ dashed. All of them have slopes at most $1$. The numbers $n - 2\pi k$ nearest to $0$ are $-0.283$, $0.150$, $-0.133$ and $0.018$, so these four functions lie close to $\sin x$.
:::

A family of functions is equicontinuous when one $\delta$ serves each function of the family for a given $\varepsilon$. The theorem of Arzelà and Ascoli says that a set of $C(K)$, for a compact space $K$, is compact exactly when it is closed, bounded and equicontinuous. So it describes the compact sets of a space of infinite dimension, where closed and bounded is not enough by Chapter 7.

The theorem turns approximate solutions into exact ones. Euler polygons with smaller and smaller steps form an equicontinuous family, and a uniformly convergent subsequence gives a solution of $y' = f(t, y)$ for each continuous $f$. This is Peano's existence theorem, which needs no Lipschitz condition and gives no uniqueness. Integral operators with continuous kernels send the unit ball of $C[a, b]$ to an equicontinuous set, so they are compact operators. The last section finds the compact sets of $c_0$ and a curve of least length, and points to the normal families of complex analysis.

## Goals

After this chapter you can:

- decide whether a family of functions is equicontinuous at a point, equicontinuous, or uniformly equicontinuous, and show that equicontinuity on a compact space is uniform;
- show that an equicontinuous family on a compact space that is bounded at each point is uniformly bounded;
- prove the Arzelà-Ascoli theorem with the diagonal argument, and use it to decide whether a set of continuous functions is compact;
- prove Peano's existence theorem with Euler polygons, and find the many solutions of $y' = \sqrt{|y|}$ through $0$;
- compute Euler polygons with a program that checks the bound on their slopes;
- show that integral operators with continuous kernels are compact, and that norm limits of compact operators are compact;
- find the compact sets of $c_0$, and prove that a curve of least length exists among Lipschitz curves in a compact set.

## Prerequisites

From Chapter 4 you need the three forms of compactness, total boundedness and the diagonal argument for countable products (@thm:cpt-sequential-equivalence, @def:cpt-epsilon-net, @cor:cpt-closed-totally-bounded, @thm:cpt-countable-product). From Chapter 5 you need uniform continuity and the modulus of continuity (@thm:mcont-heine-cantor, @def:mcont-modulus). From Chapters 7 and 8 you need the Banach spaces $C(K)$ and $c_0$, bounded linear maps, the compact unit ball and integral equations (@thm:nsp-ck-banach, @def:nsp-operator-norm, @cor:nsp-compact-ball, @def:cmap-integral-equation, @thm:cmap-picard-local). From N1 you need the theorem of Bolzano and Weierstrass, Euler's method and the integral form of an initial value problem (@thm:bolzano-weierstrass, @def:euler-method, @lem:ode-integral-equation).
