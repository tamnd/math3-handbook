---
title: Symmetric polynomials
---

We start with a fixed number $n \ge 1$ of variables. This section defines the symmetric polynomials in $x_1, \dots, x_n$ and finds a first basis of them. All coefficients are integers.

## The action of the symmetric group

A monomial in $x_1, \dots, x_n$ is $x^\alpha = x_1^{\alpha_1} x_2^{\alpha_2} \cdots x_n^{\alpha_n}$, where the exponent $\alpha = (\alpha_1, \dots, \alpha_n)$ is a vector of integers $\alpha_i \ge 0$. Its degree is $\lvert \alpha \rvert = \alpha_1 + \dots + \alpha_n$. A permutation $\sigma$ in the [[symmetric-group|symmetric group]] $S_n$ acts on the [[polynomial-ring|polynomial ring]] $\mathbb{Z}[x_1, \dots, x_n]$ by the rule $\sigma \cdot x_i = x_{\sigma(i)}$. This extends in one way to a ring homomorphism, and

$$ \sigma \cdot x^\alpha = x_{\sigma(1)}^{\alpha_1} \cdots x_{\sigma(n)}^{\alpha_n} . $$

So $\sigma$ moves the exponent $\alpha_i$ from the place $i$ to the place $\sigma(i)$. For example, the transposition $(1\,2)$ sends $x_1^2 x_2 x_3^5$ to $x_2^2 x_1 x_3^5$. The rule gives an action, since $(\sigma \tau) \cdot x_i = x_{\sigma(\tau(i))} = \sigma \cdot (\tau \cdot x_i)$. Each $\sigma$ acts as a ring automorphism with the inverse $\sigma^{-1}$, and it keeps the degree of each monomial.

::: definition def:symf-symmetric-polynomial (Symmetric polynomial) {lean="none: Mathlib has MvPolynomial.IsSymmetric and symmetricSubalgebra; the tie waits for the Lean follower"}
A polynomial $f \in \mathbb{Z}[x_1, \dots, x_n]$ is symmetric if $\sigma \cdot f = f$ for every $\sigma \in S_n$. The symmetric polynomials form the set $\Lambda_n$. For $d \ge 0$, the set $\Lambda_n^d$ consists of the symmetric polynomials that are homogeneous of degree $d$, together with $0$.
:::

Since each $\sigma$ is a ring homomorphism, sums and products of symmetric polynomials are symmetric. So $\Lambda_n$ is a subring of $\mathbb{Z}[x_1, \dots, x_n]$, and it contains the integers. Since $\sigma$ keeps degrees, a polynomial is symmetric exactly when each of its homogeneous parts is symmetric. So $\Lambda_n$ is the direct sum of the groups $\Lambda_n^d$, and $\Lambda_n^d \Lambda_n^e \subseteq \Lambda_n^{d+e}$.

The polynomials $x_1 + x_2 + x_3$ and $x_1 x_2 x_3$ lie in $\Lambda_3$. The polynomial $x_1^2 x_2$ does not: the transposition $(2\,3)$ sends it to $x_1^2 x_3$. The product of the differences $v = (x_1 - x_2)(x_1 - x_3)(x_2 - x_3)$ is not symmetric either. A transposition changes the sign of $v$, while the cyclic permutation $(1\,2\,3)$ keeps it. But $v^2$ is symmetric. Galois theory in A5 meets the same polynomials, and this chapter needs nothing from it.

## Coefficients and orbits

Write $f = \sum_\alpha c_\alpha x^\alpha$. Then $\sigma \cdot f$ has the coefficient $c_\alpha$ at the monomial $\sigma \cdot x^\alpha$. So $f$ is symmetric exactly when $c_\alpha = c_\beta$ for all exponents $\alpha$ and $\beta$ that are rearrangements of each other. In other words, the coefficient is constant on each orbit of $S_n$ on the monomials.

Each orbit contains exactly one monomial whose exponent decreases weakly: we sort the entries of $\alpha$. This sorted exponent is a [[integer-partition|partition]] $\lambda$ with at most $n$ nonzero parts, padded with zeros to the length $n$. So the orbits of monomials correspond to the partitions $\lambda$ with $\ell(\lambda) \le n$.

For such a $\lambda$, the monomial symmetric polynomial $m_\lambda(x_1, \dots, x_n)$ is the sum of all the different monomials $x^\alpha$ whose exponent $\alpha$ is a rearrangement of $(\lambda_1, \dots, \lambda_n)$. Each monomial of the orbit occurs once. If $\ell(\lambda) > n$, we set $m_\lambda(x_1, \dots, x_n) = 0$.

::: example ex:symf-orbit-21 (An orbit of six monomials) {lean="none: a worked example"}
In three variables, the orbit of $x_1^2 x_2$ has six monomials, one for each placement of the exponents $2$ and $1$ on two of the three variables:

