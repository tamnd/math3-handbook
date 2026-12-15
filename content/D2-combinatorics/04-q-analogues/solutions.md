---
title: Solutions
---

## Check yourself

::: answer chk:qan-integers
1. $[5]_q! = 1 + 4q + 9q^2 + 15q^3 + 20q^4 + 22q^5 + 20q^6 + 15q^7 + 9q^8 + 4q^9 + q^{10}$, and $1 + 4 + 9 + 15 + 20 + 22 + 20 + 15 + 9 + 4 + 1 = 120$.
2. $[2]_q + q^2 [3]_q = (1 + q) + (q^2 + q^3 + q^4) = [5]_q$.
3. $[3]_2 = 7$, $[3]_3 = 13$ and $[3]_5 = 31$.
:::

::: answer chk:qan-gaussian-binomial
1. $\binom{5}{2}_q = \frac{(1 - q^5)(1 - q^4)}{(1 - q)(1 - q^2)} = (1 + q^2)(1 + q + q^2 + q^3 + q^4)$. By the second rule, $\binom{4}{2}_q + q^3 \binom{4}{1}_q = (1 + q + 2q^2 + q^3 + q^4) + (q^3 + q^4 + q^5 + q^6)$. Both give $1 + q + 2q^2 + 2q^3 + 2q^4 + q^5 + q^6$.
2. The words $10001$ and $01010$. The coefficient of $q^3$ is 2.
3. The coefficient is 1. The only word with one inversion is $0^{n-k-1} 1 0 1^{k-1}$.
:::

::: answer chk:qan-partitions-in-box
1. The path is E, E, N, N, E, N, E in the box with 3 rows and 4 columns. The rows above the path have $3, 2, 2$ cells from the top, so $\lambda = (3, 2, 2)$. The ones have $3, 3, 1, 0$ zeros after them, and $3 + 3 + 1 = 7 = |\lambda|$.
2. The partitions with at most 2 parts of size at most 3 are $\emptyset$, $(1)$, $(2)$, $(1, 1)$, $(3)$, $(2, 1)$, $(3, 1)$, $(2, 2)$, $(3, 2)$, $(3, 3)$. Their sizes give $1 + q + 2q^2 + 2q^3 + 2q^4 + q^5 + q^6 = \binom{5}{2}_q$.
3. The terms $j = 0, 1, 2$ are $1$, $q (1 + q)^2$ and $q^4$. The sum is $1 + q + 2q^2 + q^3 + q^4 = \binom{4}{2}_q$.
:::

::: answer chk:qan-subspaces
1. $(8 - 1)(8 - 2)(8 - 4) = 168$.
2. Add the second vector to the first: the rows $(1, 0, 1)$ and $(0, 1, 1)$. The pivots are in the columns 1 and 2, and @eq:qan-free-row gives $\lambda = (1, 1)$.
3. The free entries are in the places $(1, 2)$, $(1, 4)$ and $(2, 4)$. So there are $3^3 = 27$ subspaces, with $\lambda = (2, 1)$.
:::

::: answer chk:qan-binomial-theorem
1. The product is $1 + (1 + q + q^2 + q^3) x + (q + q^2 + 2q^3 + q^4 + q^5) x^2 + (q^3 + q^4 + q^5 + q^6) x^3 + q^6 x^4$. This is $\sum_k q^{\binom{k}{2}} \binom{4}{k}_q x^k$.
2. Only $S = \{1, 3\}$.
3. On the left, the pairs of factors $q^i x$ with $i_1 \le i_2$ and $i_1 + i_2 = 3$ are $(0, 3)$ and $(1, 2)$. On the right, $1/((1 - q)(1 - q^2))$ counts the partitions of 3 into parts 1 and 2, which are $1 + 1 + 1$ and $1 + 2$. Both sides give 2.
:::

::: answer chk:qan-chains
1. $[3]_3! = 1 \cdot 4 \cdot 13 = 52$.
2. $\binom{3}{2}_q \binom{4}{1}_q = (1 + q + q^2)(1 + q + q^2 + q^3) = 1 + 2q + 3q^2 + 3q^3 + 2q^4 + q^5$. At $q = 1$ this is $12 = 4!/(1! \, 2! \, 1!)$.
3. A chain is a choice of a plane $V_1$, so there are 7 chains. Part 2 gives $\binom{3}{2, 1}_2 = \binom{3}{2}_2 = 7$.
:::

## Exercises

