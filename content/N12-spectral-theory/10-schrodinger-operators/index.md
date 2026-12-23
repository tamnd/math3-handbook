---
title: "Schrödinger operators: the harmonic oscillator and the hydrogen atom"
---

A **Schrödinger operator** is an operator $-\Delta + V$ on $L^2(\mathbb{R}^n)$, with a real function $V$, the potential. Two of them can be solved exactly: the oscillator $-\frac{d^2}{dx^2} + x^2$, with the eigenvalues $1, 3, 5, \ldots$, and hydrogen $-\Delta - 1/|x|$ on $L^2(\mathbb{R}^3)$, with the eigenvalues $-1/(4n^2)$ of multiplicity $n^2$ below the essential spectrum $[0, \infty)$ (@fig:schr-opening). This chapter proves both, with the tools of Chapters 4 to 9, and draws from them the heat kernel of the oscillator, the virial theorem and the lower bounds of atoms.

::: figure fig:schr-opening {fig=n12-schr-opening width=0.95}
(a) The eigenvalues $-1/(4n^2)$ of hydrogen for $n = 1, \ldots, 8$, below the essential spectrum $[0, \infty)$ (shaded), with the four Balmer transitions from $n = 3, 4, 5, 6$ down to $n = 2$ as arrows. (b) The Balmer lines at the frequencies $\frac14 - \frac1{n^2}$, in units of the first of them; they crowd towards the limit $\frac95$ (dashed), the frequency $\frac14$ in these units.
:::

## Goals

After this chapter you can:

- solve the oscillator with ladder operators, and compute its heat kernel by Mehler's formula;
- state the canonical commutation relations in Weyl's form and solve the oscillator in $n$ dimensions;
- reduce a radial Schrödinger operator in $\mathbb{R}^3$ to operators on the half-line with spherical harmonics;
- prove that the spectrum of hydrogen is $\{ -1/(4n^2) : n \ge 1 \} \cup [0, \infty)$, with multiplicity $n^2$;
- use the virial theorem and the bound $-\Delta - Z/|x| \ge -Z^2/4$, and compute radial eigenvalues.

## Prerequisites

From Chapters 4 and 5: the oscillator (@prop:spub-oscillator) and the dilation group (@prop:ston-dilation). From Chapter 7: Kato's theorem (@thm:krel-kato) and its bounds. From Chapters 8 and 9: the essential spectrum of hydrogen (@ex:essp-hydrogen) and its infinitely many eigenvalues (@thm:mmax-coulomb-infinite). From N8: the Hermite functions (@def:plch-hermite) and Heisenberg's inequality. From N7, N6 and N3: trace class operators, polar coordinates, the Stone-Weierstrass theorem and the theorem of Picard and Lindelöf.

The conventions of Chapter 8 hold: $\langle x, y \rangle$ is linear in $y$, and $H_0 = -\Delta$. In this chapter the oscillator is $-\frac{d^2}{dx^2} + x^2$, and $r = |x|$ in $\mathbb{R}^3$.
