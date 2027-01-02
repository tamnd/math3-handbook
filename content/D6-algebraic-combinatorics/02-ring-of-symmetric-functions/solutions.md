---
title: Solutions
---

## Check yourself

::: answer chk:symf-opening
1. The rule $p_k = p_{k-2} + p_{k-3}$ gives $p_{11} = 12 + 10 = 22$, $p_{12} = 17 + 12 = 29$, $p_{13} = 22 + 17 = 39$ and $p_{14} = 29 + 22 = 51$. The number $12$ does not divide $29$.
2. The numbers are $1, 3, 4, 7, 11, 18, 29$. Only $k = 1$ and $k = 6$ divide their numbers, since $6 \mid 18$. For the primes $k = 2, 3, 5, 7$ the remainder is $1$. Here $u + v = 1$, and for the cubic of the opening $a + b + c = 0$.
3. The product $(a + b + c)(ab + ac + bc)$ is the sum of the six terms plus $3abc$. So the sum is $(a + b + c)(ab + ac + bc) - 3abc$.
:::

::: answer chk:symf-polynomials
1. The first and the third lie in $\Lambda_3$. The exchange of $x_1$ and $x_2$ takes the second to $x_2^2 x_1 + x_1^2 x_3 + x_3^2 x_2$, which is a different polynomial.
2. The exponents are the arrangements of $2, 2, 1, 0$, so there are $4!/2! = 12$ monomials.
3. The partitions of $4$ with at most two parts are $(4)$, $(3, 1)$ and $(2, 2)$. So the rank is $3$, and $x_1^4 + x_2^4$, $x_1^3 x_2 + x_1 x_2^3$, $x_1^2 x_2^2$ are a basis.
:::

::: answer chk:symf-ring
1. Only $\sum_i x_i^2$. The second series has unbounded degree, and the exchange of $x_1$ and $x_2$ changes it. In the third series the monomial $x_1$ comes from infinitely many terms, so it has no coefficient in $\mathbb{Z}$.
2. $m_1 m_2 = m_3 + m_{21}$. Each product $x_i \cdot x_j^2$ has at most two variables, so the computation in $x_1, x_2$ shows all coefficients. The general rule of @prop:symf-truncation asks for three variables.
3. $f = m_{1111} = e_4$. The map $\pi_3$ is injective on $\Lambda^3$ by @prop:symf-truncation.
:::

::: answer chk:symf-elementary
1. A $0$-$1$ matrix with row sums $(2, 2)$ and column sums $(2, 1, 1)$ has $1, 1$ in column 1. Each of the two other columns has one $1$, in row 1 or in row 2, and each row has the sum 2. That gives $M_{(2,2),(2,1,1)} = 2$. For the column sums $(1, 1, 1, 1)$ we choose the two columns of row 1, so $M = \binom{4}{2} = 6$. With $M_{(2,2),(2,2)} = 1$ and $M_{(2,2),\mu} = 0$ for $\mu = (4), (3, 1)$, we get $e_{22} = m_{22} + 2 m_{211} + 6 m_{1111}$.
2. $m_{21} = e_1 e_2 - 3 e_3$. Multiply $e_1$ by $e_2$ as in the last question of @sec:symf-opening.
3. Step 2 subtracts $c \, e_{\lambda'}$ to remove the term $c \, m_\lambda$. With a $2$ on the diagonal it needs $\frac{c}{2} e_{\lambda'}$, which has coefficients outside $\mathbb{Z}$ if $c$ is odd.
:::

::: answer chk:symf-complete
1. $h_2 - e_1 h_1 + e_2 = (m_2 + m_{11}) - (m_2 + 2 m_{11}) + m_{11} = 0$.
2. With $e_3 = 0$ in two variables, $h_3 = e_1^3 - 2 e_1 e_2$. At $x_1 = x_2 = 1$ both sides are $4$: there are four monomials of degree 3, and $8 - 2 \cdot 2 = 4$.
3. From $m_{21} = e_2 e_1 - 3 e_3$ we get $\omega(m_{21}) = h_2 h_1 - 3 h_3 = (m_3 + 2 m_{21} + 3 m_{111}) - 3 (m_3 + m_{21} + m_{111}) = -2 m_3 - m_{21}$.
:::