::: solution exr:qan-small-factorials
1. The factorials are $1$, $1 + q$, $1 + 2q + 2q^2 + q^3$, $1 + 3q + 5q^2 + 6q^3 + 5q^4 + 3q^5 + q^6$, and $[5]_q!$ from @chk:qan-integers. The degrees $0, 1, 3, 6, 10$ are $\binom{n}{2}$, and the sums of the coefficients are $n!$.
2. Write each $i$ with $0 \le i < mn$ as $i = a + m b$ with $0 \le a < m$ and $0 \le b < n$. This is a bijection, so $[mn]_q = \sum_a q^a \sum_b (q^m)^b = [m]_q \, [n]_{q^m}$.
:::

::: solution exr:qan-recurrence-rows
1. $\binom{7}{1}_q = [7]_q$, $\binom{7}{2}_q = 1 + q + 2q^2 + 2q^3 + 3q^4 + 3q^5 + 3q^6 + 2q^7 + 2q^8 + q^9 + q^{10}$, and $\binom{7}{3}_q$ has the coefficients $1, 1, 2, 3, 4, 4, 5, 4, 4, 3, 2, 1, 1$.
2. $\binom{6}{3}_q$ has the coefficients $1, 1, 2, 3, 3, 3, 3, 2, 1, 1$, and $q^4 \binom{6}{2}_q$ adds $1, 1, 2, 2, 3, 2, 2, 1, 1$ to the coefficients of $q^4, \dots, q^{12}$. The sum is the row of part 1.
:::

::: solution exr:qan-box-count
The partitions of 4 with at most 3 parts of size at most 3 are $(3, 1)$, $(2, 2)$ and $(2, 1, 1)$. The coefficient of $q^4$ in $\binom{6}{3}_q$ is 3. The partitions of 3 are $(3)$, $(2, 1)$ and $(1, 1, 1)$, and all three fit, so the coefficient of $q^3$ is 3 too.
:::

::: solution exr:qan-small-subspaces
1. The lines of $\mathbb{F}_3^2$ are spanned by $(1, 0)$, $(0, 1)$, $(1, 1)$ and $(1, 2)$, which is $\binom{2}{1}_3 = 4$. The only plane is $\mathbb{F}_3^2$.
2. Each nonzero $\mathbf{a}$ gives the plane $\mathbf{a} \cdot \mathbf{x} = 0$. For example $x_1 = 0$ gives $\{000, 010, 001, 011\}$, and $x_1 + x_2 + x_3 = 0$ gives $\{000, 110, 101, 011\}$.
3. The counts are $1, 31, 155, 155, 31, 1$.
:::

::: solution exr:qan-pascal-rules
1. Put the terms of the first rule over $[k]_q! \, [n - k]_q!$. The sum is $[n - 1]_q! \, ([k]_q + q^k [n - k]_q)$ over it. By @eq:qan-q-add the bracket is $[n]_q$, so the sum is $\binom{n}{k}_q$. The second rule gives $[n - k]_q + q^{n-k} [k]_q = [n]_q$ in the same way.
2. The difference of the rules is $(1 - q^{n-k}) \binom{n-1}{k-1}_q - (1 - q^k) \binom{n-1}{k}_q = 0$. Divide by $1 - q$.
:::

::: solution exr:qan-vandermonde-proof
1. Let the first $n$ letters hold $k - j$ ones and the last $m$ letters hold $j$ ones. The inversions inside the two parts give $\binom{n}{k-j}_q \binom{m}{j}_q$. Each of the $k - j$ ones of the first part stands before each of the $m - j$ zeros of the second part, which gives the factor $q^{(m-j)(k-j)}$.
2. Take $m = n = k$, use $\binom{n}{n-j}_q = \binom{n}{j}_q$ and replace $j$ by $n - j$. At $q = 1$ this is $\sum_j \binom{n}{j}^2 = \binom{2n}{n}$.
:::

::: solution exr:qan-gl2
1. $(p^2 - 1)(p^2 - p)$ gives $6$, $48$ and $480$.
2. Let $D$ be the diagonal matrix. Then $\det (DA) = d \det A$, and multiplication by $D^{-1}$ is the inverse map. So all $p - 1$ nonzero values of the determinant occur equally often, and $|\mathrm{SL}_2(\mathbb{F}_p)| = (p^2 - 1)(p^2 - p)/(p - 1) = p (p^2 - 1)$.
:::

::: solution exr:qan-containing-line
1. Fix an ordered basis of $W$. The ways to extend it to independent $\mathbf{v}_1, \dots, \mathbf{v}_k$ number $(p^n - p^i) \cdots (p^n - p^{k-1})$. Each $U \supseteq W$ of dimension $k$ arises $(p^k - p^i) \cdots (p^k - p^{k-1})$ times. The quotient is $\prod_{j=i}^{k-1} (p^{n-j} - 1)/(p^{k-j} - 1) = \binom{n-i}{k-i}_p$.
2. The sequences $\mathbf{w}_1, \dots, \mathbf{w}_{n-k}$ with $\mathbf{w}_j$ outside the span of $U$ and $\mathbf{w}_1, \dots, \mathbf{w}_{j-1}$ number $(p^n - p^k) \cdots (p^n - p^{n-1})$. Each such $W$ has $(p^{n-k} - 1) \cdots (p^{n-k} - p^{n-k-1})$ ordered bases. The quotient is $\prod_{j=0}^{n-k-1} p^{k+j}/p^j = p^{k(n-k)}$.
:::

