---
title: Computing the gamma function
---

Programs need $\Gamma$ at complex points, with 15 correct digits and in a short time. This section has three methods. Here $n$ is the *work*: the number of factors, terms or nodes.

## The bounds and the shift

**A. The quotient of Gauss.** By @eq:gz-gauss, $L_n(z) \to \Gamma(z)$ for every $z$ that is not a pole. For real $x > 0$, @exr:gmfn-gauss-error shows that $\Gamma(x) = L_n(x) \big( 1 + \frac{x(x + 1)}{2n} + O(n^{-2}) \big)$. So the error is only of the order $\frac1n$. To get one more digit we need ten times the work.

**B. A shift and a power series.** The function $\operatorname{Log} \Gamma$ has the power series @eq:gmfn-taylor-integer at the integer $c$, with the radius $c$. If $c$ is large in comparison with $w$, the series converges fast. We can move every $z$ to the right by $m$ steps with @eq:gmfn-log-gamma-shift. For $z \in \mathbb{C} \setminus (-\infty, 0]$, an integer $m \ge 0$ with $m + \operatorname{Re} z > 0$, $c = m + \lceil \operatorname{Re} z \rceil$ and $w = z + m - c$,
$$ \operatorname{Log} \Gamma(z) = \operatorname{Log} \Gamma(c + w) - \sum_{j=0}^{m-1} \operatorname{Log}(z + j) . $$ {#eq:gmfn-shift-method}
Here $-1 < \operatorname{Re} w \le 0$ and $\operatorname{Im} w = \operatorname{Im} z$. The series needs $|w| < c$. Its term number $k$ contains the number $T_k(c) = \sum_{j \ge c} j^{-k}$. For $k \ge 2$ and $c \ge 2$, a comparison with the integral of $x^{-k}$ over $(c - 1, \infty)$ gives
$$ T_k(c) \le \frac{(c - 1)^{1-k}}{k - 1} , \qquad \Big| \sum_{k > K} \frac{(-1)^k w^k}{k} T_k(c) \Big| \le \frac{c - 1}{K^2} \cdot \frac{q^{K+1}}{1 - q} \quad \text{for } q = \frac{|w|}{c - 1} < 1 . $$ {#eq:gmfn-shift-error}
With $m$ and $K$ of the size $\frac n2$, the number $q$ is of the order $\frac{|w|}{n}$, so the error decreases faster than every geometric sequence. The numbers $T_k(c)$ do not depend on $w$. A program computes them once.

::: algorithm alg:gmfn-shift (Log Γ by a shift and a power series)
**Input:** $z \in \mathbb{C} \setminus (-\infty, 0]$ and integers $m \ge 0$, $K \ge 2$ with $m + \operatorname{Re} z > 0$, $c \ge 2$ and $|w| < c - 1$ for the numbers $c$ and $w$ of step 1.

**Output:** an approximation of $\operatorname{Log} \Gamma(z)$ with the error in @eq:gmfn-shift-error.

1. Let $c = m + \lceil \operatorname{Re} z \rceil$ and $w = z + m - c$.
2. Let $s = \ln (c - 1)! + (H_{c-1} - \gamma) w$.
3. For $k = 2, \dots, K$ add $\frac{(-1)^k w^k}{k} T_k(c)$ to $s$.
4. For $j = 0, \dots, m - 1$ subtract $\operatorname{Log}(z + j)$ from $s$.
5. Return $s$.
:::

```go file=examples/N23/gammafn/gammafn.go region=shift
c := m + int(math.Ceil(real(z)))
w := z + complex(float64(m-c), 0)
sum, harmonic := complex(0, 0), 0.0
for j := 1; j < c; j++ {
    sum += complex(math.Log(float64(j)), 0)
    harmonic += 1 / float64(j)
}
sum += complex(harmonic-Euler, 0) * w
power := w
for k := 2; k <= K; k++ {
    power *= -w
    sum -= power * complex(tail(k, c)/float64(k), 0)
}
for j := 0; j < m; j++ {
    sum -= cmplx.Log(z + complex(float64(j), 0))
}
return sum
```

The same program gives $\psi(z)$ if we differentiate the series term by term. This is the function `Digamma` of the package.

## The contour

**C. The trapezoidal rule on a parabola.** The integral @eq:gmfn-parabola has an integrand that is holomorphic and that decays like $e^{-\mu u^2}$. We replace it by a sum with the step $h$ over the $n$ nodes $u_k = (k + \frac12) h$, $-\frac n2 \le k < \frac n2$, for an even $n$:
$$ \frac{1}{\Gamma(z)} \approx \frac{h \, \mu^{1-z}}{\pi} \sum_{k=-n/2}^{n/2-1} e^{\mu (1 + iu_k)^2} (1 + iu_k)^{1 - 2z} . $$ {#eq:gmfn-contour-rule}

```go file=examples/N23/gammafn/gammafn.go region=contour
sum := complex(0, 0)
for k := -n / 2; k < n/2; k++ {
    s := complex(1, (float64(k)+0.5)*h)
    sum += cmplx.Exp(complex(mu, 0)*s*s) * cmplx.Pow(s, 1-2*z)
}
return cmplx.Pow(complex(mu, 0), 1-z) * sum * complex(h/math.Pi, 0)
```

The sum has two parameters. For a fixed $\mu$ and a small $h$ the rule is accurate, but the nodes must reach the points where $e^{\mu(1 - u^2)}$ is small. For $z$ near the real axis, $\mu = \frac{\pi n}{24}$ and $h = \frac6n$ is a good choice. Then the last node is close to $u = 3$, where the exponential factor has the modulus $e^{-8\mu} = e^{-\pi n/3}$. For $n = 24$ this means $\mu = \pi$ and $h = \frac14$, and the rule gives $1/\Gamma(\frac12)$ with an error of $7.1 \cdot 10^{-12}$. For complex $z$ other values are better. For $z = 2 + 3i$ and 24 nodes these two values give an absolute error of $2.2 \cdot 10^{-7}$, but $\mu = 5.45$ and $h = 0.185$ give $8.0 \cdot 10^{-12}$. Why a rule with equal weights is so accurate here is the subject of @sec:eums-trapezoid. Schmelzer and Trefethen compare several contours of this kind [@schmelzertrefethen2007].

The table shows the relative error, computed in double precision, of $\Gamma(2 + 3i) = -0.0823952727 + 0.0917742874 \, i$ for the three methods. For method B, $m = K = \frac n2$. Below about $10^{-14}$ the numbers are mainly rounding errors, and they change from program to program. @fig:gmfn-errors shows the same comparison for the even $n$ from 4 to 40.

| $n$ | A: quotient of Gauss | B: shift and series | C: contour |
| --- | --- | --- | --- |
| 8 | $8.7 \cdot 10^{-1}$ | $1.2 \cdot 10^{-2}$ | $1.4 \cdot 10^{-1}$ |
| 16 | $4.6 \cdot 10^{-1}$ | $3.9 \cdot 10^{-6}$ | $7.2 \cdot 10^{-5}$ |
| 24 | $3.1 \cdot 10^{-1}$ | $2.6 \cdot 10^{-10}$ | $2.7 \cdot 10^{-8}$ |
| 32 | $2.4 \cdot 10^{-1}$ | $4.9 \cdot 10^{-15}$ | $8.6 \cdot 10^{-12}$ |
| 1000 | $7.6 \cdot 10^{-3}$ | | |

::: figure fig:gmfn-errors {fig=n23-gmfn-errors width=0.72}
$\log_{10}$ of the relative error of $\Gamma(2 + 3i)$ against the work $n$, for the quotient of Gauss (A), the shift with the power series (B) and the contour rule (C). The dashed line is the rounding error $10^{-16}$ of a computer with double precision.
:::

Each method has its place. Method A needs no constants and has proved bounds on both sides for $0 < x \le 1$. Method B gives the logarithm, so it also works where $\Gamma(z)$ is too large or too small for a computer number. Method C needs no table of constants, and it changes little for other functions. The next example shows such a change.

::: example ex:gmfn-erfc-contour (The complementary error function on the same contour)
For $x \ge 0$,
$$ e^{x^2} \operatorname{erfc}(x) = \frac{1}{2\pi i} \int_H \frac{e^t}{\sqrt t \, (\sqrt t + x)} \, dt , $$ {#eq:gmfn-erfc-contour}
where $H$ is a Hankel contour $H_{r,\delta}$ with $0 < \delta < \frac\pi2$ and $\sqrt t$ is the principal root. Since $\operatorname{Re} \sqrt t > 0$, the denominator is not 0.

*Proof.* Let $G(x)$ be the right side. It is differentiable for $x > 0$ and continuous for $x \ge 0$, because $|\sqrt t + x| \ge \operatorname{Re} \sqrt t$ gives an integrable bound (@thm:mct-parameter-continuity and @thm:mct-parameter-derivative). First, $G(0) = \frac{1}{2\pi i} \int_H \frac{e^t}{t} \, dt = \frac{1}{\Gamma(1)} = 1$. Second, the derivative of $\frac{1}{\sqrt t + x}$ with respect to $t$ is $-\frac{1}{2 \sqrt t (\sqrt t + x)^2}$. So an integration by parts gives
$$ G'(x) = -\frac{1}{2\pi i} \int_H \frac{e^t \, dt}{\sqrt t \, (\sqrt t + x)^2} = -\frac{2}{2\pi i} \int_H \frac{e^t}{\sqrt t + x} \, dt . $$
With $\frac{1}{\sqrt t + x} = \frac{1}{\sqrt t} - \frac{x}{\sqrt t (\sqrt t + x)}$ and $\frac{1}{\Gamma(1/2)} = \frac{1}{\sqrt\pi}$ this is $G' = 2xG - \frac{2}{\sqrt\pi}$. The function $e^{x^2} \operatorname{erfc}(x)$ satisfies the same equation and has the value 1 at 0. So the two are equal.

The integrand in @eq:gmfn-erfc-contour is holomorphic on the slit plane. Since $\operatorname{Re} \sqrt t > 0$ and $x \ge 0$, we have $|\sqrt t + x| \ge |\sqrt t|$, so the modulus of the integrand is at most $|e^t| / |t|$. Hence the integrals over the arcs in the proof of @thm:gmfn-hankel tend to 0 as before, and we may replace $H$ by a parabola as in @ex:gmfn-parabola. On the parabola $t = \mu (1 + iu)^2$ we have $\sqrt t = \sqrt\mu \, (1 + iu)$, and the integral becomes $\frac{\sqrt\mu}{\pi} \int \frac{e^{\mu(1 + iu)^2}}{\sqrt\mu (1 + iu) + x} \, du$. The trapezoidal rule with 32 nodes gives $\operatorname{erfc}(3) = 2.20904969986 \cdot 10^{-5}$ and $\operatorname{erfc}(6) = 2.15197367125 \cdot 10^{-17}$. No digits cancel, although $1 - \operatorname{erf}(6)$ is $0$ on a computer.
:::

::: pitfall pit:gmfn-log-branch (Log Γ is not the logarithm of Γ)
A program for $\ln \Gamma$ on the complex plane must return $\operatorname{Log} \Gamma(z)$ and not $\operatorname{Log}(\Gamma(z))$. For $z = 1 + 5i$ the two numbers differ by $2\pi i$ (@eq:gmfn-two-logs). The real parts agree, and $\exp$ gives the same number for both. So a test that only looks at $\Gamma(z)$ finds no fault. But a sum like $\operatorname{Log} \Gamma(z) + \operatorname{Log} \Gamma(w) - \operatorname{Log} \Gamma(z + w)$ is then wrong by a multiple of $2\pi i$, and a power of $\Gamma(z)$ jumps along a curve on which $\Gamma(z)$ is negative. Test a program with @eq:gmfn-log-gamma-shift at a point with a large imaginary part.
:::

The tests of the package check the contour rule at $z = \frac12$ and at $z = 2 + 3i$. The first point is not enough, because the integrand has the power $(1 + iu)^0$ there.

::: check chk:gmfn-computing
1. How many factors does method A need for a relative error of $10^{-6}$ at $z = \frac12$?
2. In method B with $z = 2 + 3i$, which $m$ gives $|w|/c = \frac{3}{10}$?
3. In @eq:gmfn-contour-rule, show that the nodes with $k$ and $-k - 1$ give conjugate terms if $z$ is real. How does this help?
:::
