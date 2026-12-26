---
title: Power series and the radius of convergence
---

Three series show the range of behaviour. The geometric series $\sum x^n$ converges exactly for $|x| < 1$. The series $\sum x^n/n!$ converges for every $x$, by the ratio test: the ratio of two terms is $|x|/(n + 1) \to 0$. The series $\sum n!\, x^n$ converges only at $x = 0$: for $x \ne 0$ the ratio is $(n + 1)|x| \to \infty$. Each set of convergence is an interval symmetric about 0, apart from its ends, and this section proves that this is always so.

::: definition def:power-series (Power series)
Let $c_0, c_1, c_2, \dots$ be real numbers and let $a \in \mathbb{R}$. The **power series** with the coefficients $c_n$ and the centre $a$ is the series
$$ \sum_{n=0}^\infty c_n (x - a)^n = c_0 + c_1 (x - a) + c_2 (x - a)^2 + \cdots , $$
for $x \in \mathbb{R}$, with $(x - a)^0 = 1$ also at $x = a$. Its sum $f(x)$ is defined at each $x$ where the series converges.
:::

::: lean def:power-series
:::

A power series converges at its centre, with the sum $c_0$. The substitution $y = x - a$ moves the centre to 0, so we state the theorems for $a = 0$. A polynomial is a power series with finitely many coefficients $\ne 0$.

::: example ex:ps-series-examples (Power series)
1. The geometric series $\sum_{n=0}^\infty x^n$ has $c_n = 1$, and its sum is $1/(1 - x)$ for $|x| < 1$.
2. The series $\sum_{n=0}^\infty (-1)^n x^{2n}$ of @fig:ps-opening has $c_{2n} = (-1)^n$ and $c_{2n+1} = 0$.
3. The series $\sum_{n=0}^\infty (x - 2)^n / 3^n$ has the centre 2. It is the geometric series in $(x - 2)/3$, so it converges exactly for $|x - 2| < 3$, that is on $(-1, 5)$.
:::

The series of functions $\sum_{n=1}^\infty 1/(1 + x^2)^n$ is not a power series. It is geometric in $1/(1 + x^2)$, so it converges exactly for $x \ne 0$, and this set is not an interval. The next lemma shows that this cannot happen for a power series.

::: lemma lem:ps-domination (Convergence at one point)
If $\sum c_n x_0^n$ converges, then $\sum c_n x^n$ converges absolutely for every $x$ with $|x| < |x_0|$.
:::

::: proof
The terms $c_n x_0^n$ tend to 0 by @prop:ser-terms-to-zero, so they are bounded: $|c_n x_0^n| \le B$ for all $n$. Let $|x| < |x_0|$ and put $q = |x|/|x_0| < 1$. Then
$$ |c_n x^n| = |c_n x_0^n| \, q^n \le B q^n . $$
The geometric series $\sum B q^n$ converges, and $\sum |c_n x^n|$ converges by @thm:comparison-test.
:::

::: lean lem:ps-domination
:::

So convergence at one point gives convergence at all points nearer to 0, and the boundary is one number.

::: definition def:radius-of-convergence (Radius of convergence)
The **radius of convergence** of $\sum c_n x^n$ is
$$ R = \sup \Bigl\{ |x| : \sum c_n x^n \text{ converges} \Bigr\} , $$
with $R = \infty$ when this set is not bounded above. The set is never empty, since it contains 0, so $0 \le R \le \infty$.
:::

::: lean def:radius-of-convergence
:::

::: proposition prop:ps-radius (Inside and outside the radius)
Let $R$ be the radius of convergence of $\sum c_n x^n$. The series converges absolutely for $|x| < R$, and it diverges for $|x| > R$.
:::

::: proof
Let $|x| < R$. By @prop:reals-sup-approx, or because the set is not bounded when $R = \infty$, there is a point $x_0$ of convergence with $|x_0| > |x|$. By @lem:ps-domination the series converges absolutely at $x$. Let $|x| > R$. If the series converged at $x$, then $|x|$ would lie in the set of the definition, and $|x| \le R$. So it diverges.
:::

::: lean prop:ps-radius
:::

The proposition says nothing about the two points $x = \pm R$. The set of convergence is therefore one of the intervals $(-R, R)$, $[-R, R)$, $(-R, R]$ and $[-R, R]$ when $0 < R < \infty$. This set is the **interval of convergence**. For $R = 0$ it is $\{0\}$, and for $R = \infty$ it is $\mathbb{R}$. All four cases occur, already with $R = 1$, as @fig:ps-radius shows.

::: figure fig:ps-radius {fig=n1-radius width=1}
The interval of convergence of four power series with radius 1. Inside $(-1, 1)$ each converges absolutely, and outside $[-1, 1]$ each diverges. At the ends the four cases occur: a filled point marks convergence, a hollow point divergence.
:::

::: example ex:ps-ends (The four cases at the ends)
Each series below has $R = 1$, by @prop:ps-ratio-radius below.

