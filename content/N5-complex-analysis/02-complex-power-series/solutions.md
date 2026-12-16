---
title: Solutions
---

## Check yourself

::: answer chk:cps-series
1. Yes, since $|(1 + i)/2| = 1/\sqrt2 < 1$. The sum is $1/(1 - (1 + i)/2) = 1 + i$.
2. For $|z| \le 1$ the terms satisfy $|z^n/(n^3 + |z|)| \le 1/n^3$, and $\sum 1/n^3$ converges. The M-test applies.
3. On $|z| \le r$ the terms are at most $M_n = (2r)^n$, and $\sum M_n$ converges exactly when $r < 1/2$. So the M-test works on the discs with $r < 1/2$.
:::

::: answer chk:cps-disc
1. Here $|a_n|^{1/n} = 5/(n^2 + 1)^{1/n} \to 5$, so the radius is $1/5$.
2. With $w = z^2$ it converges for $|w| < 2$ and diverges for $|w| > 2$, so the radius is $\sqrt2$.
3. Yes, by @ex:cps-boundary, since $-i \ne 1$.
:::

::: answer chk:cps-holomorphic
1. Differentiate $\sum z^n = 1/(1 - z)$ by @thm:cps-holomorphic: the sum is $1/(1 - z)^2$.
2. Differentiating twice term by term gives $f''(z) = \sum_{n \ge 1} z^{2n-2}/(2n - 2)! = \sum_{m \ge 0} z^{2m}/(2m)! = f(z)$.
3. By @prop:cps-coefficients, $a_5 = f^{(5)}(0)/5!$, so $f^{(5)}(0) = 5! \cdot 2^{-5} = 120/32$.
:::

::: answer chk:cps-exponential
1. $e^2 (\cos \frac{\pi}{3} + i \sin \frac{\pi}{3}) = 3.695 + 6.399 i$.
2. We need $e^x = 2$ and $e^{iy} = -1$, so $z = \ln 2 + i(2k + 1)\pi$ for integers $k$.
3. $|e^{iz}| = e^{\operatorname{Re}(iz)} = e^{-\operatorname{Im} z} \le 1$ when $\operatorname{Im} z \ge 0$.
:::

::: answer chk:cps-trigonometric
1. $\cos i = (e^{-1} + e)/2 = \cosh 1 = 1.543$. By @eq:cps-addition, $\sin(\pi/2 + i) = \cos i = 1.543$.
2. The coefficients are real, and conjugation is continuous.
3. With $w = e^{iz}$, $w + 1/w = 6$, so $w = 3 \pm 2\sqrt2$ and $z = 2\pi k \pm 1.763 i$.
:::

::: answer chk:cps-logarithm
1. $\operatorname{Log}(-3i) = \ln 3 - i\pi/2 = 1.099 - 1.571 i$ and $\operatorname{Log}(\sqrt3 + i) = \ln 2 + i\pi/6 = 0.693 + 0.524 i$.
2. By @eq:cps-all-logs, $w = \frac12 \ln 2 + i(\pi/4 + 2\pi k)$ for integers $k$.
3. The branch $\ln|z| + i \arg_{\pi/2} z$, with the argument in $(\pi/2, 5\pi/2)$, has the value $i\pi$ at $-1$.
:::

::: answer chk:cps-powers
1. $2^i = e^{i \ln 2} = 0.769 + 0.639 i$. The values of $1^{1/4}$ are $1$, $i$, $-1$ and $-i$.
2. $|z^a| = e^{\operatorname{Re}(a \operatorname{Log} z)}$ and $\operatorname{Re}(a \operatorname{Log} z) = \operatorname{Re} a \ln|z| - \operatorname{Im} a \operatorname{Arg} z$.
3. $\binom{i}{0} = 1$, $\binom{i}{1} = i$ and $\binom{i}{2} = i(i - 1)/2 = -(1 + i)/2$. So $(1 + z)^i = 1 + iz - \frac{1 + i}{2} z^2 + \cdots$.
:::

::: answer chk:cps-analytic
1. $\frac{1}{1 - z} = \sum_{k \ge 0} \frac{(z - i)^k}{(1 - i)^{k+1}}$, with the radius $|1 - i| = \sqrt2$.
2. $b_k = \sum_{n \ge k} \binom{n}{k} \frac{b^{n-k}}{n!} = \frac{1}{k!} \sum_{n \ge k} \frac{b^{n-k}}{(n - k)!} = \frac{e^b}{k!}$, so $e^z = e^b \sum_k (z - b)^k/k!$ for all $z$.
3. Yes, by @prop:cps-analytic-operations, since $1 + z^2$ is a polynomial with the zeros $\pm i$ only.
:::

