---
title: Any quadratic form
---

## Three signs

Let us make the quadratic form
$$ x^{\mathsf T} A x = 2 (x_1 + x_2)^2 + 2 (x_1 + x_3)^2 + 4 (x_2 - x_3)^2 , \qquad A = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 6 & -4 \\ 2 & -4 & 6 \end{bmatrix} $$ {#eq:sdpr-form}
as large as possible for signs $x_i = \pm 1$. Each square is 0 or 4. The first two squares want all three signs to be equal, and the third one wants $x_2 \neq x_3$. The signs $(1, 1, -1)$ give $8 + 0 + 16 = 24$, and equal signs give 16. The largest value is 24.

With unit vectors in the place of signs the value is
$$ \sum_{i,j} a_{ij} \, v_i \cdot v_j = 16 + 4 v_1 \cdot v_2 + 4 v_1 \cdot v_3 - 8 v_2 \cdot v_3 = 25 - \lVert 2 v_2 + 2 v_3 - v_1 \rVert^2 . $$
So it is at most 25. It is equal to 25 for $v_1 = 2(v_2 + v_3)$, that is for $v_2 \cdot v_3 = -\frac78$ and $v_1 \cdot v_2 = v_1 \cdot v_3 = \frac14$, and such vectors exist in the plane.

The largest cut is a case of this problem. By @eq:sdpr-laplacian it is the form with $A = \frac14 L$, and for $w \ge 0$ this matrix is positive semidefinite. In general a positive semidefinite $A$ can have entries $a_{ij} > 0$ and entries $a_{ij} < 0$ outside the diagonal. Then the proof of Section 11.3 breaks down: it compared the two sides edge by edge, and this needs the same sign everywhere. We need an argument for the whole matrix at once.

## Products of signs

Let $x_i$ be the sign of $g \cdot v_i$ for a random vector $g$. The product $x_i x_j$ is $-1$ with the probability $\frac{\theta_{ij}}{\pi}$ and 1 otherwise. So
$$ \mathbb{E}[x_i x_j] = 1 - \frac{2 \theta_{ij}}{\pi} = \frac2\pi \Bigl( \frac\pi2 - \arccos(v_i \cdot v_j) \Bigr) = \frac2\pi \arcsin(v_i \cdot v_j) . $$ {#eq:sdpr-arcsine}
The arcsine is close to its argument near 0. In the example, the random plane gives the expected value $16 + \frac2\pi (8 \arcsin\frac14 + 8 \arcsin\frac78) = 22.71\ldots$, which is about 91 percent of 25.

To compare $\arcsin(v_i \cdot v_j)$ with $v_i \cdot v_j$ for all pairs together, we use the power series of the arcsine. It contains powers of the entries of a matrix, and for these there is a theorem of Schur.

::: lemma lem:sdpr-schur (Schur) {lean="none: Mathlib has the Hadamard product as Matrix.hadamard; the statement here is proved in the text"}
Let $A$ and $B$ be positive semidefinite $n \times n$ matrices. Then the matrix with the entries $a_{ij} b_{ij}$ is positive semidefinite.
:::

::: proof
By @prop:sdpr-gram there are vectors with $a_{ij} = u_i \cdot u_j$ and $b_{ij} = v_i \cdot v_j$. Then
$$ a_{ij} b_{ij} = \sum_{k} u_i(k) u_j(k) \cdot \sum_{l} v_i(l) v_j(l) = \sum_{k, l} \bigl( u_i(k) v_i(l) \bigr) \bigl( u_j(k) v_j(l) \bigr) . $$
This is the inner product of two long vectors: the vector of $i$ has the entries $u_i(k) v_i(l)$ for all pairs $(k, l)$. So the matrix is a table of inner products, and @prop:sdpr-gram gives the claim.
:::

Note that this is not the matrix product. The product $AB$ of two positive semidefinite matrices does not even have to be symmetric.

::: theorem thm:sdpr-nesterov (Nesterov) {lean="none: Mathlib has no approximation algorithms"}
Let $A$ be a positive semidefinite $n \times n$ matrix, and let $v_1, \dots, v_n$ be unit vectors with the value $Z = \sum_{i,j} a_{ij} \, v_i \cdot v_j$. Then the signs $x$ of random hyperplane rounding have
$$ \mathbb{E}[x^{\mathsf T} A x] = \frac2\pi \sum_{i,j} a_{ij} \arcsin(v_i \cdot v_j) \ge \frac2\pi Z . $$
If the vectors have the largest value of the vector program, this is at least $\frac2\pi$ times the largest value of $x^{\mathsf T} A x$ over all $x \in \{-1, 1\}^n$.
:::

::: proof
The equation is @eq:sdpr-arcsine, also for $i = j$, where both sides are 1.

*The series.* For $-1 < t < 1$ the arcsine is the integral of $(1 - s^2)^{-1/2}$ from 0 to $t$. The binomial series (@thm:binomial-series) and integration term by term (@prop:ps-integrate) give
$$ \arcsin t = \sum_{k=0}^{\infty} c_k t^{2k+1} , \qquad c_k = \frac{1}{4^k (2k+1)} \binom{2k}{k} > 0 , \qquad c_0 = 1 . $$ {#eq:sdpr-series}
We also need $t = \pm 1$. For $0 < t < 1$ a partial sum $\sum_{k \le K} c_k t^{2k+1}$ is at most $\arcsin t < \frac\pi2$. Let $t$ go to 1: $\sum_{k \le K} c_k \le \frac\pi2$ for each $K$. So $\sum_k c_k$ converges, and by the test of Weierstrass (@thm:weierstrass-m-test) the series converges uniformly on $[-1, 1]$. Its sum is continuous there and agrees with the arcsine inside, so it agrees also at the two ends.

*The matrix.* Let $X$ be the matrix with the entries $x_{ij} = v_i \cdot v_j$, and let $Y$ have the entries $\arcsin(x_{ij}) - x_{ij}$. By @eq:sdpr-series, $y_{ij} = \sum_{k \ge 1} c_k x_{ij}^{2k+1}$. For each $k$ the matrix with the entries $x_{ij}^{2k+1}$ is positive semidefinite, by @lem:sdpr-schur used $2k$ times. Sums with factors $c_k > 0$ and limits keep this property, since $z^{\mathsf T} Y z \ge 0$ is a closed condition. So $Y \succeq 0$.

*The end.* Two positive semidefinite matrices have $\langle A, Y \rangle \ge 0$, as in part 1 of @thm:ipm-sdp-duality. This says $\sum_{i,j} a_{ij} \arcsin(v_i \cdot v_j) \ge Z$. The last sentence holds because signs are unit vectors in one dimension, so $Z$ is at least the largest value over signs.
:::

The number is $\frac2\pi = 0.6366\ldots$, less than $\alpha_{\mathrm{GW}}$. This is the price for matrices with entries of both signs. In the example the theorem promises $15.9$ and the mean was $22.7$. @exr:sdpr-two-over-pi shows with a guided proof that $\frac2\pi$ is best possible for this rounding: there are matrices and optimal vectors for which the random plane does not get more.

The condition $A \succeq 0$ is needed. The pitfall with the negative weights in Section 11.3 is a form that is not semidefinite, and there no ratio holds. If $A$ has a negative eigenvalue, one can add a multiple of $I$. For signs this adds a constant, but a ratio does not survive the addition of a constant.

::: check chk:sdpr-quadratic
1. Let $A$ be the matrix with all entries 1. Find the largest value over signs and over vectors. What does random hyperplane rounding give for optimal vectors?
2. The first two terms of the series are $t + \frac{t^3}{6}$. Compute them for $t = \frac14$, and compare with $\arcsin\frac14 = 0.25268\ldots$
3. Two matrices $A, B \succeq 0$ have the property that $a_{ij} b_{ij} = 0$ for all $i \neq j$. What does @lem:sdpr-schur say, and why is it easy to see here?
:::
