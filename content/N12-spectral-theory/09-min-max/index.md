---
title: "The min-max principle"
---

The lowest eigenvalue of $-\frac{d^2}{dx^2} + x^4$ is $1.0603620905$, and no formula is known for it. Any function $u$ in the form domain gives the upper bound $q(u)/\lVert u \rVert^2$, and the best Gaussian gives $1.0817$ (@fig:mmax-opening). This chapter turns such guesses into theorems: upper bounds for every eigenvalue below the essential spectrum, lower bounds, and comparisons of operators ordered as forms.

::: figure fig:mmax-opening {fig=n12-mmax-opening width=0.95}
(a) The Rayleigh quotient $E(a) = \frac{a}{2} + \frac{3}{4a^2}$ of the Gaussian $e^{-ax^2/2}$ for $-\frac{d^2}{dx^2} + x^4$ against $a$, with its minimum $\frac34 \cdot 3^{1/3}$ at $a = 3^{1/3}$ above the true value $1.0604$ (dashed). (b) The same for hydrogen, $\frac{3a}{2} - 2\sqrt{a/\pi}$, with the minimum $-\frac{2}{3\pi}$ above the ground state energy $-\frac14$ (dashed).
:::

## Goals

After this chapter you can:

- state and prove the min-max principle for self-adjoint operators bounded below, and use it with a form core;
- compare the eigenvalues of ordered forms and of nested regions, and count eigenvalues with Glazman's lemma;
- bound the counting function of a region by Dirichlet and Neumann bracketing;
- compute upper bounds by the Rayleigh-Ritz method and lower bounds by Temple's inequality;
- decide whether a potential has bound states, and how many.

## Prerequisites

From Chapters 4 to 7: the spectral theorem (@thm:spub-spectral, @prop:spub-integral) and the representation theorem for closed forms (@thm:qfrm-representation). Also the Dirichlet and Neumann Laplacians of a box (@def:qfrm-dirichlet-laplacian, @ex:qfrm-box, @prop:qfrm-neumann-box), the KLMN theorem and Hardy's inequality (@thm:krel-klmn, @thm:krel-hardy). From Chapter 8: the essential spectrum (@def:essp-essential, @prop:essp-characterization, @thm:essp-schrodinger). From N7: the min-max principle for compact operators (@thm:cst-min-max). From N8: the transform of $e^{-|x|}$ (@ex:ftr-four) and Plancherel's theorem (@thm:plch-plancherel).

The conventions of Chapter 8 hold: $\langle x, y \rangle$ is linear in $y$, $E$ and $\mu_x$ are the spectral measures of $A$ and of $x$, and $H_0 = -\Delta$ is the multiplier $4\pi^2 |\xi|^2$. For $A$ bounded below, $q$ is its closed form and $Q(A)$ its form domain (@thm:qfrm-representation).