## Exercises

::: solution exr:cps-radii
1. $|a_n|^{1/n} = \sqrt2 / n^{1/n} \to \sqrt2$, so the radius is $1/\sqrt2$.
2. $|a_n/a_{n+1}| = (n + 1)^{n+1} n! / ((n + 1)! \, n^n) = (1 + 1/n)^n \to e$, so the radius is $e$ (@prop:ps-ratio-radius).
3. The coefficient of $z^{3n}$ is $2^n$, and the other coefficients are $0$. So $\limsup |a_m|^{1/m} = \lim 2^{n/(3n)} = 2^{1/3}$, and the radius is $2^{-1/3}$.
4. $2^n - 1 \le |2^n + i^n| \le 2^n + 1$, so $|a_n|^{1/n} \to 1/2$, and the radius is $2$.
:::

::: solution exr:cps-values
1. $e^{-1 + 3\pi i/4} = e^{-1}(-1 + i)/\sqrt2 = -0.260 + 0.260 i$. By @thm:cps-exp-add, $e^{i\pi/2} e^{-i\pi/6} = e^{i\pi/3} = \frac12 + \frac{\sqrt3}{2} i = 0.500 + 0.866 i$.
2. $\sin i = (e^{-1} - e)/(2i) = i \sinh 1 = 1.175 i$. $\cos(\pi + i) = -\cos i = -\cosh 1 = -1.543$. $\sin(\frac{\pi}{2} + i \ln 2) = \cos(i \ln 2) = \cosh(\ln 2) = (2 + \frac12)/2 = 1.250$.
3. $\operatorname{Log}(1 - i) = \frac12 \ln 2 - i\pi/4 = 0.347 - 0.785 i$. $\operatorname{Log}(-3 - 4i) = \ln 5 + i(\arctan \frac43 - \pi) = 1.609 - 2.214 i$.
:::

::: solution exr:cps-all-values
1. The values of $i^i$ are $e^{i \cdot i(\pi/2 + 2\pi k)} = e^{-\pi/2 - 2\pi k}$, all real and positive.
2. The values are $e^{\frac13 (i\pi + 2\pi i k)}$ for $k = 0, 1, 2$: the principal value $e^{i\pi/3} = \frac12 + \frac{\sqrt3}{2} i$, then $e^{i\pi} = -1$ and $e^{5i\pi/3} = \frac12 - \frac{\sqrt3}{2} i$.
3. The logarithms of $1 + i$ are $\frac12 \ln 2 + i(\pi/4 + 2\pi k)$. Multiplying by $1 + i$ gives the real part $\frac12 \ln 2 - \pi/4 - 2\pi k$ and the imaginary part $\frac12 \ln 2 + \pi/4 + 2\pi k$. So the values are $\sqrt2 \, e^{-\pi/4 - 2\pi k} e^{i(\frac12 \ln 2 + \pi/4)}$, all on one ray. The principal value ($k = 0$) is $0.274 + 0.584 i$.
:::

::: solution exr:cps-modulus-exp
1. With $z = x + iy$, @prop:cps-euler-formula gives $e^z = e^x(\cos y + i \sin y)$. So $|e^z| = e^x$, and $\overline{e^z} = e^x (\cos y - i \sin y) = e^{x - iy} = e^{\bar z}$.
2. $|e^z| = e^{\operatorname{Re} z} \le e^{|z|}$, since $\operatorname{Re} z \le |z|$ and the real exponential is increasing. Equality holds exactly when $\operatorname{Re} z = |z|$, that is when $z$ is real and $z \ge 0$.
3. $|e^{iz}| = e^{-\operatorname{Im} z} > 1$ exactly when $\operatorname{Im} z < 0$. Next $|e^{z^2}| = e^{x^2 - y^2}$, which is $1$ exactly when $|x| = |y|$, on the two diagonals.
:::

