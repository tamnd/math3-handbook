---
title: Exercises
---

::: exercise exr:qan-small-factorials {level=1}
1. Expand $[n]_q!$ for $n \le 5$. Check that the degree is $\binom{n}{2}$, that the coefficients add up to $n!$ and that they read the same in both directions.
2. Prove $[mn]_q = [m]_q \, [n]_{q^m}$ for $m, n \ge 1$.
:::

::: exercise exr:qan-recurrence-rows {level=1 compute=true}
1. Compute row 7 of @fig:qan-q-pascal by @eq:qan-pascal-1, for $k \le 3$.
2. Check $\binom{7}{3}_q$ by @eq:qan-pascal-2 and by `Gaussian` of `examples/D2/qbinom`.
:::

::: exercise exr:qan-box-count {level=1}
List the partitions of 4 that fit in the box $3 \times 3$, and find the coefficient of $q^4$ in $\binom{6}{3}_q$ in @fig:qan-q-pascal. Do the same for the partitions of 3.
:::

::: exercise exr:qan-small-subspaces {level=1 compute=true}
1. List the subspaces of dimension 1 and 2 of $\mathbb{F}_3^2$, and check their numbers with @thm:qan-subspace-count.
2. List the 7 planes of $\mathbb{F}_2^3$ as sets of vectors, each by an equation $a_1 x_1 + a_2 x_2 + a_3 x_3 = 0$.
3. Run `CountSubspaces` of `examples/D2/qbinom` for $p = 2$ and $n = 5$, and compare with $\binom{5}{k}_2$.
:::

::: exercise exr:qan-pascal-rules {level=2 lean=true}
1. Prove both rules of @thm:qan-pascal from the definition @eq:qan-gaussian, by @eq:qan-q-add.
2. Subtract the two rules, and deduce $[k]_q \binom{n-1}{k}_q = [n - k]_q \binom{n-1}{k-1}_q$ for $1 \le k \le n - 1$.
:::

::: exercise exr:qan-vandermonde-proof {level=2}
1. Prove $\binom{m + n}{k}_q = \sum_j q^{(m - j)(k - j)} \binom{m}{j}_q \binom{n}{k - j}_q$ by cutting the word after its first $n$ letters.
2. Deduce $\sum_{j=0}^{n} q^{j^2} \binom{n}{j}_q^2 = \binom{2n}{n}_q$. What does this say at $q = 1$?
:::

::: exercise exr:qan-gl2 {level=2 compute=true}
1. Compute $|\mathrm{GL}_2(\mathbb{F}_p)|$ for $p = 2, 3, 5$ by @eq:qan-gl-order, and check the values with `CountGL` of `examples/D2/qbinom`.
2. Let $\mathrm{SL}_2(\mathbb{F}_p)$ be the set of $2 \times 2$ matrices of determinant 1. Show that for each $d \ne 0$ the map $A \mapsto \begin{bmatrix} d & 0 \\ 0 & 1 \end{bmatrix} A$ is a bijection from the matrices of determinant 1 to those of determinant $d$. Deduce $|\mathrm{SL}_2(\mathbb{F}_p)| = p (p^2 - 1)$.
:::

::: exercise exr:qan-containing-line {level=2}
1. Let $W$ be a subspace of dimension $i$ of $\mathbb{F}_p^n$. Show that the subspaces of dimension $k \ge i$ that contain $W$ number $\binom{n - i}{k - i}_p$. Count the pairs of an ordered basis of $W$ extended to independent vectors $\mathbf{v}_1, \dots, \mathbf{v}_k$, as in the proof of @thm:qan-subspace-count.
2. Let $U$ have dimension $k$. Show that the subspaces $W$ of dimension $n - k$ with $U \cap W = \{\mathbf{0}\}$ number $p^{k(n - k)}$. Count the sequences of $n - k$ vectors that are independent of $U$ and of each other.
:::

::: exercise exr:qan-minus-one {level=2}
Show that $\binom{n}{k}_{-1} = 0$ when $n$ is even and $k$ is odd, and that otherwise $\binom{n}{k}_{-1} = \binom{\lfloor n/2 \rfloor}{\lfloor k/2 \rfloor}$. Use @eq:qan-pascal-1 at $q = -1$ and induction on $n$.
:::

::: exercise exr:qan-rref-proof {level=3}
1. Sort the $k \times n$ matrices in reduced echelon form with $k$ pivots over $\mathbb{F}_p$ by whether column $n$ holds a pivot. Show that the two classes have $\binom{n-1}{k-1}_p$ and $p^k \binom{n-1}{k}_p$ members. This proves @eq:qan-pascal-1 at $q = p$ with subspaces.
2. For a subspace $U$ of $\mathbb{F}_p^n$ let $U^{\perp}$ be the set of $\mathbf{x}$ with $\mathbf{u} \cdot \mathbf{x} = 0$ for all $\mathbf{u} \in U$. Show that $\dim U^{\perp} = n - \dim U$ and $(U^{\perp})^{\perp} = U$, and deduce the first equation of @eq:qan-symmetry at $q = p$.
:::

