---
title: "Discrete and essential spectrum and Weyl's theorem"
---

The well $-2 \operatorname{sech}^2 x$ holds one bound state of $-\frac{d^2}{dx^2} + V$, and the deeper well $-6 \operatorname{sech}^2 x$ holds two. Above $0$ both operators have the spectrum $[0, \infty)$ of the free operator, as if the wells were not there (@fig:essp-opening).

::: figure fig:essp-opening {fig=n12-essp-opening width=0.95}
(a) The well $-2 \operatorname{sech}^2 x$ with its eigenvalue $-1$ and the eigenfunction $\operatorname{sech} x$. (b) The well $-6 \operatorname{sech}^2 x$ with the eigenvalues $-4$ and $-1$ and the eigenfunctions $\operatorname{sech}^2 x$ and $\operatorname{sech} x \tanh x$. Each eigenfunction is drawn at the height of its eigenvalue; the shaded strip above $0$ is the spectrum $[0, \infty)$.
:::

This chapter splits the spectrum of a self-adjoint operator into a discrete part, the isolated eigenvalues of finite multiplicity, and an essential part. The essential part does not change under relatively compact perturbations, by Weyl's theorem. So a potential that decays does not move $[0, \infty)$, a potential that grows leaves only eigenvalues, and a periodic potential gives bands.

## Goals

After this chapter you can:

- find the discrete and essential spectrum of an operator from its spectral projections or from Weyl sequences;
- prove Weyl's theorem and apply it to $-\Delta + V$ for potentials that decay, hydrogen among them;
- prove that confining potentials give compact resolvents, and relate the essential spectrum to Fredholm operators;
- compute the bands of periodic Jacobi operators and of the Kronig-Penney model, and the eigenvalues of wells in large boxes.

## Prerequisites

From Chapters 1 to 7: the spectral theorem and compact resolvents (@thm:spub-spectral, @prop:spub-spectrum-support, @thm:spub-compact-resolvent), closed forms (@thm:qfrm-representation, @lem:qfrm-compact-embedding), and the theorems of Kato and Rellich (@thm:krel-kato-rellich, @thm:krel-kato). From N7: compact and Fredholm operators (@prop:fred-weak-to-norm, @def:fred-operator, @thm:fred-index-stable). From N6 and N8: the Kolmogorov-Riesz theorem, Plancherel's theorem and Fourier series (@thm:lsp-kolmogorov-riesz, @thm:plch-plancherel, @thm:ltwo-riesz-fischer).

The conventions of Chapter 7 hold: $\langle x, y \rangle$ is linear in $y$, $R(z) = (z - A)^{-1}$, $E$ is the projection-valued measure of a self-adjoint $A$ and $\mu_x$ the spectral measure of $x$. $H_0 = -\Delta$ on $H^2(\mathbb{R}^n)$ is the multiplier $4\pi^2 |\xi|^2$ of the Fourier transform $\hat u(\xi) = \int u(x) e^{-2\pi i x \xi} \, dx$.
