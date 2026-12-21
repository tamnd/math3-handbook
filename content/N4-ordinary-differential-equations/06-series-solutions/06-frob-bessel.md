---
title: Bessel's equation
---

The equation
$$ x^2 y'' + x y' + (x^2 - \nu^2) \, y = 0 , \qquad x > 0 , $$ {#eq:frob-bessel}
with a constant $\nu \ge 0$ is **Bessel's equation** of order $\nu$. For this equation it is usual to write $x$ for the variable. It appears whenever the Laplace operator is separated in polar or cylindrical coordinates: for the vibrating drum of @sec:frob-bessel-zeros, for heat in a cylinder and for waves in a pipe. Its only singular point in $\mathbb{R}$ is $0$, a regular singular point by @ex:frob-singular-kinds, with the indicial polynomial $F(r) = r^2 - \nu^2$ and the exponents $\pm \nu$.

## The Bessel functions of the first kind

Here $p = 1$ and $q = x^2 - \nu^2$, so $q_2 = 1$ is the only coefficient beyond $p_0$ and $q_0$. The recurrence @eq:frob-frobenius-recurrence for the exponent $r$ is
$$ F(r + k) \, a_k = -a_{k-2} , \qquad F(r + k) = (r + k)^2 - \nu^2 , $$
with $a_{-1} = 0$. For $r = \nu$ we get $F(\nu + 1) a_1 = 0$ with $F(\nu + 1) = 2\nu + 1 > 0$, so $a_1 = 0$ and all odd coefficients vanish. For the even ones $F(\nu + 2m) = 4m(m + \nu)$, so
$$ a_{2m} = -\frac{a_{2m-2}}{4 m (m + \nu)} = \frac{(-1)^m \, a_0}{4^m \, m! \, (\nu + 1)(\nu + 2) \cdots (\nu + m)} . $$
The product $(\nu + 1) \cdots (\nu + m)$ is $\Gamma(\nu + m + 1)/\Gamma(\nu + 1)$, by $\Gamma(s + 1) = s \Gamma(s)$. The choice $a_0 = 1/(2^\nu \Gamma(\nu + 1))$ makes the formula clean.