::: solution exr:cps-cos-zeros
1. By @eq:cps-addition, $\cos z = \sin(\frac{\pi}{2} - z)$. By @prop:cps-trig-zeros the zeros of $\sin$ are the numbers $k\pi$, so $\cos z = 0$ exactly when $\frac{\pi}{2} - z = k\pi$, that is $z = \frac{\pi}{2} + k\pi$ after the change $k \to -k$.
2. By @eq:cps-addition, $\cos(x + iy) = \cos x \cosh y - i \sin x \sinh y$. So $|\cos(x + iy)|^2 = \cos^2 x \cosh^2 y + \sin^2 x \sinh^2 y = \cos^2 x (1 + \sinh^2 y) + \sin^2 x \sinh^2 y = \cos^2 x + \sinh^2 y$.
3. With $w = e^{iz}$, the equation reads $w + 1/w = -4$, so $w = -2 \pm \sqrt3$. Both values are negative, with $\operatorname{Log} w = \ln(2 \mp \sqrt3) + i\pi$. Since $\ln(2 - \sqrt3) = -\ln(2 + \sqrt3)$, the solutions are $z = \pi + 2\pi k \pm i \ln(2 + \sqrt3) = \pi + 2\pi k \pm 1.317 i$.
:::

::: solution exr:cps-log-series
1. The coefficients have modulus $1/n$ and $n^{1/n} \to 1$, so the radius is $1$. The terms are $-(-z)^n/n$. By @ex:cps-boundary, $\sum w^n/n$ converges for $|w| = 1$, $w \ne 1$, so the series converges for $|z| = 1$, $z \ne -1$. At $z = -1$ it is $-\sum 1/n$, which diverges.
2. By @prop:cps-log-series, $\operatorname{Log}(1 + z) - \operatorname{Log}(1 - z) = \sum (-1)^{n-1} z^n/n + \sum z^n/n = 2 \sum_k z^{2k+1}/(2k + 1)$. The numbers $1 \pm z$ have a positive real part, so their principal arguments lie in $(-\pi/2, \pi/2)$. The difference of the two logarithms is a logarithm of $(1 + z)/(1 - z)$ with the imaginary part in $(-\pi, \pi)$, so it is the principal one.
3. With $z = 1/3$ we have $(1 + z)/(1 - z) = 2$, so $\ln 2 = 2 \sum_k 3^{-(2k+1)}/(2k + 1)$. Five terms give $0.6931460$, with the error $1.1 \times 10^{-6}$. Six terms give $0.6931471$, with the error $1.1 \times 10^{-7}$, which fixes six decimals: $\ln 2 = 0.693147$.
:::

::: solution exr:cps-pythagoras
1. By @thm:cauchy-product, the coefficient of $z^{2m}$ in $\cos^2 z$ is
$$ \sum_{k + l = m} \frac{(-1)^{k+l}}{(2k)! \, (2l)!} = \frac{(-1)^m}{(2m)!} \sum_{k} \binom{2m}{2k} , $$
and in $\sin^2 z$ it is
$$ \sum_{k + l = m - 1} \frac{(-1)^{k+l}}{(2k + 1)! \, (2l + 1)!} = \frac{(-1)^{m-1}}{(2m)!} \sum_{k} \binom{2m}{2k + 1} . $$
The sum of the two is $\frac{(-1)^m}{(2m)!} \sum_j (-1)^j \binom{2m}{j}$, as claimed. The odd coefficients of both squares are $0$.
2. The sum $\sum_j (-1)^j \binom{2m}{j} = (1 - 1)^{2m}$ is $0$ for $m \ge 1$. The constant term is $1$, so $\cos^2 z + \sin^2 z = 1$, by uniqueness of the coefficients.
3. By @eq:cps-sin-cos-exp,
$$ \cos^2 z + \sin^2 z = \frac{e^{2iz} + 2 + e^{-2iz}}{4} - \frac{e^{2iz} - 2 + e^{-2iz}}{4} = 1 . $$
:::

::: solution exr:cps-sqrt-continuity
1. On the slit plane $\sqrt z = e^{\frac12 \operatorname{Log} z}$ is continuous, as $\operatorname{Log}$ is continuous there. At $0$ we have $|\sqrt z - \sqrt 0| = \sqrt{|z|} \to 0$.
2. Let $r > 0$. Then $\sqrt{-r} = i\sqrt r$. The points $z_n = -r - i/n$ tend to $-r$, and $\operatorname{Arg} z_n \to -\pi$, so $\sqrt{z_n} = \sqrt{|z_n|} \, e^{i \operatorname{Arg}(z_n)/2} \to -i \sqrt r \ne \sqrt{-r}$.
3. For $h$ in the slit plane, $|(\sqrt h - \sqrt 0)/h| = 1/\sqrt{|h|} \to \infty$ as $h \to 0$. So the difference quotient has no limit.
:::

