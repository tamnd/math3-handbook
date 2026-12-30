---
title: Solutions
---

## Check yourself

::: answer chk:eums-opening
1. The error is $-3.3 \cdot 10^{-7}$, so the sum has six correct decimals.
2. Here $f(x) = x^{-3}$ and $f'(N) = -3 N^{-4}$. The correction is $-\frac{B_2}{2!} f'(N) = \frac{1}{4 N^4}$.
3. The sum over $k < n$ is the operator applied at the two ends: $\int_0^n x^2 \, dx - \frac12 n^2 + \frac{1}{12} \cdot 2n = \frac{n^3}{3} - \frac{n^2}{2} + \frac n6$. This is right, and all later terms are 0.
:::

::: answer chk:eums-bernoulli-polynomials
1. $B_3(\frac14) = \frac{1}{64} - \frac{3}{32} + \frac18 = \frac{3}{64} > 0$. The lemma with $m = 2$ says that $B_3 > 0$ on $(0, \frac12)$.
2. $\tilde B_1(2.75) = B_1(0.75) = 0.25$, and $\tilde B_2(-0.5) = B_2(0.5) = -\frac{1}{12}$.
3. The left side is $-\frac14$, and the right side is $-\frac1\pi \sum_{k \ge 1} \frac{1}{k} \sin \frac{\pi k}{2}$. So $\frac\pi4 = 1 - \frac13 + \frac15 - \cdots$, the series of Leibniz.
:::

::: answer chk:eums-formula
1. The left side is $1 + 2 + 3 = 6$. The integral is $\frac92$, the term with $B_1$ is $\frac12 (3 - 0) = \frac32$, and the term with $B_2$ and the remainder are 0, because $f'$ is constant and $f'' = 0$.
2. $E_0 = \frac32 - \ln 2 - \frac34 = 0.056853$ and $T_1 = \frac{1}{12} (1 - \frac14) = 0.0625$, so $\theta = 0.9096$.
3. Two. With one correction the next one is $T_2 = -\frac{1}{720} \cdot 24 (b - a) = -\frac{b - a}{30} \ne 0$. After two corrections the remainder contains $f^{(6)} = 0$.
:::

::: answer chk:eums-constants
1. The approximation is $1 - 0 - \frac12 + \frac{1}{12} = 0.58333$. The error lies between $-\frac{1}{120}$ and 0. In fact it is $-0.0061$.
2. The formula is $\zeta(s) = \frac12 + \frac{1}{s - 1} + \frac{s}{12} - \frac{s(s + 1)}{2} \int_1^\infty \tilde B_2(x) x^{-s-2} \, dx$. At $s = 0$ the factor $s$ is 0, so $\zeta(0) = -\frac12$ exactly. At $s = -\frac12$ the first parts give $\frac12 - \frac23 - \frac{1}{24} = -0.2083$, and the true value is $-0.2079$.
3. The part $\frac{N^{1-s}}{s - 1}$ has a pole there. Its residue is $N^0 = 1$, and all other parts are holomorphic at 1. So the residue of $\zeta$ is 1.
:::

::: answer chk:eums-stirling
1. $\frac{1}{360 \cdot 10^3} \sec^4 \frac\pi4 = \frac{4}{360000} = 1.1 \cdot 10^{-5}$.
2. By $\binom{2n}{n} 4^{-n} = \frac{\Gamma(n + 1/2)}{\sqrt\pi \, \Gamma(n + 1)}$ and @cor:eums-ratio with $a = \frac12$, $b = 1$, the limit is $\frac{1}{\sqrt\pi}$.
3. $\Gamma(2 + it)$ is larger in absolute value, by a factor of about $|t|^{3}$. The exponential factors are the same.
:::

::: answer chk:eums-divergence
1. The least term is about $e^{-10\pi} / (\pi \sqrt5) = 3.2 \cdot 10^{-15}$, so about 14 decimals.
2. The terms are $\frac{1}{1260}$ and $-\frac{1}{1680}$, so the fourth one is smaller by the factor $0.75$. The quotient of consecutive terms is close to $(2j - 1)(2j)/(2\pi)^2$, and for the step from $j = 4$ to $j = 5$ this is $1.4 > 1$. So the least term is at $j = 4$.
3. No. The theorem speaks about a fixed $m$ and gives a bound for every $z$. The bound tends to 0 as $|z| \to \infty$ in a sector, and it tends to infinity as $m \to \infty$ for fixed $z$.
:::

