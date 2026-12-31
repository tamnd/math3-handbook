---
title: From one basis to another
---

By @prop:symf-ring-basis, the $m_\mu$ with $\mu \vdash n$ form a basis of $\Lambda^n$. A function $f \in \Lambda^n$ is $\sum_\mu c_\mu m_\mu$, where $c_\mu$ is the coefficient of the monomial $x^\mu = x_1^{\mu_1} x_2^{\mu_2} \cdots$ in $f$. So to write a symmetric function in the basis $m_\mu$, we need one coefficient for each $\mu$. Chapter 2 did this for $e_\lambda$ in @prop:symf-zero-one. This section does it for $h_\lambda$ and $p_\lambda$.

For the power sums we count maps. Let $\lambda$ and $\mu$ be partitions of $n$. A map $f \colon \{1, \dots, \ell(\lambda)\} \to \{1, \dots, \ell(\mu)\}$ sends each place $i$ of $\lambda$ to a place $f(i)$ of $\mu$. It fits if, for each place $j$ of $\mu$, the parts $\lambda_i$ with $f(i) = j$ have the sum $\mu_j$. Let $R_{\lambda\mu}$ be the number of maps that fit. For example, let $\lambda = (1, 1, 1)$ and $\mu = (2, 1)$. A map that fits sends two places of $\lambda$ to the place $1$ and one place to the place $2$. The place that goes to $2$ can be any of the three, so $R_{(1,1,1),(2,1)} = 3$.

::: proposition prop:hinn-transition (Two changes of basis) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
In $\Lambda$, for each partition $\lambda$ of $n$,