::: solution exr:cps-exp-compute
The package `examples/N5/series` gives the following values. The relative error is measured against the library function `cmplx.Exp` of Go.

| $z$ | halvings | terms | bound | error |
| --- | --- | --- | --- | --- |
| $10i$ | 5 | 13 | $4.2 \times 10^{-13}$ | $3.0 \times 10^{-15}$ |
| $100i$ | 8 | 14 | $3.6 \times 10^{-12}$ | $1.1 \times 10^{-14}$ |
| $1000i$ | 11 | 15 | $3.0 \times 10^{-11}$ | $1.1 \times 10^{-13}$ |
| $20 + 20i$ | 6 | 14 | $8.9 \times 10^{-13}$ | $6.4 \times 10^{-15}$ |
| $-30$ | 6 | 14 | $8.9 \times 10^{-13}$ | $9.4 \times 10^{-16}$ |

1. The bound holds in each case, and it is about $100$ times the true error. The value for $1000i$ is $0.562379076290622 + 0.826879540531934 i$.
2. The plain series gives $0.154354 - 0.988034 i$ for $z = 30i$, with the relative error $10^{-4}$. It gives $1.2 \times 10^{26}$ for $z = 100i$ and $6.1 \times 10^{-6}$ for $z = -30$, where the true values have modulus $1$ and $9.36 \times 10^{-14}$. The largest term has the size about $e^{|z|}/\sqrt{2\pi |z|}$, and its rounding error of $2^{-53}$ times its size does not cancel.
3. The loop stops at the first $k$ with $|z|/2^k \le 1/2$, so $2|z| \le 2^k < 4|z|$ for $|z| > 1/2$. Each squaring doubles the relative error, since $(1 + \varepsilon)^2 \approx 1 + 2\varepsilon$. So the relative error of the sum is multiplied by about $2^k$, which is between $2|z|$ and $4|z|$. No method does much better: rounding $z$ to the relative error $\delta$ changes $e^z$ by the relative amount $|z| \delta$.
:::

::: solution exr:cps-lean
The lemma `Function.Periodic.int_mul` turns a period $c$ into the period $n c$ for an integer $n$.

```lean
import Mathlib

example : Function.Periodic Complex.exp (2 * Real.pi * Complex.I) :=
  Complex.exp_periodic

example (n : ℤ) (z : ℂ) :
    Complex.exp (z + n * (2 * Real.pi * Complex.I)) = Complex.exp z :=
  (Complex.exp_periodic.int_mul n) z

example (z : ℂ) : Complex.exp z = 1 ↔ ∃ n : ℤ, z = n * (2 * Real.pi * Complex.I) :=
  Complex.exp_eq_one_iff

#check @Complex.log_exp
```

The statement of `Complex.exp_eq_one_iff` is the second claim of @thm:cps-exp-periodic. The lemma `Complex.log_exp` says that $\log(e^x) = x$ when $-\pi < \operatorname{Im} x \le \pi$, that is on the strip of @prop:cps-exp-strip.
:::

::: solution exr:cps-holomorphic-recentering
1. Let $|h| \le \rho/2$. Then $|f(b + h) - b_0 - b_1 h| = \left| \sum_{k \ge 2} b_k h^k \right| \le C |h|^2$ with $C = \sum_{k \ge 2} |b_k| (\rho/2)^{k-2}$. This sum is finite, since the series about $b$ converges absolutely at the distance $\rho/2 < \rho$.
2. For $0 < |h| \le \rho/2$, part 1 gives $\left| \frac{f(b + h) - f(b)}{h} - b_1 \right| \le C|h|$, which tends to $0$. So $f'(b) = b_1$.
3. The formula @eq:cps-recentering with $k = 1$ gives $b_1 = \sum_n n a_n (b - c)^{n-1}$. With part 2 this is @eq:cps-derived at $z = b$. The proof uses only the double series, not @thm:cps-holomorphic.
:::