::: answer chk:eums-trapezoid
1. All three values are $\cos^2 0 = \cos^2 \pi = \cos^2 2\pi = 1$, so the rule gives 1, and the integral is $\frac12$. The function is entire, but $M$ grows with $a$ like $\frac14 e^{6\pi a}$, exactly as fast as $e^{2\pi a n}$ with $n = 3$. So the bound never becomes small.
2. The strip is $|\operatorname{Im} z| < \frac\pi2$, since $\cosh z = 0$ at $z = \pm \frac{\pi i}{2}$. The size is a constant times $e^{-\pi^2/h} = e^{-2\pi^2} = 2.7 \cdot 10^{-9}$. The difference is in fact $3.4 \cdot 10^{-8}$.
3. In the middle between two nodes $|g| \le 1$. Near a node $g$ has a pole and is not bounded, so the small values of $f$ would not be enough for the limit.
:::

::: answer chk:eums-abel-plana
1. $\frac{1}{1 - e^{-c}} - \frac1c - \frac12 = 2 \int_0^\infty \frac{\sin cy}{e^{2\pi y} - 1} \, dy$.
2. The function is only $O(1/|z|)$, so no $\delta > 0$ is possible. Also both the sum and the first integral diverge.
3. It is $\frac{1}{24}$, by @eq:eums-bose-integral with $j = 1$ and $B_2 = \frac16$.
:::

::: answer chk:eums-computing
1. $|s| + 2J = 100.001 + 20$, and $120.001 / \pi = 38.2$. So $N = 39$.
2. The bound needs $\sigma + 2m + 1 > 0$, and the algorithm starts with $m = 0$. For $\sigma = -3.5$ start with $m = 2$, and use the bound only from there on.
3. Direct addition. The terms $1, 2^{-20}, 3^{-20}, 4^{-20}$ are enough, because the rest is about $5^{-20} = 1.0 \cdot 10^{-14}$.
:::

::: answer chk:eums-link-zeta
1. The main sum has $\lfloor \sqrt{5000 / 2\pi} \rfloor = 28$ terms. The Euler-Maclaurin formula needs $2\pi N$ larger than $|s|$, so $N$ is at least 796.
2. The computed values of the real function have an error. A change of sign is certain only if both values are larger in absolute value than their error bounds. Without the bound the change could come from the error.
:::

## Solutions

::: solution exr:eums-b4
1. With $B_0 = 1$, $B_1 = -\frac12$, $B_2 = \frac16$, $B_3 = 0$ and $B_4 = -\frac{1}{30}$, @eq:eums-bernoulli-expansion gives $B_4(x) = x^4 + 4 \cdot (-\frac12) x^3 + 6 \cdot \frac16 x^2 - \frac{1}{30}$. So $B_4(x) - B_4 = x^2 (x^2 - 2x + 1) = x^2 (1 - x)^2$.
2. By @eq:eums-power-sums with $m = 3$ the sum is $\frac14 (B_4(N) - B_4) = \frac14 N^2 (N - 1)^2$.
:::

::: solution exr:eums-harmonic-block
Use $f(x) = \frac1x$ on $[100, 200]$, with the sum from $a + 1$ to $b$. The integral is $\ln 2$. The first correction is $\frac12 (\frac{1}{200} - \frac{1}{100}) = -\frac{1}{400}$. The second one is $T_1 = \frac{1}{12} \big( \frac{1}{100^2} - \frac{1}{200^2} \big) = 6.25 \cdot 10^{-6}$. The sum is
$$ 0.6931471805599 - 0.0025 + 0.00000625 = 0.6906534305599 . $$
All even derivatives of $f$ are positive, so the error lies between 0 and $T_2 = -\frac{1}{120} \big( \frac{1}{100^4} - \frac{1}{200^4} \big) = -7.8 \cdot 10^{-11}$. The sum lies between $0.6906534304818$ and $0.6906534305599$, up to rounding of the last digit.
:::

