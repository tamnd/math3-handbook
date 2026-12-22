---
title: Completion and the Artin-Rees lemma
---

The numbers $2$, $7$, $57$ and $182$ solve $x^2 = -1$ modulo $5$, $25$, $125$ and $625$. Each is congruent to the one before it (@fig:acmp-opening). No integer solves the equation, yet the four numbers look like approximations of one solution. In which ring does this solution live, and what does that ring remember of $\mathbb{Z}$?

::: figure fig:acmp-opening {fig=a7-acmp-opening width=0.85}
Residues modulo $5$, $25$ and $125$ as a tree. Below a residue $a$ modulo $5^n$ are the five residues $a + 5^ns$ modulo $5^{n+1}$, drawn only along the marked path. The path $2, 7, 57$ consists of square roots of $-1$. The hollow point is the other root modulo $5$, the residue $3$. Its branch is not drawn.
:::

The solution lives in the completion of $\mathbb{Z}$ at the ideal $(5)$, the ring $\mathbb{Z}_5$ of $5$-adic integers. This chapter builds the completion of any ring $A$ at any ideal $I$, as the inverse limit of the quotients $A/I^n$. For the ideal $(x)$ of $k[x]$ it is the ring $k[[x]]$ of power series. Over a Noetherian ring completion is well behaved. The Artin-Rees lemma compares the powers of $I$ in a module and in a submodule, and the exactness of completion and the Krull intersection theorem follow from it. In the completion of a local ring, Newton's method turns approximate roots into roots.

## Goals

After this chapter you can:

- describe the $I$-adic topology of a module, and decide when it is Hausdorff;
- compute completions such as $\mathbb{Z}_p$ and $k[[x]]$, with digits and truncated power series;
- state and prove the Artin-Rees lemma through the Rees algebra, and find the shift in examples;
- prove that completion is exact on finitely generated modules over a Noetherian ring, and that it is a tensor product with $\hat{A}$;
- prove that the completion of a Noetherian ring is Noetherian;
- use the Krull intersection theorem, and say why each hypothesis is there;
- lift a simple root from the residue field to a complete local ring by Newton's method.

## Prerequisites

From A4 you need [[noetherian-ring|Noetherian rings]] and [[noetherian-module|modules]] with the [[hilbert-basis-theorem|Hilbert basis theorem]] (Chapter 11), and the Chinese remainder theorem (Chapter 7). From A5 you need the [[inverse-limit|inverse limit]] (Chapter 12). From A6 you need the [[tensor-product-modules|tensor product]] of modules (Chapter 5), [[local-ring|local rings]] (Chapter 9), and [[nakayama-lemma|Nakayama's lemma]] with the [[jacobson-radical|Jacobson radical]] (Chapter 12). From this book you need [[ring-localization|localization]] (Chapter 2) and the determinant trick (Chapter 5).
