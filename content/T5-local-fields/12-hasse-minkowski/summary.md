---
title: Summary
---

- For $a, b \in \mathbb{Q}^\times$ the product of the Hilbert symbols over all places is $1$ (@thm:lhmk-product-formula). This is the reciprocity law of Gauss with its two supplements. So a conic has an even number of bad places, and one place needs no check (@cor:lhmk-one-place).
- There is a rational number with given symbols at all places if almost all signs are $1$, the product of the signs is $1$, and each place has its own solution (@thm:lhmk-given-symbols). The proof uses weak approximation and a prime of Dirichlet.
- A quadratic form over $\mathbb{Q}$ has a rational zero exactly if it has a zero in $\mathbb{R}$ and in each $\mathbb{Q}_p$ (@thm:lhmk-hasse-minkowski). An indefinite form of rank at least $5$ always has one (@cor:lhmk-meyer).
- A form represents a number over $\mathbb{Q}$ exactly if it does so at each place (@cor:lhmk-represents). Two forms are equivalent over $\mathbb{Q}$ exactly if they are equivalent at each place (@thm:lhmk-equivalence). @thm:lhmk-existence says which invariants occur.
- A whole number $n \geq 1$ is a sum of three squares exactly if it does not have the form $4^a(8b + 7)$ (@thm:lhmk-three-squares). The lemma of Davenport and Cassels turns a rational solution into a whole one (@lem:lhmk-davenport-cassels).
- The equation $2y^2 = x^4 - 17z^4$ has solutions at all places and none in $\mathbb{Q}$ (@thm:lhmk-lind-reichardt). So the principle fails for equations of degree $4$.
- Two forms over $\mathbb{Z}$ can be equivalent over $\mathbb{R}$ and over each $\mathbb{Z}_p$, but not over $\mathbb{Z}$ (@prop:lhmk-genus-example).
- Finitely many signs decide if a form has a rational zero (@alg:lhmk-decide), and a descent finds a zero of a conic (@alg:lhmk-conic).

## Symbols

In this chapter $v$ is a prime or $\infty$, and $Q$ is a quadratic form over $\mathbb{Q}$.

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{Q}_\infty$ | the field $\mathbb{R}$, as the completion at the place $\infty$ | chapter page |
| $(a, b)_v$ | the Hilbert symbol in $\mathbb{Q}_v$ | @sec:lhmk-product-formula |
| $e(u)$ | the class of $\frac{u - 1}2$ modulo $2$, for $u \in \mathbb{Z}_2^\times$ | @sec:lhmk-product-formula |
| $o(u)$ | the class of $\frac{u^2 - 1}8$ modulo $2$, for $u \in \mathbb{Z}_2^\times$ | @sec:lhmk-product-formula |
| $d(Q)$ | the discriminant, a class in $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ | chapter page |
| $\varepsilon_v(Q)$ | the Hasse invariant of $Q$ over $\mathbb{Q}_v$ | chapter page |

## Which conditions are left?

| Rank | Real place | Primes to check | Remark |
| --- | --- | --- | --- |
| rank $2$ | signs differ | $2$ and all primes that divide a coefficient | $-d(Q)$ must be a square |
| rank $3$ | signs differ | $2$ and all primes that divide a coefficient | one place is free |
| rank $4$ | signs differ | $2$ and all primes that divide a coefficient | a zero can be missing only where $d(Q)$ is a square |
| rank $5$ or more | signs differ | none | Meyer's theorem |

## What does "at all places" decide?

| Question | Is the answer at all places enough? | Where |
| --- | --- | --- |
| zero of a quadratic form over $\mathbb{Q}$ | yes | @thm:lhmk-hasse-minkowski |
| value of a quadratic form over $\mathbb{Q}$ | yes | @cor:lhmk-represents |
| equivalence of forms over $\mathbb{Q}$ | yes | @thm:lhmk-equivalence |
| equivalence of forms over $\mathbb{Z}$ | no | @prop:lhmk-genus-example |
| zero of an equation of degree $3$ or $4$ | no | @sec:lhmk-failure |