::: solution exr:eums-factorial
Since $\ln n! = \ln \Gamma(n) + \ln n$, @thm:eums-stirling with $m = 2$ gives
$$ \ln n! = \Big( n + \frac12 \Big) \ln n - n + \frac12 \ln 2\pi + \frac{1}{12n} - \frac{\theta}{360 n^3} , \qquad 0 \le \theta \le 1 . $$
For $n = 100$ the first four parts have the sum $363.7393755583$, and the last part is at most $2.8 \cdot 10^{-9}$. So $\ln 100!$ lies between $363.7393755555$ and $363.7393755584$, and it is $363.739376$ to six decimals.
:::

::: solution exr:eums-polynomial
1. For $m > d$ we have $f^{(m)} = 0$. For $m = d \ge 1$ the derivative $f^{(d)}$ is a constant $c$, and the integral is $c \, (b - a) \int_0^1 B_d(u) \, du = 0$ by part 4 of @prop:eums-bernoulli-rules. For odd $d \ge 3$ and $m = d - 1$, the formulas for $m = d - 1$ and for $m = d$ differ only by the term with $B_d = 0$. So their integrals, with the factors, are equal.
2. Take $f(x) = x^5$, $a = 0$, $b = n$ and $m = 4$. The corrections are $\frac12 n^5$, $\frac{1}{12} \cdot 5 n^4$ and $-\frac{1}{720} \cdot 60 n^2$, so
$$ \sum_{k=1}^{n} k^5 = \frac{n^6}{6} + \frac{n^5}{2} + \frac{5 n^4}{12} - \frac{n^2}{12} . $$
For $n = 2$ this is $\frac{64}{6} + 16 + \frac{80}{12} - \frac13 = 33$, and $1 + 32 = 33$.
:::

::: solution exr:eums-half
1. Let $u = \frac t2$. From $e^u = (e^u + 1) - 1$ and $e^{2u} - 1 = (e^u - 1)(e^u + 1)$ we get
$$ \frac{t \, e^{t/2}}{e^t - 1} = \frac{2u \, e^u}{e^{2u} - 1} = 2 \cdot \frac{u}{e^u - 1} - \frac{t}{e^t - 1} . $$
The coefficient of $t^n / n!$ is $B_n(\frac12)$ on the left side and $2 \cdot 2^{-n} B_n - B_n$ on the right side.
2. The nodes of $Q_{2n}$ are those of $Q_n$ and the midpoints, so $M_n = 2 Q_{2n}(f) - Q_n(f)$. By @eq:eums-step with $m = 2$, $Q_n(f) = \int_a^b f \, dx + h^2 T_1 + O(h^4)$. For $Q_{2n}$ the step is $\frac h2$. So
$$ M_n = \int_a^b f \, dx + \Big( \frac24 - 1 \Big) h^2 T_1 + O(h^4) , \qquad T_1 = \frac{f'(b) - f'(a)}{12} . $$
:::

::: solution exr:eums-multiplication
1. Add @eq:eums-generating at the points $x + \frac km$. The sum of the geometric series is $\sum_{k=0}^{m-1} e^{kt/m} = \frac{e^t - 1}{e^{t/m} - 1}$, so
$$ \sum_{k=0}^{m-1} \frac{t \, e^{(x + k/m) t}}{e^t - 1} = \frac{t \, e^{xt}}{e^{t/m} - 1} = m \cdot \frac{(t/m) \, e^{mx \cdot t/m}}{e^{t/m} - 1} . $$
The coefficient of $t^n / n!$ on the right side is $m \cdot m^{-n} B_n(mx)$.
2. Take $x = 0$ and $m = 3$. For even $n$, $B_n(\frac23) = B_n(\frac13)$. So $B_n = 3^{n-1} (B_n + 2 B_n(\frac13))$ and $B_n(\frac13) = \frac12 (3^{1-n} - 1) B_n$. For $n = 2$ this is $-\frac{1}{18}$.
3. The values at the ends are both $B_n$, so the rule is $\frac1m \sum_{k=0}^{m-1} B_n(\frac km) = m^{-n} B_n$. The integral is 0. For even $n$ the error is exactly proportional to $m^{-n}$.
:::