::: definition def:frob-bessel (Bessel function of the first kind)
For real $\nu$ the **Bessel function** of the first kind of order $\nu$ is
$$ J_\nu(x) = \sum_{m \ge 0} \frac{(-1)^m}{m! \, \Gamma(m + \nu + 1)} \Big( \frac{x}{2} \Big)^{2m + \nu} , \qquad x > 0 , $$ {#eq:frob-bessel-series}
where $1/\Gamma(m + \nu + 1)$ is read as $0$ when $m + \nu + 1$ is $0$ or a negative integer.
:::

::: lean def:frob-bessel
:::

The convention for $1/\Gamma$ agrees with the limit, since $|\Gamma(s)| \to \infty$ as $s$ tends to $0$ or to a negative integer. For $\nu = 0$ and $\nu = 1$,
$$ J_0(x) = 1 - \frac{x^2}{4} + \frac{x^4}{64} - \frac{x^6}{2304} + \cdots , \qquad J_1(x) = \frac{x}{2} - \frac{x^3}{16} + \frac{x^5}{384} - \cdots . $$

::: theorem thm:frob-bessel-series (The series of the Bessel functions)
For each real $\nu$ the series @eq:frob-bessel-series converges for all $x > 0$, and $J_\nu$ solves Bessel's equation @eq:frob-bessel of order $|\nu|$. If $\nu \ge 0$ is not an integer, then $J_\nu$ and $J_{-\nu}$ form a fundamental system on $(0, \infty)$. For an integer $n$, $J_{-n} = (-1)^n J_n$.
:::

::: proof
Write $J_\nu = \sum_m d_m x^{2m + \nu}$ with $d_m = (-1)^m / (2^{2m + \nu} m! \, \Gamma(m + \nu + 1))$. Where $d_m \ne 0$ and $d_{m+1} \ne 0$, $|d_{m+1}/d_m| = 1/(4(m + 1)(m + \nu + 1))$, which tends to $0$, so the series converges for all $x$ by the ratio test. Term by term,
$$ x^2 J_\nu'' + x J_\nu' - \nu^2 J_\nu = \sum_m \big( (2m + \nu)^2 - \nu^2 \big) d_m x^{2m + \nu} = \sum_m 4m(m + \nu) \, d_m x^{2m+\nu} , $$
and $x^2 J_\nu = \sum_m d_{m-1} x^{2m + \nu}$. So the equation holds if $4m(m + \nu) d_m = -d_{m-1}$ for $m \ge 1$. For $m + \nu \ne 0$ this follows from $\Gamma(m + \nu + 1) = (m + \nu) \Gamma(m + \nu)$. If $m + \nu = 0$, then $1/\Gamma(m + \nu) = 0$, so $d_{m-1} = 0$ and both sides are $0$. The order of the equation is $|\nu|$, since only $\nu^2$ appears in it.

Let $\nu > 0$ not be an integer. Then $\Gamma(1 - \nu)$ is finite and not $0$, and as $x \to 0$,
$$ J_\nu(x) \sim \frac{(x/2)^\nu}{\Gamma(\nu + 1)} \to 0 , \qquad J_{-\nu}(x) \sim \frac{(x/2)^{-\nu}}{\Gamma(1 - \nu)} \to \pm \infty . $$
A bounded function and an unbounded function are not multiples of each other, so the two solutions are independent. For $\nu = -n$ the terms with $m < n$ vanish, and with $m = n + l$,
$$ J_{-n}(x) = \sum_{l \ge 0} \frac{(-1)^{n + l}}{(n + l)! \, l!} \Big( \frac{x}{2} \Big)^{2l + n} = (-1)^n J_n(x) . $$
:::

For non-integer $\nu$ whose exponents $\pm\nu$ differ by an integer, that is for $\nu = \frac12, \frac32, \dots$, the theorem gives two independent solutions without a logarithm. This is the case $c = 0$ of @prop:frob-log-case: the odd coefficients vanish, and the step $k = 2\nu$, which is odd, has $0$ on both sides. For an integer $\nu = n$ the theorem gives only one solution, and the second needs a logarithm.

The case $\nu = \frac12$ is elementary. @exr:lvar-normal-form found the solutions $x^{-1/2} \sin x$ and $x^{-1/2} \cos x$, and the series gives the factors.

::: proposition prop:frob-bessel-half (Bessel functions of order one half)
For $x > 0$,
$$ J_{1/2}(x) = \sqrt{\frac{2}{\pi x}} \, \sin x , \qquad J_{-1/2}(x) = \sqrt{\frac{2}{\pi x}} \, \cos x . $$
:::

::: proof
We prove the first formula; the second is @exr:frob-bessel-half. From $\Gamma(\frac12) = \sqrt{\pi}$ and $\Gamma(s + 1) = s \Gamma(s)$,
$$ \Gamma\big( m + \tfrac32 \big) = \tfrac{2m + 1}{2} \cdot \tfrac{2m - 1}{2} \cdots \tfrac12 \sqrt{\pi} = \frac{(2m + 1)!}{2^{2m+1} \, m!} \sqrt{\pi} , $$
since $(2m + 1)(2m - 1) \cdots 1 = (2m + 1)!/(2^m m!)$. So $m! \, \Gamma(m + \frac32) = (2m + 1)! \sqrt{\pi} / 2^{2m+1}$, and the term $m$ of @eq:frob-bessel-series with $\nu = \frac12$ is
$$ \frac{(-1)^m \, 2^{2m+1}}{(2m + 1)! \sqrt{\pi}} \cdot \frac{x^{2m + 1/2}}{2^{2m + 1/2}} = \sqrt{\frac{2}{\pi x}} \cdot \frac{(-1)^m x^{2m+1}}{(2m + 1)!} . $$
The sum over $m$ is $\sqrt{2/(\pi x)} \sin x$.
:::

## Recurrences

The Bessel functions of neighbouring orders are tied by derivatives.

::: proposition prop:frob-bessel-recurrence (Recurrences of the Bessel functions)
For real $\nu$ and $x > 0$,
$$ \big( x^\nu J_\nu(x) \big)' = x^\nu J_{\nu - 1}(x) , \qquad \big( x^{-\nu} J_\nu(x) \big)' = -x^{-\nu} J_{\nu + 1}(x) . $$ {#eq:frob-bessel-derivative}
Consequently
$$ J_{\nu - 1} + J_{\nu + 1} = \frac{2\nu}{x} J_\nu , \qquad J_{\nu - 1} - J_{\nu + 1} = 2 J_\nu' , $$ {#eq:frob-bessel-three-term}
and in particular $J_0' = -J_1$.
:::

::: proof
By @eq:frob-bessel-series, $x^\nu J_\nu = \sum_m (-1)^m x^{2m + 2\nu} / (2^{2m + \nu} m! \, \Gamma(m + \nu + 1))$. Differentiating the term $m$ gives the factor $2(m + \nu)$, and $(m + \nu)/\Gamma(m + \nu + 1) = 1/\Gamma(m + \nu)$, also when $m + \nu = 0$. So
$$ \big( x^\nu J_\nu \big)' = \sum_m \frac{(-1)^m \, x^{2m + 2\nu - 1}}{2^{2m + \nu - 1} \, m! \, \Gamma(m + \nu)} = x^\nu \sum_m \frac{(-1)^m}{m! \, \Gamma(m + \nu)} \Big( \frac{x}{2} \Big)^{2m + \nu - 1} = x^\nu J_{\nu - 1} . $$
In the same way $x^{-\nu} J_\nu = \sum_m (-1)^m x^{2m} / (2^{2m + \nu} m! \, \Gamma(m + \nu + 1))$. The term $m = 0$ is constant, and for $m \ge 1$ the derivative of the term is
$$ \frac{(-1)^m \, x^{2m - 1}}{2^{2m + \nu - 1} (m - 1)! \, \Gamma(m + \nu + 1)} = -x^{-\nu} \frac{(-1)^{m-1}}{(m - 1)! \, \Gamma(m - 1 + \nu + 2)} \Big( \frac{x}{2} \Big)^{2(m-1) + \nu + 1} , $$
the term $m - 1$ of $-x^{-\nu} J_{\nu + 1}$. Expanding the derivatives in @eq:frob-bessel-derivative gives $J_\nu' + \frac{\nu}{x} J_\nu = J_{\nu - 1}$ and $J_\nu' - \frac{\nu}{x} J_\nu = -J_{\nu + 1}$. The sum and the difference of these two equations are @eq:frob-bessel-three-term. For $\nu = 0$ the second gives $J_0' = -J_1$.
:::

The first relation of @eq:frob-bessel-three-term computes $J_{n+1}$ from $J_n$ and $J_{n-1}$. With @prop:frob-bessel-half it gives all $J_{n + 1/2}$ in terms of $\sin$, $\cos$ and powers of $x$. @fig:frob-bessel-j draws $J_0$, $J_1$ and $J_2$. They oscillate like damped waves, and the zeros of $J_0$ and $J_1$ alternate.

::: figure fig:frob-bessel-j {fig=n4-frob-bessel-j width=0.9}
The Bessel functions $J_0$ (solid), $J_1$ (dashed) and $J_2$ (dotted) for $0 \le x \le 20$. $J_0(0) = 1$, while $J_n$ starts like $(x/2)^n / n!$ for $n \ge 1$. The amplitudes decay like $x^{-1/2}$, and the distance of consecutive zeros tends to $\pi$.
:::

## The generating function

The functions $J_n$ of integer order are the coefficients of one function of two variables.

::: example ex:frob-generating (The generating function)
For $x > 0$ and $z \ne 0$,
$$ \exp\Big( \frac{x}{2} \Big( z - \frac{1}{z} \Big) \Big) = \sum_{n = -\infty}^{\infty} J_n(x) \, z^n . $$ {#eq:frob-generating}
To see this, multiply the series $e^{xz/2} = \sum_{j \ge 0} (x/2)^j z^j / j!$ and $e^{-x/(2z)} = \sum_{m \ge 0} (-1)^m (x/2)^m z^{-m} / m!$. Both converge absolutely, so the product may be ordered by powers of $z$. For $n \ge 0$ the power $z^n$ comes from $j = n + m$, with the coefficient
$$ \sum_{m \ge 0} \frac{(-1)^m}{m! \, (n + m)!} \Big( \frac{x}{2} \Big)^{n + 2m} = J_n(x) . $$
For $n < 0$, replacing $z$ by $-1/z$ leaves the left side unchanged, so the coefficient of $z^{n}$ is $(-1)^n J_{-n} = J_n$. With $z = 1$ the left side is $1$. The odd terms cancel in pairs, since $J_{-n} = -J_n$ for odd $n$, and
$$ 1 = J_0(x) + 2 J_2(x) + 2 J_4(x) + 2 J_6(x) + \cdots . $$ {#eq:frob-bessel-sum}
:::

[@watson1922, Section 2.1] takes @eq:frob-generating as the definition of $J_n$, and derives the series and the equation from it.

## Computing $J_n$

The series @eq:frob-bessel-series is good for small $x$. For $x = 20$ its largest term is about $7.6 \cdot 10^6$, while $J_0(20) = 0.167$, so floating point loses about seven digits. The recurrence @eq:frob-bessel-three-term avoids this, but it must run in the right direction.

::: pitfall pit:frob-forward-recurrence (The recurrence upward)
The relation $J_{n+1} = \frac{2n}{x} J_n - J_{n-1}$ is a linear recurrence of second order in $n$, and the Bessel functions of the second kind below satisfy it too. For $n > x$ the functions $J_n(x)$ decrease fast as $n$ grows, while the solutions of the second kind grow. An error in $J_0$ and $J_1$ is a small multiple of a growing solution, and it swamps $J_n$. For $x = 1$, computed from the exact values of $J_0(1)$ and $J_1(1)$ in double precision, the upward recurrence gives $J_8(1)$ with only three correct digits, and $J_{10}(1) = -6.9 \cdot 10^{-9}$ in place of $2.6 \cdot 10^{-10}$, with the wrong sign.
:::

Downward the roles change: for decreasing $n$ the functions $J_n$ grow and the others decay. So one starts at a large $m$ with $J_{m+1} = 0$ and $J_m$ equal to a tiny number, runs the recurrence down to $n = 0$, and obtains numbers that are nearly proportional to $J_m(x), \dots, J_0(x)$. The unknown factor follows from @eq:frob-bessel-sum.

::: algorithm alg:frob-bessel (Bessel functions by the downward recurrence)
1. input: the order $n \ge 0$ and $x > 0$
2. if $x^2 < 4(n + 1)$: return the sum of @eq:frob-bessel-series, up to a term below the rounding error
3. choose an even $m$ well above $\max(n, x)$, and set $f_{m+1} = 0$ and $f_m = 10^{-300}$
4. for $k = m, m - 1, \dots, 1$: set $f_{k-1} = \frac{2k}{x} f_k - f_{k+1}$, and if the numbers become larger than $10^{250}$, divide all the stored numbers by $10^{250}$
5. return $f_n / (f_0 + 2 f_2 + 2 f_4 + \cdots + 2 f_m)$
:::

The function `BesselJ` of the package `series` takes $m = \max(n, x) + 20 + \sqrt{40 \max(n, x)}$, rounded up to an even number, and keeps only the two last values, the value $f_n$ and the running sum:

```go file=examples/N4/series/series.go region=bessel
m := int(math.Max(float64(n), x)) + 20 + int(math.Sqrt(40*math.Max(float64(n), x)))
m += m % 2
next, cur := 0.0, 1e-300
norm, jn := 0.0, 0.0
for k := m; k > 0; k-- {
    prev := 2*float64(k)/x*cur - next
    next, cur = cur, prev
    if k-1 == n {
        jn = cur
    }
    if (k-1)%2 == 0 && k-1 > 0 {
        norm += 2 * cur
    }
    if math.Abs(cur) > 1e250 {
        next, cur, norm, jn = next*1e-250, cur*1e-250, norm*1e-250, jn*1e-250
    }
}
norm += cur
return jn / norm
```

Its tests compare $J_n(x)$ for $n \le 5$ and $x \le 20$ with values from the series in exact arithmetic with $60$ digits. All agree to $10^{-14}$.

## The second solution for integer order

For $\nu = n$ an integer the exponents $\pm n$ differ by the integer $2n$, and for $n = 0$ they coincide. By @prop:frob-log-case the second solution contains $J_n(x) \ln x$. For $n = 0$ the form is $y_2 = J_0 \ln x + \sum_{k \ge 1} b_k x^k$, and @exr:frob-bessel-y0 finds $b_2 = \frac14$ and $b_4 = -\frac{3}{128}$. The usual choice adds a multiple of $J_0$ and a factor:
$$ Y_0(x) = \frac{2}{\pi} \Big[ \Big( \ln \frac{x}{2} + \gamma \Big) J_0(x) + \sum_{m \ge 1} \frac{(-1)^{m+1} H_m}{(m!)^2} \Big( \frac{x}{2} \Big)^{2m} \Big] , $$ {#eq:frob-y0}
where $H_m = 1 + \frac12 + \cdots + \frac1m$ and $\gamma = 0.5772\ldots$ is Euler's constant [@olver2026, 10.8.2]. The constants make $Y_0(x)$ close to $\sqrt{2/(\pi x)} \sin(x - \pi/4)$ for large $x$, a shifted copy of the large-$x$ form of $J_0$ in @sec:frob-bessel-zeros.

The derivative of a solution of order $0$ solves the equation of order $1$. Indeed, if $x y'' + y' + x y = 0$, then differentiation gives $x y''' + 2 y'' + x y' + y = 0$, and with $u = y'$ and $y = -u' - u/x$ from the equation itself,
$$ x u'' + u' + \Big( x - \frac{1}{x} \Big) u = 0 , $$
which is @eq:frob-bessel with $\nu = 1$ divided by $x$. For $y = J_0$ this gives $-J_1$ again. The function $Y_1 = -Y_0'$ is a second solution of order $1$. It behaves like $-2/(\pi x)$ near $0$, so it is independent of $J_1$. In general $Y_n$ is defined by a formula like @eq:frob-y0, and the $Y_n$ satisfy the same recurrences as the $J_n$ [@olver2026, 10.8]. These are the Bessel functions of the second kind. @fig:frob-bessel-y shows $Y_0$ and $Y_1$.

::: figure fig:frob-bessel-y {fig=n4-frob-bessel-y width=0.9}
The Bessel functions of the second kind $Y_0$ (solid) and $Y_1$ (dashed) for $0 < x \le 20$. Near $0$, $Y_0$ tends to $-\infty$ like $\frac{2}{\pi} \ln x$ and $Y_1$ like $-\frac{2}{\pi x}$. For larger $x$ they oscillate like $J_0$ and $J_1$, shifted by a quarter of a period.
:::

::: check chk:frob-bessel
1. Find the first three terms of $J_2$ from @eq:frob-bessel-series and check $J_0 + J_2 = \frac{2}{x} J_1$ up to the order $x^2$.
2. Use @eq:frob-bessel-derivative to show $\int x J_0(x) \, dx = x J_1(x) + C$.
3. Find all positive zeros of $J_{1/2}$ and of $J_{-1/2}$, and check that they alternate.
:::
