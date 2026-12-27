---
title: The first minor and the solution
---

Cramer's rule gives the solution of a linear system as a quotient of two determinants. Fredholm found the numerator for his equation in the same way as the denominator, as a series of integrals of determinants with one row and one column more.

::: definition def:fdet-minor (Fredholm's first minor)
Let $k$ be continuous on $[a, b]^2$. The **first minor** of $k$ is
$$ D(x, y; \lambda) = \sum_{n=0}^\infty \frac{(-\lambda)^n}{n!} \, c_n(x, y) , \qquad c_n(x, y) = \int_a^b \!\! \cdots \! \int_a^b k\binom{x, s_1, \dots, s_n}{y, s_1, \dots, s_n} \, ds_1 \cdots ds_n , $$
with $c_0(x, y) = k(x, y)$.
:::

By @thm:fdet-hadamard-inequality $|c_n(x, y)| \le (b - a)^n M^{n+1} (n + 1)^{(n+1)/2}$. So the series converges uniformly for $x, y \in [a, b]$ and $\lambda$ in a bounded set, as in @thm:fdet-limit. The first minor is continuous in $(x, y, \lambda)$ and entire in $\lambda$. For $\lambda = 0$ it is the kernel $k(x, y)$ itself.

::: theorem thm:fdet-resolvent (The solution as a quotient) {lean="none: the library has no Fredholm determinants and no resolvent kernels"}
Let $k$ be continuous on $[a, b]^2$.

1. For all $x, y$ and $\lambda$
$$ \begin{aligned} D(x, y; \lambda) &= k(x, y) \, D(\lambda) + \lambda \int_a^b k(x, z) \, D(z, y; \lambda) \, dz \\ &= k(x, y) \, D(\lambda) + \lambda \int_a^b D(x, z; \lambda) \, k(z, y) \, dz . \end{aligned} $$ {#eq:fdet-minor}
2. If $D(\lambda) \ne 0$, then $u - \lambda K u = g$ has for each $g \in C[a, b]$ exactly one solution $u \in C[a, b]$, and
$$ u(x) = g(x) + \lambda \int_a^b \frac{D(x, y; \lambda)}{D(\lambda)} \, g(y) \, dy . $$ {#eq:fdet-solution}
:::

::: proof
*Part 1.* Expand the determinant of size $n + 1$ in $c_n(x, y)$ along its first row $k(x, y), k(x, s_1), \dots, k(x, s_n)$. The first entry gives $k(x, y) \, k\binom{s_1, \dots, s_n}{s_1, \dots, s_n}$. The entry $k(x, s_j)$ has the sign $(-1)^j$. Its minor has the rows $s_1, \dots, s_n$ and the columns $y, s_1, \dots, s_n$ without $s_j$. Move the row $s_j$ to the top, which gives the sign $(-1)^{j-1}$. So the term is
$$ - k(x, s_j) \; k\binom{s_j, s_1, \dots, \widehat{s_j}, \dots, s_n}{y, \; s_1, \dots, \widehat{s_j}, \dots, s_n} , $$
where the hat marks a point that is left out. Integrate over $s_1, \dots, s_n$. The $n$ terms give the same number, so
$$ c_n(x, y) = k(x, y) \, c_n - n \int_a^b k(x, z) \, c_{n-1}(z, y) \, dz . $$
Multiply by $\frac{(-\lambda)^n}{n!}$ and add over $n$. The factor of the last term is $-n \frac{(-\lambda)^n}{n!} = \lambda \frac{(-\lambda)^{n-1}}{(n-1)!}$, and this is the first equation. The expansion along the first column gives the second one.

*Part 2.* Let $R$ be the operator with the continuous kernel $\frac{D(x, y; \lambda)}{D(\lambda)}$. Divide @eq:fdet-minor by $D(\lambda)$. The two lines say that $R = K + \lambda K R = K + \lambda R K$. So
$$ (I - \lambda K)(I + \lambda R) = I + \lambda (R - K - \lambda K R) = I , \qquad (I + \lambda R)(I - \lambda K) = I . $$
Hence $I - \lambda K$ is a bijection of $C[a, b]$ with the inverse $I + \lambda R$, and this is @eq:fdet-solution.
:::

The kernel $\frac{D(x, y; \lambda)}{D(\lambda)}$ of $R$ is the *resolvent kernel*. For small $|\lambda|$ it is the series $\sum_{n \ge 1} \lambda^{n-1} k_n(x, y)$, where $k_n$ is the kernel of $K^n$ (see the proof of @prop:fdet-log). This is the series of @def:volt-resolvent for a Volterra kernel. The series can diverge for a large $|\lambda|$, but the quotient is defined for each $\lambda$ with $D(\lambda) \ne 0$. It is a meromorphic function of $\lambda$.

::: example ex:fdet-resolvent (The string)
Let $k(x, y) = \min(x, y) - xy$ and $\lambda \ne n^2\pi^2$. With $\omega = \sqrt\lambda$, the resolvent kernel is
$$ R(x, y; \lambda) = \frac{\sin(\omega x) \, \sin(\omega (1 - y))}{\omega \sin \omega} \quad (x \le y) , \qquad R(x, y; \lambda) = R(y, x; \lambda) . $$
To check this, fix $y$ and put $r(x) = R(x, y; \lambda)$. Then $-r'' = \omega^2 r$ on both sides of $y$, $r(0) = r(1) = 0$, and $r'$ falls by $\frac{\cos(\omega y) \sin(\omega(1 - y)) + \sin(\omega y) \cos(\omega(1 - y))}{\sin\omega} = 1$ at $y$. The function $k(x, y) + \lambda \int k(x, z) \, r(z) \, dz$ of $x$ has the same three properties, with $-(\;)'' = \lambda r$. So the difference of the two functions is linear and 0 at both ends, and it is 0.

With $D(\lambda) = \frac{\sin\omega}{\omega}$ the first minor is $\frac{1}{\lambda} \sin(\omega x) \sin(\omega(1 - y))$ for $x \le y$. It is an entire function of $\lambda$, as it must be. At $\lambda = n^2\pi^2$ it is a multiple of $\sin(n\pi x) \sin(n\pi y)$. @fig:fdet-resolvent shows $R$ for three values of $\lambda$.
:::

::: figure fig:fdet-resolvent {fig=n24-fdet-resolvent width=0.82}
The resolvent kernel $R(x, y; \lambda)$ for the kernel $\min(x, y) - xy$ and $y = 0.3$, as a function of $x$. Solid: $\lambda = 5$, below the first zero $\pi^2$ of $D$. Dashed: $\lambda = 20$, between $\pi^2$ and $4\pi^2$. Dotted: $\lambda = 0$, the kernel itself. Each curve has its slope fall by 1 at $x = 0.3$.
:::

Now we can prove that the zeros of $D$ are the right numbers. In the proof the first minor gives a solution of the homogeneous equation.

::: theorem thm:fdet-zeros (The zeros of the determinant) {lean="none: the library has no Fredholm determinants"}
Let $k$ be continuous on $[a, b]^2$.

1. $D'(\lambda) = - \displaystyle\int_a^b D(x, x; \lambda) \, dx$ for each $\lambda \in \mathbb{C}$.
2. $D(\lambda_0) = 0$ if and only if $\lambda_0$ is a characteristic value of $k$.
:::

::: proof
*Part 1.* By definition $\int_a^b c_{n-1}(x, x) \, dx = c_n$. So $D'(\lambda) = - \sum_{n \ge 1} \frac{(-\lambda)^{n-1}}{(n-1)!} c_n = - \int_a^b D(x, x; \lambda) \, dx$. We may integrate the series term by term, since it converges uniformly.

*Part 2.* If $D(\lambda_0) \ne 0$, then $u = \lambda_0 K u$ has only the solution $0$ by @thm:fdet-resolvent. Now let $D(\lambda_0) = 0$. Since $D(0) = 1$, the function $D$ is not identically 0, and $\lambda_0$ is a zero of some finite order $m \ge 1$. Expand the first minor in powers of $\lambda - \lambda_0$:
$$ D(x, y; \lambda) = \sum_{j \ge 0} h_j(x, y) \, (\lambda - \lambda_0)^j . $$
The coefficients $h_j$ are continuous, since Cauchy's formula writes them as integrals of $D(x, y; \lambda)$ over a circle. Not all of them are 0, since otherwise $D' = 0$ by part 1. Let $p$ be the least $j$ with $h_j \ne 0$. By part 1, the function $D'$ has a zero of order at least $p$ at $\lambda_0$. Its order is $m - 1$, so $p \le m - 1$.

Divide the first line of @eq:fdet-minor by $(\lambda - \lambda_0)^p$ and let $\lambda \to \lambda_0$. The term $k(x, y) D(\lambda)$ goes to 0, since $p < m$. What remains is
$$ h_p(x, y) = \lambda_0 \int_a^b k(x, z) \, h_p(z, y) \, dz . $$
Choose $y$ such that $u(x) = h_p(x, y)$ is not the zero function. Then $u = \lambda_0 K u$, and $\lambda_0$ is a characteristic value.
:::

This proves part 3 of @thm:fdet-alternative again for continuous kernels, with no theorem on compact operators.

::: check chk:fdet-minor
1. Compute $D(x, y; \lambda)$ for $k(x, y) = xy$ on $[0, 1]$ from the definition. Write the solution of $u - \lambda K u = g$ with it.
2. For the kernel of @ex:fdet-resolvent find $\int_0^1 D(x, x; \lambda) \, dx$ from the formula for the first minor, and compare with $-D'(\lambda)$.
3. The transposed kernel $k^{\mathsf T}$ has the determinant $D$ and the first minor $D(y, x; \lambda)$. Why?
:::
