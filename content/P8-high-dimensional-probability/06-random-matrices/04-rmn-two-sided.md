---
title: From both sides
---

For the smallest singular value we need the length $\lvert Ax \rvert$ itself. Now the rows need not have independent coordinates. We ask that the rows $A_1, \ldots, A_m$ are independent isotropic vectors (@def:rvd-isotropic). Then $\lvert Ax \rvert^2 = \sum_i \langle A_i, x \rangle^2$ is a sum of independent terms, with the mean $m$ for a unit vector $x$.

::: theorem thm:rmn-two-sided (Singular values from both sides) {lean="none: the sub-Gaussian norm is not in Mathlib"}
Let $A$ be an $m \times n$ matrix with independent isotropic rows $A_i$, and let $\lVert A_i \rVert_{\psi_2} \le K$ for each $i$. Then for every $t \ge 0$, with a probability of at least $1 - 2e^{-t^2}$,
$$ \sqrt m - C K^2 ( \sqrt n + t ) \le s_n(A) \le s_1(A) \le \sqrt m + C K^2 ( \sqrt n + t ) . $$ {#eq:rmn-two-sided}
More exactly, with $\delta = C K^2 ( \sqrt n + t ) / \sqrt m$ and the same probability
$$ \Big\lVert \frac1m A^{\mathsf T} A - I_n \Big\rVert \le \max(\delta, \delta^2) . $$ {#eq:rmn-gram}
The constant $C = 12$ is enough.
:::

::: proof
Let $\eta = \max(\delta, \delta^2)$ and $S = \frac1m A^{\mathsf T} A - I_n$.

*Step 1: @eq:rmn-gram gives @eq:rmn-two-sided.* Let $x$ be a unit vector and $z = \lvert Ax \rvert / \sqrt m \ge 0$. By @eq:rmn-gram $\lvert z^2 - 1 \rvert = \lvert \langle Sx, x \rangle \rvert \le \eta$. If $\lvert z - 1 \rvert > \delta$, then $\lvert z^2 - 1 \rvert = \lvert z - 1 \rvert (z + 1) \ge \lvert z - 1 \rvert \max(1, \lvert z - 1 \rvert) > \eta$, a contradiction. So $\big\lvert \lvert Ax \rvert - \sqrt m \big\rvert \le \delta \sqrt m$ for all unit vectors $x$, and @eq:rmn-extreme gives the claim.

*Step 2: one direction.* For a unit vector $x$ let $Y_i = \langle A_i, x \rangle^2 - 1$. These variables are independent. They have the mean $0$, since the rows are isotropic. By @lem:sgv-product the square has a $\psi_1$ norm of at most $K^2$, and centring at most doubles it (@sec:sgv-psi1), so $\lVert Y_i \rVert_{\psi_1} \le 2K^2$. Also $K \ge 1$, since $1 = \mathbb{E} \langle A_i, x \rangle^2 \le K^2$ (@prop:sgv-norm). Bernstein's inequality @eq:sgv-bernstein-weights with the weights $\frac1m$ gives for $u \ge 0$
$$ \mathbb{P}\big( \lvert \langle Sx, x \rangle \rvert \ge u \big) \le 2 \exp\Big( - \min\Big( \frac{m u^2}{16 K^4} , \frac{mu}{4 K^2} \Big) \Big) \le 2 \exp\Big( - \frac{m}{16 K^4} \min(u^2, u) \Big) . $$ {#eq:rmn-one-direction}

*Step 3: all directions.* Let $\mathcal N$ be a $\frac14$-net of $S^{n-1}$ with at most $9^n$ points. By @eq:rmn-net-symmetric it is enough that $\lvert \langle Sx, x \rangle \rvert < \eta/2$ for all $x \in \mathcal N$. For $u = \eta/2$ we have $\min(u^2, u) \ge \frac14 \min(\eta^2, \eta) = \frac14 \delta^2$, in both cases $\delta \le 1$ and $\delta > 1$. So the probability that the condition fails is at most
$$ 9^n \cdot 2 \exp\Big( - \frac{m \delta^2}{64 K^4} \Big) = 2 \exp\Big( n \log 9 - \frac{C^2}{64} (\sqrt n + t)^2 \Big) \le 2 e^{-t^2} \quad \text{for } C = 12 , $$
because $144/64 = 2.25 > \log 9 > 1$.
:::

The theorem says something about $s_n(A)$ only if $m$ is larger than $C^2 K^4 n$. Then $A / \sqrt m$ changes no length by more than a small factor. We solve $\delta = C K^2 (\sqrt n + t)/\sqrt m$ for $m$.

::: corollary cor:rmn-isometry (Tall random matrices are nearly isometries) {lean="none: rests on thm:rmn-two-sided"}
Let $A$ be as in @thm:rmn-two-sided, let $0 < \delta \le 1$ and $t \ge 0$. If $m \ge 144 K^4 (\sqrt n + t)^2 / \delta^2$, then with a probability of at least $1 - 2e^{-t^2}$
$$ (1 - \delta) \lvert x \rvert \le \frac{1}{\sqrt m} \lvert Ax \rvert \le (1 + \delta) \lvert x \rvert \qquad \text{for all } x \in \mathbb{R}^n . $$ {#eq:rmn-isometry}
:::

The difference from the random projections of Chapter 3 is the word "all": there finitely many lengths are kept (@cor:cms-few-dimensions), here the lengths of a whole space of dimension $n$. Volume C5 uses such embeddings of subspaces for fast least squares. The unit circle in @fig:rmn-ellipse shows the effect for $n = 2$.

::: figure fig:rmn-ellipse {fig=p8-rmn-ellipse width=0.85 panels=2}
The image of the unit circle under $A/\sqrt m$ for five independent $m \times 2$ Gaussian matrices $A$, with the principal axes turned back to the plane, that is, under the matrix $(\frac1m A^{\mathsf T} A)^{1/2}$. The dashed line is the unit circle. (a) $m = 10$. (b) $m = 200$.
:::

For Gaussian entries the constants are $1$. With a probability of at least $1 - 2e^{-t^2/2}$, all singular values lie between $\sqrt m - \sqrt n - t$ and $\sqrt m + \sqrt n + t$ [@davidsonszarek2001]. The bounds $\mathbb{E} s_1 \le \sqrt m + \sqrt n$ and $\mathbb{E} s_n \ge \sqrt m - \sqrt n$ behind this need the comparison of Gaussian processes in Chapter 8. The sample of signs in @fig:rmn-opening follows them too.

The norm $K$ cannot be left out.

::: example ex:rmn-coupon (Rows from a basis)
Let the rows be independent copies of $\sqrt n \, e_J$ with $J$ uniform on $\{1, \ldots, n\}$, as in @ex:rvd-basis. They are isotropic, and $K^2 = n/\log(n + 1)$. If $J_1, \ldots, J_m$ miss the number $k$, then $A e_k = 0$ and $s_n(A) = 0$. So $s_n(A) > 0$ needs all $n$ numbers. Each number is missed with the probability $(1 - \frac1n)^m$, and the mean number of missed ones is about $n e^{-m/n}$. Two numbers are both missed with the probability $(1 - \frac2n)^m \le (1 - \frac1n)^{2m}$. So the variance of the number of missed ones is at most its mean, and by Chebyshev's inequality (@thm:chebyshev-inequality) no number is missed only with a probability of at most the inverse of the mean. For $m = an$ with a fixed $a$ this is about $e^a/n$. No constant multiple of $n$ is enough for all isotropic laws.
:::

::: check chk:rmn-two-sided
1. Write the theorem for $n = 1$. Which inequality of an earlier chapter is it?
2. The rows of $A$ are independent and uniform on the sphere of radius $\sqrt n$. Which $K$ can you use?
3. Let the rows be isotropic, but all equal to the same random vector $X$. What are the singular values of $A$?
:::