$$ m_{21}(x_1, x_2, x_3) = x_1^2 x_2 + x_1^2 x_3 + x_2^2 x_1 + x_2^2 x_3 + x_3^2 x_1 + x_3^2 x_2 . $$

@fig:symf-orbit draws them. The two transpositions $(1\,2)$ and $(2\,3)$ join them in a hexagon. In four variables the orbit has twelve monomials. In general $m_\lambda(x_1, \dots, x_n)$ has $n! / \big( (n - \ell(\lambda))! \prod_i m_i(\lambda)! \big)$ monomials, since the stabilizer of the sorted exponent permutes the places of equal entries.
:::

::: figure fig:symf-orbit {fig=d6-symf-orbit width=0.6}
The six monomials of $m_{21}(x_1, x_2, x_3)$. A line joins two monomials that the transposition $(1\,2)$ or $(2\,3)$ exchanges. The marked monomial is $x_1^2 x_2$, the only one whose exponent $(2, 1, 0)$ decreases weakly.
:::

::: proposition prop:symf-monomial-basis (The monomial basis) {lean="none: Mathlib has msymm, but not the statement that the msymm form a basis"}
The polynomials $m_\lambda(x_1, \dots, x_n)$ with $\ell(\lambda) \le n$ form a basis of $\Lambda_n$ as a free abelian group. Those with $\lvert \lambda \rvert = d$ form a basis of $\Lambda_n^d$. So $\Lambda_n^d$ is free of rank equal to the number of partitions of $d$ into at most $n$ parts.
:::

::: proof
Let $f = \sum_\alpha c_\alpha x^\alpha$ be symmetric. For each partition $\lambda$ with $\ell(\lambda) \le n$, let $c_\lambda$ be the coefficient of $x^\lambda = x_1^{\lambda_1} \cdots x_n^{\lambda_n}$. By the orbit criterion, all monomials of the orbit of $x^\lambda$ have the coefficient $c_\lambda$ in $f$. The orbits cover all monomials and do not overlap. So

$$ f = \sum_{\ell(\lambda) \le n} c_\lambda \, m_\lambda(x_1, \dots, x_n) , $$

and the sum is finite, since $f$ has finitely many monomials. The coefficients in such a sum are unique: the coefficient of $m_\lambda$ is the coefficient of $x^\lambda$ in the sum, because different $\lambda$ give orbits that do not meet. So the $m_\lambda$ form a basis. If $f$ is homogeneous of degree $d$, only partitions of $d$ occur, which gives the basis of $\Lambda_n^d$.
:::

In the language of Chapter 1, the rank of $\Lambda_n^d$ is the number of partitions of $d$ whose diagram has at most $n$ rows. For $d \le n$ this is the number $p(d)$ of all partitions of $d$.

::: example ex:symf-discriminant-m (A discriminant in the monomial basis) {lean="none: a worked example"}
Take $\Delta = (x_1 - x_2)^2 (x_1 - x_3)^2 (x_2 - x_3)^2$, the square of $v$. It is symmetric and homogeneous of degree $6$, so it is a combination of the $m_\lambda$ with $\lambda \vdash 6$ and $\ell(\lambda) \le 3$. The proof says how to find the coefficients: read the coefficient of $x^\lambda$ for each such $\lambda$. Expand $v$ first:

$$ v = x_1^2 x_2 - x_1^2 x_3 - x_2^2 x_1 + x_2^2 x_3 + x_3^2 x_1 - x_3^2 x_2 . $$

The square of $v$ has $x_1^4 x_2^2$ only from the square of the first term, so its coefficient is $1$. The monomial $x_1^3 x_2^3$ comes from $2 \cdot (x_1^2 x_2)(-x_2^2 x_1)$, with the coefficient $-2$. In the same way we find the other coefficients, and a program confirms them:

$$ \Delta = m_{42} - 2 m_{411} - 2 m_{33} + 2 m_{321} - 6 m_{222} . $$

The partitions $(6)$ and $(5, 1)$ do not occur. Put $x_3 = 0$: then $\Delta$ becomes $(x_1 - x_2)^2 x_1^2 x_2^2$, in which no variable has an exponent above $4$.
:::

::: check chk:symf-polynomials
1. Which of these lie in $\Lambda_3$: $x_1 x_2 + x_2 x_3 + x_3 x_1$, $x_1^2 x_2 + x_2^2 x_3 + x_3^2 x_1$, $(x_1 + x_2)(x_2 + x_3)(x_3 + x_1)$?
2. How many monomials does $m_{221}(x_1, x_2, x_3, x_4)$ have?
3. What is the rank of $\Lambda_2^4$? List a basis.
:::
