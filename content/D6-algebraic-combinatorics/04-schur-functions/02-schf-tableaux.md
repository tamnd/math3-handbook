---
title: Schur functions by tableaux
---

We work with the variables $x_1, x_2, \dots$ of Chapter 2. For a skew tableau $T$ (@def:ptab-skew-tableau) we write $x^T$ for the product of $x_i$ over the entries $i$ of $T$. If $T$ has the weight $\alpha$, then $x^T = x_1^{\alpha_1} x_2^{\alpha_2} \cdots$. In this chapter a tableau is always semistandard: its rows increase weakly and its columns increase strictly.

::: definition def:schf-schur (Schur function) {lean="none: Mathlib has SemistandardYoungTableau, but no ring of symmetric functions in infinitely many variables"}
Let $\lambda$ and $\mu$ be partitions. If $\mu \subseteq \lambda$, the **skew Schur function** is the series

$$ s_{\lambda/\mu} = \sum_T x^T , $$ {#eq:schf-schur}

where $T$ runs over the skew tableaux of shape $\lambda/\mu$ with entries in $\{1, 2, \dots\}$. If $\mu \not\subseteq \lambda$, we put $s_{\lambda/\mu} = 0$. The **Schur function** of $\lambda$ is $s_\lambda = s_{\lambda/\varnothing}$.
:::

For $\mu = \lambda$ the shape has no cells, and the empty tableau gives $s_{\lambda/\lambda} = 1$. For $\lambda = (1)$ each positive integer is a tableau, so $s_1 = x_1 + x_2 + \dots = h_1$.

A series in infinitely many variables needs two checks before it is an element of $\Lambda$. First, its coefficients must be integers, that is, finite. The coefficient of $x^\alpha$ in @eq:schf-schur is the number $K_{\lambda/\mu, \alpha}$ of tableaux of weight $\alpha$. Such a tableau has $\lvert \lambda/\mu \rvert$ cells, and its entries are among the finitely many $i$ with $\alpha_i > 0$. So there are finitely many of them. Second, every monomial $x^T$ has the degree $\lvert \lambda/\mu \rvert$, the number of cells. So $s_{\lambda/\mu}$ is a series of bounded degree.

::: proposition prop:schf-symmetric (Schur functions are symmetric) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
For all partitions $\mu \subseteq \lambda$, the series $s_{\lambda/\mu}$ lies in $\Lambda^{\lvert \lambda/\mu \rvert}$. Its coefficient of $x^\alpha$ is $K_{\lambda/\mu, \alpha}$.
:::

::: proof
We saw that the coefficients are the integers $K_{\lambda/\mu, \alpha}$ and that all terms have the degree $\lvert \lambda/\mu \rvert$. Let $\sigma$ be a permutation that moves finitely many indices. It maps the monomial $x^\alpha$ to a monomial whose exponent sequence $\beta$ is a rearrangement of $\alpha$. By @thm:ptab-bender-knuth, $K_{\lambda/\mu, \beta} = K_{\lambda/\mu, \alpha}$, zeros included. So $\sigma$ does not change $s_{\lambda/\mu}$, and $s_{\lambda/\mu} \in \Lambda$ by @def:symf-ring.
:::

In $n$ variables we apply the truncation $\pi_n$ of @prop:symf-truncation, which puts $x_i = 0$ for $i > n$. A tableau with an entry above $n$ then gives $0$. So $s_{\lambda/\mu}(x_1, \dots, x_n)$ is the sum of $x^T$ over the tableaux with entries in $\{1, \dots, n\}$. We say in each statement in how many variables it holds. The next fact uses $n$ variables, and we use it many times.

::: lemma lem:schf-first-column (A column longer than n) {lean="none: rests on the definition by tableaux in n variables"}
Let $\mu \subseteq \lambda$, and let $n \ge 0$. If some column of $\lambda/\mu$ has more than $n$ cells, then $s_{\lambda/\mu}(x_1, \dots, x_n) = 0$. In particular $s_\lambda(x_1, \dots, x_n) = 0$ if $\ell(\lambda) > n$.
:::

::: proof
The entries of a column increase strictly. A column with $k$ cells and entries $\ge 1$ has a last entry $\ge k$. For $k > n$ no tableau has all its entries in $\{1, \dots, n\}$, so the sum is empty. The first column of $\lambda$ has $\ell(\lambda)$ cells.
:::

## The expansion in monomials

Take $\lambda = (2, 1)$. A tableau of weight $(2, 1)$ has two entries $1$ and one entry $2$. The two $1$ must fill the first row, so the only tableau has the rows $11 \mid 2$. A tableau of weight $(1, 1, 1)$ has the entries $1, 2, 3$. The $1$ is in the corner, and the rows are $12 \mid 3$ or $13 \mid 2$. No tableau of shape $(2, 1)$ has the weight $(3)$. So

$$ s_{21} = m_{21} + 2 m_{111} . $$ {#eq:schf-s21}

Here the coefficient of $m_\lambda$ is $1$, and $m_\mu$ appears only for $\mu$ below $\lambda$ in the dominance order. This holds for every $\lambda$. The coefficients $K_{\lambda\mu}$ for straight shapes are the Kostka numbers.

::: proposition prop:schf-basis (The Schur basis) {lean="none: needs Kostka numbers of SemistandardYoungTableau and a basis of symmetric functions, not in Mathlib"}
For each partition $\lambda$,

$$ s_\lambda = \sum_{\mu \vdash \lvert \lambda \rvert} K_{\lambda\mu} \, m_\mu , $$ {#eq:schf-kostka}

with $K_{\lambda\lambda} = 1$, and $K_{\lambda\mu} = 0$ unless $\mu \le \lambda$ in the dominance order. So the $s_\lambda$ with $\lambda \vdash n$ form a $\mathbb{Z}$-basis of $\Lambda^n$. In $n$ variables, the $s_\lambda(x_1, \dots, x_n)$ with $\lambda \vdash d$ and $\ell(\lambda) \le n$ form a $\mathbb{Z}$-basis of the symmetric polynomials of degree $d$ in $\Lambda_n$.
:::

::: proof
A symmetric series is the sum of its coefficients of $x^\mu$ times $m_\mu$, over the partitions $\mu$. By @prop:schf-symmetric the coefficient of $x^\mu$ in $s_\lambda$ is $K_{\lambda\mu}$, and this gives @eq:schf-kostka.

Let $T$ be a tableau of shape $\lambda$ and weight $\mu$. An entry in row $k$ has $k - 1$ smaller positive entries above it in its column, so it is at least $k$. Hence the entries $\le i$ lie in the rows $1, \dots, i$. There are $\mu_1 + \dots + \mu_i$ of them, so $\mu_1 + \dots + \mu_i \le \lambda_1 + \dots + \lambda_i$ for every $i$. This is $\mu \le \lambda$.

Now let $\mu = \lambda$. The $\lambda_1$ entries $1$ lie in row $1$, which has $\lambda_1$ cells, so they fill it. The $\lambda_2$ entries $2$ lie in the rows $1$ and $2$, and row $1$ is full, so they fill row $2$. Going on, row $i$ holds only entries $i$. So exactly one tableau exists, and $K_{\lambda\lambda} = 1$.

List the partitions of $n$ in the lexicographic order. If $\mu \le \lambda$ and $\mu \ne \lambda$, then $\mu$ comes before $\lambda$, as in Chapter 2 (@eq:symf-triangular). So the matrix $(K_{\lambda\mu})$ is triangular with $1$ on the diagonal, and its inverse has integer entries. The $m_\mu$ form a $\mathbb{Z}$-basis of $\Lambda^n$ (@prop:symf-ring-basis), and so do the $s_\lambda$.

In $n$ variables, $m_\mu(x_1, \dots, x_n) = 0$ for $\ell(\mu) > n$. So $s_\lambda(x_1, \dots, x_n)$ is the sum of $K_{\lambda\mu} m_\mu(x_1, \dots, x_n)$ over the $\mu$ with $\ell(\mu) \le n$. Keep the rows and columns of the partitions with at most $n$ parts. The smaller matrix is again triangular with $1$ on the diagonal. The $m_\mu(x_1, \dots, x_n)$ with $\ell(\mu) \le n$ form a basis (@prop:symf-monomial-basis), and the claim follows as before.
:::

## Two sets of variables

Chapter 3 defined $f(x, y)$ for $f \in \Lambda$: number the variables $x_1, x_2, \dots, y_1, y_2, \dots$ as one sequence and substitute (@sec:hinn-coproduct). For a Schur function we can split a tableau into two pieces. Let the letters $x$ be the small entries and the letters $y$ the large ones.

::: proposition prop:schf-two-sets (Schur functions of two sets of variables) {lean="none: needs symmetric functions in two sets of variables, not in Mathlib"}
For all partitions $\mu \subseteq \lambda$,

$$ s_{\lambda/\mu}(x, y) = \sum_{\mu \subseteq \nu \subseteq \lambda} s_{\nu/\mu}(x) \, s_{\lambda/\nu}(y) . $$ {#eq:schf-two-sets}
:::

::: proof
Two series in $\mathbb{Z}[\![x, y]\!]$ are equal if all their truncations $\pi_N$ are equal (@sec:hinn-kernel). The truncation $\pi_N$ puts $x_i = y_i = 0$ for $i > N$. Since $f$ is symmetric, $\pi_N(f(x, y))$ is $f$ in the $2N$ variables $z_1, \dots, z_{2N}$ with $z_i = x_i$ and $z_{N+i} = y_i$, in this order.

Let $T$ be a tableau of shape $\lambda/\mu$ with entries at most $2N$. By @lem:ptab-strips its cells with entries at most $N$ form a skew shape $\nu/\mu$ with $\mu \subseteq \nu \subseteq \lambda$. These cells form a tableau $T_1$ of shape $\nu/\mu$ with entries at most $N$. On the other cells subtract $N$ from each entry. This gives a tableau $T_2$ of shape $\lambda/\nu$ with entries at most $N$, since subtraction keeps the order of the entries. Then $z^T = x^{T_1} y^{T_2}$.

Conversely, take $\nu$, $T_1$ and $T_2$, and add $N$ to the entries of $T_2$. In each row and each column the cells of $\nu/\mu$ come before the cells of $\lambda/\nu$, and their entries are smaller. So the union is a tableau of shape $\lambda/\mu$. The two maps are inverse to each other. Summing over $T$ gives $\pi_N$ of both sides of @eq:schf-two-sets.
:::

For $\mu = \varnothing$ and one variable $y$, the shape $\lambda/\nu$ must be a horizontal strip, since a column of two cells needs two different entries (@lem:schf-first-column). Then $s_{\lambda/\nu}(y) = y^{\lvert \lambda/\nu \rvert}$. So $s_\lambda(x, y)$ is the sum of $s_\nu(x) \, y^{\lvert \lambda/\nu \rvert}$ over the $\nu$ for which $\lambda/\nu$ is a horizontal strip.

## Turning a shape around

Turn the diagram of $(3, 2, 1)/(1)$ by $180$ degrees inside the square with $3$ rows of length $3$. The cell $(i, j)$ goes to $(4 - i, 4 - j)$. The result is the shape $(3, 3, 2)/(2, 1)$. Its rows have the lengths $1, 2, 2$ from the top, and the rows of $(3, 2, 1)/(1)$ have the lengths $2, 2, 1$. The two Schur functions are equal. In general we use a box with $r$ rows of length $N$ that holds $\lambda$.

::: proposition prop:schf-rotation (A shape turned by 180 degrees) {lean="none: rests on the definition by tableaux and on the symmetry"}
Let $\mu \subseteq \lambda$, let $r \ge \ell(\lambda)$ and let $N \ge \lambda_1$. Put

$$ \lambda^\circ = (N - \mu_r, \dots, N - \mu_1), \qquad \mu^\circ = (N - \lambda_r, \dots, N - \lambda_1) . $$

Then $\mu^\circ \subseteq \lambda^\circ$ and $s_{\lambda^\circ/\mu^\circ} = s_{\lambda/\mu}$. In particular, for a partition $\nu$ in the box with $m$ rows of length $N$, let $\nu^\vee = (N - \nu_m, \dots, N - \nu_1)$. Then $s_{(N^m)/\nu^\vee} = s_\nu$.
:::

::: proof
The map $(i, j) \mapsto (r + 1 - i, N + 1 - j)$ turns the box by $180$ degrees. A cell $(i, j)$ lies in $\lambda/\mu$ when $\mu_i < j \le \lambda_i$. With $i' = r + 1 - i$ and $j' = N + 1 - j$ this reads $N - \lambda_i < j' \le N - \mu_i$, that is, $\mu^\circ_{i'} < j' \le \lambda^\circ_{i'}$. So the map sends $\lambda/\mu$ onto $\lambda^\circ/\mu^\circ$. Both $\lambda^\circ$ and $\mu^\circ$ are weakly decreasing, and $\mu^\circ \subseteq \lambda^\circ$ because $\mu_i \le \lambda_i$. Some of their parts may be $0$. Zero parts at the end of a partition change nothing.

Fix $n$. For a tableau $T$ of shape $\lambda/\mu$ with entries at most $n$, put $n + 1 - T(i, j)$ in the cell $(r + 1 - i, N + 1 - j)$. Each row and each column is read backwards, and $t \mapsto n + 1 - t$ reverses the order. So the rows still increase weakly and the columns strictly, and we get a tableau $T^\circ$ of shape $\lambda^\circ/\mu^\circ$. Doing it twice gives $T$ back. If $T$ has the weight $(\alpha_1, \dots, \alpha_n)$, then $T^\circ$ has the weight $(\alpha_n, \dots, \alpha_1)$. Hence

$$ s_{\lambda^\circ/\mu^\circ}(x_1, \dots, x_n) = s_{\lambda/\mu}(x_n, \dots, x_1) = s_{\lambda/\mu}(x_1, \dots, x_n) , $$

where the second step is the symmetry of @prop:schf-symmetric. This holds for every $n$. By @prop:symf-truncation, $\pi_n$ is injective on $\Lambda^d$ for $n \ge d$, so the two functions are equal. If $\mu = \lambda$, both shapes are empty and both sides are $1$.

For the last claim take $\lambda = (N^m)$, $\mu = \nu^\vee$ and $r = m$. Then $\lambda^\circ = (N - \nu^\vee_m, \dots, N - \nu^\vee_1) = (\nu_1, \dots, \nu_m)$, and $\mu^\circ = (0, \dots, 0)$.
:::

::: check chk:schf-tableaux
1. Find $s_{21}(x_1, x_2)$ from the tableaux, and compare it with @eq:schf-s21.
2. Compute $K_{(3,1),(2,1,1)}$ and $K_{(2,2),(2,1,1)}$.
3. Which shape do you get from $(4, 2)/(1)$ in the box with $2$ rows of length $4$?
:::
