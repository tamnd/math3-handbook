---
title: "$L^p$ spaces"
---

How large is a function? Take $f = 2$ on $[0, \frac14]$ and $f = 1$ on $(\frac14, 1]$, drawn in @fig:lsp-opening. The area under $|f|$ is $\frac54$. The area under $f^2$ is $\frac74$, a measure of energy, and its square root is $\sqrt{7/4} \approx 1.32$. The height of $f$ is $2$. Each number measures the size of $f$ in its own way, and each gives a distance between two functions.

::: figure fig:lsp-opening {fig=n6-lsp-opening width=0.95}
Three sizes of one function $f$ on $[0, 1]$. Left: the area under $|f|$ is $\lVert f \rVert_1 = 1.25$. Middle: the area under $f^2$ is $\frac74$, and $\lVert f \rVert_2 = \sqrt{7/4} \approx 1.32$. Right: the height is $\lVert f \rVert_\infty = 2$.
:::

This chapter studies the spaces $L^p$ of the functions with a finite size of each kind. The size $\lVert f \rVert_p$ is defined for $1 \le p \le \infty$ (@sec:lsp-norms). The inequalities of Young, Hölder and Minkowski make it a norm (@sec:lsp-holder). With this norm each $L^p$ is complete (@sec:lsp-complete), and for $p < \infty$ simple functions are dense in it, and step functions and continuous functions are dense in $L^p(\mathbb{R}^n)$ (@sec:lsp-dense). There are several ways for functions to converge, and @sec:lsp-modes compares them. Convolution with a narrow bump smooths a function and changes it little in $L^p$ (@sec:lsp-convolution). The space $L^2$ has an inner product, and in it each point has a nearest point in a closed convex set (@sec:lsp-hilbert). @sec:lsp-compact says which sets of $L^p$ are compact, and the last section reads the chapter in the language of P1 (@sec:lsp-link-p1).

## Goals

After this chapter you can:

- find the $L^p$ norms of a function, decide for which $p$ it lies in $L^p$, and compare the spaces $L^p$ for different $p$;
- prove the inequalities of Young, Hölder, Minkowski and Jensen, and use them to bound integrals;
- prove that $L^p$ is complete, that simple functions are dense in it for $p < \infty$, and that step and continuous functions are dense in $L^p(\mathbb{R}^n)$;
- tell convergence almost everywhere, in measure and in $L^p$ apart, with a counterexample for each missing implication;
- smooth a function with a mollifier, and find the nearest point of a closed convex set of $L^2$;
- test a set of $L^p(\mathbb{R}^n)$ for compactness with the theorem of Kolmogorov and Riesz.

## Prerequisites

From Chapters 2 to 4 you need measures, regularity and staircases (@def:salg-measure, @thm:salg-continuity, @thm:omeas-regularity, @thm:mfn-simple-approx). From Chapter 5 you need the integral and its rules (@def:lint-integrable, @prop:lint-zero-ae, @prop:lint-finite-ae, @prop:lint-markov, @prop:lint-translation). From Chapter 6 you need the convergence theorems (@thm:mct-monotone, @thm:mct-dominated, @prop:mct-borel-cantelli), and from Chapter 7 Tonelli's theorem and convolution (@thm:fub-tonelli, @def:fub-convolution). From N3 you need normed spaces, completeness and compactness (@def:nsp-normed-space, @def:nsp-banach-space, @cor:cpt-closed-totally-bounded, @thm:asc-arzela-ascoli). From A1 you need inner products (@def:inner-product-space).