::: exercise exr:qan-cauchy-induction {level=3 lean=true}
Let $P_n(x) = \prod_{i=0}^{n-1} (1 + q^i x)$. Show that $P_n(x) = (1 + x) \, P_{n-1}(qx)$, and use it with the first rule @eq:qan-pascal-1 to give a second proof of @thm:qan-q-binomial-theorem by induction.
:::

::: exercise exr:qan-alternating-sum {level=3 lean=true}
1. Show that $\sum_{k=0}^{n} (-1)^k q^{\binom{k}{2}} \binom{n}{k}_q = 0$ for $n \ge 1$.
2. Show that $\sum_{k=0}^{n} (-1)^k \binom{n}{k}_q = 0$ for odd $n$. Compute the sum for $n = 2$ and $n = 4$.
:::

::: lean exr:qan-alternating-sum
:::

::: exercise exr:qan-euler-products {level=3}
1. Let $F(x) = \prod_{i \ge 0} (1 + q^i x) = \sum_k a_k x^k$. Show that $F(x) = (1 + x) F(qx)$, deduce $(1 - q^k) a_k = q^{k-1} a_{k-1}$, and prove @eq:qan-euler-distinct again.
2. Prove @eq:qan-euler-all in the same way from $G(x) = \prod_{i \ge 0} (1 - q^i x)^{-1}$.
3. Multiply @eq:qan-euler-distinct with $-x$ in place of $x$ by @eq:qan-euler-all, and deduce that $\sum_{j + k = m} (-1)^j q^{\binom{j}{2}} / ((q)_j \, (q)_k) = 0$ for $m \ge 1$.
:::

::: exercise exr:qan-galois-numbers {level=3 compute=true}
Let $G_n(q) = \sum_{k=0}^{n} \binom{n}{k}_q$, so that $G_n(p)$ is the number of all subspaces of $\mathbb{F}_p^n$.

1. Show $(q^k - 1) \binom{n}{k}_q = (q^n - 1) \binom{n-1}{k-1}_q$.
2. Deduce $G_{n+1}(q) = 2 G_n(q) + (q^n - 1) G_{n-1}(q)$ from @eq:qan-pascal-1.
3. Compute $G_n(2)$ for $n \le 6$, and check $G_4(2)$ against `CountSubspaces`.
:::

::: exercise exr:qan-unimodal {level=4 source=sylvester1878b}
Call a polynomial $a_0 + a_1 q + \dots + a_d q^d$ with $a_d \ne 0$ and nonnegative coefficients symmetric unimodal when $a_i = a_{d-i}$ for all $i$ and the coefficients are unimodal.

1. Show that a symmetric unimodal polynomial is a sum, with nonnegative coefficients, of the polynomials $q^i (1 + q + \dots + q^{d - 2i})$ for $0 \le 2i \le d$.
2. Show that the product of two symmetric unimodal polynomials is symmetric unimodal. Deduce that $[n]_q!$ is symmetric unimodal.
3. The quotient @eq:qan-gaussian is not a product of this kind. Use @thm:qan-unimodal and @eq:qan-multinomial-product to show that each $q$-multinomial coefficient is symmetric unimodal.
:::

::: exercise exr:qan-symmetric-matrices {level=4 compute=true source=macwilliams1969}
Let $N_n$ be the number of invertible symmetric $n \times n$ matrices over $\mathbb{F}_2$, and $M_n$ the number of symmetric ones of rank $n - 1$.

1. Write a symmetric matrix as $A = \begin{bmatrix} B & \mathbf{b} \\ \mathbf{b}^{\mathsf T} & c \end{bmatrix}$ with $B$ of size $n - 1$. Show that $N_n = 2^{n-1} (N_{n-1} + M_{n-1})$.
2. Count by computer to check $N_n = 2^{n(n+1)/2} \prod_{i=1}^{\lceil n/2 \rceil} (1 - 2^{1 - 2i})$ for $n \le 5$, and prove it.
:::

::: exercise exr:qan-q-lucas {level=4}
Let $\omega$ be a complex number with $\omega^d = 1$ and $\omega^j \ne 1$ for $0 < j < d$. Write $n = ad + b$ and $k = cd + e$ with $0 \le b, e < d$. Prove the $q$-Lucas theorem
$$ \binom{n}{k}_{\omega} = \binom{a}{c} \binom{b}{e}_{\omega} . $$
Start from $\prod_{i=0}^{d-1} (1 + \omega^i x) = 1 - (-x)^d$ and @eq:qan-q-binomial at $q = \omega$. What does the theorem give for $d = 2$?
:::
