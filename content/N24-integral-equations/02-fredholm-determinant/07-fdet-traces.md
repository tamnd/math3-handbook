---
title: Sums over the eigenvalues
---

A matrix has $\operatorname{tr} A^n = \sum_j \mu_j^n$, with its eigenvalues $\mu_j$. For a kernel, the trace is replaced by the integral over the diagonal. For the string kernel $\min(x, y) - xy$ the eigenvalues are $\frac{1}{n^2\pi^2}$, and
$$ \sum_{n=1}^\infty \frac{1}{n^2 \pi^2} = \frac16 = \int_0^1 (x - x^2) \, dx . $$ {#eq:fdet-basel}
This is Euler's sum $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$, read from a diagonal. We ask when such a formula is true.

Let $k_n(x, y)$ be the kernel of $K^n$: $k_1 = k$ and $k_{n+1}(x, y) = \int_a^b k(x, z) \, k_n(z, y) \, dz$. The numbers $\int_a^b k_n(x, x) \, dx$ are the *traces* of $k$.

::: proposition prop:fdet-log (The logarithm of the determinant) {lean="none: the library has no Fredholm determinants"}
Let $k$ be continuous on $[a, b]^2$ with $|k| \le M$, and let $|\lambda| < \frac{1}{M(b - a)}$. Then $D(\lambda) \ne 0$, and the logarithm of $D$ with the value 0 at $\lambda = 0$ is
$$ \log D(\lambda) = - \sum_{n=1}^\infty \frac{\lambda^n}{n} \int_a^b k_n(x, x) \, dx . $$
:::

::: proof
We have $|k_n| \le M^n (b - a)^{n-1}$. So the series $r(x, y; \lambda) = \sum_{n \ge 1} \lambda^{n-1} k_n(x, y)$ converges uniformly in $x, y$ for such $\lambda$. Let $R$ be its operator. Then $R = K + \lambda K R = K + \lambda R K$, term by term. As in the proof of @thm:fdet-resolvent, $I - \lambda K$ is a bijection with the inverse $I + \lambda R$. So $\lambda$ is not a characteristic value, and $D(\lambda) \ne 0$ by @thm:fdet-zeros. The inverse is unique, so $R$ has also the kernel $\frac{D(x, y; \lambda)}{D(\lambda)}$ for $\lambda \neq 0$. Two continuous kernels with the same operator are equal, so
$$ \frac{D'(\lambda)}{D(\lambda)} = - \int_a^b \frac{D(x, x; \lambda)}{D(\lambda)} \, dx = - \sum_{n=1}^\infty \lambda^{n-1} \int_a^b k_n(x, x) \, dx $$
by part 1 of @thm:fdet-zeros. For $\lambda = 0$ this is also true. Integrate from 0 to $\lambda$.
:::

On the other side, @thm:ent-hadamard writes $D$ as a product over its zeros. The zeros are $\lambda_j = \frac{1}{\mu_j}$. The comparison of the two forms gives the trace formula.

::: theorem thm:fdet-trace-formula (Trace formula) {lean="none: the library has no trace formula for integral operators"}
Let $k$ be continuous on $[a, b]^2$, and let $\mu_1, \mu_2, \dots$ be the nonzero eigenvalues of $K$, each repeated by its multiplicity.

1. For each integer $n \ge 3$ we have $\sum_j |\mu_j|^n < \infty$ and
$$ \sum_j \mu_j^n = \int_a^b k_n(x, x) \, dx . $$ {#eq:fdet-trace-formula}
2. If $|k(x, y) - k(x', y)| \le L|x - x'|^\alpha$ with some $\alpha > \frac12$, or if $k$ satisfies this in the variable $y$, then $\sum_j |\mu_j| < \infty$, the formula @eq:fdet-trace-formula holds for all $n \ge 1$, and
$$ D(\lambda) = \prod_j (1 - \lambda \mu_j) \qquad \text{for all } \lambda \in \mathbb{C} . $$ {#eq:fdet-product-eigenvalues}
:::

::: proof
By @thm:fdet-zeros and @thm:fdet-multiplicity the zeros of $D$, repeated by their order, are $\lambda_j = \frac{1}{\mu_j}$. Let $\rho$ be the order of $D$ and $p$ the integer with $p \le \rho < p + 1$. By @thm:ent-hadamard $\sum_j |\mu_j|^{p+1} < \infty$ and
$$ D(\lambda) = e^{g(\lambda)} \prod_j E_p(\lambda \mu_j) , \qquad E_p(w) = (1 - w) \exp \Big( w + \frac{w^2}{2} + \dots + \frac{w^p}{p} \Big) , $$
with a polynomial $g$ of degree at most $p$, where $g(0) = 0$ since $D(0) = 1$. For $|w| < 1$ the logarithm of $E_p(w)$ that is 0 at $w = 0$ is $- \sum_{n > p} \frac{w^n}{n}$. So for small $|\lambda|$
$$ \log D(\lambda) = g(\lambda) - \sum_{n > p} \frac{\lambda^n}{n} \sum_j \mu_j^n . $$
We may exchange the two sums if $|\lambda \mu_j| \le \frac12$ for all $j$, since $\sum_{n > p} |\lambda \mu_j|^n \le 2 |\lambda \mu_j|^{p+1}$. Compare the coefficients of $\lambda^n$ with @prop:fdet-log for $n > p$. The polynomial $g$ does not contribute, so @eq:fdet-trace-formula holds for all $n > p$.

By @prop:fdet-order $\rho \le 2$, so $p \le 2$ and this covers all $n \ge 3$. In part 2 we have $\rho \le \frac{2}{1 + 2\alpha} < 1$. So $p = 0$, $g = 0$ and $E_0(w) = 1 - w$. This gives @eq:fdet-product-eigenvalues and the formula for all $n \ge 1$.
:::

::: example ex:fdet-min-kernel (The kernel $\min(x, y)$)
The kernel $k(x, y) = \min(x, y)$ on $[0, 1]$ is Lipschitz, and by @prop:cst-min-kernel its eigenvalues are $\mu_j = \frac{1}{(j - \frac12)^2 \pi^2}$, each with multiplicity 1. By @eq:fdet-product-eigenvalues
$$ D(\lambda) = \prod_{j=1}^\infty \Big( 1 - \frac{\lambda}{(j - \frac12)^2 \pi^2} \Big) = \cos \sqrt\lambda . $$
This is the product for the cosine, since $\cos z = \frac{\sin 2z}{2 \sin z}$ and @thm:ent-sine-product leave the factors with odd multiples of $\frac\pi2$. So $D(1) = \cos 1 = .5403\ldots$ The trace formula for $n = 1$ is $\sum_j \frac{1}{(j - \frac12)^2\pi^2} = \int_0^1 x \, dx = \frac12$.
:::

For the kernel of @ex:fdet-zero-corner there are no eigenvalues except 0. The trace formula then says that $\int k_n(x, x) \, dx = 0$, and this is true, since $k_n(x, y) = 0$ for $y \ge x$.

## Why the formula starts with $n = 3$

For a kernel that is only continuous, the case $n = 1$ can fail in the worst way. There is a continuous function $e$ on the circle such that the operator with the kernel $e(x - y)$ has $\sum_j |\mu_j| = \infty$ (@exr:fdet-circle-kernel). Then the left side of @eq:fdet-trace-formula has no meaning for $n = 1$, while the right side is $2\pi \, e(0)$.

For $n = 2$ the sum $\sum_j |\mu_j|^2$ is at most $\iint |k|^2$ (@exr:fdet-square-sum), so both sides have a meaning. Our proof does not reach this case, because a polynomial $g$ of degree 2 can change the coefficient of $\lambda^2$. The formula is still true, as we see below.

For $n = 1$ the right condition is on the operator and not on the kernel. In a Hilbert space the condition is that the singular values have a finite sum.

::: theorem thm:fdet-lidskii (Lidskii's theorem, stated) {lean="none: the library has neither the trace class nor this theorem"}
Let $T$ be a compact operator on a separable complex Hilbert space with $\sum_n s_n(T) < \infty$, and let $\mu_j$ be its nonzero eigenvalues, each repeated by its multiplicity. Then $\sum_j |\mu_j| \le \sum_n s_n(T)$, and for each orthonormal basis $(e_n)$
$$ \sum_n \langle e_n, T e_n \rangle = \sum_j \mu_j . $$
:::

For a proof see [@simon2005, Chapter 3]. For a self-adjoint $T$ this is easy, since the eigenvectors give an orthonormal basis. In general the eigenvectors can be very few: the operator of @ex:fdet-zero-corner has none for $\mu \ne 0$. The theorem then says that the sum of the diagonal in each orthonormal basis is 0, if the singular values have a finite sum.

Lidskii's theorem also gives the case $n = 2$ of @eq:fdet-trace-formula for each continuous kernel. The operator $K^2$ is a product of two Hilbert-Schmidt operators, so its singular values have a finite sum, as Section 2.9 shows. Its nonzero eigenvalues are the $\mu_j^2$. We do not use this case.

::: pitfall pit:fdet-trace-class (Continuous is not enough)
The integral $\int_a^b k(x, x) \, dx$ exists for each continuous kernel. This does not make it a sum over eigenvalues, and it does not make $\sum_n s_n$ finite. Check the smoothness first: a Hölder exponent greater than $\frac12$ in one variable is enough for @eq:fdet-trace-formula with $n = 1$.
:::

::: check chk:fdet-traces
1. Compute $\int_0^1 k_2(x, x) \, dx$ for $k(x, y) = xy + x^2y^2$, and compare with $\mu_1^2 + \mu_2^2$ from the zeros in @ex:fdet-two-unknowns.
2. Use $D(\lambda) = \cos \sqrt\lambda$ to find $\sum_j \frac{1}{(j - \frac12)^4 \pi^4}$.
3. Let $k(x, y) = \sqrt{|x - y|}$ on $[0, 1]$. For which $n$ does @thm:fdet-trace-formula give the trace formula?
:::
