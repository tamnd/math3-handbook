---
title: Summary
---

- The Sturm chain of $x^3 - 3x + 1$ shows three real roots without a computation of a root (@ex:rcfm-chain). The quartic $x^4 + ax + b$ is nowhere negative if and only if $b \geq 0$ and $256 b^3 \geq 27 a^4$ (@ex:rcfm-quartic).
- A field is formally real if $-1$ is not a sum of squares. It has an order if and only if it is formally real (@thm:rcfm-orderable). In characteristic different from $2$, an element is a sum of squares if and only if it is $\geq 0$ in each order (@cor:rcfm-positive).
- A real closed field is a formally real field with no formally real algebraic extension except itself (@def:rcfm-real-closed). Equivalent: the squares are the elements $\geq 0$ of an order and each polynomial of odd degree has a root; or $-1$ is not a square and $R(i)$ is algebraically closed (@thm:rcfm-equivalents). Then the order is unique, and polynomials have the intermediate value property (@cor:rcfm-intermediate).
- Sturm's theorem: over a real closed field, the number of different roots of $p$ in $(a, b)$ is $V(a) - V(b)$ if $p(a), p(b) \neq 0$ (@thm:rcfm-sturm). The number of roots does not depend on the real closed field that contains the coefficients (@cor:rcfm-sturm-line).
- Each ordered field has a real closure, and two real closures are isomorphic by exactly one isomorphism over the field (@thm:rcfm-real-closure). The real algebraic numbers are the real closure of $\mathbb{Q}$ (@cor:rcfm-algebraic-part).
- Tarski: the theory $\operatorname{RCF}$ eliminates quantifiers in $\mathcal{L}_{\mathrm{or}}$ (@thm:rcfm-tarski). So it is complete, model complete and decidable, and it is the theory of the ordered field $\mathbb{R}$ (@cor:rcfm-decidable). The projection of a semialgebraic set is semialgebraic (@cor:rcfm-tarski-seidenberg).
- A definable subset of the line is a finite union of points and open intervals (@cor:rcfm-line). Closure and interior of a semialgebraic set are semialgebraic. A definable function of one variable grows at most like a power (@prop:rcfm-growth), so the exponential function and the sine are not definable (@ex:rcfm-not-definable).
- Artin: a polynomial that is nowhere negative over a real closed field is a sum of squares of rational functions (@thm:rcfm-hilbert). The polynomial of Motzkin is nowhere negative and is no sum of squares of polynomials (@prop:rcfm-motzkin). At most $2^n$ squares are needed in $n$ variables (@thm:rcfm-pfister, stated).
- The algorithm of Cohen and Hörmander computes the sign table of a list of polynomials with field operations and signs only (@alg:rcfm-cohen-hormander, @thm:rcfm-cohen-hormander). Real quantifier elimination is doubly exponential (@thm:rcfm-doubly-exponential, stated).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $V(a)$ | the number of changes of sign in the Sturm chain at $a$ | 6.1, 6.4 |
| $V(\pm\infty)$ | the number of changes of sign at the two ends of the line | 6.4 |
| $R(i)$ | the field $R[x]/(x^2 + 1)$, for $R$ in which $-1$ is not a square | 6.3 |
| $K^{\mathrm{a}}$ | the elements of a real closed field that are algebraic over the subfield $K$ | 6.5 |
| $\mathcal{L}_{\mathrm{or}}$ | the language $\{0, 1, +, -, \cdot, <\}$ of ordered rings | 6.6 |
| $\operatorname{RCF}$ | the theory of the real closed ordered fields | 6.6 |
| $\operatorname{int} A$ | the interior of the set $A$ | 6.7 |
| $\operatorname{sgn} a$ | the sign $-1$, $0$ or $1$ of $a$ | 6.9 |
