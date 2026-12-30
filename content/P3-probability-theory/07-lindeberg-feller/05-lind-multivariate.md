---
title: Gaussian vectors and the central limit theorem in R^d
---

The central limit theorem for random vectors needs a normal law on $\mathbb{R}^d$. Densities are not the right tool for it, since the limit may live on a subspace. Characteristic functions are, and they make the whole theory short.

## Gaussian vectors

::: example ex:lind-correlated-pair (A correlated pair)
Let $Z_1, Z_2$ be independent and standard normal, and let $X = (Z_1, \ 0.8 Z_1 + 0.6 Z_2)$. Each coordinate is standard normal, since $0.8^2 + 0.6^2 = 1$, and $\operatorname{Cov}(X_1, X_2) = 0.8$. For $t = (t_1, t_2)$, independence and @prop:chf-table give
$$ \varphi_X(t) = \mathbb{E} e^{i (t_1 + 0.8 t_2) Z_1 + i \, 0.6 t_2 Z_2} = e^{-(t_1 + 0.8 t_2)^2/2 - 0.36 t_2^2/2} = e^{-(t_1^2 + 1.6 t_1 t_2 + t_2^2)/2} . $$
The exponent is $-\frac12 \langle t, \Sigma t \rangle$ with $\Sigma = \begin{pmatrix} 1 & 0.8 \\ 0.8 & 1 \end{pmatrix}$, the matrix of the covariances. The vector has the bivariate normal law of @def:bivariate-normal with $\rho = 0.8$. Each projection $\langle a, X \rangle$ is normal: for $a = (1, 1)$ it is $1.8 Z_1 + 0.6 Z_2$, with the variance $3.6 = \langle a, \Sigma a \rangle$. @fig:lind-gaussian-vector draws a sample of the pair and of a projection.
:::

::: figure fig:lind-gaussian-vector {fig=p3-lind-gaussian-vector width=1.0 panels=2}
(a) $1000$ of $2000$ values of the pair of @ex:lind-correlated-pair, with the ellipses $\langle x, \Sigma^{-1} x \rangle = c$ that hold $50\%$ and $95\%$ of the law, and the direction $a = (1, 1)/\sqrt{2}$. (b) A histogram of the $2000$ projections $\langle a, X \rangle$, against the normal density with the variance $\langle a, \Sigma a \rangle = 1.8$.
:::

