---
title: Summary
---

- An algebraic integer is a root of a monic polynomial in $\mathbb{Z}[x]$. It is one exactly when it multiplies a finitely generated $\mathbb{Z}$-module containing $1$ into itself (@def:bpq-algebraic-integer, @prop:bpq-module-criterion).
- Algebraic integers form a ring, a rational one is an integer, and character values are algebraic integers (@thm:bpq-ring, @prop:bpq-rational, @prop:bpq-character-values).
- The central characters $\omega_\chi(C) = |C|\chi(g)/\chi(1)$ are algebraic integers, so $\chi(1)$ divides $|G|$, and even $[G : Z(G)]$ (@prop:bpq-central-integral, @thm:bpq-degree-divides, @cor:bpq-center-degree).
- Sums over primitive roots of unity are integers, and an average of roots of unity whose companions are algebraic integers is $0$ or has absolute value $1$ (@prop:bpq-primitive-sums, @lem:bpq-average).
- If $\gcd(|C|, \chi(1)) = 1$, then $\chi(g) = 0$ or $|\chi(g)| = \chi(1)$ (@thm:bpq-class-lemma). A group with a class of size $p^k > 1$ is not simple (@thm:bpq-prime-power-class).
- Each group of order $p^aq^b$ is solvable (@thm:bpq-burnside).
- The kernel of a Frobenius group is a normal subgroup with the complement $H$, found as the intersection of the kernels of the characters $\theta_\psi$ (@thm:bpq-frobenius-kernel).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{Z}[\alpha]$ | the ring of the numbers $f(\alpha)$ with $f$ a polynomial with integer coefficients | @sec:bpq-integers |
| $\omega_\chi(C)$ | the scalar by which the class sum of $C$ acts in the representation of $\chi$, the size of $C$ times $\chi(g)/\chi(1)$ | @sec:bpq-degrees |
| $r_n(k)$ | the sum of the $k$-th powers of the primitive $n$-th roots of unity | @sec:bpq-class-lemma |
| $\alpha_j$ | a companion of an average $\alpha$ of roots of unity, with each root raised to the power $j$ | @sec:bpq-class-lemma |
| $\theta_\psi$ | the irreducible character of a Frobenius group that extends the character $\psi$ of the complement | @sec:bpq-frobenius |
