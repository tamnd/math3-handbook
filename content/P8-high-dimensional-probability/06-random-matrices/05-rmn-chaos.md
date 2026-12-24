---
title: Quadratic forms
---

The square $\lvert Ax \rvert^2$ of the last section is a sum of independent terms. A general quadratic form $\langle X, AX \rangle = \sum_{i,j} a_{ij} X_i X_j$ in independent variables is not, since each $X_i$ is in $2n - 1$ terms. Bernstein's inequality treats the terms $a_{ii} X_i^2$. For the terms with $i \ne j$ we replace one of the two copies of $X$ by an independent one. This is **decoupling**.

::: lemma lem:rmn-decoupling (Decoupling) {lean="none: not in Mathlib"}
Let $X = (X_1, \ldots, X_n)$ have independent coordinates with mean $0$ and finite variances, let $X'$ be an independent copy of $X$, and let $B$ be a real $n \times n$ matrix with zeros on the diagonal. Then for every convex function $F: \mathbb{R} \to \mathbb{R}$
$$ \mathbb{E} F( \langle X, BX \rangle ) \le \mathbb{E} F( 4 \langle X, BX' \rangle ) . $$ {#eq:rmn-decoupling}
:::

The proof takes a random set $I$ of indices, each with the probability $\frac12$. A pair $i \ne j$ has $i \in I$ and $j \notin I$ with the probability $\frac14$, and this is the origin of the $4$. For a fixed $I$ the first factors have their index in $I$ and the second ones outside $I$. So the two families are independent, and $X_j$ can be replaced by $X_j'$. @exr:rmn-decoupling has the steps.

::: theorem thm:rmn-hanson-wright (Hanson-Wright inequality) {lean="none: the sub-Gaussian norm is not in Mathlib"}
Let $X = (X_1, \ldots, X_n)$ have independent coordinates with mean $0$ and $\lVert X_i \rVert_{\psi_2} \le K$, where $K > 0$. Let $A \ne 0$ be a real $n \times n$ matrix. Then for every $t \ge 0$
$$ \mathbb{P}\big( \lvert \langle X, AX \rangle - \mathbb{E} \langle X, AX \rangle \rvert \ge t \big) \le 2 \exp\Big( - c \min\Big( \frac{t^2}{K^4 \lVert A \rVert_F^2} , \frac{t}{K^2 \lVert A \rVert} \Big) \Big) . $$ {#eq:rmn-hanson-wright}
:::

This is the **Hanson-Wright inequality**. The matrix need not be symmetric, and $c$ is a universal constant.

::: proof
Let $B$ be $A$ with zeros on the diagonal, and let $M$ be the minimum in @eq:rmn-hanson-wright. For $t = 0$ the bound is $2$, so let $t > 0$. If the diagonal of $A$ or the matrix $B$ is zero, its part of the form is $0$, and there is nothing to prove for it.

*Step 1: the diagonal.* The variables $X_i^2 - \mathbb{E} X_i^2$ are independent with $\psi_1$ norms of at most $2K^2$ (@lem:sgv-product, @sec:sgv-psi1). Also $\sum_i a_{ii}^2 \le \lVert A \rVert_F^2$ and $\lvert a_{ii} \rvert = \lvert \langle A e_i, e_i \rangle \rvert \le \lVert A \rVert$. So @eq:sgv-bernstein-weights gives
$$ \mathbb{P}\Big( \Big\lvert \sum_i a_{ii} (X_i^2 - \mathbb{E} X_i^2) \Big\rvert \ge \frac t2 \Big) \le 2 \exp\Big( - \min\Big( \frac{t^2}{64 K^4 \lVert A \rVert_F^2} , \frac{t}{8 K^2 \lVert A \rVert} \Big) \Big) \le 2 e^{-M/64} . $$ {#eq:rmn-diagonal}

*Step 2: the exponential moment off the diagonal.* Let $\lambda \in \mathbb{R}$. By @lem:rmn-decoupling, $\mathbb{E} e^{\lambda \langle X, BX \rangle} \le \mathbb{E} e^{4 \lambda \langle X, BX' \rangle}$. For a fixed $X'$ the exponent is a sum of independent terms $4 \lambda (BX')_i X_i$. By @thm:sgv-equivalence each has $\mathbb{E} e^{s X_i} \le e^{K^2 s^2}$, so the mean over $X$ is at most $e^{16 K^2 \lambda^2 \lvert BX' \rvert^2}$. Now a standard Gaussian vector $g$, independent of $X'$, makes the exponent linear in $X'$. With $a^2 = 32 K^2 \lambda^2$, $a \ge 0$,
$$ \mathbb{E} e^{16 K^2 \lambda^2 \lvert BX' \rvert^2} = \mathbb{E} e^{a \langle g, BX' \rangle} = \mathbb{E} e^{a \langle B^{\mathsf T} g, X' \rangle} \le \mathbb{E} e^{K^2 a^2 \lvert B^{\mathsf T} g \rvert^2} . $$
The last step takes the mean over $X'$ first, for a fixed $g$. All integrands are positive, so Tonelli's theorem (@thm:fub-tonelli) allows each order.

*Step 3: the Gaussian integral.* Let $s_1 \ge \cdots \ge s_n$ be the singular values of $B$. By the singular value decomposition and the rotation invariance of the Gaussian law, $\lvert B^{\mathsf T} g \rvert^2$ has the law of $\sum_k s_k^2 g_k^2$. For $b < \frac12$ we have $\mathbb{E} e^{b g_k^2} = (1 - 2b)^{-1/2}$, and $(1 - y)^{-1/2} \le e^y$ for $0 \le y \le \frac12$. So for $64 K^4 \lambda^2 \lVert B \rVert^2 \le \frac12$
$$ \mathbb{E} e^{\lambda \langle X, BX \rangle} \le \prod_k \big( 1 - 64 K^4 \lambda^2 s_k^2 \big)^{-1/2} \le e^{64 K^4 \lambda^2 \lVert B \rVert_F^2} . $$ {#eq:rmn-chaos-moment}

*Step 4: the tail off the diagonal.* If $B \ne 0$, put $u = t/2$ and $\lambda = \min\big( \frac{u}{128 K^4 \lVert B \rVert_F^2} , \frac{1}{12 K^2 \lVert B \rVert} \big)$. This $\lambda$ is allowed in Step 3. Markov's inequality gives $\mathbb{P}( \langle X, BX \rangle \ge u ) \le e^{-\lambda u + 64 K^4 \lambda^2 \lVert B \rVert_F^2} \le e^{-\lambda u/2}$, and $-B$ has the same bound. Here $\lVert B \rVert_F \le \lVert A \rVert_F$ and $\lVert B \rVert \le \lVert A \rVert + \max_i \lvert a_{ii} \rvert \le 2 \lVert A \rVert$. So
$$ \mathbb{P}\Big( \lvert \langle X, BX \rangle \rvert \ge \frac t2 \Big) \le 2 \exp\Big( - \min\Big( \frac{t^2}{1{,}024 K^4 \lVert A \rVert_F^2} , \frac{t}{96 K^2 \lVert A \rVert} \Big) \Big) \le 2 e^{-M/1{,}024} . $$

*Step 5: the sum.* Since $\mathbb{E} \langle X, BX \rangle = 0$, the probability in @eq:rmn-hanson-wright is at most $4 e^{-M/1{,}024}$. A probability is also at most $1$, and $\min(1, 4 e^{-y}) \le 2 e^{-y/2}$ for $y \ge 0$. So $c = 1/2{,}048$ is enough.
:::

The bound is Gaussian up to $t = K^2 \lVert A \rVert_F^2 / \lVert A \rVert$ and exponential from there on. @fig:rmn-chaos shows an example.

::: figure fig:rmn-chaos {fig=p8-rmn-chaos width=0.85}
The logarithm of $\mathbb{P}( \langle g, Ag \rangle - \mathbb{E} \langle g, Ag \rangle \ge t )$ for a standard Gaussian vector $g$ in $\mathbb{R}^{101}$ and the diagonal matrix $A$ with one entry $10$ and $100$ entries $1$: the solid line, from the exact law. The dashed line is $-t^2/(4 \lVert A \rVert_F^2)$, the Gaussian rate. The dotted line has the slope $-1/(2 \lVert A \rVert)$ of the exponential rate.
:::

::: example ex:rmn-chi-squared (Back to the chi-squared law)
Let $A = I_n$ and $X = g$. Then $\lVert A \rVert_F^2 = n$ and $\lVert A \rVert = 1$, and @eq:rmn-hanson-wright bounds $\mathbb{P}( \lvert \lvert g \rvert^2 - n \rvert \ge t )$ by $2 \exp(-c' \min(t^2/n, t))$. This is @eq:sgv-chi-squared, there with $c' = \frac18$. For the orthogonal projection $P$ to a subspace of dimension $k$ the numbers are $\lVert P \rVert_F^2 = \operatorname{tr} P = k$ and $\lVert P \rVert = 1$. The bound is then that of a sum of $k$ squares, although all $n$ coordinates occur.
:::

::: corollary cor:rmn-distance (Distance to a subspace) {lean="none: rests on thm:rmn-hanson-wright"}
Let $X$ be as in @thm:rmn-hanson-wright, with $\mathbb{E} X_i^2 = 1$ for each $i$. Let $H$ be a fixed subspace of $\mathbb{R}^n$ of dimension $n - k$, where $k \ge 1$. Then for every $t \ge 0$
$$ \mathbb{P}\big( \big\lvert \operatorname{dist}(X, H) - \sqrt k \big\rvert \ge t \big) \le 2 e^{-c t^2/K^4} . $$ {#eq:rmn-distance}
:::

The proof is @exr:rmn-distance. For $k = n$ the corollary is @thm:rvd-norm. For small $k$ it says little: a vector of signs has the distance $0$ to $H = \{ x_1 = x_2 \}$ with the probability $\frac12$.

::: check chk:rmn-chaos
1. Show with $n = 1$ and $F(x) = x^2$ that @eq:rmn-decoupling is false for a matrix with a nonzero diagonal, if $\mathbb{E} X_1^4$ is large.
2. Let $X$ be a vector of random signs and $A$ a diagonal matrix. What does @thm:rmn-hanson-wright say, and what is true?
3. Compute $\mathbb{E} \langle X, AX \rangle$ for coordinates with the mean $0$ and the variance $1$.
:::