::: answer chk:symf-power-sums
1. $p_1 = h_1$, $p_2 = 2 h_2 - h_1^2$ and $p_3 = 3 h_3 - p_1 h_2 - p_2 h_1 = 3 h_3 - 3 h_1 h_2 + h_1^3$.
2. $z_3 = 3$, $z_{21} = 2$ and $z_{111} = 6$. The sum is $\frac{1}{3} + \frac{1}{2} + \frac{1}{6} = 1$.
3. Here $p_1 = 1$, so $p_5 \equiv p_1^5 = 1 \pmod{5}$. Indeed $p_5 = 11 = 2 \cdot 5 + 1$.
:::

::: answer chk:symf-specializations
1. Directly, $e_2(1, q, q^2) = q + q^2 + q^3$. The proposition gives $q \binom{3}{2}_q = q (1 + q + q^2)$, the same polynomial.
2. The value $1 + 1 + 1 + \cdots$ has infinitely many nonzero terms of degree $0$, so it is no element of $\mathbb{Z}$. With $x_i = q^{i-1}$ the degree of the terms rises, and each coefficient of the series in $q$ is a finite sum.
3. Both $\operatorname{ex}$ and $\operatorname{ex} \circ \omega$ are ring homomorphisms on $\Lambda_{\mathbb{Q}} = \mathbb{Q}[p_1, p_2, \dots]$. They agree on the generators: $\omega(p_1) = p_1$, and $\omega(p_k) = \pm p_k$ goes to $0$ for $k \ge 2$. So they are equal.
:::

::: answer chk:symf-plethysm
1. With $h_2 = \frac{1}{2}(p_1^2 + p_2)$ we get $p_2[h_2] = \frac{1}{2}(p_2^2 + p_4)$ and $h_2[p_2] = \frac{1}{2}(p_2^2 + p_4)$. They are equal.
2. With $e_2 = \frac{1}{2}(p_1^2 - p_2)$ and $p_k[c] = c$ we get $e_2[2] = \frac{1}{2}(4 - 2) = 1$ and $e_2[-2] = \frac{1}{2}(4 + 2) = 3$.
3. $h_2[p_1 + p_1] = h_2 + h_1 h_1 + h_2 = 2 h_2 + h_1^2$. This is $h_2(x_1, x_1, x_2, x_2, \dots)$, by part 2 of @prop:symf-plethysm.
:::

## Exercises

::: solution exr:symf-m21-three
The monomials are $x_1^2 x_2$, $x_1^2 x_3$, $x_2^2 x_1$, $x_2^2 x_3$, $x_3^2 x_1$ and $x_3^2 x_2$. At $(1, 2, 3)$ they are $2, 3, 4, 12, 9, 18$, with the sum $48$. Also $e_1 = 6$, $e_2 = 2 + 3 + 6 = 11$ and $e_3 = 6$, and $6 \cdot 11 - 3 \cdot 6 = 48$.
:::

::: solution exr:symf-p3
The second identity of @eq:symf-newton for $n = 1, 2, 3$ gives $p_1 = e_1$, then $p_2 = e_1 p_1 - 2 e_2 = e_1^2 - 2 e_2$, then

$$ p_3 = e_1 p_2 - e_2 p_1 + 3 e_3 = e_1^3 - 3 e_1 e_2 + 3 e_3 . $$

By @eq:symf-vieta, $t^3 - t - 1 = t^3 - e_1 t^2 + e_2 t - e_3$ at the roots. So $e_1 = 0$, $e_2 = -1$, $e_3 = 1$ and $p_3 = 3$, as in the table of @sec:symf-opening.
:::

::: solution exr:symf-h3
By @eq:symf-eh, $h_n = \sum_{i=1}^{n} (-1)^{i-1} e_i h_{n-i}$. So $h_1 = e_1$, $h_2 = e_1 h_1 - e_2 = e_1^2 - e_2$ and

$$ h_3 = e_1 h_2 - e_2 h_1 + e_3 = e_1^3 - 2 e_1 e_2 + e_3 . $$

The map $\omega$ is a ring homomorphism with $\omega(e_i) = h_i$ and $\omega(h_3) = e_3$ by @thm:symf-omega. So $e_3 = h_1^3 - 2 h_1 h_2 + h_3$.
:::

::: solution exr:symf-e21-h21
In $m_{11} \cdot m_1$, a term $x_i x_j \cdot x_k$ with $k \in \{i, j\}$ gives a monomial $x_a^2 x_b$. Each such monomial comes once, from the pair $\{a, b\}$ and $k = a$. A term with $k \notin \{i, j\}$ gives $x_i x_j x_k$, and each such monomial comes from three choices of $k$. So $e_2 e_1 = m_{21} + 3 m_{111}$, as in @ex:symf-matrices-21. In the same way $m_2 m_1 = m_3 + m_{21}$. With $h_2 = m_2 + m_{11}$ we get

