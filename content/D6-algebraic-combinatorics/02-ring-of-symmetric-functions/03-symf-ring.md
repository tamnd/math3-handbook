---
title: Without end
---

An identity such as $(x_1 + x_2 + x_3)(x_1 x_2 + x_1 x_3 + x_2 x_3) = m_{21} + 3 x_1 x_2 x_3$ has a twin in each number of variables. This section puts all of them into one ring. Its elements are series in infinitely many variables, with a bound on the degree.

## Series of bounded degree

Take the variables $x_1, x_2, x_3, \dots$, one for each positive integer. An exponent is now a sequence $\alpha = (\alpha_1, \alpha_2, \dots)$ of integers $\alpha_i \ge 0$ with only finitely many $\alpha_i \neq 0$. It gives the monomial $x^\alpha = \prod_{\alpha_i > 0} x_i^{\alpha_i}$ of degree $\lvert \alpha \rvert = \sum_i \alpha_i$. A formal series $f = \sum_\alpha c_\alpha x^\alpha$ is any choice of one integer $c_\alpha$ for each exponent. The series of @def:formal-power-series in D1 have one variable and real coefficients. Here too, a series is only the list of its coefficients. We use series over any commutative ring of coefficients in the same way. It has bounded degree if there is a number $d$ with $c_\alpha = 0$ for all $\lvert \alpha \rvert > d$.

The series $x_1 + x_2 + x_3 + \cdots$ has bounded degree, but it is not a polynomial: it has infinitely many terms. We add series coefficient by coefficient. The product of $f = \sum a_\alpha x^\alpha$ and $g = \sum b_\beta x^\beta$ is