::: solution exr:eums-simpson
1. Use @eq:eums-step with $m = 3$ for the steps $h$ and $\frac h2$. The coefficient of $h^{2j} T_j$ in $S_n$ is $\frac{4 \cdot 4^{-j} - 1}{3}$. It is 0 for $j = 1$ and $-\frac14$ for $j = 2$. Since $T_2 = -\frac{1}{720} (f'''(b) - f'''(a))$, the main part of $S_n - \int_a^b f \, dx$ is $\frac{h^4}{2880} (f'''(b) - f'''(a))$. The other parts are $O(h^6)$.
2. Here $f'''(x) = -6 x^{-4}$, so $f'''(2) - f'''(1) = 5.625$, and the main part is $\frac{5.625}{256 \cdot 2880} = 7.63 \cdot 10^{-6}$. The rule exceeds $\ln 2 = 0.6931471806$ by $7.35 \cdot 10^{-6}$. After the subtraction we have $0.6931469013$, with an error of $2.8 \cdot 10^{-7}$. The number of correct decimals goes from five to six, and for larger $n$ the gain is larger.
:::

::: solution exr:eums-sqrt
1. This is @eq:eums-zeta-constant for $s = -\frac12$. The last part there is $O(n^{-1/2})$.
2. In @prop:eums-zeta-error take $s = -\frac12$, $N = 4$ and $m = 1$. The approximation is
$$ 1 + \sqrt2 + \sqrt3 + 2 - \frac23 \cdot 8 - \frac12 \cdot 2 - \frac{1}{24 \cdot 2} = -0.207902 . $$
The bound is $|T_2(-\frac12)| = \frac{1}{720} \cdot \frac12 \cdot \frac12 \cdot \frac32 \cdot 4^{-5/2} = \frac{1}{1920 \cdot 32} = 1.63 \cdot 10^{-5}$. The true value is $-0.207886$.
3. @eq:gz-asymmetric with $s = \frac32$ gives $\zeta(-\frac12) = 2 (2\pi)^{-3/2} \cos \frac{3\pi}{4} \, \Gamma(\frac32) \, \zeta(\frac32) = -\frac{1}{4\pi} \zeta(\frac32)$.
:::

::: solution exr:eums-glaisher
1. Let $f(x) = x \ln x$ on $[1, \infty)$. Then $f'(x) = \ln x + 1$, $f''(x) = \frac1x$, $f'''(x) = -\frac{1}{x^2}$ and $f^{(4)}(x) = \frac{2}{x^3}$. So part 1 of @prop:eums-constant applies with $m = 2$. The integral of $f$ over $[1, n]$ is $\frac{n^2}{2} \ln n - \frac{n^2}{4} + \frac14$, and
$$ \sum_{k=1}^{n} k \ln k = C + \frac{n^2}{2} \ln n - \frac{n^2}{4} + \frac14 + \frac{n \ln n}{2} + \frac{\ln n + 1}{12} + O \Big( \frac{1}{n^2} \Big) . $$
Take the exponential, with $\ln A = C + \frac14 + \frac{1}{12}$.
2. For $m = 2$ also part 2 of the proposition applies, since $f^{(k)}(x) = (-1)^k (k - 2)! \, x^{1-k}$ for $k \ge 2$. It gives
$$ \ln A = \sum_{k=1}^{n} k \ln k - \Big( \frac{n^2}{2} + \frac n2 + \frac{1}{12} \Big) \ln n + \frac{n^2}{4} - \frac{1}{720 n^2} + \frac{\theta}{5040 n^4} , \qquad 0 \le \theta \le 1 . $$
For $n = 10$ the parts without $\theta$ give $0.2487544573$, and the last part is at most $2.0 \cdot 10^{-8}$. So $A$ lies between $1.28242710$ and $1.28242714$, and it is $1.282427$ to six decimals. This number is called the constant of Glaisher.
:::

::: solution exr:eums-odd
The sum is $H_{2n} - \frac12 H_n$. By @eq:eums-gamma with $m = 1$, $H_n = \ln n + \gamma + \frac{1}{2n} - \frac{1}{12 n^2} + O(n^{-4})$. So the sum is
$$ \ln 2n + \gamma + \frac{1}{4n} - \frac{1}{48 n^2} - \frac12 \Big( \ln n + \gamma + \frac{1}{2n} - \frac{1}{12 n^2} \Big) + O(n^{-4}) , $$
and the terms with $\frac1n$ cancel. For $n = 10$ the formula gives $2.1332559$, and the sum is $2.1332555$.
:::

