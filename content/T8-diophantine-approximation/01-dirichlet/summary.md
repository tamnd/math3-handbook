---
title: Summary
---

- For a real $n \times m$ matrix $A$ and $Q \geq 1$ there are integer vectors $q \neq 0$ and $p$ with $|q|_\infty \leq Q$ and $|Aq - p|_\infty < Q^{-m/n}$ (@thm:dgeo-dirichlet).
- If $1, \alpha_1, \dots, \alpha_n$ is a basis of a real number field, then the exponent $n$ cannot be improved for the form $q \cdot \alpha - p$ (@thm:dgeo-perron). The same holds for the exponent $\frac1n$ of one common denominator (@cor:dgeo-bad-transpose).
- The product of the successive minima and the volume of the body is the covolume up to a constant that depends only on $n$ (@thm:dgeo-second-theorem, @cor:dgeo-second-general).
- Vectors that attain the minima need not be a basis (@ex:dgeo-not-a-basis).
- The minima of the polar body on the dual lattice are the reciprocals in reverse order, up to a constant (@thm:dgeo-dual-minima).
- The exponents $\omega$ and $\lambda$ bound each other (@thm:dgeo-khinchin-transference).
- If $1, \alpha_1, \dots, \alpha_n$ are independent over $\mathbb{Q}$, then the multiples of $\alpha$ come near every point modulo $1$ (@thm:dgeo-kronecker). In general the integer relations of $\alpha$ decide which points are approached (@cor:dgeo-kronecker-relations).
- The LLL algorithm finds in few steps a vector of length at most $2^{(n-1)/2}\lambda_1$ (@thm:dgeo-lll). It gives common denominators and integer relations.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert x \rVert$ | the distance from the real number $x$ to the nearest integer | @sec:dgeo-opening |
| $\lvert x \rvert_\infty$ | the largest absolute value of a coordinate of a vector $x$ | @sec:dgeo-opening |
| $\omega(\alpha)$ | the exponent of the linear form with the coefficients $\alpha$ | @sec:dgeo-systems |
| $\lambda(\alpha)$ | the exponent of one denominator for the numbers $\alpha$ | @sec:dgeo-systems |
| $\lvert x \rvert_K$ | the norm with the unit ball $K$ | @sec:dgeo-minima |
| $\lambda_i(K, \Lambda)$ | the $i$-th successive minimum | @sec:dgeo-minima |
| $K^*$ | the polar body of the convex body $K$ | @sec:dgeo-transference |
| $\Lambda^*$ | the dual lattice of $\Lambda$ | @sec:dgeo-transference |
