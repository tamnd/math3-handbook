---
title: Sobolev embeddings and the Rellich-Kondrachov theorem
---

Push a drum skin up with a thin needle. How much energy does it cost to lift one point by $1$? Take the cone $u(x) = (1 - |x|/\varepsilon)_+$ of height $1$ over the ball $B_\varepsilon$ in $\mathbb{R}^n$. Its slope is $1/\varepsilon$, so its energy is $\int |\nabla u|^2 \, dx = \omega_n \varepsilon^{n-2}$. On a line this is $2/\varepsilon$, and a thin spike is expensive. In space it is $\frac{4\pi}{3} \varepsilon$, and a thin spike costs almost nothing. So a bound for the energy does not bound the height of a function on $\mathbb{R}^3$. Does it bound anything besides the energy?

It does. A thin spike has little volume, and high powers of $u$ weigh height against volume. @fig:esm-opening shows that for one power both effects balance.

::: figure fig:esm-opening {fig=n11-esm-opening width=0.95}
(a) The bump $u(x) = (1 - |x|^2)_+^2$ in $\mathbb{R}^3$, drawn along a line through $0$, and the thinner bumps $u(2x)$ and $u(4x)$. (b) For each of the three bumps, from left to right: the norm of the gradient in $L^2$, and the norms of the function in $L^4$, $L^6$ and $L^{10}$. Each norm is divided by its value for the first bump. Only the norm in $L^6$ falls at the same rate as the norm of the gradient.
:::

An *embedding* is an inequality between norms: each $u \in W^{1,p}$ belongs to a second space, and the second norm of $u$ is at most a constant times the first. This chapter finds all embeddings of the spaces $W^{k,p}$ into the spaces $L^q$ and into spaces of Hölder continuous functions. Then it asks for more. From a bounded sequence in $W^{1,p}(U)$ we want a subsequence that converges in $L^q(U)$. This compactness is the tool that produces solutions, eigenvalues and constants in the rest of the book.

## Goals

After this chapter you can:

- find the exponents of an embedding by scaling, and show with an example that no better exponent works;
- prove Sobolev's inequality for $p < n$ and Morrey's inequality for $p > n$;
- say in which spaces a function in $W^{k,p}(U)$ lies, and why the domain matters;
- extract a convergent subsequence from a bounded sequence in $W^{1,p}(U)$, and name the ways in which this fails;
- bound a function by its gradient, if its mean is $0$ or if it vanishes on a large set;
- compute the best constant for radial functions, and the constant of a domain with a thin corridor.

## Prerequisites

From Chapter 1: approximation (@prop:esb-local-approximation), extension (@thm:esb-extension) and Lipschitz domains (@def:esb-lipschitz-domain). From N6: Hölder's inequality (@thm:lsp-holder), polar coordinates (@thm:cvar-polar) and the Kolmogorov-Riesz theorem (@thm:lsp-kolmogorov-riesz). From N3: the Arzelà-Ascoli theorem (@thm:asc-arzela-ascoli) and [[holder-continuous|Hölder continuous]] functions.

The notation of Chapter 1 stays. In particular $B_r(x)$ is an open ball, $p'$ is the conjugate exponent of $p$, and test functions are the elements of $C_c^\infty(U)$. The volume of the unit ball of $\mathbb{R}^n$ is $\omega_n$, so its sphere has the area $n \omega_n$. For a measurable set $E$ with $0 < |E| < \infty$ and $u \in L^1(E)$ the mean is
$$ u_E = \frac{1}{|E|} \int_E u \, dx , \qquad\text{and}\qquad u_{x,r} = u_{B_r(x)} . $$
$D^2 u$ is the matrix of the second weak derivatives, and $|D^2 u|$ is the root of the sum of their squares. $C$ is a constant that can change from line to line. We say what it depends on.