$$ h_2 h_1 = m_3 + 2 m_{21} + 3 m_{111} . $$
:::

::: solution exr:symf-z-four
The values are $z_4 = 4$, $z_{31} = 3$, $z_{22} = 2^2 \cdot 2! = 8$, $z_{211} = 2 \cdot 2! = 4$ and $z_{1111} = 4! = 24$. Then

$$ \frac{1}{4} + \frac{1}{3} + \frac{1}{8} + \frac{1}{4} + \frac{1}{24} = \frac{6 + 8 + 3 + 6 + 1}{24} = 1 . $$

At $x_1 = 1$ and $x_i = 0$ for $i \ge 2$, each $p_k$ takes the value $1$, so each $p_\lambda$ does too. Also $h_4$ takes the value $1$. So @eq:symf-power-expansions gives $\sum_{\lambda \vdash 4} 1/z_\lambda = 1$. In the words of D2: there are $4!/z_\lambda$ permutations of cycle type $\lambda$, and together they are the $4!$ permutations.
:::

::: solution exr:symf-quartic
By @eq:symf-vieta, $e_1 = -a$, $e_2 = b$, $e_3 = -c$ and $e_4 = d$. So $\sum x_i^2 = p_2 = e_1^2 - 2 e_2 = a^2 - 2b$.

For the second sum we need $m_{22}$. By @prop:symf-zero-one, $e_2^2 = m_{22} + 2 m_{211} + 6 m_{1111}$, with the numbers $M_{(2,2),(2,1,1)} = 2$ and $M_{(2,2),(1,1,1,1)} = 6$. As in @exr:symf-e21-h21, $e_1 e_3 = m_{211} + 4 m_{1111}$, and $e_4 = m_{1111}$. So

$$ m_{22} = e_2^2 - 2 e_1 e_3 + 2 e_4 = b^2 - 2ac + 2d . $$

For $x^4 - 1$ we have $a = b = c = 0$ and $d = -1$. The roots are $1, -1, i, -i$, and their squares are $1, 1, -1, -1$. The sum of the squares is $0 = a^2 - 2b$. The products of two of these squares are $1$ twice and $-1$ four times, with the sum $-2 = 2d$.
:::

::: solution exr:symf-newton-short
First proof. Apply $\pi_n$ to the second identity of @eq:symf-newton for the index $k$. It sends $e_j$ to $0$ for $j > n$. The left side $k e_k$ goes to $0$, and so do the terms with $k - j > n$. Put $i = k - j$. What remains is

$$ \sum_{i=0}^{n} (-1)^{k-i-1} p_{k-i} e_i = 0 . $$

Multiply by $(-1)^{k-1}$ and move the term $i = 0$ to the other side. This gives the rule.

Second proof. Put $t = x_j$ in @eq:symf-vieta. Then $x_j^n - e_1 x_j^{n-1} + \cdots + (-1)^n e_n = 0$. Multiply by $x_j^{k-n}$ and add over $j = 1, \dots, n$. This gives $p_k - e_1 p_{k-1} + \cdots + (-1)^n e_n p_{k-n} = 0$.

For the opening, $n = 3$, $e_1 = 0$, $e_2 = -1$ and $e_3 = 1$. The rule is $p_k = p_{k-2} + p_{k-3}$ for $k \ge 4$.
:::

::: solution exr:symf-transpose
The transpose of a $0$-$1$ matrix with row sums $\lambda$ and column sums $\mu$ is a $0$-$1$ matrix with row sums $\mu$ and column sums $\lambda$. Transposition is a bijection between the two sets, because it is its own inverse. So $M_{\lambda\mu} = M_{\mu\lambda}$.

For $n = 3$ we have $e_3 = m_{111}$, $e_{21} = m_{21} + 3 m_{111}$ and $e_{111} = e_1^3 = m_3 + 3 m_{21} + 6 m_{111}$. In the order $(3), (2, 1), (1, 1, 1)$ for rows and columns the matrix is

$$ \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 3 \\ 1 & 3 & 6 \end{pmatrix} , $$

and it is symmetric.
:::

