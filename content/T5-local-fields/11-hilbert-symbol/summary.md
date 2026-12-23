---
title: Summary
---

- A nondegenerate form with a zero splits off the hyperbolic form $H$, and it is universal (@prop:lqfm-isotropic). A common part can be cancelled (@thm:lqfm-cancellation), and each form is $H^m \perp Q_0$ with a unique anisotropic part $Q_0$ (@thm:lqfm-decomposition).
- Over a finite field of odd order the rank and the discriminant decide the class, and each form of rank $3$ has a zero (@prop:lqfm-finite). For an odd residue characteristic two unit forms over the residue field decide if a form has a zero (@cor:lqfm-two-parts).
- The Hilbert symbol $(a, b)$ is $1$ if $z^2 = ax^2 + by^2$ has a nontrivial solution, which means that $b$ is a norm from $K(\sqrt a)$ (@prop:lqfm-norm). Over a local field it is bimultiplicative and nondegenerate (@thm:lqfm-symbol), with short formulas for odd $q$ and for $\mathbb{Q}_2$ (@thm:lqfm-formulas).
- The Hasse invariant is the product of the symbols $(a_i, a_j)$ with $i < j$. It depends only on the class of the form (@thm:lqfm-hasse-invariant).
- Rank, $d$ and $\varepsilon$ decide if a form has a zero (@thm:lqfm-isotropy). From rank $5$ on there is always one. The same three invariants decide the class (@thm:lqfm-classification).
- Over a local field there is exactly one quaternion algebra $D$ that is a division algebra, and its norm is the only anisotropic form of rank $4$ (@thm:lqfm-quaternion).
- Let all entries of a diagonal form have valuation $0$ or $1$. Then a zero modulo $p^3$, or modulo $2^5$ for $p = 2$, with a unit coordinate gives a zero in $\mathbb{Q}_p$ (@prop:lqfm-lifting).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\langle a_1, \dots, a_n \rangle$ | the diagonal form $a_1x_1^2 + \dots + a_nx_n^2$ | @sec:lqfm-forms |
| $d(Q)$ | the discriminant, a class in $K^\times/K^{\times 2}$ | @sec:lqfm-forms |
| $Q \perp Q'$ | the orthogonal sum | @sec:lqfm-forms |
| $H$ | the hyperbolic form $xy$; the form $H^m$ is the orthogonal sum of $m$ copies | @sec:lqfm-forms |
| $(a, b)$ | the Hilbert symbol of $a, b \in K^\times$ | @sec:lqfm-symbol |
| $(a, b)_v$ | the Hilbert symbol in $\mathbb{Q}_v$, for a prime $v$ or $v = \infty$ | @sec:lqfm-symbol |
| $N_a$ | the group of norms from $K(\sqrt a)$ | @sec:lqfm-symbol |
| $e(u)$ | the class of $\frac{u - 1}2$ modulo $2$, for $u \in \mathbb{Z}_2^\times$ | @sec:lqfm-formulas |
| $o(u)$ | the class of $\frac{u^2 - 1}8$ modulo $2$, for $u \in \mathbb{Z}_2^\times$ | @sec:lqfm-formulas |
| $\varepsilon(Q)$ | the Hasse invariant | @sec:lqfm-hasse |
| $\mathsf A_{a, b}$ | the quaternion algebra with $i^2 = a$ and $j^2 = b$ | @sec:lqfm-quaternion |

## When does a form have a zero?

| Rank | Zero exactly if | It represents $a$ exactly if | Number of classes |
| --- | --- | --- | --- |
| rank $1$ | never | $a = d$ | $N$ |
| rank $2$ | $d = -1$ | $(a, -d) = \varepsilon$ | $2N - 1$ |
| rank $3$ | $\varepsilon = (-1, -d)$ | $a \neq -d$ or $\varepsilon = (-1, -d)$ | $2N$ |
| rank $4$ | $d \neq 1$ or $\varepsilon = (-1, -1)$ | always | $2N$ |
| rank $5$ or more | always | always | $2N$ |

Here $N$ is the number of square classes of $K$. It is $4$ if the residue characteristic is odd, and $2^{d + 2}$ for an extension of $\mathbb{Q}_2$ of degree $d$.
