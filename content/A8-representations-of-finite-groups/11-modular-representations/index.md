---
title: A first look at modular representations
---

Maschke's theorem needs $|G| \ne 0$ in $k$. What is left of the theory when the characteristic $p$ of $k$ divides $|G|$? Then a **modular representation** of $G$ is a $k[G]$-module. Submodules need not have complements, and the simple modules no longer tell the whole story. Already $S_3$ on $k^3$ behaves differently over $\mathbb{F}_2$ and over $\mathbb{F}_3$ (@fig:modr-opening).

::: figure fig:modr-opening {fig=a8-modr-opening width=0.95}
The submodules of the permutation module $k^3$ of $S_3$. Over $\mathbb{F}_2$ they form a diamond, and $k^3 = L \oplus V_0$. Over $\mathbb{F}_3$ they form a chain, with the factors $1$, $\operatorname{sgn}$ and $1$, and the line $L$ of $(1, 1, 1)$ has no complement.
:::

This chapter studies $k[G]$ through its radical, its simple modules and its principal indecomposable modules. Brauer counted the simple modules with the $p$-regular classes, and he lifted their eigenvalues to $\mathbb{C}$ to get Brauer characters. Reduction modulo $p$ then links ordinary characters with Brauer characters through the decomposition matrix $D$. The Cartan matrix is $C = D^{\mathsf T}D$, and blocks split both. A Go package spins submodules over $\mathbb{F}_p$, computes Brauer characters, and finds $D$ and $C$ for $S_3$, $S_4$ and $S_5$.

## Goals

After this chapter you can:

- decompose a module of $C_p$ in characteristic $p$, and explain why Maschke's theorem fails;
- find the radical and the simple modules of a small group algebra;
- count the simple modules with the $p$-regular classes;
- compute Brauer characters and decomposition matrices of small groups;
- find Cartan matrices and blocks, and recognize blocks of defect zero.

## Prerequisites

From this volume you need Maschke's theorem (@thm:msk-maschke, @prop:msk-converse), the central idempotents (@thm:chor-central-idempotents), and the tables of $S_3$ and $S_4$ (Chapter 4). You also need the facts on algebraic integers of Chapter 7 (@prop:bpq-rational, @thm:bpq-degree-divides). From A6 you need the Krull-Schmidt theorem (Chapter 9), the [[jacobson-radical|Jacobson radical]] and [[principal-indecomposable-module|principal indecomposable modules]] (Chapter 12), and finite division rings (Chapter 13). From A4 you need cyclotomic polynomials modulo a prime (Chapter 6) and [[jordan-block|Jordan blocks]] (Chapter 10).