::: solution exr:symf-ex-m
Let $\lambda \vdash n$. By @prop:symf-exponential, $\operatorname{ex}(m_\lambda)$ is $t^n/n!$ times the coefficient of $x_1 x_2 \cdots x_n$ in $m_\lambda$. That monomial lies in $m_\lambda$ if and only if $\lambda = (1^n)$, and then once. So $\operatorname{ex}(m_{(1^n)}) = t^n/n!$, and $\operatorname{ex}(m_\lambda) = 0$ for all other $\lambda$.

By @prop:symf-zero-one, $e_\lambda = \sum_\mu M_{\lambda\mu} m_\mu$, so $\operatorname{ex}(e_\lambda) = M_{\lambda,(1^n)} \, t^n/n!$. A $0$-$1$ matrix with column sums $1$ has one $1$ in each of its $n$ columns. Row $i$ has $\lambda_i$ of them. So the matrix is a way to put $n$ columns into rows of the sizes $\lambda_1, \lambda_2, \dots$, and $M_{\lambda,(1^n)} = n!/\prod_i \lambda_i!$. This gives $\operatorname{ex}(e_\lambda) = t^n / \prod_i \lambda_i! = \prod_i t^{\lambda_i}/\lambda_i!$, as the homomorphism property says.
:::

::: solution exr:symf-fermat-roots
Let $x_1, \dots, x_n$ be the roots. By @eq:symf-vieta the numbers $e_k(x_1, \dots, x_n)$ are the coefficients of $f$ up to sign, so they are integers. Let $g \in \Lambda$. By @thm:symf-fundamental, $g = G(e_1, e_2, \dots)$ for a polynomial $G$ with coefficients in $\mathbb{Z}$. Then $\pi_n(g) = G(e_1, \dots, e_n, 0, 0, \dots)$, and its value at the roots is an integer.

