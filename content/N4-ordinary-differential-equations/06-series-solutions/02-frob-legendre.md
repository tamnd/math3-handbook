---
title: Legendre's equation
---

The equation
$$ (1 - t^2) y'' - 2t y' + \lambda y = 0 $$ {#eq:frob-legendre}
with a real parameter $\lambda$ is **Legendre's equation**. It comes from the Laplace equation in spherical coordinates, where $t = \cos \theta$ is the cosine of the angle to the axis, and N9 derives it there. Its points $\pm 1$ are singular, the poles of the sphere. At $0$ it has the ordinary point of @def:frob-ordinary-point, and this section solves it there by a series.

## The recurrence

With $y = \sum_k a_k t^k$ the four terms of @eq:frob-legendre contribute at $t^k$ the coefficients $(k + 2)(k + 1) a_{k+2}$, $-k(k - 1) a_k$, $-2k a_k$ and $\lambda a_k$. So
$$ a_{k+2} = \frac{k(k + 1) - \lambda}{(k + 2)(k + 1)} \, a_k . $$ {#eq:frob-legendre-recurrence}
The recurrence connects $a_k$ only with $a_{k+2}$. The choice $a_0 = 1$, $a_1 = 0$ gives an even solution and $a_0 = 0$, $a_1 = 1$ an odd solution. The coefficients $p = -2t/(1 - t^2)$ and $q = \lambda/(1 - t^2)$ have series with radius $1$, so by @thm:frob-analytic both series converge for $|t| < 1$.

Write $\lambda = n(n + 1)$. Each real $\lambda \ge -\frac14$ has this form with a real $n \ge -\frac12$, and then the numerator of @eq:frob-legendre-recurrence factors as
$$ k(k + 1) - n(n + 1) = (k - n)(k + n + 1) . $$
If $n$ is a nonnegative integer, then $a_{n+2} = 0$, and all later coefficients of the same parity vanish. One of the two series is a polynomial of degree $n$. If $\lambda$ has no such form, no coefficient vanishes, the ratio $a_{k+2}/a_k$ tends to $1$, and both series have the radius $1$ exactly.

::: example ex:frob-legendre-zero (The case $n = 0$)
For $\lambda = 0$ the even series is the constant $1$. The odd series has $a_{k+2} = \frac{k}{k + 2} a_k$, so $a_{2m+1} = \frac{1}{2m + 1}$ and
$$ y(t) = t + \frac{t^3}{3} + \frac{t^5}{5} + \cdots = \frac12 \ln \frac{1 + t}{1 - t} . $$
This second solution tends to infinity at both ends of $(-1, 1)$. It is $Q_0$, the companion of the function $Q_1$ of @ex:lvar-legendre-q.
:::

The example shows the general rule. If the series does not terminate, its coefficients behave for large $k$ like a constant times $1/k$, and the solution has a logarithmic singularity at $1$ or at $-1$. We do not prove this here. In the applications $t = \cos \theta$ runs over all of $[-1, 1]$, and only the polynomial solutions stay bounded there. Chapter 8 returns to this as an eigenvalue problem: the values $\lambda = n(n + 1)$ are the eigenvalues.

## The Legendre polynomials

The polynomial solution has no zero at $t = 1$. To see this, differentiate @eq:frob-legendre $m$ times with the rule of Leibniz. This gives
$$ (1 - t^2) y^{(m+2)} - 2(m + 1) t \, y^{(m+1)} + (n - m)(n + m + 1) \, y^{(m)} = 0 , $$
and at $t = 1$ the first term vanishes. So $y^{(m+1)}(1)$ is a multiple of $y^{(m)}(1)$ for each $m$. If $y(1) = 0$, then all derivatives vanish at $1$, and a polynomial with this property is $0$. We may therefore fix the factor by the value at $1$.

::: definition def:frob-legendre-poly (Legendre polynomials)
For $n = 0, 1, 2, \dots$ the **Legendre polynomials** $P_n$ are the polynomial solutions of @eq:frob-legendre with $\lambda = n(n + 1)$ and $P_n(1) = 1$.
:::

::: lean def:frob-legendre-poly
:::

The first six are
$$ \begin{aligned} P_0 &= 1 , & P_1 &= t , & P_2 &= \tfrac12 (3t^2 - 1) , \\ P_3 &= \tfrac12 (5t^3 - 3t) , & P_4 &= \tfrac18 (35 t^4 - 30 t^2 + 3) , & P_5 &= \tfrac18 (63 t^5 - 70 t^3 + 15 t) . \end{aligned} $$
$P_n$ has the parity of $n$ and degree $n$. @fig:frob-legendre draws them. Each $P_n$ has $n$ zeros in $(-1, 1)$, and $|P_n| \le 1$ there.

::: figure fig:frob-legendre {fig=n4-frob-legendre width=0.9}
The Legendre polynomials $P_0$ to $P_5$ on $[-1, 1]$. All of them have the value $1$ at $t = 1$ and the value $(-1)^n$ at $t = -1$. $P_n$ has $n$ simple zeros in $(-1, 1)$, and the zeros of $P_n$ and $P_{n+1}$ alternate.
:::

The coefficients are rational numbers, and a program can compute them exactly. The function `Legendre` of the package `series` runs @eq:frob-legendre-recurrence in rational arithmetic, from $a_0 = 1$ or $a_1 = 1$, and then divides by the sum of the coefficients, which is the value at $1$:

```go file=examples/N4/series/series.go region=legendre
a[n%2].SetInt64(1)
for k := n % 2; k+2 <= n; k += 2 {
    r := big.NewRat(int64((k-n)*(k+n+1)), int64((k+2)*(k+1)))
    a[k+2].Mul(a[k], r)
}
sum := new(big.Rat)
for _, c := range a {
    sum.Add(sum, c)
}
for _, c := range a {
    c.Quo(c, sum)
}
```

Its test checks $P_5$ above and $P_4(0) = \frac38$.

## Rodrigues' formula

There is a closed form for $P_n$ as a derivative.

::: proposition prop:frob-rodrigues (Rodrigues' formula)
For $n \ge 0$,
$$ P_n(t) = \frac{1}{2^n \, n!} \, \frac{d^n}{dt^n} (t^2 - 1)^n . $$ {#eq:frob-rodrigues}
:::

::: proof
Let $u = (t^2 - 1)^n$. Then $u' = 2n t (t^2 - 1)^{n-1}$, so
$$ (t^2 - 1) \, u' = 2n t \, u . $$
Differentiate both sides $n + 1$ times with the rule of Leibniz. Only the first three terms on the left and the first two on the right survive, since $(t^2 - 1)''' = 0$ and $t'' = 0$:
$$ (t^2 - 1) u^{(n+2)} + 2(n + 1) t \, u^{(n+1)} + n(n + 1) u^{(n)} = 2n t \, u^{(n+1)} + 2n(n + 1) u^{(n)} . $$
For $v = u^{(n)}$ this is $(t^2 - 1) v'' + 2t v' - n(n + 1) v = 0$, which is @eq:frob-legendre with $\lambda = n(n + 1)$ times $-1$. So $v$ is a polynomial solution of degree $n$. The space of polynomial solutions has dimension $1$, since one of the two series of @eq:frob-legendre-recurrence does not terminate, so $v$ is a multiple of $P_n$. To find the factor, write $u = (t - 1)^n (t + 1)^n$. In the $n$-th derivative by Leibniz's rule, every term but one keeps a factor $t - 1$. The remaining term is $n! \, (t + 1)^n$, so $v(1) = 2^n n!$.
:::

## Orthogonality

The term $(1 - t^2) y'' - 2t y'$ is the derivative $\big( (1 - t^2) y' \big)'$, so Legendre's equation can be written
$$ \big( (1 - t^2) P_n' \big)' + n(n + 1) P_n = 0 . $$ {#eq:frob-legendre-selfadjoint}
This form gives an integral relation between different $P_n$.

::: theorem thm:frob-legendre-orthogonal (Orthogonality of the Legendre polynomials)
For $m \ne n$,
$$ \int_{-1}^{1} P_m(t) P_n(t) \, dt = 0 . $$
:::

::: proof
Multiply @eq:frob-legendre-selfadjoint by $P_m$, the same equation for $P_m$ by $P_n$, and subtract:
$$ \big( (1 - t^2) P_n' \big)' P_m - \big( (1 - t^2) P_m' \big)' P_n = \big( m(m + 1) - n(n + 1) \big) P_m P_n . $$
The left side is the derivative of $(1 - t^2)(P_n' P_m - P_m' P_n)$, by the product rule. Integrate over $[-1, 1]$. The factor $1 - t^2$ vanishes at both ends, so the left side gives $0$. Since $m(m + 1) \ne n(n + 1)$ for $m \ne n \ge 0$, the integral of $P_m P_n$ is $0$.
:::

::: lean thm:frob-legendre-orthogonal
:::

With Rodrigues' formula and integration by parts one finds the norms,
$$ \int_{-1}^{1} P_n(t)^2 \, dt = \frac{2}{2n + 1} , $$ {#eq:frob-legendre-norm}
in @exr:frob-legendre-norm. In the language of A2 the $P_n$ are an orthogonal basis of the polynomials for the inner product $\langle f, g \rangle = \int_{-1}^1 f g \, dt$. The $P_n$ arise from $1, t, t^2, \dots$ by the Gram-Schmidt process, up to factors, since $P_n$ has degree $n$ and is orthogonal to all polynomials of lower degree. A polynomial $f$ of degree $N$ is $\sum_{n \le N} c_n P_n$ with $c_n = \frac{2n + 1}{2} \int_{-1}^1 f P_n \, dt$.

::: check chk:frob-legendre
1. Use @eq:frob-legendre-recurrence to find $P_3$ from $a_1 = 1$, and normalize it.
2. Check $\int_{-1}^1 P_1 P_3 \, dt = 0$ directly.
3. Write $t^2$ as a combination of $P_0$ and $P_2$.
:::