::: definition def:lind-gaussian-vector (Gaussian vector)
Let $\mu \in \mathbb{R}^d$, and let $\Sigma$ be a symmetric positive semidefinite $d \times d$ matrix (@def:positive-semidefinite). A random vector $X$ in $\mathbb{R}^d$ is a **Gaussian vector** with the mean $\mu$ and the covariance $\Sigma$ when
$$ \varphi_X(t) = \mathbb{E} e^{i \langle t, X \rangle} = \exp\Big( i \langle t, \mu \rangle - \frac12 \langle t, \Sigma t \rangle \Big) \qquad \text{for all } t \in \mathbb{R}^d . $$ {#eq:lind-gaussian-chf}
We write $X \sim N(\mu, \Sigma)$. By @prop:chf-vector-uniqueness, the law is fixed by $\mu$ and $\Sigma$.
:::

::: lean def:lind-gaussian-vector
:::

The matrix $\Sigma$ may be singular. For $d = 1$ and $\Sigma = 0$ the law is the point mass at $\mu$, and for the vector $(Z, Z)$ the matrix is $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ and the law sits on the diagonal. Such laws have no density on $\mathbb{R}^d$.

::: proposition prop:lind-gaussian-linear (Properties of Gaussian vectors)
1. For each $\mu$ and each symmetric positive semidefinite $\Sigma$, there is a Gaussian vector $N(\mu, \Sigma)$: if $\Sigma = A A^{\mathsf T}$ and $Z$ has independent standard normal coordinates, then $\mu + AZ \sim N(\mu, \Sigma)$.
2. If $X \sim N(\mu, \Sigma)$ in $\mathbb{R}^d$, $B$ is an $m \times d$ matrix and $c \in \mathbb{R}^m$, then $BX + c \sim N(B \mu + c, B \Sigma B^{\mathsf T})$.
3. A random vector $X$ is Gaussian if and only if $\langle a, X \rangle$ is normal or constant for each $a \in \mathbb{R}^d$.
4. If $X \sim N(\mu, \Sigma)$, then $\mathbb{E} X = \mu$ and $\operatorname{Cov}(X_i, X_j) = \Sigma_{ij}$.
:::

::: proof
1. By @thm:spectral-real, $\Sigma = Q \Lambda Q^{\mathsf T}$ with $Q$ orthogonal and $\Lambda$ diagonal. The entries of $\Lambda$ are $\langle q, \Sigma q \rangle \ge 0$ for the columns $q$ of $Q$, so $A = Q \Lambda^{1/2}$ is real, and $A A^{\mathsf T} = \Sigma$. By @prop:chf-vector-uniqueness and @prop:chf-table, $\varphi_Z(s) = \prod_j e^{-s_j^2/2} = e^{-\lvert s \rvert^2/2}$. Then
$$ \varphi_{\mu + AZ}(t) = e^{i \langle t, \mu \rangle} \, \mathbb{E} e^{i \langle A^{\mathsf T} t, Z \rangle} = e^{i \langle t, \mu \rangle - \lvert A^{\mathsf T} t \rvert^2 / 2} , $$
and $\lvert A^{\mathsf T} t \rvert^2 = \langle t, A A^{\mathsf T} t \rangle = \langle t, \Sigma t \rangle$.

2. For $s \in \mathbb{R}^m$, $\langle s, BX + c \rangle = \langle B^{\mathsf T} s, X \rangle + \langle s, c \rangle$. So $\varphi_{BX + c}(s) = e^{i \langle s, c \rangle} \varphi_X(B^{\mathsf T} s)$, which is @eq:lind-gaussian-chf with $B\mu + c$ and $B \Sigma B^{\mathsf T}$. This matrix is symmetric and positive semidefinite, since $\langle s, B \Sigma B^{\mathsf T} s \rangle = \langle B^{\mathsf T} s, \Sigma B^{\mathsf T} s \rangle \ge 0$.

3. If $X \sim N(\mu, \Sigma)$, part 2 with the $1 \times d$ matrix $a^{\mathsf T}$ gives $\langle a, X \rangle \sim N(\langle a, \mu \rangle, \langle a, \Sigma a \rangle)$, which is constant when $\langle a, \Sigma a \rangle = 0$. Conversely, let each $\langle a, X \rangle$ be normal or constant. Taking $a$ among the unit vectors, each coordinate has a finite variance, so $\mu = \mathbb{E} X$ and the matrix $\Sigma$ of the covariances exist, and $\Sigma$ is positive semidefinite. The variable $\langle a, X \rangle$ has the mean $\langle a, \mu \rangle$ and the variance $\langle a, \Sigma a \rangle$, so $\varphi_X(a) = \varphi_{\langle a, X \rangle}(1) = e^{i \langle a, \mu \rangle - \langle a, \Sigma a \rangle / 2}$.

4. By part 3, $\langle a, X \rangle \sim N(\langle a, \mu \rangle, \langle a, \Sigma a \rangle)$ for each $a$. The unit vectors $a = e_i$ give $\mathbb{E} X_i = \mu_i$ and $\operatorname{Var} X_i = \Sigma_{ii}$. The vectors $a = e_i + e_j$ give $\operatorname{Var}(X_i + X_j) = \Sigma_{ii} + 2 \Sigma_{ij} + \Sigma_{jj}$, and so $\operatorname{Cov}(X_i, X_j) = \Sigma_{ij}$.
:::

::: lean prop:lind-gaussian-linear
:::

::: proposition prop:lind-uncorrelated-independent (Uncorrelated Gaussian coordinates are independent)
Let $X \sim N(\mu, \Sigma)$. If $\Sigma$ is diagonal, the coordinates $X_1, \ldots, X_d$ are independent. More generally, if the coordinates split into two groups with $\Sigma_{ij} = 0$ for $i$ in the first and $j$ in the second, the two groups are independent.
:::

::: proof
For a diagonal $\Sigma$, the exponent in @eq:lind-gaussian-chf is $\sum_j (i t_j \mu_j - \Sigma_{jj} t_j^2 / 2)$, so $\varphi_X(t) = \prod_j \varphi_{X_j}(t_j)$, with $X_j \sim N(\mu_j, \Sigma_{jj})$ by part 3 of @prop:lind-gaussian-linear. By part 2 of @prop:chf-vector-uniqueness, the coordinates are independent. For two groups, $\varphi_X$ factors in the same way into a function of the first group of $t_j$ times a function of the second. The proof of @prop:chf-vector-uniqueness applies to the two subvectors in the same way.
:::

::: lean prop:lind-uncorrelated-independent
:::

The condition that $X$ is a Gaussian vector cannot be weakened to normal coordinates. @pit:jd-normal-marginals gives two standard normal variables with the covariance $0$ that are dependent. The pair is not a Gaussian vector, since $X + Y$ has an atom at $0$.

## The central limit theorem in R^d

::: theorem thm:lind-multivariate (The central limit theorem in R^d)
Let $X_1, X_2, \ldots$ be independent random vectors in $\mathbb{R}^d$ with the same law, the mean $\mu$, and finite second moments, with the matrix of covariances $\Sigma$. Then
$$ \frac{X_1 + \cdots + X_n - n \mu}{\sqrt{n}} \Rightarrow N(0, \Sigma) . $$
:::

::: proof
Let $T_n$ be the vector on the left, and let $W \sim N(0, \Sigma)$. Fix $a \in \mathbb{R}^d$. The variables $\langle a, X_k \rangle$ are independent with the same law, the mean $\langle a, \mu \rangle$ and the variance $v = \langle a, \Sigma a \rangle$. If $v > 0$, @thm:chf-clt gives $\langle a, T_n \rangle \Rightarrow N(0, v)$. If $v = 0$, then $\langle a, X_k \rangle = \langle a, \mu \rangle$ almost surely, and $\langle a, T_n \rangle = 0$. In both cases $\langle a, T_n \rangle \Rightarrow \langle a, W \rangle$, by part 3 of @prop:lind-gaussian-linear. By @thm:chf-cramer-wold, $T_n \Rightarrow W$.
:::

::: lean thm:lind-multivariate
:::

Lindeberg's condition extends in the same way. If the projections of a triangular array of vectors satisfy it in every direction, and the covariances of the row sums tend to $\Sigma$, the row sums tend to $N(0, \Sigma)$. @exr:lind-vector-lindeberg asks for the proof.

## Pearson's chi-squared statistic

Roll a fair die $n = 600$ times, and let $O_1, \ldots, O_6$ be the counts of the faces. Pearson's statistic of @def:sim-chi-squared is $X^2 = \sum_i (O_i - 100)^2 / 100$. With seed $2$, the Go program repeats the experiment $20\,000$ times. The mean of $X^2$ is $5.0134$, and $X^2 > 11.0705$ happens in a fraction $0.0505$ of the runs. For the chi-squared law $\chi^2(5)$, the mean is $5$ and the probability is $0.05$. @fig:lind-multinomial shows the whole law. P1 stated this limit without proof. Here is the proof.

::: figure fig:lind-multinomial {fig=p3-lind-multinomial width=0.8}
A histogram of Pearson's statistic for $20\,000$ experiments of $600$ rolls of a fair die, against the density of $\chi^2(5)$. The shaded tail $X^2 > 11.07$ has the probability $0.05$ under $\chi^2(5)$.
:::

::: proposition prop:lind-pearson (The limit law of Pearson's statistic)
Let $p_1, \ldots, p_k > 0$ with $\sum_i p_i = 1$. Let $J_1, J_2, \ldots$ be independent with $\mathbb{P}(J = i) = p_i$, let $O_i$ be the number of $m \le n$ with $J_m = i$, and let $X_n^2 = \sum_i (O_i - n p_i)^2 / (n p_i)$. Then $X_n^2 \Rightarrow \chi^2(k - 1)$.
:::

::: proof
Let $q = (\sqrt{p_1}, \ldots, \sqrt{p_k})$, a unit vector. For one trial $J$, let $V$ be the vector with the coordinates $V_i = (\mathbf{1}\{J = i\} - p_i)/\sqrt{p_i}$. Then $\mathbb{E} V = 0$, and
$$ \operatorname{Cov}(V_i, V_j) = \frac{p_i \mathbf{1}\{i = j\} - p_i p_j}{\sqrt{p_i p_j}} = \mathbf{1}\{i = j\} - q_i q_j , $$
so the matrix of covariances is $P = I - q q^{\mathsf T}$. The vector $Y_n$ with the coordinates $(O_i - n p_i)/\sqrt{n p_i}$ is $(V^{(1)} + \cdots + V^{(n)})/\sqrt{n}$, a sum over the $n$ trials. By @thm:lind-multivariate, $Y_n \Rightarrow W \sim N(0, P)$. The map $y \mapsto \lvert y \rvert^2$ is continuous, so by @thm:wconv-mapping, $X_n^2 = \lvert Y_n \rvert^2 \Rightarrow \lvert W \rvert^2$.

It remains to find the law of $\lvert W \rvert^2$. The matrix $P$ is the orthogonal projection onto the hyperplane $q^\perp$ (@def:orthogonal-projection). It is symmetric with $P^2 = P$. Let $Z$ be standard normal in $\mathbb{R}^k$. By part 2 of @prop:lind-gaussian-linear, $PZ \sim N(0, P P^{\mathsf T}) = N(0, P)$, so $\lvert W \rvert^2$ has the law of $\lvert PZ \rvert^2$. Complete $u_k = q$ to an orthonormal basis $u_1, \ldots, u_k$ of $\mathbb{R}^k$, and let $U$ be the orthogonal matrix with the rows $u_i$. Then $UZ \sim N(0, U U^{\mathsf T}) = N(0, I)$, so the numbers $\langle u_i, Z \rangle$ are independent and standard normal, by @prop:lind-uncorrelated-independent. Since $PZ = \sum_{i < k} \langle u_i, Z \rangle u_i$,
$$ \lvert PZ \rvert^2 = \sum_{i=1}^{k-1} \langle u_i, Z \rangle^2 \sim \chi^2(k - 1) , $$
by the fact stated after @def:cl-chi-squared. @exr:lind-chi-squared proves it again with moment generating functions.
:::

::: lean prop:lind-pearson
:::

The proof shows where the $k - 1$ comes from. The counts satisfy $\sum_i O_i = n$, so $\langle q, Y_n \rangle = \sum_i (O_i - n p_i)/\sqrt{n} = 0$, and $Y_n$ lies in the hyperplane $q^\perp$ of dimension $k - 1$.

::: check chk:lind-multivariate
1. Let $X \sim N(0, \Sigma)$ with $\Sigma$ of @ex:lind-correlated-pair. Find the law of $X_1 - X_2$, and a number $c$ such that $X_1$ and $X_2 - cX_1$ are independent.
2. For the die, $p_i = \frac16$. Write the matrix $P$ of the proof of @prop:lind-pearson, and check that $P q = 0$.
3. Is every vector whose coordinates are independent normal variables a Gaussian vector?
:::
