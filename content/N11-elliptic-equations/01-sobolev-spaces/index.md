---
title: Sobolev spaces
---

A rod is made of two metals, joined at $x = 0$. The left half conducts heat twice as well as the right half. At rest the same heat flows through each point, so the slope of the temperature on the right is twice the slope on the left. The graph of the temperature has a corner at the joint. So the function that nature chooses is not of class $C^1$, and we need a space of functions in which it has a derivative.

@fig:esb-opening shows the same corner as a limit. Smooth functions bend more and more sharply, and their energies stay bounded.

::: figure fig:esb-opening {fig=n11-esb-opening width=0.95}
(a) The functions $u_k(x) = \sqrt{x^2 + k^{-2}}$ on $(-1, 1)$ for $k = 2, 4, 8$, and their limit $|x|$. (b) Their derivatives. (c) The energies $\int_{-1}^1 u_k'^2 \, dx$ for $k = 1, \dots, 16$. They increase to $2$, which is the integral of the square of the slope $\pm 1$ of $|x|$.
:::

This chapter builds the Sobolev spaces. A function belongs to such a space if it and its derivatives are in $L^p$, where the derivatives are defined by integration by parts. The spaces are complete, so limits of functions with bounded energy exist. The price is that a function is known only up to a null set, and its values on the boundary of a domain need a definition of their own.

## Goals

After this chapter you can:

- decide if a function has a weak derivative, and compute it;
- decide which powers of $|x|$ belong to $W^{1,p}$;
- approximate a Sobolev function by smooth ones, inside a set and up to the boundary;
- extend Sobolev functions from a Lipschitz domain to the whole space, and say why a cusp does not allow it;
- give a Sobolev function boundary values, and use them in integration by parts;
- decide which functions on the circle are boundary values of functions with finite energy.

## Prerequisites

From N6: the spaces $L^p$, mollification (@prop:lsp-mollify) and continuity of translation (@prop:lsp-translation). From N7: test functions and derivatives of distributions (@def:lcvx-derivative), and reflexive spaces. From N8: Plancherel's theorem and the spaces $H^s(\mathbb{R}^n)$ (@def:tdis-sobolev), for Sections 1.3, 1.7 and 1.9. From N9: the energy space (@def:psv-energy), Rademacher's theorem (@prop:phj-rademacher) and Dirichlet's principle.

$U$ is an open subset of $\mathbb{R}^n$ that is not empty, $n \ge 1$. We write $V \Subset U$ if $\bar V$ is compact and lies in $U$. The norm of $L^p(U)$ is $\lVert \cdot \rVert_{L^p(U)}$, and $p'$ is the conjugate exponent, $\frac1p + \frac1{p'} = 1$. $B_r(x)$ is the open ball with the center $x$ and the radius $r$, and $B_r = B_r(0)$. *Test functions* are the elements of $C_c^\infty(U)$, and $\rho_\varepsilon$ is the mollifier of N7, which is $0$ outside $B_\varepsilon$. A function is *of class $C^k$ on $\bar U$* if it is of class $C^k$ on an open set that contains $\bar U$. A *cutoff function* for a compact $K \subset U$ is a $\chi \in C_c^\infty(U)$ with $0 \le \chi \le 1$ and $\chi = 1$ near $K$. Functions are real, except where the Fourier transform is used.
