---
title: Summary
---

- In a finite lattice many terms of the recursion for $\mu(\hat{0}, \hat{1})$ cancel. The theorems of this chapter tell which terms are enough (@sec:mfl-opening).
- The Möbius algebra $A(L)$ of a finite lattice has the basis $L$ and the product $x \cdot y = x \wedge y$ (@def:mfl-mobius-algebra). The elements $e_x = \sum_{y \le x} \mu(y, x) \, y$ are orthogonal idempotents, and $x = \sum_{y \le x} e_y$ (@prop:mfl-idempotents). So $A(L)$ is a product of $\lvert L \rvert$ copies of $\mathbb{Q}$.
- Weisner: if $a > \hat{0}$, then the sum of $\mu(\hat{0}, x)$ over all $x$ with $x \vee a = \hat{1}$ is $0$ (@thm:mfl-weisner). With a good choice of $a$, few terms remain, and the values for subsets and divisors follow in a few lines.
- In a finite semimodular lattice the sign of $\mu(x, y)$ is $(-1)^{\rho(y) - \rho(x)}$ or $\mu(x, y) = 0$. If the lattice is also atomistic, then $\mu(x, y) \ne 0$ for all $x \le y$ (@thm:mfl-sign).
- Crosscuts: $\mu(\hat{0}, \hat{1}) = \sum_k (-1)^k N_k$, where $N_k$ is the number of sets of $k$ atoms with join $\hat{1}$ (@thm:mfl-crosscut). If $\hat{1}$ is not a join of atoms, then $\mu(\hat{0}, \hat{1}) = 0$ (@cor:mfl-atoms). The same sum works for each crosscut (@thm:mfl-crosscut-general).
- Crapo: for each $a$, $\mu(\hat{0}, \hat{1})$ is the sum of $\mu(\hat{0}, x) \, \mu(y, \hat{1})$ over the pairs $x \le y$ of complements of $a$ (@thm:mfl-crapo). If some element has no complement, then $\mu(\hat{0}, \hat{1}) = 0$ (@cor:mfl-no-complement).
- For a closure operator on a finite lattice, the sums of $\mu(x, z)$ over the elements $z$ with a given closure give the Möbius function of the closed elements (@prop:mfl-closure). In a lattice of down-sets, $\mu(D, E)$ is $(-1)^{\lvert E \setminus D \rvert}$ or $0$ (@prop:mfl-down-sets). From this, $\Omega(P, -m) = (-1)^n \Omega^{\circ}(P, m)$ for a poset with $n$ elements (@thm:mfl-reciprocity).
- The determinant of the matrix $f(x \wedge y)$ over a down-set of a finite lattice is a product of the values $g(x) = \sum_{y \le x} \mu(y, x) f(y)$ (@prop:mfl-determinant). For the numbers $\gcd(i, j)$ this gives $\varphi(1) \, \varphi(2) \cdots \varphi(n)$ (@eq:mfl-smith).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A(L)$ | the Möbius algebra of a finite lattice $L$, with the product $x \cdot y = x \wedge y$ | @sec:mfl-mobius-algebra |
| $A^{\vee}(L)$ | the dual Möbius algebra of $L$, with the product $x \cdot y = x \vee y$ | @sec:mfl-mobius-algebra |
| $e_x$ | the idempotent $\sum_{y \le x} \mu(y, x) \, y$ of $A(L)$ | @sec:mfl-mobius-algebra |
| $f_x$ | the idempotent $\sum_{y \ge x} \mu(x, y) \, y$ of $A^{\vee}(L)$ | @sec:mfl-mobius-algebra |
| $L^{*}$ | the dual lattice, the set $L$ with the order reversed | @sec:mfl-mobius-algebra |
| $N_k$ | the number of sets of $k$ atoms with join $\hat{1}$ | @sec:mfl-crosscuts |
| $\operatorname{comp}(a)$ | the set of the complements of an element $a$ of a lattice | @sec:mfl-crapo |
| $\overline{x}$ | the closure of an element $x$ under a closure operator on a lattice | @sec:mfl-closures |
| $\mu_Q$ | the Möbius function of the poset $Q$ of the closed elements | @sec:mfl-closures |
| $\eta$ | the function $\zeta - \delta$ of an incidence algebra | @sec:mfl-closures |
| $\Omega^{\circ}(P, m)$ | the number of strictly order-preserving maps $P \to [m]$ | @sec:mfl-closures |
| $\varphi(n)$ | the number of $i \in [n]$ with $\gcd(i, n) = 1$ | @sec:mfl-determinant |