::: solution exr:eums-central-binomial
By the formula in the solution of @exr:eums-factorial, $\ln n! = (n + \frac12) \ln n - n + \frac12 \ln 2\pi + \frac{1}{12n} + O(n^{-3})$. In $\ln (2n)! - 2 \ln n!$ the first parts give $2n \ln 2 - \frac12 \ln \pi n$, and the terms with $\frac1n$ give $\frac{1}{24n} - \frac{1}{6n} = -\frac{1}{8n}$. So
$$ \binom{2n}{n} = \frac{4^n}{\sqrt{\pi n}} \, e^{-1/(8n) + O(n^{-3})} , $$
and $e^{-u} = 1 - u + \frac{u^2}{2} + O(u^3)$ with $u = \frac{1}{8n}$ gives the claim. For $n = 10$ the formula gives $184755.1$, and $\binom{20}{10} = 184756$. The relative error is $4.9 \cdot 10^{-6}$.
:::

::: solution exr:eums-half-ratio
1. By @thm:eums-stirling with $m = 3$ at $x + \frac12$ and at $x$,
$$ \ln q(x) = x \ln \Big( x + \frac12 \Big) - \Big( x - \frac12 \Big) \ln x - \frac12 + v \Big( x + \frac12 \Big) - v(x) + O(x^{-5}) , \qquad v(x) = \frac{1}{12x} - \frac{1}{360 x^3} . $$
Write $\ln(x + \frac12) = \ln x + \ln(1 + \frac{1}{2x})$. The logarithms give $\frac12 \ln x$ plus $x \ln(1 + \frac{1}{2x})$, which begins with $\frac12$. All other parts are power series in $\frac1x$ without a constant term.
2. The product is $\frac{\Gamma(x + 1)}{\Gamma(x)} = x$. So $\ln q(x) + \ln q(x + \frac12) = \ln x$, and
$$ \frac12 \ln \Big( 1 + \frac{1}{2x} \Big) + \sum_{j=1}^{3} d_j \Big( \frac{1}{x^j} + \frac{1}{(x + \frac12)^j} \Big) = O(x^{-4}) . $$
We expand in powers of $\frac1x$. The coefficient of $\frac1x$ is $\frac14 + 2 d_1$, so $d_1 = -\frac18$. The coefficient of $\frac{1}{x^2}$ is $-\frac{1}{16} - \frac12 d_1 + 2 d_2$, so $d_2 = 0$. The coefficient of $\frac{1}{x^3}$ is $\frac{1}{48} + \frac14 d_1 - d_2 + 2 d_3$, so $d_3 = \frac{1}{192}$.
3. The exponential of $-\frac{1}{8x} + \frac{1}{192 x^3}$ is $1 - \frac{1}{8x} + \frac{1}{128 x^2} + \big( \frac{1}{192} - \frac{1}{3072} \big) \frac{1}{x^3} + O(x^{-4})$, and the bracket is $\frac{15}{3072} = \frac{5}{1024}$.
:::