$$ f g = \sum_\gamma \Big( \sum_{\alpha + \beta = \gamma} a_\alpha b_\beta \Big) x^\gamma . $$ {#eq:symf-product}

The inner sum is finite: $\alpha + \beta = \gamma$ forces $\alpha_i \le \gamma_i$ for all $i$, and only finitely many exponents $\alpha$ satisfy this. If $f$ and $g$ have degrees at most $d$ and $e$, then $fg$ has degree at most $d + e$. So the series of bounded degree form a commutative ring. We call it $P$, and $P_{\mathbb{Q}}$ is the same ring with rational coefficients.

A permutation $\sigma$ of the positive integers acts on $P$ by $\sigma \cdot x_i = x_{\sigma(i)}$, as in @sec:symf-polynomials. On coefficients, $\sigma \cdot f$ has the coefficient $c_\alpha$ at the exponent $\beta$ with $\beta_{\sigma(i)} = \alpha_i$. This is again a ring automorphism, by @eq:symf-product. We use the group $S_\infty$ of the permutations that move only finitely many numbers.

::: definition def:symf-ring (The ring of symmetric functions) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
A **symmetric function** is a series $f \in P$ of bounded degree, with integer coefficients, such that $\sigma \cdot f = f$ for every $\sigma \in S_\infty$. The symmetric functions form the **ring of symmetric functions** $\Lambda$. For $n \ge 0$ the group $\Lambda^n$ consists of the symmetric functions that are homogeneous of degree $n$, together with $0$. The ring $\Lambda_{\mathbb{Q}}$ is defined in the same way with rational coefficients.
:::

The upper index and the lower index mean different things. $\Lambda^3$ is a group of series of degree $3$ in infinitely many variables. $\Lambda_3$ is the ring of symmetric polynomials of all degrees in three variables.

A symmetric function is not a function: it is a formal series, and we never put numbers into all its variables. The name is the tradition.

The condition $\sigma \cdot f = f$ for all $\sigma \in S_\infty$ says that $c_\alpha = c_\beta$ whenever the nonzero entries of $\alpha$ and $\beta$ are the same numbers with the same multiplicities. Indeed, a permutation keeps this multiset. Conversely, if $\alpha$ and $\beta$ have the same multiset of nonzero entries, a permutation of the finite set of places where $\alpha$ or $\beta$ is nonzero carries $\alpha$ to $\beta$. A permutation of all positive integers also keeps the multiset. So invariance under $S_\infty$ and invariance under all permutations of the variables are the same condition. Both say: the coefficient $c_\alpha$ depends only on the partition $\lambda$ that we get when we sort the nonzero entries of $\alpha$.

::: definition def:symf-monomial (Monomial symmetric function) {lean="none: Mathlib has msymm only in finitely many variables"}
For a partition $\lambda$, the **monomial symmetric function** $m_\lambda$ is the sum of all monomials $x^\alpha$ whose sorted nonzero entries form $\lambda$. We set $m_\emptyset = 1$.
:::

So $m_1 = x_1 + x_2 + \cdots$, and $m_{21} = \sum x_i^2 x_j$ over all pairs $i \neq j$, and $m_{11} = \sum_{i < j} x_i x_j$. Each $m_\lambda$ has bounded degree $\lvert \lambda \rvert$ and lies in $\Lambda$.

Two series show what the definition excludes. The product $x_1 x_2 x_3 \cdots$ is not in $P$ at all: its exponent would have infinitely many nonzero entries. The product $\prod_{i \ge 1} (1 + x_i)$ is a formal series, since each square-free monomial occurs once in it. All permutations of the variables fix it. But it is the sum of $m_{1^k}$ over all $k \ge 0$, so its degree is not bounded, and it is not in $\Lambda$.

::: proposition prop:symf-ring-basis (Grading and basis) {lean="none: no ring of symmetric functions in Mathlib"}
$\Lambda$ is a subring of $P$, and it is the direct sum of the groups $\Lambda^n$, with $\Lambda^d \Lambda^e \subseteq \Lambda^{d+e}$. The functions $m_\lambda$ with $\lambda \vdash n$ form a basis of $\Lambda^n$, so $\Lambda^n$ is free of rank $p(n)$. The $m_\lambda$ for all partitions $\lambda$ form a basis of $\Lambda$.
:::

::: proof
Each $\sigma \in S_\infty$ is a ring automorphism of $P$ that keeps degrees, so the invariant series form a subring, and the homogeneous parts of an invariant series are invariant. A series of bounded degree has only finitely many nonzero homogeneous parts, so $\Lambda$ is the direct sum of the $\Lambda^n$. A homogeneous $f \in \Lambda^n$ has the coefficient $c_\lambda$ at all monomials of the class of $\lambda$, and only partitions of $n$ occur. So $f = \sum_{\lambda \vdash n} c_\lambda m_\lambda$, a finite sum, and the coefficients are unique since different classes do not meet.
:::

## Truncation

Put $x_i = 0$ for all $i > n$. On a series $f = \sum c_\alpha x^\alpha$ this keeps the terms with $\alpha_i = 0$ for $i > n$. Since $f$ has bounded degree, finitely many terms remain, and we get a polynomial $\pi_n(f) \in \mathbb{Z}[x_1, \dots, x_n]$. The map $\pi_n$ is a ring homomorphism. In @eq:symf-product, if $\gamma$ has no nonzero entries beyond the place $n$, then neither $\alpha$ nor $\beta$ has one.

::: proposition prop:symf-truncation (Truncation) {lean="none: no ring of symmetric functions in Mathlib"}
Let $n \ge 1$. The truncation $\pi_n$ maps $\Lambda$ onto $\Lambda_n$, and

$$ \pi_n(m_\lambda) = \begin{cases} m_\lambda(x_1, \dots, x_n) & \text{if } \ell(\lambda) \le n , \\ 0 & \text{if } \ell(\lambda) > n . \end{cases} $$

On $\Lambda^d$ the map $\pi_n$ is injective if and only if $d \le n$.
:::

::: proof
A permutation in $S_n$ is also a permutation in $S_\infty$ that fixes all $i > n$. It commutes with $\pi_n$. So $\pi_n(f)$ is symmetric for $f \in \Lambda$. The monomials of $m_\lambda$ without variables beyond $x_n$ are the rearrangements of $(\lambda_1, \dots, \lambda_n)$ if $\ell(\lambda) \le n$; if $\ell(\lambda) > n$, there is none. This gives the formula. The image contains the basis of @prop:symf-monomial-basis, so $\pi_n$ is onto.

Let $f = \sum_{\lambda \vdash d} c_\lambda m_\lambda$. Then $\pi_n(f) = \sum_{\ell(\lambda) \le n} c_\lambda m_\lambda(x_1, \dots, x_n)$, and this is $0$ exactly when $c_\lambda = 0$ for all $\lambda$ with $\ell(\lambda) \le n$. If $d \le n$, every $\lambda \vdash d$ has $\ell(\lambda) \le d \le n$, so $\pi_n(f) = 0$ forces $f = 0$. If $d > n$, the partition $(1^d)$ has $d > n$ parts, so $m_{1^d} \neq 0$ lies in the kernel.
:::

@fig:symf-truncation shows the basis of $\Lambda^3$ and its images.

::: figure fig:symf-truncation {fig=d6-symf-truncation width=0.8}
The basis $m_3$, $m_{21}$, $m_{111}$ of $\Lambda^3$ and its images in $\Lambda_3^3$, $\Lambda_2^3$ and $\Lambda_1^3$. The first arrow puts $x_4, x_5, \dots$ equal to $0$, and each later arrow one more variable. A basis element that becomes $0$ is replaced by a grey $0$. The map from $\Lambda^3$ to $\Lambda_n^3$ is injective for $n \ge 3$ only.
:::

The truncations fit together: putting $x_n = 0$ in $\pi_n(f)$ gives $\pi_{n-1}(f)$. So $\Lambda$ remembers all the rings $\Lambda_n$ at once. In practice, @prop:symf-truncation gives a method of proof. To prove an identity between symmetric functions of degree $d$, prove it in $d$ variables.

::: example ex:symf-product-two (A product in two variables) {lean="none: a worked example"}
We compute $m_1^2$. It lies in $\Lambda^2$, and $\pi_2$ is injective there. In two variables, $(x_1 + x_2)^2 = (x_1^2 + x_2^2) + 2 x_1 x_2 = m_2 + 2 m_{11}$. So $m_1^2 = m_2 + 2 m_{11}$ in $\Lambda$. In one variable the same computation gives $x_1^2 = m_2(x_1)$ and loses the term $2 m_{11}$. That is why we need two variables.

For a product of degree $3$ we use three variables. In three variables, $m_1 m_{11}$ has the monomial $x_1^2 x_2$ once (from $x_1 \cdot x_1 x_2$) and the monomial $x_1 x_2 x_3$ three times. So $m_1 m_{11} = m_{21} + 3 m_{111}$. This is the identity at the start of the section.
:::

::: check chk:symf-ring
1. Which of these series lie in $\Lambda$: $\sum_{i} x_i^2$, $\sum_{i} x_i^i$, $\sum_{i < j} (x_i + x_j)$?
2. Compute $m_1 m_2$ in $\Lambda$. How many variables does the computation need?
3. Find a nonzero $f \in \Lambda^4$ with $\pi_3(f) = 0$, and say why no nonzero $f \in \Lambda^3$ has this property.
:::