1. $\sum x^n$: at $x = \pm 1$ the terms do not tend to 0. The interval is $(-1, 1)$.
2. $\sum x^n/n$: at $x = 1$ it is the harmonic series, which diverges (@prop:harmonic-diverges). At $x = -1$ it converges by @thm:alternating-series-test. The interval is $[-1, 1)$.
3. $\sum (-1)^{n+1} x^n/n$: the same series with $-x$ in place of $x$. The interval is $(-1, 1]$.
4. $\sum x^n/n^2$: at $x = \pm 1$ the series of absolute values is $\sum 1/n^2$, which converges by @prop:p-series. The interval is $[-1, 1]$.
:::

The ratio test gives the radius in most examples.

::: proposition prop:ps-ratio-radius (The ratio formula)
Let $c_n \ne 0$ for all $n$, and let $|c_{n+1}|/|c_n| \to L$, where $L$ is a number $\ge 0$ or $\infty$. Then $R = 1/L$, with $1/0 = \infty$ and $1/\infty = 0$.
:::

::: proof
For $x \ne 0$ put $a_n = |c_n x^n| > 0$. Then $a_{n+1}/a_n \to L|x|$. If $L|x| < 1$, then $\sum a_n$ converges by @thm:ratio-test. If $L|x| > 1$, then $a_{n+1} > a_n$ from some index on, so the terms do not tend to 0, and the series diverges by @prop:ser-terms-to-zero. So $R = 1/L$.
:::

::: lean prop:ps-ratio-radius
:::

The ratio formula fails when infinitely many coefficients are 0, as in $\sum (-1)^n x^{2n}$. The root test with the limit superior of Chapter 3 always works, with $\limsup b_n = \infty$ when $(b_n)$ is not bounded above.

::: theorem thm:cauchy-hadamard (Cauchy-Hadamard formula)
Let $\rho = \limsup_{n \to \infty} \sqrt[n]{|c_n|}$, a number $\ge 0$ or $\infty$. The radius of convergence of $\sum c_n x^n$ is
$$ R = \frac{1}{\rho} , \qquad\text{with } \frac10 = \infty \text{ and } \frac{1}{\infty} = 0 . $$ {#eq:ps-cauchy-hadamard}
:::

::: proof
Fix $x \ne 0$ and put $b_n = \sqrt[n]{|c_n x^n|} = |x| \sqrt[n]{|c_n|}$. Multiplying a sequence by the constant $|x| > 0$ multiplies its limit superior by $|x|$, so $\limsup b_n = \rho |x|$, also when both are $\infty$.

Let $\rho |x| < 1$, and pick $q$ with $\rho |x| < q < 1$. By condition 1 of @prop:limsup-characterization there is an $N$ with $b_n < q$ for $n \ge N$, that is $|c_n x^n| < q^n$. The series $\sum |c_n x^n|$ converges by comparison with $\sum q^n$ (@thm:comparison-test).

Let $\rho |x| > 1$. If $\rho < \infty$, condition 2 of @prop:limsup-characterization with $\varepsilon = \rho |x| - 1$ gives $b_n > 1$ for infinitely many $n$. If $\rho = \infty$, the sequence $(b_n)$ is not bounded above, and again $b_n > 1$ for infinitely many $n$. For these $n$, $|c_n x^n| > 1$, so the terms do not tend to 0, and the series diverges by @prop:ser-terms-to-zero.

So the series converges for $|x| < 1/\rho$ and diverges for $|x| > 1/\rho$. By @def:radius-of-convergence, $R = 1/\rho$.
:::

::: lean thm:cauchy-hadamard
:::

When the ratios have a limit $L$ with $0 < L < \infty$, the roots $\sqrt[n]{|c_n|}$ also tend to $L$ (@exr:ser-root-stronger), so the two formulas agree.

::: example ex:ps-gap-series (A series with gaps)
Find the radius of $\sum_{n=0}^\infty 2^n x^{2n} = 1 + 2x^2 + 4x^4 + \cdots$.

The coefficients are $c_{2n} = 2^n$ and $c_{2n+1} = 0$, so the ratio formula does not apply. The roots are $\sqrt[2n]{2^n} = \sqrt 2$ at the even places and 0 at the odd places. Their limit superior is $\rho = \sqrt 2$, so $R = 1/\sqrt 2 \approx 0.7071$ by @thm:cauchy-hadamard. As a check, the series is geometric in $2x^2$, and both ends diverge.
:::

::: pitfall pit:ps-ends
The radius says nothing about the end points. The ratio test at $x = R$ gives the ratio 1 and does not decide, so use the tests of Chapter 4, as in @ex:ps-ends. A second error is the centre: for $\sum c_n (x - a)^n$ the ends are $a - R$ and $a + R$.
:::

::: check chk:ps-radius
1. Find the radius of $\sum_{n=0}^\infty n^2 x^n / 3^n$.
2. Find the interval of convergence of $\sum_{n=1}^\infty (x - 2)^n / (n \, 2^n)$.
3. Can a power series $\sum c_n x^n$ converge at $x = 3$ and diverge at $x = -2$?
:::