::: solution exr:eums-alternating
1. From $e^{2t} - 1 = (e^t - 1)(e^t + 1)$ we get $\frac{1}{e^t + 1} = \frac{1}{e^t - 1} - \frac{2}{e^{2t} - 1}$. So
$$ \frac{2t}{e^t + 1} = 2 \cdot \frac{t}{e^t - 1} - 2 \cdot \frac{2t}{e^{2t} - 1} = \sum_{n=0}^{\infty} \frac{2 (1 - 2^n) B_n}{n!} t^n . $$
Compare the coefficients of $t^{n+1}$: $\frac{E_n(0)}{n!} = \frac{2 (1 - 2^{n+1}) B_{n+1}}{(n + 1)!}$.
2. Let $g(x) = 2 f(2x)$. Then $\sum_{k=0}^{n} g(k) - \sum_{k=0}^{2n} f(k) = \sum_{k=0}^{2n} (-1)^k f(k)$. We use @eq:eums-even-form with $m = 2$ for $g$ on $[0, n]$ and for $f$ on $[0, 2n]$. The integrals cancel. Since $g^{(j)}(x) = 2^{j+1} f^{(j)}(2x)$, the difference is
$$ \frac{f(0) + f(2n)}{2} + \frac{3}{12} \big( f'(2n) - f'(0) \big) - \frac{15}{720} \big( f'''(2n) - f'''(0) \big) + R(n) . $$
Here $R(n)$ is $-\frac{1}{24}$ times the difference of the integrals of $\tilde B_4 g^{(4)}$ and $\tilde B_4 f^{(4)}$. So $|R(n)| \le \frac{1}{720} (16 + 1) \int_0^\infty |f^{(4)}| \, dx$, because $\int_0^n |g^{(4)}(x)| \, dx = 16 \int_0^{2n} |f^{(4)}(x)| \, dx$. The integrals converge as $n \to \infty$, so the sums up to $2n$ have a limit. The sums up to $2n + 1$ have the same limit, since $f \to 0$.
3. $\frac12 E_0(0) = \frac12$, $\frac12 E_1(0) = -\frac14$, $E_2(0) = 0$ and $\frac{E_3(0)}{2 \cdot 3!} = \frac{1}{12} \cdot \frac14 = \frac{1}{48}$. These are the coefficients. The terms after the tenth are $\sum_k (-1)^k f(k)$ with $f(x) = \frac{1}{2x + 21}$. The corrections are $\frac{1}{42} + \frac{1}{2 \cdot 21^2} - \frac{1}{21^4}$. With them, the ten terms $0.7604599047$ become $0.7853980735$, and four times this is $3.1415922940$. The error is $3.6 \cdot 10^{-7}$. Without corrections it is $0.1$.
:::

::: solution exr:eums-binet-second
Let $J(z)$ be the right side. We show that $J$ and $\mu$ have the same second derivative, and then that they agree at infinity.

*The derivative of $J$.* For $\operatorname{Re} z > 0$, $\arctan \frac tz = \int_0^t \frac{z}{z^2 + u^2} \, du$, and $|z^2 + u^2| = |z + iu| \, |z - iu| \ge (\operatorname{Re} z)^2$. So for $z$ in a compact set the integrand of $J$ is at most a constant times $\frac{t}{e^{2\pi t} - 1}$. Hence $J$ is holomorphic, and we may differentiate under the integral:
$$ J''(z) = i \int_0^\infty \frac{(z + it)^{-2} - (z - it)^{-2}}{e^{2\pi t} - 1} \, dt . $$

*The derivative of $\mu$.* Two derivatives of @eq:eums-log-gamma give $(\operatorname{Log} \Gamma)''(z) = \sum_{n \ge 0} (z + n)^{-2}$. We apply @thm:eums-abel-plana to $w \mapsto (z + w)^{-2}$, which satisfies the hypothesis with $\delta = 1$. So
$$ (\operatorname{Log} \Gamma)''(z) = \frac1z + \frac{1}{2z^2} + J''(z) . $$
The second derivative of $(z - \frac12) \operatorname{Log} z - z$ is $\frac1z + \frac{1}{2z^2}$. By @eq:eums-binet-definition, $\mu'' = J''$.

*The end.* So $J(z) - \mu(z) = \alpha z + \beta$ with constants $\alpha, \beta$. For real $z \to \infty$, $|\mu(z)| \le \frac{1}{12z}$, and $0 \le J(z) \le \frac2z \int_0^\infty \frac{t}{e^{2\pi t} - 1} \, dt = \frac{1}{12z}$. So $\alpha = \beta = 0$.
:::

