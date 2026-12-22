---
title: Dirichlet characters and L-functions
---

A prime $p > 2$ has the form $4k + 1$ or $4k + 3$. Up to $10^6$ there are 39 175 primes of the first form and 39 322 of the second (@fig:anch-opening). The two classes get almost equal shares, but the primes give no reason for this. We need a function that knows the class of $n$ and also knows how $n$ is a product of primes. Which functions do both, and what does $\zeta(s)$ become when we put them into its series?

::: figure fig:anch-opening {fig=t3-anch-opening width=0.95}
Left: the number of primes $4k + 1$ (solid) and $4k + 3$ (dashed) up to $x$, for $x \le 200$. Right: the second number minus the first for $x \le 10000$. Up to $10^4$ it is never below $0$, and it is at most $19$.
:::

Such functions are the characters modulo $q$. Chapter 5 uses them to prove that each class $a$ modulo $q$ with $\gcd(a, q) = 1$ contains infinitely many primes. This chapter prepares the functions $L(s, \chi)$ as Chapter 2 prepared $\zeta(s)$. The new parts are the finite sums that come with a modulus.

## Goals

After this chapter you can:

- write down all characters modulo $q$, and write one residue class as a mean over them;
- find the conductor of a character, and find the primitive character behind it;
- list the real primitive characters, and compute their values by the Jacobi symbol;
- compute the absolute value of a Gauss sum, and the exact value for a real character;
- bound the sum of a character over any interval by $\sqrt q \log q$;
- continue $L(s, \chi)$ to the whole plane, and prove its functional equation;
- write $L'(s, \chi)/L(s, \chi)$ as a sum over zeros, and find the first zeros with a computer.

## Prerequisites

From T1 you need the units modulo $q$: [[primitive-root|primitive roots]], indices, the units modulo $2^k$ (Chapter 2), the [[chinese-remainder-theorem|Chinese remainder theorem]] (Chapter 1), [[mobius-inversion|Möbius inversion]] (Chapter 5) and quadratic reciprocity with the [[jacobi-symbol|Jacobi symbol]] (Chapter 4). From N5 you need the [[gamma-function|gamma function]] and [[hadamard-factorization-theorem|Hadamard's theorem]]. From this book you need partial summation and the [[euler-product|Euler product]] of Chapter 1. From Chapter 2 you need the theta function with a shift, the Euler-Maclaurin formula, Stirling's formula and the theorem of Phragmén and Lindelöf.

In this chapter $q \ge 1$ is an integer, $s = \sigma + it$, $\log$ is the natural logarithm and $e(x) = e^{2\pi i x}$. A sum over $n$ modulo $q$ has one term for each class. Sums over $\chi$ without another condition run over all characters modulo $q$. A constant in an $O$ that depends on a parameter has it as an index, and it never depends on $q$ or $\chi$ without a word.
