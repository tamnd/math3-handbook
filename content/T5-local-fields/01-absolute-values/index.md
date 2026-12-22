---
title: Absolute values and Ostrowski's theorem
---

Take the rational function $f = \frac{t^2 - 1}{t^3}$. It has a simple zero at $1$ and at $-1$, and a pole of order $3$ at $0$. That is one pole too many. What happens for large $t$? There $f$ is close to $\frac 1t$, so it has a simple zero at infinity. Now the books balance: $1 + 1 + 1 - 3 = 0$. @fig:labs-opening shows the four orders.

::: figure fig:labs-opening {fig=t5-labs-opening width=0.95}
The orders of $\frac{t^2 - 1}{t^3}$ at the points of the line, with the point at infinity on the right. Three zeros of order $1$ stand above the line, and the pole of order $3$ hangs below it. At every other point the order is $0$.
:::

Next take the number $\frac23$. It has a zero of order $1$ at the prime $2$ and a pole of order $1$ at the prime $3$. Here the orders add up to $0$, but for $\frac43$ they do not. For numbers the balance is about sizes: $\lvert \frac23 \rvert_2 = \frac12$, $\lvert \frac23 \rvert_3 = 3$, the usual size is $\frac23$, and the product of the three is $1$.

So numbers and functions have the same kind of list. The entries of the list belong to places. T2 defined the places of $\mathbb{Q}$ and of a number field. This chapter defines them for every field, finds all of them for the field of rational functions, and shows that finitely many places never influence each other. At the end it shows that among the complete fields only $\mathbb{R}$ and $\mathbb{C}$ have an archimedean absolute value. All other complete fields in this book obey the strong triangle inequality.

## Goals

After this chapter you can:

- decide in one line whether an absolute value is nonarchimedean, and draw its discs as the nodes of a tree;
- pass between an absolute value, a valuation and a valuation ring, and say when two of them give the same place;
- find a rational number that is near given numbers at several primes and on the real line, and prove that it always exists;
- list the places of $k(t)$, and check the product formula for a rational function;
- compute the Gauss norm of a polynomial for each radius, and use it to prove Gauss's lemma in one line;
- prove that a complete field with an archimedean absolute value is $\mathbb{R}$ or $\mathbb{C}$.

## Prerequisites

From T2, Chapter 11 you need the [[absolute-value-on-field|absolute values on a field]] with the test on the integers (@prop:padl-nonarchimedean), [[ostrowski-theorem|Ostrowski's theorem]] for $\mathbb{Q}$ (@thm:padl-ostrowski), the [[product-formula|product formula]] (@prop:padl-product) and the completion of a field (@lem:padl-completion). From A7, Chapter 10 you need the [[valuation-ring|valuation rings]] and the [[discrete-valuation-ring|discrete valuation rings]]. From A4 you need unique factorization in $k[t]$. The proof in @sec:labs-archimedean also uses two facts: a continuous real function on a [[compact-set|compact set]] has a smallest value, and an algebraic extension of $\mathbb{R}$ embeds in $\mathbb{C}$ (A5, @thm:aclo-uniqueness).

In this chapter $K$ is a field and $\lvert x \rvert$ is an absolute value on it. The usual absolute value on $\mathbb{Q}$, $\mathbb{R}$ and $\mathbb{C}$ is written $\lvert x \rvert_\infty$ when another one stands next to it, and $\lvert x \rvert_p$ is the [[p-adic-absolute-value|$p$-adic absolute value]] with $\lvert p \rvert_p = \frac 1p$. The letter $k$ is a field of constants in $k(t)$, or the residue field of $K$.
