---
title: The p-adic numbers as a first look
---

Does the equation $x^2 = 2$ have a solution? It has none in $\mathbb{Q}$, and it has two in $\mathbb{R}$. Now ask the question modulo $7$, modulo $49$, modulo $343$ and so on. The answer is always yes. The numbers $3$, $10$, $108$, $2166$ solve it modulo $7$, $7^2$, $7^3$, $7^4$, and each of them continues the one before. @fig:padl-opening shows the solutions as classes that lie inside each other.

::: figure fig:padl-opening {fig=t2-padl-opening width=0.95}
The solutions of $x^2 \equiv 2$ modulo $7$, $49$, $343$ and $2401$ that start with $3$. The first bar shows the classes modulo $7$. Each bar below shows the seven subclasses of the filled class, and exactly one of them contains solutions of the next congruence.
:::

The classes shrink to one point, and this point is a number $\xi$ with $\xi^2 = 2$. It is neither rational nor real. It lives in the field $\mathbb{Q}_7$ of the $7$-adic numbers. For each prime $p$ there is such a field $\mathbb{Q}_p$. The real field and the fields $\mathbb{Q}_p$ are all the completions of $\mathbb{Q}$. In them equations become easier, and often the answers for all of them together give the answer in $\mathbb{Q}$.

## Goals

After this chapter you can:

- list all absolute values on $\mathbb{Q}$, and prove that the list is complete;
- compute with $p$-adic numbers by their digits;
- find a root of a polynomial in $\mathbb{Z}_p$ from a good approximation, and say how fast Newton's method converges;
- bound the number of zeros of a $p$-adic power series, and use the bound to solve $x^2 + 7 = 2^n$;
- decide whether a conic $ax^2 + by^2 + cz^2 = 0$ has a rational point by a look at $\mathbb{R}$ and finitely many fields $\mathbb{Q}_p$;
- list all absolute values on a number field, and read the primes over $p$ and the products $ef$ from a factorization over $\mathbb{Q}_p$.

## Prerequisites

From N3 you need the [[p-adic-absolute-value|$p$-adic absolute value]] (Chapter 1), the [[completion]] of a metric space with the first facts on $\mathbb{Q}_p$ (Chapter 3), and [[compact-set|compactness]] (Chapter 4). From A7 you need the [[discrete-valuation-ring|discrete valuation rings]] of Chapter 10. From this volume you need the primes and norms of Chapters 1 to 4. You also need two results of Chapter 8, the units of $\mathbb{Q}(\sqrt{-7})$ and Legendre's theorem.

In this chapter $p$ is a prime number, $v_p$ is the $p$-adic valuation, and $\lvert x \rvert_p = p^{-v_p(x)}$ for $x \neq 0$. The usual absolute value on $\mathbb{Q}$ is written $\lvert x \rvert_\infty$ when it stands next to the others.
