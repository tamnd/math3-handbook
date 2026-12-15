---
title: Summary
---

1. Long division of polynomials repeats one step: divide the leading term of the running remainder by the leading term of the divisor, multiply the divisor by the result, and subtract. It stops when the running remainder is 0 or has a smaller degree than the divisor.
2. Each step keeps $p = d\,q + r$ true and lowers the degree of $r$, so long division stops.
3. The division theorem: for polynomials $p$ and $d \ne 0$ there is exactly one pair $q$, $r$ with $p = d\,q + r$ and $r = 0$ or a degree of $r$ less than the degree of $d$. They are the quotient and the remainder.
4. If the degree $k$ of $p$ is at least the degree $n$ of $d$, the quotient has the degree $k - n$.
5. A monic polynomial has the leading coefficient 1. If $p$ and $d$ have integer coefficients and $d$ is monic, the quotient and the remainder have integer coefficients.
6. Synthetic division by $x - a$ keeps only the coefficients: $b_{n-1} = a_n$, $b_{k-1} = a_k + a\,b_k$, $r = a_0 + a\,b_0$. These are the steps of the scheme of Horner, and the last number is the remainder.
7. A proper algebraic fraction $\frac{r}{d}$ has $r = 0$ or a degree of $r$ less than the degree of $d$. Always $\frac{p}{d} = q + \frac{r}{d}$ where $d(x) \ne 0$.
8. A proper algebraic fraction gets small for large $|x|$: its size is at most $\frac{C}{|x|}$ for $|x| \ge M$. So for large $|x|$ the graph of $\frac{p}{d}$ comes close to the graph of the quotient.
9. The Euclidean algorithm divides $p$ by $s$, then $s$ by the remainder, and so on. The last remainder that is not 0, made monic, is the greatest common divisor.
10. The common roots of two polynomials are the roots of their greatest common divisor.