By @prop:symf-prime there is a $g \in \Lambda$ with $p_1^q - p_q = q g$. At the roots this gives $p_q \equiv p_1^q \pmod{q}$, because $g$ has an integer value. Here $p_1$ is an integer. It is congruent modulo $q$ to a positive integer, so [[fermat-little-theorem|Fermat's little theorem]] (@cor:pol-fermat) gives $p_1^q \equiv p_1 \pmod{q}$.
:::

::: solution exr:symf-perrin-compute
For each $k$, run the rule $p_j = p_{j-2} + p_{j-3}$ of @exr:symf-newton-short modulo $k$, from $p_1 = 0$, $p_2 = 2$, $p_3 = 3$, up to $j = k$. This takes about $k$ additions of numbers less than $k$, so about $500\,000$ steps for all $k \le 1000$. The numbers never grow above $2k$.

For $k = 1, \dots, 12$ the remainders are $0, 0, 0, 2, 0, 5, 0, 2, 3, 7, 0, 5$. Up to $1000$ the numbers $k$ with $k \mid p_k$ are $k = 1$ and the $168$ primes up to $1000$. No composite number up to $1000$ divides $p_k$. This agrees with @ex:symf-271441, where the first composite $k$ with $k \mid p_k$ is $271441$.
:::

::: solution exr:symf-lean-newton
For $k = 2$ the theorem says $p_2 = (-1)^3 \cdot 2 \, e_2 - \sum (-1)^{a_1} e_{a_1} p_{a_2}$, where the sum is over the pairs $(a_1, a_2)$ with $a_1 + a_2 = 2$ and $0 < a_1 < 2$. The only pair is $(1, 1)$, so $p_2 = -2 e_2 + e_1 p_1$. With $e_1 = p_1$ this is the claim.

```lean
import Mathlib.RingTheory.MvPolynomial.Symmetric.NewtonIdentities

open MvPolynomial Finset

variable (σ : Type*) [Fintype σ] (R : Type*) [CommRing R]

example : 2 * esymm σ R 2 = psum σ R 1 ^ 2 - psum σ R 2 := by
  have h := psum_eq_mul_esymm_sub_sum σ R 2 (by norm_num)
  have h1 : esymm σ R 1 = psum σ R 1 := by rw [esymm_one, psum_one]
  have hs : {a ∈ antidiagonal 2 | a.1 ∈ Set.Ioo 0 2} = ({(1, 1)} : Finset (ℕ × ℕ)) := by
    decide
  rw [hs, sum_singleton, h1] at h
  rw [h]
  push_cast
  ring
```

The lemmas `esymm_one` and `psum_one` write $e_1$ and $p_1$ as $\sum_i X_i$. The set of pairs is a finite computation, which `decide` does. The rest is a computation in a commutative ring.
:::

::: solution exr:symf-m-denominators
In $\Lambda^2$ we have $p_2 = m_2$ and $p_{11} = m_2 + 2 m_{11}$. So $a p_2 + b p_{11} = (a + b) m_2 + 2b \, m_{11}$, and the coefficient of $m_{11}$ is even. So $m_{11}$ is not in the subgroup.

In general, a term of the product $p_\lambda = \prod_j p_{\lambda_j}$ is a product of powers $x_{i_j}^{\lambda_j}$. It is $x_1 x_2 \cdots x_n$ only if all $\lambda_j$ are $1$. For $\lambda = (1^n)$ the coefficient of $x_1 \cdots x_n$ in $p_1^n$ is $n!$, one for each order of the variables. So the coefficient of $m_{(1^n)}$ in each element of the subgroup is a multiple of $n!$. As $e_n = m_{(1^n)}$, we need $n! \mid N$.

Conversely, @eq:symf-power-expansions gives $n! \, e_n = \sum_{\lambda \vdash n} \varepsilon_\lambda \frac{n!}{z_\lambda} p_\lambda$. By @lem:pol-cycle-type-count, $n!/z_\lambda$ is the number of permutations of cycle type $\lambda$, an integer. So $N = n!$. For $n = 2$ this is the first part again, as $e_2 = m_{11}$.
:::

::: solution exr:symf-power-index
Write $p_\lambda = \sum_\mu R_{\lambda\mu} m_\mu$. The coefficient $R_{\lambda\mu}$ is the coefficient of $x^\mu = x_1^{\mu_1} x_2^{\mu_2} \cdots$. A term of $\prod_j p_{\lambda_j}$ is a choice of a variable $x_{i(j)}$ for each part $\lambda_j$. It gives $x^\mu$ if and only if the parts $\lambda_j$ with $i(j) = i$ add up to $\mu_i$ for each $i$.

Step 1: $R_{\lambda\mu} \ne 0$ implies $\lambda \le \mu$. Each part of $\mu$ is the sum of a block of parts of $\lambda$, and the blocks are disjoint. The parts $\lambda_1, \dots, \lambda_k$ lie in at most $k$ blocks. The sum of these blocks is at least $\lambda_1 + \cdots + \lambda_k$, and it is at most $\mu_1 + \cdots + \mu_k$.

Step 2: $R_{\lambda\lambda} = \prod_i m_i(\lambda)!$. Let $\ell = \ell(\lambda)$. Each of $x_1, \dots, x_\ell$ needs a positive sum, so it gets at least one of the $\ell$ parts. So it gets exactly one, and the map $j \mapsto i(j)$ is a permutation of $\{1, \dots, \ell\}$ with $\lambda_{i(j)} = \lambda_j$. There are $\prod_i m_i(\lambda)!$ such permutations.

Step 3: the index. Order the partitions of $n$ by the lexicographic order of @sec:symf-elementary, which extends the dominance order. The $m_\mu$ are a basis of $\Lambda^n$ by @prop:symf-ring-basis. By Step 1, row $\lambda$ of $R$ has its nonzero entries at $\mu \ge \lambda$, and by Step 2 its entry at $\lambda$ is $d_\lambda = \prod_i m_i(\lambda)! > 0$. Let $H$ be the subgroup that the rows generate. Let $N$ be the number of partitions of $n$. Each vector $v \in \mathbb{Z}^N$ is congruent modulo $H$ to a vector with $0 \le v_\mu < d_\mu$ for all $\mu$. To get it, go through the $\mu$ in increasing order and subtract a multiple of row $\mu$; this changes only the later entries. Two such vectors are not congruent. If their difference is $\sum_\lambda c_\lambda \cdot (\text{row } \lambda)$ with not all $c_\lambda = 0$, let $\lambda$ be the least index with $c_\lambda \ne 0$. The entry of the difference at $\lambda$ is $c_\lambda d_\lambda$, and its absolute value is less than $d_\lambda$. That is not possible. So the index is $\prod_{\lambda \vdash n} d_\lambda$.

For $n = 1, \dots, 6$ the index is $1, 2, 6, 96, 2880, 9953280$.
:::

::: solution exr:symf-graphs
The function $e_2 = \sum_{i < j} x_i x_j$ is a sum of the monomials $y_{ij} = x_i x_j$ with coefficient 1. By part 2 of @prop:symf-plethysm, $h_n[e_2] = h_n(y_{12}, y_{13}, y_{23}, \dots)$. This is the sum of all monomials of degree $n$ in the $y_{ij}$, each once. Such a monomial is a list of $n$ pairs $\{i, j\}$ with $i \ne j$, with repetitions and without order. That is a graph $G$ with $n$ edges and no loops, in which two vertices can have several edges. The monomial is $\prod_i x_i^{d_G(i)}$, where $d_G(i)$ is the degree of vertex $i$.

The coefficient of $m_\lambda$ is the coefficient of $x_1^{\lambda_1} \cdots x_\ell^{\lambda_\ell}$, with $\ell = \ell(\lambda)$. So it is the number of such graphs with $d_G(i) = \lambda_i$ for $i \le \ell$ and no edges at the other vertices. These are the graphs on the vertices $1, \dots, \ell$ of the exercise. The vertices have names, so two graphs that differ by a change of names count twice.

For $n = 2$ the degrees add up to $4$. No graph without loops has a vertex of degree $4$ or $3$ with two edges. The degrees $(2, 2)$ need two edges between 1 and 2. The degrees $(2, 1, 1)$ need the edges $\{1, 2\}$ and $\{1, 3\}$. The degrees $(1, 1, 1, 1)$ need two disjoint edges, and there are 3 ways. So $h_2[e_2] = m_{22} + m_{211} + 3 m_{1111}$.
:::

::: solution exr:symf-integer-values
We have $m_{21} = \sum_{i < j} x_i x_j (x_i + x_j)$. For integers $a, b$ the number $ab(a + b)$ is even. If $a$ or $b$ is even this is true, and if both are odd, then $a + b$ is even. So each term of $m_{21}$ is even at a point of $\mathbb{Z}^n$, and $\frac{1}{2} m_{21}$ has integer values.

For $n \ge 2$ the polynomial $m_{21}(x_1, \dots, x_n)$ is not zero. By @prop:symf-monomial-basis the $m_\lambda$ with $\ell(\lambda) \le n$ are a basis of $\Lambda_n$ over $\mathbb{Z}$, and they are linearly independent over $\mathbb{Q}$. The coefficient of $m_{21}$ in $\frac{1}{2} m_{21}$ is $\frac{1}{2}$. So $\frac{1}{2} m_{21} \notin \Lambda_n$.

In one variable a homogeneous polynomial is $c x^d$. Its value at $x = 1$ is $c$. So $c \in \mathbb{Z}$ if all values at integers are integers.
:::

::: solution exr:symf-quintic
Let $D = \prod_{i < j} (x_i - x_j)^2$. It does not change under a permutation of the roots, so $D \in \Lambda_5$, and it is homogeneous of degree 20. By @thm:symf-fundamental it is a polynomial in $e_1, \dots, e_5$ with integer coefficients, and each of its monomials $e_1^{a_1} \cdots e_5^{a_5}$ has $\sum_k k a_k = 20$. By @eq:symf-vieta the roots of $x^5 + ax + b$ have $e_1 = e_2 = e_3 = 0$, $e_4 = a$ and $e_5 = -b$. The only monomials that remain are $e_4^5$ and $e_5^4$, since $4 a_4 + 5 a_5 = 20$ has only the solutions $(5, 0)$ and $(0, 4)$ in $\mathbb{N}$. So $D = \alpha a^5 + \beta b^4$ with integers $\alpha$ and $\beta$ that do not depend on $a$ and $b$.

Let $f$ be the polynomial. Then $f'(x_i) = \prod_{j \ne i} (x_i - x_j)$. The product over $i$ has each pair $i < j$ twice, once as $x_i - x_j$ and once as $x_j - x_i$. So $\prod_i f'(x_i) = (-1)^{10} D = D$.

For $a = 0$ we get $f' = 5 x^4$ and $D = 5^5 (x_1 \cdots x_5)^4 = 3125 \, e_5^4 = 3125 \, b^4$. So $\beta = 3125$.

For $b = 0$ we get $f = x(x^4 + a)$ and $f' = 5 x^4 + a$. The roots are $0$ and the four numbers $y$ with $y^4 = -a$. Then $f'(0) = a$ and $f'(y) = -5a + a = -4a$. So $D = a \cdot (-4a)^4 = 256 \, a^5$, and $\alpha = 256$.
:::