::: solution exr:eums-smooth-periodic
1. Let $c_j$ be the Fourier coefficients of $f$. Integration by parts $k$ times gives $c_j = (2\pi i j)^{-k} \int_0^1 f^{(k)}(x) e^{-2\pi i j x} \, dx$ for $j \ne 0$. Since $k \ge 2$, the sum of the $|c_j|$ is finite, and $f$ is the sum of its Fourier series (@thm:fser-absolute-convergence). The mean of $e^{2\pi i j x}$ over the nodes is 1 if $n$ divides $j$, and 0 if not. So $D_n = \sum_{l \ne 0} c_{ln}$, and
$$ |D_n| \le \int_0^1 |f^{(k)}(x)| \, dx \cdot 2 \sum_{l=1}^{\infty} \frac{1}{(2\pi l n)^k} . $$
2. The function $\tilde B_{k+2}$ has $k$ continuous derivatives, by @eq:eums-periodic-derivative. By @exr:eums-multiplication its $D_n$ is $B_{k+2} \, n^{-k-2}$, and $B_{k+2} \ne 0$ because $k + 2$ is even.
3. The series of the derivatives of each order converge uniformly, since $j^p e^{-\sqrt j}$ has a finite sum over $j$. So $f$ is smooth, and part 1 holds for every $k$. Hence $n^p D_n \to 0$. By the formula in part 1, $D_n = \sum_{l \ge 1} e^{-\sqrt{ln}} \ge e^{-\sqrt n}$. For $0 < q < 1$, $q^n e^{\sqrt n} \to 0$. So $D_n = O(q^n)$ is false.
:::

::: solution exr:eums-abel-plana-sharp
1. For $z = x + iy$ with $x \ge 0$, $|\sin 2\pi z| \le e^{2\pi |y|}$ and $|1 + z| \ge \frac{1}{\sqrt2} (1 + |z|)$. This is the bound with $\delta = 0$ and $C = \sqrt2$. For $z = iy$ and $y \to \infty$, $|f(iy)| \, e^{-2\pi y}$ is about $\frac{1}{2y}$, and this is not $O(y^{-1-\delta})$ for any $\delta > 0$.
2. Integrate $\frac{e^{2\pi i z}}{1 + z}$ over the boundary of the quarter disc $|z| \le X$, $\operatorname{Re} z \ge 0$, $\operatorname{Im} z \ge 0$. On the arc $|1 + z| \ge X$ and $\sin \varphi \ge \frac{2\varphi}{\pi}$, so the integral over the arc is at most $\int_0^{\pi/2} e^{-4 X \varphi} \, d\varphi \le \frac{1}{4X}$. As $X \to \infty$,
$$ \int_0^\infty \frac{e^{2\pi i x}}{1 + x} \, dx = \int_0^\infty \frac{i \, e^{-2\pi y}}{1 + iy} \, dy = \int_0^\infty \frac{(i + y) \, e^{-2\pi y}}{1 + y^2} \, dy . $$
Take the imaginary parts.
3. All $f(n)$ are 0. Let $K$ be the integral in part 2. Since $f(\pm iy) = \pm \frac{i \sinh 2\pi y}{1 \pm iy}$, we have $i (f(iy) - f(-iy)) = -\frac{2 \sinh 2\pi y}{1 + y^2}$. Also $\frac{2 \sinh 2\pi y}{e^{2\pi y} - 1} = 1 + e^{-2\pi y}$. So the last integral of the formula, with the factor $i$, is $-\int_0^\infty \frac{1 + e^{-2\pi y}}{1 + y^2} \, dy = -\frac\pi2 - K$. The right side is $K + 0 - \frac\pi2 - K$.
4. The step with the right side of the rectangle. For $\delta = 0$ the bound in @eq:eums-abel-plana-right is an integral that diverges. The other steps are still right if the first integral is a limit. So the right side of the rectangle contributes $\frac\pi2$ in the limit $N \to \infty$.
:::

::: solution exr:eums-exponential-sum
Let $F(z) = z \cot(\pi z) \coth(\pi z)$ and $S_N = \sum_{n=1}^{N} \frac{n}{e^{2\pi n} - 1}$. We integrate $F$ over the boundary of the square with the vertices $\pm X \pm iX$, where $X = N + \frac12$.

*Residues.* At 0 the function is $\frac{1}{\pi^2 z}$ plus a holomorphic function, so the residue is $\frac{1}{\pi^2}$. At $z = \pm n$ the residue is $\frac1\pi n \coth \pi n$. At $z = \pm in$ it is the same number, because $\cot ix = -i \coth x$. With $\coth \pi n = 1 + \frac{2}{e^{2\pi n} - 1}$ the sum of all residues in the square is
$$ \frac{1}{\pi^2} + \frac4\pi \sum_{n=1}^{N} n \coth \pi n = \frac{1}{\pi^2} + \frac{2 N (N + 1)}{\pi} + \frac{8 S_N}{\pi} . $$

