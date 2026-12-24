---
title: The semidefinite method
---

## Many squares in one matrix

In the last section one square was enough. In general we want to add several squares, of several types, each with its own coefficients. A positive semidefinite matrix is a convenient way to store such a sum. Recall that a symmetric real matrix $Q$ is [[positive-semidefinite|positive semidefinite]] if $x^{\mathsf T} Q x \ge 0$ for every real vector $x$.

Let $\sigma$ be a type, and let $F_1, \dots, F_N$ be the list $\mathcal{F}^\sigma_\ell$. Let $Q$ be a symmetric $N \times N$ matrix. It gives the element $\sum_{a,b} Q_{ab} F_a F_b$ of $\mathcal{A}^\sigma$. If $Q = \sum_i c_i\, v_i v_i^{\mathsf T}$ with $c_i \ge 0$ and vectors $v_i$, then this element is a sum of squares, $\sum_i c_i f_i^2$, where $f_i$ has the coefficients in $v_i$. Each positive semidefinite matrix can be written in this way, for example with its eigenvectors. So matrices and sums of squares say the same.

The next theorem is the **semidefinite method**. Let $\mathcal{H}$ be a family of graphs, each with at least one edge. It may be empty or infinite. Let $\mathcal{G}$ be the class of the graphs that contain no member of $\mathcal{H}$ as a subgraph. This class has the three properties of @sec:flga-flags. The *target* $T$ is a graph in $\mathcal{G}$, and we look for an upper bound for its density. For the Turán density we take $T = K_2$.