::: solution exr:cps-periods-subgroup
1. If $w \in P$, take $z = 0$: then $e^w = 1$. Conversely, $e^w = 1$ gives $e^{z + w} = e^z e^w = e^z$ by @thm:cps-exp-add. If $e^{w_1} = e^{w_2} = 1$, then $e^{w_1 + w_2} = 1$ and $e^{-w_1} = 1/e^{w_1} = 1$, so $P$ is a subgroup.
2. For $|w| \le 1/2$,
$$ |e^w - 1 - w| \le \sum_{n \ge 2} \frac{|w|^n}{n!} \le |w| \sum_{n \ge 2} \frac{2^{1-n}}{n!} = 2|w| (e^{1/2} - \tfrac32) \le 0.3 |w| , $$
so $|e^w - 1| \ge 0.7 |w| \ge |w|/2$. So $e^w \ne 1$ for $0 < |w| \le 1/2$.
3. $e^w = 1$ gives $e^{\operatorname{Re} w} = |e^w| = 1$, so $\operatorname{Re} w = 0$. Let $G \subseteq i\mathbb{R}$ be such a subgroup with $G \ne \{0\}$, and let $t$ be the infimum of the $s > 0$ with $is \in G$. Then $t \ge 1/2$. If $t$ were not in $G$, there would be $is_1, is_2 \in G$ with $t < s_1 < s_2 < t + 1/2$, and $i(s_2 - s_1) \in G$ would be a point of $D(0, 1/2)$ other than $0$. So $it \in G$. For $is \in G$ write $s = mt + r$ with $m \in \mathbb{Z}$ and $0 \le r < t$. Then $ir = is - m \cdot it \in G$, so $r = 0$ by the choice of $t$. Thus $G = it\mathbb{Z}$. For $G = P$, @prop:cps-euler-formula gives $e^{is} = 1$ exactly when $\cos s = 1$ and $\sin s = 0$. The least such $s > 0$ is $2\pi$ (@prop:elem-periodic), so $t = 2\pi$.
:::

::: solution exr:cps-no-sqrt
1. $h$ is continuous as a product of continuous functions, and $h(t)^2 = g(e^{it})^2 e^{-it} = e^{it} e^{-it} = 1$, so $h(t) = \pm 1$.
2. $[0, 2\pi]$ is connected, and $h$ is continuous with values in the set $\{1, -1\}$, so $h$ is constant (@prop:mcon-constant). But $h(2\pi) = g(1) e^{-i\pi} = -g(1) = -h(0)$, and $h(0) \ne 0$. This is a contradiction.
3. If $L$ is a branch of the logarithm, then $e^{L/2}$ is continuous and $(e^{L/2})^2 = e^{L} = z$. A branch on an open set that contains the unit circle would give a continuous square root on the circle, which part 2 excludes.
:::

::: solution exr:cps-recentering-radius
1. $\frac{1}{1 - z} = \frac{1}{(1 - b) - (z - b)} = \sum_{k \ge 0} \frac{(z - b)^k}{(1 - b)^{k+1}}$ for $|z - b| < |1 - b|$, and the radius is $|1 - b|$ by the root test. Since $|1 - b| \ge 1 - |b|$ with equality exactly when $b$ is a nonnegative real number, the promised radius is the true one exactly for $b \in [0, 1)$.
2. The series has the radius $1$, since its coefficients are $0$ and $1$. For $n \ge m$ we have $\eta^{2^n} = 1$, so $f(t\eta) = \sum_{n < m} (t\eta)^{2^n} + \sum_{n \ge m} t^{2^n}$. The first sum is bounded by $m$, and the second tends to $\infty$ as $t \to 1$. Now let $g$ be the sum of the series of $f$ about $b = r\eta$, and suppose that its radius is $\rho > 1 - r$. By @thm:cps-recentering, $g = f$ on $|z - b| < 1 - r$, which contains the points $t\eta$ for $r \le t < 1$. The point $\eta$ lies in the disc $|z - b| < \rho$, so $f(t\eta) = g(t\eta) \to g(\eta)$, a contradiction.
3. The series $F$ of @ex:cps-log-analytic has the coefficients $(-1)^{n-1}/(n c^n)$, so its radius is $|c|$. When $\operatorname{Re} c < 0$, the distance from $c$ to the cut is $|\operatorname{Im} c| < |c|$, and the disc of $F$ crosses the cut. The sum $F$ is continuous, while $\operatorname{Log}$ jumps across the cut, so $F \ne \operatorname{Log}$ on the other side of the cut. There $F$ is the branch $\operatorname{Log} + 2\pi i$; for $c = -1 + \frac{i}{10}$ and $z = -1 - \frac{i}{10}$ it gives $0.005 + 3.241 i$.
:::