::: solution exr:qan-minus-one
At $q = -1$ the rule reads $\binom{n}{k}_{-1} = \binom{n-1}{k-1}_{-1} + (-1)^k \binom{n-1}{k}_{-1}$. Let $n = 2m$. For $k = 2c + 1$ the two terms are $\binom{m-1}{c}$ and $-\binom{m-1}{c}$, with the sum 0. For $k = 2c$ the sum is $\binom{m-1}{c-1} + \binom{m-1}{c} = \binom{m}{c}$. Let $n = 2m + 1$. Then $n - 1$ is even, and the term with an odd lower index is 0. This leaves $\binom{m}{c}$ for $k = 2c$ and for $k = 2c + 1$.
:::

::: hint exr:qan-rref-proof
1. If column $n$ holds a pivot, it is the last pivot, the last row is $(0, \dots, 0, 1)$, and the other rows form a matrix of size $(k - 1) \times (n - 1)$. Otherwise column $n$ is free in all $k$ rows.
2. $U^{\perp}$ is the solution set of $k$ independent equations, so it has dimension $n - k$. It contains $U$ in its own orthogonal, and the dimensions agree.
:::

::: hint exr:qan-cauchy-induction
The factor for $i = 0$ is $1 + x$, and the others are $P_{n-1}(qx)$. Compare the coefficients of $x^k$, and use $k - 1 + \binom{k-1}{2} = \binom{k}{2}$.
:::

::: hint exr:qan-alternating-sum
1. Put $x = -1$ in @eq:qan-q-binomial. The factor for $i = 0$ is 0.
2. By @eq:qan-symmetry the terms for $k$ and $n - k$ cancel. For $n = 2$ the sum is $1 - q$, and for $n = 4$ it is $(1 - q)(1 - q^3)$.
:::

::: hint exr:qan-euler-products
1. Take out the factor for $i = 0$. Then $a_k = q^k a_k + q^{k-1} a_{k-1}$ with $a_0 = 1$, and $q^{0 + 1 + \dots + (k-1)} = q^{\binom{k}{2}}$.
2. Here $(1 - x) G(x) = G(qx)$, so $(1 - q^k) b_k = b_{k-1}$.
3. The product of the two series is $\prod_i (1 - q^i x) / (1 - q^i x) = 1$.
:::

::: hint exr:qan-galois-numbers
1. Both sides equal $(q - 1) [n]_q! / ([k - 1]_q! \, [n - k]_q!)$.
2. By @eq:qan-pascal-1, $G_{n+1} = G_n + \sum_k q^k \binom{n}{k}_q$. Write $q^k = 1 + (q^k - 1)$ and use part 1.
3. The values are $1, 2, 5, 16, 67, 374, 2825$.
:::

::: hint exr:qan-unimodal
1. The coefficient of $q^i (1 + \dots + q^{d-2i})$ is $a_i - a_{i-1}$.
2. For $a \le b$, $[a]_q [b]_q = \sum_{t=0}^{a-1} q^t [a + b - 1 - 2t]_q$. All the pieces of a product have the same centre, so their sum is symmetric unimodal.
3. Use @eq:qan-multinomial-product and part 2.
:::

::: hint exr:qan-symmetric-matrices
1. If $B$ is invertible, exactly one $c$ makes $A$ invertible for each $\mathbf{b}$. If $B$ has rank $n - 2$, with the kernel spanned by $\mathbf{v}$, then $A$ is invertible exactly when $\mathbf{b} \cdot \mathbf{v} = 1$. Otherwise $A$ is singular.
2. The values are $1, 4, 28, 448, 13888$. The formula says $N_n = 2^n N_{n-1}$ for even $n$ and $N_n = (2^n - 1) N_{n-1}$ for odd $n$. Find a recurrence for $M_n$ with the same split, or see [@macwilliams1969].
:::

::: hint exr:qan-q-lucas
Group the $n$ factors of @eq:qan-q-binomial at $q = \omega$ into $a$ blocks of $d$, so that the product is $(1 - (-x)^d)^a \prod_{i<b} (1 + \omega^i x)$. Compare the coefficients of $x^{cd + e}$, and check that the powers of $\omega$ and the signs agree. For $d = 2$ the theorem gives @exr:qan-minus-one.
:::