$$ h_\lambda = \sum_{\mu \vdash n} N_{\lambda\mu} \, m_\mu , \qquad p_\lambda = \sum_{\mu \vdash n} R_{\lambda\mu} \, m_\mu . $$ {#eq:hinn-transition}

Here $N_{\lambda\mu}$ is the number of contingency tables with row sums $\lambda$ and column sums $\mu$. Moreover $R_{\lambda\mu} = 0$ unless $\lambda \le \mu$ in the dominance order, and $R_{\lambda\lambda} = \prod_{i \ge 1} m_i(\lambda)!$.
:::

::: proof
Let $r = \ell(\lambda)$. Since $h_\lambda$ is symmetric, its coefficient of $m_\mu$ is its coefficient of $x^\mu$. We have $h_k = \sum_\alpha x^\alpha$ over the exponents $\alpha$ with $\lvert \alpha \rvert = k$. Multiply out the product $h_{\lambda_1} \cdots h_{\lambda_r}$. Each term comes from a choice of $\alpha^{(1)}, \dots, \alpha^{(r)}$ with $\lvert \alpha^{(i)} \rvert = \lambda_i$, and it is $x^{\alpha^{(1)} + \dots + \alpha^{(r)}}$. Write the choice as a table $A$ with the entry $A_{ij} = \alpha^{(i)}_j$. Row $i$ of $A$ has the sum $\lambda_i$. The term is $x^\mu$ if and only if column $j$ has the sum $\mu_j$ for every $j$. Then the columns $j > \ell(\mu)$ are zero, so $A$ is a contingency table with $r$ rows and $\ell(\mu)$ columns. Conversely, each such table gives one choice. So the coefficient of $x^\mu$ is $N_{\lambda\mu}$.

For $p_\lambda$, write $p_{\lambda_i} = \sum_{j \ge 1} x_j^{\lambda_i}$. A term of the product $p_{\lambda_1} \cdots p_{\lambda_r}$ comes from a choice of an index $f(i) \ge 1$ for each $i$, and it is $\prod_i x_{f(i)}^{\lambda_i}$. The exponent of $x_j$ in this term is the sum of the $\lambda_i$ with $f(i) = j$. So the term is $x^\mu$ if and only if this sum is $\mu_j$ for all $j$. Then no $i$ has $f(i) > \ell(\mu)$, since $\lambda_i > 0$. So the coefficient of $x^\mu$ in $p_\lambda$ is $R_{\lambda\mu}$.

Now let $f$ fit, and fix $k$ with $1 \le k \le r$. The parts $\lambda_1, \dots, \lambda_k$ go to a set $T$ of at most $k$ places of $\mu$. Each of these parts is a summand of $\mu_{f(i)}$, and different parts are different summands. So $\lambda_1 + \dots + \lambda_k \le \sum_{j \in T} \mu_j$. A sum of at most $k$ parts of $\mu$ is at most $\mu_1 + \dots + \mu_k$. For $k > r$, the case of $r$ parts gives $\lambda_1 + \dots + \lambda_k = n \le \mu_1 + \dots + \mu_r \le \mu_1 + \dots + \mu_k$. So $\lambda \le \mu$ if a map fits.

Last, let $\mu = \lambda$ and let $f$ fit. Each place $j$ of $\lambda$ has $\lambda_j > 0$, so some $i$ has $f(i) = j$. So $f$ is a surjection of a set of $r$ elements onto a set of $r$ elements, and it is a bijection. Then $\lambda_i = \lambda_{f(i)}$ for all $i$. So $f$ permutes the places with equal parts among themselves, and each such permutation fits. There are $\prod_i m_i(\lambda)!$ of them.
:::

The two matrices behave in different ways. The table with one row is the only table with row sums $(n)$, so $N_{(n),\mu} = 1$ for all $\mu \vdash n$. In fact $N_{\lambda\mu} \ge 1$ for all $\lambda, \mu \vdash n$, by the third question of @chk:hinn-opening. So $N$ has no zero entries and no triangle. The matrix $R$ has zeros at all places with $\lambda \not\le \mu$. @fig:hinn-triangular shows $R$ for $n = 5$, where the dominance order is a chain.

::: figure fig:hinn-triangular {fig=d6-hinn-triangular width=0.62}
The matrix $R$ for $n = 5$, with the row $\lambda$ and the column $\mu$. The entry is the coefficient of $m_\mu$ in $p_\lambda$. The entries above the diagonal are $0$, and the diagonal holds $\prod_i m_i(\lambda)!$. Two entries below the diagonal are $0$ as well.
:::

The figure has two zeros below the diagonal. For $\lambda = (3, 2)$ and $\mu = (4, 1)$, we have $\lambda \le \mu$. But no set of parts of $\lambda$ has the sum $1$, so no map fits. For $\lambda = (2, 2, 1)$ and $\mu = (3, 1, 1)$, the two parts $1$ of $\mu$ need two parts $1$ of $\lambda$, and $\lambda$ has only one. The test $\lambda \le \mu$ is necessary for $R_{\lambda\mu} \ne 0$, but it is not sufficient.

::: example ex:hinn-matrices-three (The three matrices for $n = 3$) {lean="none: a worked example"}
Order the partitions of $3$ as $(3), (2, 1), (1, 1, 1)$. The rows are $\lambda$, and the columns are $\mu$. The matrix $M$ of @prop:symf-zero-one counts the tables with entries $0$ and $1$. The matrices are

$$ M = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 3 \\ 1 & 3 & 6 \end{pmatrix} , \qquad N = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & 6 \end{pmatrix} , \qquad R = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 3 & 6 \end{pmatrix} . $$

The last rows agree, since $e_1^3 = h_1^3 = p_1^3$. The row of $(2, 1)$ in $N$ is $h_{21} = m_3 + 2 m_{21} + 3 m_{111}$. The middle entry counts the two tables $\left(\begin{smallmatrix} 2 & 0 \\ 0 & 1 \end{smallmatrix}\right)$ and $\left(\begin{smallmatrix} 1 & 1 \\ 1 & 0 \end{smallmatrix}\right)$. The same row in $R$ is $p_{21} = m_3 + m_{21}$. The three matrices show three shapes. $M$ has zeros above the antidiagonal, since $M_{\lambda\mu} = 0$ unless $\mu \le \lambda'$. $R$ has zeros above the diagonal. $N$ is symmetric and has no zeros.
:::

The matrix $N$ is symmetric by @eq:hinn-n-symmetric. So the coefficient of $m_\mu$ in $h_\lambda$ equals the coefficient of $m_\lambda$ in $h_\mu$. A proof of this fact by a computation in $\Lambda$, with no tables, would show where the symmetry comes from. The next section gives such a proof: one series contains all the numbers $N_{\lambda\mu}$ at once, and it is symmetric in its two sets of variables.

::: check chk:hinn-transition
1. Compute $R_{(2,1,1),(2,2)}$ and $R_{(2,2),(3,1)}$ from the definition.
2. Write $p_{22}$ in the basis $m_\mu$ of $\Lambda^4$.
3. Show that $R_{\lambda,(n)} = 1$ for every $\lambda \vdash n$.
:::