::: solution exr:cps-fejer
1. Put $W_k = \sum_{j=1}^{k} w^j$, so that $|W_k| = |w(1 - w^k)/(1 - w)| \le 2/|1 - w|$. Summation by parts gives
$$ \sum_{k=1}^{p} \frac{w^k}{k} = \frac{W_p}{p} + \sum_{k=1}^{p-1} W_k \left( \frac1k - \frac{1}{k + 1} \right) , $$
so the modulus is at most $\frac{2}{|1 - w|} \left( \frac1p + 1 - \frac1p \right) = \frac{2}{|1 - w|}$.
2. $V_n(w) = \sum_{k=1}^{n} w^k/k - \sum_{k=1}^{n} w^{n+k}/k$. For $p \le n$ the partial sum is $\sum_{k \le p} w^k/k$, of modulus at most $\min(H_n, 2/|1 - w|)$ by part 1. For $p = n + q$ with $1 \le q \le n$ it is $L_n(w) - w^n \sum_{k \le q} w^k/k$, of modulus at most $\min(2H_n, 4/|1 - w|)$.
3. Each coefficient has modulus at most $\varepsilon_j/k \le 1$, so the radius is at least $1$. The coefficient of $z^{m_j + 1}$ is $\varepsilon_j e^{-i\alpha_j}$, of modulus $1/j^2$, and $(1/j^2)^{1/(m_j + 1)} \to 1$. So the radius is $1$. Let $|z| = 1$ and $w_j = z e^{-i\alpha_j}$. By part 2 each complete or partial block $j$ of a partial sum has modulus at most $4\varepsilon_j/|1 - w_j|$. So the series converges if $\sum_j \varepsilon_j/|1 - w_j| < \infty$, by the Cauchy criterion. For $z \ne 1$ we have $|1 - w_j| = |e^{i\alpha_j} - z| \to |1 - z| > 0$, so the terms are at most a constant times $1/j^2$ for large $j$. For $z = 1$, $|1 - w_j| = 2\sin(\alpha_j/2) \ge 2\alpha_j/\pi$, since $\sin x \ge 2x/\pi$ on $[0, \pi/2]$. Then $\varepsilon_j/|1 - w_j| \le \frac{\pi}{2} j^{-3/2}$, and these terms are summable as well.
4. At $z = e^{i\alpha_j}$ we have $w_j = 1$. The terms of the series of degrees $m_j + 1$ to $m_j + n_j$ add up to $\varepsilon_j H_{n_j} \ge \varepsilon_j \ln n_j \ge \varepsilon_j j^2 = 1$. So the partial sums are not uniformly Cauchy on the circle.
:::

::: solution exr:cps-exp-unique
1. Let $h(z) = f(z) e^{-z}$. Then $h' = f' e^{-z} - f e^{-z} = 0$ on $\mathbb{C}$, so $h$ is constant by @thm:hol-zero-derivative, with $h(0) = 1$. Thus $f(z) = e^z$, using $e^z e^{-z} = 1$.
2. Since $(n + 1)! \, j! \le (n + 1 + j)!$,
$$ \left| \sum_{k > n} \frac{z^k}{k!} \right| \le \frac{|z|^{n+1}}{(n + 1)!} \sum_{j \ge 0} \frac{(n + 1)! \, |z|^j}{(n + 1 + j)!} \le \frac{|z|^{n+1}}{(n + 1)!} e^{|z|} . $$
3. Part 2 gives the bound for $p_n$ with $C = e/(n + 1)!$ on $|z| \le 1$. Let $p$ be another such polynomial, and $q = p - p_n = \sum_{k \le n} q_k z^k$. Then $|q(z)| \le C' |z|^{n+1}$ for small $|z|$. If $q \ne 0$, let $q_k$ be its first nonzero coefficient. Then $|q(z)|/|z|^k \to |q_k| > 0$ as $z \to 0$, but also $|q(z)|/|z|^k \le C' |z|^{n+1-k} \to 0$. So $q = 0$.
4. $g(0) = g(0)^2$, so $g(0)$ is $0$ or $1$. If $g(0) = 0$, then $g(z) = g(z) g(0) = 0$ for all $z$, which is excluded. So $g(0) = 1$, and
$$ \frac{g(z + h) - g(z)}{h} = g(z) \frac{g(h) - g(0)}{h} \to a \, g(z) . $$
So $g' = a g$. As in part 1, $g(z) e^{-az}$ has the derivative $0$ and the value $1$ at $0$, so $g(z) = e^{az}$.
:::
