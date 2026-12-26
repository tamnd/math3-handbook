---
title: The Lindemann-Weierstrass theorem
---

Can finitely many exponentials with algebraic exponents and algebraic coefficients add up to zero? Euler's formula gives $e^{i\pi} + 1 = 0$, but the exponent $i\pi$ is not algebraic. In @fig:dlwt-conjugates the exponents are algebraic. The proof of this chapter works with all their conjugates at the same time.

::: figure fig:dlwt-conjugates {fig=t8-dlwt-conjugates width=0.75}
The exponents $0$, $\sqrt[3]{2}$ and $1 + i$ of a sum $\beta_1 + \beta_2e^{\sqrt[3]{2}} + \beta_3e^{1+i}$ are the filled points. The hollow points are their other conjugates over $\mathbb{Q}$, with $\omega = e^{2\pi i/3}$.
:::

Chapter 3 proved that $e$ and $\pi$ are transcendental. This chapter proves one theorem that contains both results, and that settles in one step which values of $\exp$, $\sin$, $\cos$, $\tan$ and $\log$ at algebraic points are transcendental.

## Goals

After this chapter you can:

- pass between the two forms of the Lindemann-Weierstrass theorem;
- change a relation between exponentials into a relation with integer coefficients that contains full sets of conjugates;
- prove the theorem with Hermite's integral, and follow the proof for a small example;
- decide for many numbers built with $\exp$, $\sin$ and $\log$ that they are transcendental;
- say what an $E$-function is and what the theorem of Siegel and Shidlovskii adds;
- derive consequences of Schanuel's conjecture, and say which of them are known.

## Prerequisites

From Chapter 3 you need Hermite's identity (@lem:dliu-hermite-identity) and the four steps of @sec:dliu-hermite. From A5 you need Galois groups (@def:ftgt-galois-group), the minimal polynomial as a product over an orbit (@prop:ftgt-orbit-minpoly), and [[algebraically-independent|algebraic independence]] (@def:aclo-independent). From T2 you need the algebraic integers of a [[number-field|number field]] (@def:nfld-ring-of-integers). Integrals along segments come from N5. The [[algebraic-number|algebraic numbers]] form the field $\overline{\mathbb{Q}} \subset \mathbb{C}$, which is algebraically closed (@prop:aclo-qbar-closed).