::: theorem thm:flga-certificate (Certificates)
Let $m \ge 1$ be at least the number of vertices of the target $T$. For $j = 1, \dots, s$ let $\sigma_j$ be a type of size $k_j$, let $\ell_j > k_j$ with $2 \ell_j - k_j \le m$, and let $Q_j$ be a real positive semidefinite matrix with a row and a column for each flag in $\mathcal{F}^{\sigma_j}_{\ell_j}$. For $L \in \mathcal{F}^\emptyset_m$ put
$$ v(L) = p(T; L) + \sum_{j=1}^{s} c_j(L) , \qquad c_j(L) = \sum_{F, F'} (Q_j)_{F F'} \, p([\![ F \cdot F' ]\!]_{\sigma_j}; L) , $$ {#eq:flga-value}
where the products are written with flags of size $m$. Let $B$ be the largest of the numbers $v(L)$. Then every $G \in \mathcal{G}$ with $n \ge m$ vertices has
$$ p(T; G) \le B + \sum_{j=1}^{s} \frac{(\ell_j - k_j)^2}{n - k_j} \sum_{F, F'} \lvert (Q_j)_{F F'} \rvert . $$ {#eq:flga-certificate-bound}
In particular $\varphi(T) \le B$ for each limit $\varphi$ of graphs in $\mathcal{G}$. For $T = K_2$ the Turán density of $\mathcal{H}$ is at most $B$.
:::

::: proof
Plan: the chain rule writes $p(T; G)$ plus the averages of the squares as a mean of the numbers $v(L)$, so the sum is at most $B$. The averages are not much smaller than 0.

Let $G \in \mathcal{G}$ have $n \ge m$ vertices, and let $c_j(G) = \sum_{F, F'} (Q_j)_{FF'}\, p([\![ F \cdot F' ]\!]; G)$. The densities of the graphs $L \in \mathcal{F}^\emptyset_m$ in $G$ add up to 1. By the chain rule
$$ p(T; G) + \sum_j c_j(G) = \sum_{L} v(L)\, p(L; G) \le B . $$

Now fix $j$, and drop this index. We have $k < \ell$, so $n \ge m \ge 2\ell - k > k$. Let $\Theta$ be a random injective map from $[k]$ to $V(G)$, and let $x$ be the vector of the numbers $X_F$ from @eq:flga-random-roots, for $F \in \mathcal{F}^\sigma_\ell$. If $(G, \Theta)$ is a $\sigma$-flag, let $Y = \sum_{F,F'} Q_{FF'}\, p(F, F'; (G, \Theta))$, and if not let $Y = 0$. As in the proof of @thm:flga-cauchy-schwarz we have $\mathbb{E}\, Y = c(G)$, and by @lem:flga-product
$$ Y \ge x^{\mathsf T} Q x - \frac{(\ell - k)^2}{n - k} \sum_{F,F'} \lvert Q_{FF'} \rvert . $$
The first term on the right is at least 0. So $c(G)$ is at least the negative of the error term, and the bound for $p(T; G)$ follows. For $n \to \infty$ the error tends to 0.
:::

The numbers $v(L)$ do not depend on $G$. There are finitely many of them, and they are found from a finite list of graphs. So the pair of the types and the matrices is a *certificate* for the bound $B$. To check it one needs no knowledge of how it was found. @fig:flga-certificate shows all the data for Mantel's theorem.

::: figure fig:flga-certificate {fig=d7-flga-certificate width=1}
The certificate for Mantel's theorem. The matrix $Q$ has a row for $e$ and a row for $\bar e$. It is positive semidefinite, since it belongs to $\frac12 (e - \bar e)^2$. Each triangle-free graph $L$ on three vertices gets the value $v(L)$, its edge density plus the part of the square. The values are $\frac12$, $\frac16$, $\frac12$, and the largest one is the bound.
:::

::: example ex:flga-mantel-matrix (The three values)
For triangle-free graphs take $m = 3$, the type of size 1, $\ell = 2$, and $Q = \frac12 \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$ for the flags $e, \bar e$. By @eq:flga-one-square the part $c(L)$ is $\frac12$, $-\frac16$ and $-\frac16$ for $D_0$, $D_1$ and $D_2$. The edge densities are $0$, $\frac13$ and $\frac23$. So $v = \frac12, \frac16, \frac12$ and $B = \frac12$. The entries of $Q$ have the sum 2 of absolute values, so @eq:flga-certificate-bound gives $p(K_2; G) \le \frac12 + \frac{2}{n-1}$ for each triangle-free graph with $n \ge 3$ vertices. By @thm:tur-mantel the true maximum of $p(K_2; G)$ is $\frac12 + \frac{1}{2(n-1)}$ for even $n$.
:::

## The search {#sec:flga-search link=C4}

How do we find good matrices? The numbers $c_j(L)$ are linear in the entries of the matrices. So we look for the smallest number $B$ under these conditions: $p(T; L) + \sum_j c_j(L) \le B$ for each $L$ in the list, and each $Q_j$ is positive semidefinite. The function and the first conditions are linear. Such a problem is a [[semidefinite-program|semidefinite program]], and good programs solve it with floating numbers when the matrices are not too large.

For the pentagons of the next section $m = 5$ is enough, and there are 14 graphs in the list. For larger $m$ the lists grow fast. There are 34 graphs on 5 vertices, 156 on 6 and 1044 on 7. A larger $m$ never makes the best bound worse. If all products for $m$ are written with flags of size $m' > m$, then by the chain rule each new value is a mean of old ones.

## From floating numbers to a proof

The result of the search is a list of rounded numbers, and it proves nothing. A matrix that a program calls positive semidefinite may have an eigenvalue $-10^{-9}$, and then the proof of @thm:flga-certificate fails. We need matrices that we can check exactly. In practice these are matrices with rational entries.

If a slightly weaker bound is good enough, then this is always possible.

::: proposition prop:flga-rational (Rational matrices)
Suppose that a certificate with real matrices gives the bound $B$, and let $\varepsilon > 0$. Then there are positive semidefinite matrices with rational entries, for the same $m$ and the same types, that give a bound $B' \le B + \varepsilon$.
:::

::: proof
Let $\delta > 0$. For each $j$ let $N_j$ be the number of rows of $Q_j$. Choose a symmetric rational matrix $R_j$ such that each entry of $R_j - (Q_j + \delta I)$ has absolute value at most $\delta / N_j$. For a real vector $x$ we have
$$ x^{\mathsf T} R_j x \ge x^{\mathsf T} Q_j x + \delta \lvert x \rvert^2 - \frac{\delta}{N_j} \Bigl( \sum_a \lvert x_a \rvert \Bigr)^2 \ge 0 , $$
since $(\sum_a \lvert x_a \rvert)^2 \le N_j \lvert x \rvert^2$ by @thm:cauchy-schwarz. So $R_j$ is positive semidefinite. Each entry of $R_j$ differs from the entry of $Q_j$ by at most $2\delta$, and the densities $p([\![ F \cdot F' ]\!]; L)$ are in $[0, 1]$. So each value $v(L)$ grows by at most $2 \delta \sum_j N_j^2$, and this is at most $\varepsilon$ for small $\delta$.
:::

For an exact result we need the exact bound $B$, with no $\varepsilon$. Then the trick with $\delta I$ is not possible. The next proposition shows why, and what helps.

::: proposition prop:flga-sharp (What a sharp certificate must do)
Let a certificate give the bound $B$, and let $\varphi$ be a limit of graphs in $\mathcal{G}$ with $\varphi(T) = B$. Then $\varphi(L) = 0$ for each $L \in \mathcal{F}^\emptyset_m$ with $v(L) < B$. If the matrices are written as sums of squares $\sum_i c_i f_i^2$ with $c_i > 0$, then $\varphi([\![ f_i^2 ]\!]) = 0$ for each $i$.
:::

::: proof
By linearity $\varphi(T) + \sum_i c_i\, \varphi([\![ f_i^2 ]\!]) = \sum_L v(L)\, \varphi(L)$, where the first sum is over all squares of all types. On the left side the first term is $B$ and the others are at least 0, by @thm:flga-cauchy-schwarz. The right side is a mean of numbers $v(L) \le B$, so it is at most $B$. So both sides are $B$, all the other terms on the left are 0, and only graphs with $v(L) = B$ have a positive density.
:::

So the known best construction gives equations. Let $\varphi$ be the limit of the blow-ups of a graph $H$, as in @ex:flga-blowup-limit. Choose parts for the roots such that they span $\sigma$. This choice has a positive probability in the limit, and $\varphi([\![ f_i^2 ]\!]) = 0$ says that the value of $f_i$ is 0 for these roots. That is one linear equation for the coefficients of $f_i$. All the equations together say that the rows of $Q_j$ are orthogonal to certain known vectors.

This gives a plan for an exact certificate.

1. Solve the semidefinite program with floating numbers, and compare the bound with the best construction. Guess the exact $B$.
2. Write down the forced equations. Look only for matrices that satisfy them. Mostly this makes the matrices smaller.
3. For each graph $L$ with a positive density in the construction, $v(L) = B$ is a forced linear equation too.
4. Choose a rational solution of all these equations near the numerical one. If the remaining matrices are positive definite and the remaining inequalities are strict, then a solution that is near enough satisfies them too.
5. Check the result with exact arithmetic.

::: example ex:flga-mantel-forced (Mantel again)
The limit of $K_{t,t}$ has $\rho = \frac12$. For each root the flag $e$ has the value $\frac12$, and so has $\bar e$. A combination $f = a e + b \bar e$ in a sharp certificate must have the value $\frac12 (a + b) = 0$. So $f$ is a multiple of $e - \bar e$, and the matrix is $c \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$ with $c \ge 0$. The graphs $D_0$ and $D_2$ have positive densities in the limit. So $v(D_0) = c$ and $v(D_2) = \frac23 - \frac c3$ must both be $B = \frac12$. This gives $c = \frac12$. The whole certificate is forced.
:::

::: pitfall pit:flga-real-rational (Two different claims)
@thm:flga-certificate is true for real matrices, and rational entries are not part of the statement. They are part of the check. A table of rounded decimals is not a certificate, also if it comes from a true one. When you read that a bound was "found by flag algebras", ask whether exact matrices exist, and who has checked them.
:::

::: check chk:flga-semidefinite
1. Which part of the proof of @thm:flga-certificate uses that $Q_j$ is positive semidefinite?
2. Let $c > \frac12$ in @ex:flga-mantel-forced. Which bound does the matrix give?
3. A certificate gives $B = \frac12$, and $v(L) = \frac13$ for some $L$. What do you know about $L$ in a limit with $\varphi(T) = \frac12$?
:::