*The sides.* From $\cot(iw) = -i \coth w$ and $\coth(iw) = -i \cot w$ we get $F(iz) = -i F(z)$, so $F(iz) \, d(iz) = F(z) \, dz$. The four sides give equal integrals. On the right side $z = X + iy$ and $\cot \pi z = -\tan(i \pi y) = -i \tanh \pi y$. Also $|\coth \pi z - 1| \le \frac{2}{e^{2\pi X} - 1}$. So the integral over this side is
$$ \int_{-X}^{X} (X + iy) (-i \tanh \pi y) \, i \, dy + o(1) = 2i \int_0^X y \tanh \pi y \, dy + o(1) , $$
because the part with $X$ is odd. Here $1 - \tanh \pi y = \frac{2}{e^{2\pi y} + 1}$, and
$$ \int_0^\infty \frac{2y}{e^{2\pi y} + 1} \, dy = \int_0^\infty \Big( \frac{2y}{e^{2\pi y} - 1} - \frac{4y}{e^{4\pi y} - 1} \Big) dy = \frac{2}{24} - \frac{1}{24} = \frac{1}{24} $$
by @eq:eums-bose-integral. So the integral over one side is $2i \big( \frac{X^2}{2} - \frac{1}{24} \big) + o(1)$.

*The equation.* By the residue theorem the sum of the residues is $\frac{4}{2\pi i}$ times this integral, which is $\frac{4}{\pi} \big( \frac{X^2}{2} - \frac{1}{24} \big) + o(1)$. Since $X^2 = N(N + 1) + \frac14$, the terms with $N(N + 1)$ cancel, and
$$ \frac{1}{\pi^2} + \frac{8 S_N}{\pi} = \frac4\pi \Big( \frac18 - \frac{1}{24} \Big) + o(1) = \frac{1}{3\pi} + o(1) . $$
So $S_N \to \frac{1}{24} - \frac{1}{8\pi} = 0.0018779$.
:::

::: solution exr:eums-zeta-zero
1. For $N = 10$ and $m = 5$:

| $t$ | $\lvert Z_5(\frac12 + it) \rvert$ | Bound |
| --- | --- | --- |
| $14.1$ | $0.0274632$ | $3.0 \cdot 10^{-8}$ |
| $14.134725$ | $1.24 \cdot 10^{-7}$ | $3.1 \cdot 10^{-8}$ |
| $14.17$ | $0.0280588$ | $3.2 \cdot 10^{-8}$ |

2. They prove that $|\zeta|$ is at least $0.027$ at the two outer points and at most $1.6 \cdot 10^{-7}$ at the middle one. This is no proof of a zero, since a small value need not be 0. A proof needs a change of sign of a real function with the same absolute value, or Rouché's theorem on a small circle, where $|Z_5|$ is larger than the error bound.
3. With $m = 10$ the value is $1.124 \cdot 10^{-7}$ and the bound is $4.7 \cdot 10^{-13}$. The value stays, because the point is not the zero. The zero is at $t = 14.1347251417$ to ten decimals.
:::

::: solution exr:eums-lean
Take $u(x) = x - \frac12$ and $v = f$. The theorem gives $u(1) f(1) - u(0) f(0) - \int_0^1 1 \cdot f(x) \, dx$.

```lean
import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts

theorem euler_maclaurin_one (f f' : ℝ → ℝ)
    (hf : ∀ x, HasDerivAt f (f' x) x) (hc : Continuous f') :
    ∫ x in (0 : ℝ)..1, (x - 1 / 2) * f' x =
      (f 0 + f 1) / 2 - ∫ x in (0 : ℝ)..1, f x := by
  have h := intervalIntegral.integral_mul_deriv_eq_deriv_mul
    (a := 0) (b := 1) (u := fun x => x - 1 / 2) (u' := fun _ => 1)
    (v := f) (v' := f')
    (fun x _ => (hasDerivAt_id x).sub_const (1 / 2))
    (fun x _ => hf x) intervalIntegrable_const
    (hc.intervalIntegrable 0 1)
  rw [h]
  simp only [one_mul]
  ring
```
:::
