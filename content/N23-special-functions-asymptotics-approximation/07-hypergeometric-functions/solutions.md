---
title: Solutions
---

## Check yourself

::: answer chk:hygf-opening
1. Here $k^2 = \sin^2 30^\circ = \frac14$, and $1 + \frac{1}{16} + \frac{9}{1024} = 1.071289$. The value is $1.073182$.
2. The quotient is $\frac{2n + 1}{2n + 3} z = \frac{(n + 1/2)(n + 1)}{(n + 3/2)(n + 1)} z$. So $a = \frac12$, $b = 1$, $c = \frac32$.
3. Not of the form with three parameters. The quotient is $\frac{n^2 + 1}{(n + 1)^2 + 1} z = \frac{(n + i)(n - i)(n + 1)}{(n + 1 + i)(n + 1 - i)(n + 1)} z$. It has three factors above, and below it has two factors besides $n + 1$. So the series is ${}_3F_2(i, -i, 1; 1 + i, 1 - i; z)$ in the notation of @def:hygf-general.
:::

::: answer chk:hygf-series
1. $\frac{\Gamma(4) \Gamma(1)}{\Gamma(2) \Gamma(3)} = \frac{6}{2} = 3$.
2. For $\operatorname{Re} c > 3$. The size of the terms is $n^{2 - \operatorname{Re} c}$ by @eq:hygf-coefficient-size, on the whole circle $|z| = 1$.
3. @eq:hygf-raise-b writes it with $F(a, \frac12; 2; z)$ and $F(a + 1, \frac12; 3; z)$. For both of them $\operatorname{Re} c > \operatorname{Re} b > 0$.
:::

::: answer chk:hygf-transformations
1. The first term is $1$, and the quotient is $\frac{(k - 10)(k - 5)}{(k + 1)(k + 1)}$. So the sum is $F(-5, -10; 1; 1) = \frac{(11)_5}{5!} = 3003 = \binom{15}{5}$.
2. Here $c - a - b = -\frac32$. The power is $(1 - x)^{-3/2}$, and the factor is $\frac{\Gamma(1/2) \Gamma(3/2)}{\Gamma(1)^2} = \frac\pi2$.
3. $\ln 2 = F(1, 1; 2; -1) = \frac12 F(1, 1; 2; \frac12) = \sum_{n \ge 0} \frac{1}{(n + 1) \, 2^{n+1}}$.
:::

::: answer chk:hygf-ode
1. $z (1 - z) w'' + (1 - 2z) w' - \frac14 w = 0$. Both exponents at 0 are 0. So $F$ is one solution, up to a factor the only holomorphic one, and the second solution contains $\ln z$.
2. The coefficient is $\frac{ab}{c} \big( (b - a) + (a + 1) - (b + 1) \big) = 0$.
3. $F(1, \frac12; \frac12; z) = \frac{1}{1 - z}$ and $z^{1/2} F(\frac32, 1; \frac32; z) = \frac{\sqrt z}{1 - z}$.
:::

::: answer chk:hygf-connection
1. $\frac\pi2 \cdot \frac{\Gamma(1) \Gamma(1)}{\Gamma(3/2) \Gamma(1/2)} = 1$, and this is $\int_0^{\pi/2} \cos \varphi \, d\varphi$. The theorem does not apply, because $c - a - b = 1$ is an integer.
2. By @eq:hygf-connection-infinity the smaller parameter $\frac13$ gives the leading term $\frac{\Gamma(2) \Gamma(2/3)}{\Gamma(1) \Gamma(5/3)} \, x^{-1/3} = \frac32 \, x^{-1/3}$.
3. The constant is $-(2 \psi(1) + 2 \gamma) = 0$. The closed form gives $-\frac{\ln(1 - x)}{x} + \ln(1 - x) = -\frac{(1 - x) \ln(1 - x)}{x} \to 0$.
:::

::: answer chk:hygf-quadratic
1. For the modulus $0.8$ the complementary modulus is $0.6$, and $k = \frac{1 - 0.6}{1 + 0.6} = \frac14$. So $K(0.8) = \frac54 \, K(\frac14)$.
2. The left side is $1 + \frac x2 + \frac{x^2}{3} + \cdots$ with $x = 4z - 8z^2 + \cdots$, so its coefficients are $2$ and $-4 + \frac{16}{3} = \frac43$. The right side is $(1 + 2z + z^2)(1 + \frac{z^2}{3} + \cdots)$, and it has the same coefficients.
3. $1 + 2 e^{-\pi} + 2 e^{-4\pi} = 1.086434811$. The rest is $2 e^{-9\pi} + \cdots \approx 1.1 \cdot 10^{-12}$.
:::

::: answer chk:hygf-confluent
1. $\operatorname{erf} x = \frac{2x}{\sqrt\pi} \, e^{-x^2} M(1, \frac32, x^2) = \frac{2x}{\sqrt\pi} \, e^{-x^2} \big( 1 + \frac{2x^2}{3} + \frac{4x^4}{15} + \cdots \big)$.
2. $M(2, 5, -x) = e^{-x} M(3, 5, x)$, so the leading term is $\frac{\Gamma(5)}{\Gamma(3)} \, x^{-2} = \frac{12}{x^2}$.
3. It ends if $a - c + 1$ is in $\{0, -1, -2, \dots\}$. Then $(1 + t)^{c - a - 1}$ is a polynomial, and the integral in @eq:hygf-kummer-u is a finite sum of gamma integrals. For $a - c + 1 = 0$ it is $U = z^{-a}$.
:::

::: answer chk:hygf-barnes
1. For $0 < \delta < 2$. The poles of the first set are $-2, -3, \dots$. The text takes $\delta < 1$.
2. The path is a vertical line to the left of 0. The residue of $\Gamma(-s) \, x^s$ at $n$ is $-\frac{(-x)^n}{n!}$. We move the path to the right, and the minus sign disappears because the poles are on the right of the path.
3. In @eq:hygf-barnes-lemma let $a = c = 1$ and $b = d = 2$. The integral is $2 \pi \, \frac{\Gamma(2) \Gamma(3)^2 \Gamma(4)}{\Gamma(6)} = 2 \pi \cdot \frac{24}{120} = \frac{2\pi}{5}$.
:::

::: answer chk:hygf-saalschutz
1. With $n = k + 1$ the first term is 1 and the quotient is $\frac{(k + 1)^2}{(k + 2)^2} = \frac{(k + 1)^3}{(k + 2)^2 (k + 1)}$. So the sum is ${}_3F_2(1, 1, 1; 2, 2; 1)$.
2. For $z = -4$ it takes $\frac{1}{1 - z} = 0.2$. For $z = 2 + i$ it takes $\frac1z$ with the absolute value $0.447$. For $z = 0.9 + 0.1i$ it takes $1 - z$ with the absolute value $0.141$.
3. For fixed $k$ we have $\frac{(-n)_k}{(1 + a + b - c - n)_k} \to 1$. By $\frac{(x)_n}{(y)_n} \sim \frac{\Gamma(y)}{\Gamma(x)} n^{x - y}$ the right side tends to $\frac{\Gamma(c) \Gamma(c - a - b)}{\Gamma(c - a) \Gamma(c - b)}$, which is Gauss's value. For a proof one must still show that the limit and the sum may be exchanged.
:::

::: answer chk:hygf-link-q-vandermonde
1. The left side is $\binom31_q = 1 + q + q^2$. On the right the term $j = 0$ is $\binom11_q = 1$, and the term $j = 1$ is $q \binom21_q = q (1 + q)$.
2. $\binom31_2 = 1 + 2 + 4 = 7$.
:::

## Solutions

::: solution exr:hygf-arctan
1. The series is $\frac12 \operatorname{Log} \frac{1 + z}{1 - z} = z \sum \frac{z^{2n}}{2n + 1}$. The quotient of two terms is $\frac{2n + 1}{2n + 3} z^2 = \frac{(n + 1/2)(n + 1)}{(n + 3/2)(n + 1)} z^2$. With $ix$ in place of $z$ the series becomes $i \sum \frac{(-1)^n x^{2n+1}}{2n + 1} = i \arctan x$. So $\arctan x = x \, F(\frac12, 1; \frac32; -x^2)$ for $|x| < 1$, and by the identity theorem for all real $x$.
2. For $z = \frac13$ we have $\frac{1 + z}{1 - z} = 2$. So $\ln 2 \approx \frac23 \big( 1 + \frac{1}{27} + \frac{1}{405} + \frac{1}{5103} \big) = 0.6931348$. The error is $-1.2 \cdot 10^{-5}$.
3. We use @eq:hygf-pfaff for $F(1, \frac12; \frac32; -x^2)$. The new variable is $\frac{-x^2}{-x^2 - 1} = \frac{x^2}{1 + x^2}$, so $\arctan x = \frac{x}{1 + x^2} F(1, 1; \frac32; \frac{x^2}{1 + x^2})$. The coefficients are $\frac{n!}{(3/2)_n}$ with $(\frac32)_n = \frac{3 \cdot 5 \cdots (2n + 1)}{2^n} = \frac{(2n + 1)!}{4^n \, n!}$. For $x = \frac12$ this is $0.4 \big( 1 + \frac23 \cdot 0.2 + \frac{8}{15} \cdot 0.04 + \frac{16}{35} \cdot 0.008 \big) = 0.463330$, and the value is $0.463648$.
:::

::: solution exr:hygf-derivative
1. For $|z| < 1$ we differentiate each term. The coefficient of $z^m$ in the derivative is $\frac{(a)_{m+1} (b)_{m+1}}{(c)_{m+1} \, m!}$, and $(a)_{m+1} = a \, (a + 1)_m$. This gives the formula, and the identity theorem extends it. After $n$ steps, $F^{(n)}(a, b; c; z) = \frac{(a)_n (b)_n}{(c)_n} F(a + n, b + n; c + n; z)$.
2. $\frac{dK}{dk} = \frac\pi2 \cdot \frac14 \cdot 2k \, F(\frac32, \frac32; 2; k^2) = \frac{\pi k}{4} F(\frac32, \frac32; 2; k^2)$.
:::

::: solution exr:hygf-erf
1. $\int_0^x e^{-t^2} \, dt = \sum \frac{(-1)^n x^{2n+1}}{n! \, (2n + 1)}$, and $\frac{(1/2)_n}{(3/2)_n} = \frac{1/2}{n + 1/2} = \frac{1}{2n + 1}$.
2. In the same way the integral is $x \, M(\frac12, \frac32, x^2)$. By @eq:hygf-m-asymptotic it behaves like $x \cdot \frac{\Gamma(3/2)}{\Gamma(1/2)} \, e^{x^2} (x^2)^{-1} = \frac{e^{x^2}}{2x}$.
:::

::: solution exr:hygf-incomplete
1. We integrate the series of $t^{a-1} e^{-t}$ term by term: $\gamma(a, x) = \sum \frac{(-1)^n x^{a+n}}{n! \, (a + n)}$, and $\frac{(a)_n}{(a + 1)_n} = \frac{a}{a + n}$. The second form is Kummer's transformation.
2. In $\Gamma(a, x) = \int_x^\infty s^{a-1} e^{-s} \, ds$ let $s = x (1 + t)$. This gives $x^a e^{-x} \int_0^\infty e^{-xt} (1 + t)^{a-1} \, dt = x^a e^{-x} \, U(1, a + 1, x)$. By @eq:hygf-u-asymptotic
$$ \Gamma(a, x) \sim x^{a-1} e^{-x} \sum_{n=0}^{\infty} (1 - a)_n (-x)^{-n} = x^{a-1} e^{-x} \Big( 1 + \frac{a - 1}{x} + \frac{(a - 1)(a - 2)}{x^2} + \cdots \Big) . $$
:::

::: solution exr:hygf-legendre-poly
1. Let $t = \frac{1 - x}{2}$ and $P_n(x) = w(t)$. Then $1 - x^2 = 4t (1 - t)$, $P_n' = -\frac12 w'$ and $P_n'' = \frac14 w''$. Legendre's equation @eq:frob-legendre with $\lambda = n (n + 1)$ becomes $t (1 - t) w'' + (1 - 2t) w' + n (n + 1) w = 0$. This is @eq:hygf-ode for $a = -n$, $b = n + 1$, $c = 1$. By @prop:hygf-ode, $w$ is a multiple of $F(-n, n + 1; 1; t)$, and at $t = 0$ both are 1, because $P_n(1) = 1$.
2. $P_n(-1) = F(-n, n + 1; 1; 1) = \frac{(-n)_n}{(1)_n} = (-1)^n$.
3. For $x > -1$ we use @eq:hygf-pfaff with $1 - t = \frac{1 + x}{2}$ and $\frac{t}{t - 1} = \frac{x - 1}{x + 1}$:
$$ P_n(x) = \Big( \frac{1 + x}{2} \Big)^n F \Big( -n, -n; 1; \frac{x - 1}{x + 1} \Big) = \Big( \frac{1 + x}{2} \Big)^n \sum_{k=0}^{n} \binom nk^2 \Big( \frac{x - 1}{x + 1} \Big)^k . $$
Both sides of the claim are polynomials, so it holds for all $x$.
:::

::: solution exr:hygf-hermite
The polynomial $y = H_{2n}$ satisfies $y'' - 2xy' + 4ny = 0$ (@exr:frob-hermite-recurrence), and it is even. So $y = w(u)$ with $u = x^2$ and a polynomial $w$. From $y' = 2x w'$ and $y'' = 2w' + 4u w''$ we get $u w'' + (\frac12 - u) w' + n w = 0$. This is @eq:hygf-kummer-equation with $a = -n$, $c = \frac12$. The recurrence $(k + 1)(k + c) u_{k+1} = (k + a) u_k$ shows that each solution that is holomorphic at 0 is a multiple of $M(-n, \frac12, u)$. The factor is $H_{2n}(0)$. This is the derivative of order $2n$ of $e^{-x^2}$ at 0, so it is $(2n)!$ times the coefficient $\frac{(-1)^n}{n!}$ of $x^{2n}$.

The polynomial $H_{2n+1}$ is odd, so it is $x \, w(x^2)$. The equation $y'' - 2xy' + (4n + 2) y = 0$ becomes $u w'' + (\frac32 - u) w' + n w = 0$. So $w = w(0) \, M(-n, \frac32, u)$, and $w(0) = H_{2n+1}'(0)$. We have $H_{2n+1} = -e^{x^2} g$, where $g$ is the derivative of order $2n + 1$ of $e^{-x^2}$, and $g(0) = 0$. So
$$ H_{2n+1}'(0) = -g'(0) = -\frac{(-1)^{n+1} (2n + 2)!}{(n + 1)!} = (-1)^n \, \frac{2 (2n + 1)!}{n!} . $$
:::

::: solution exr:hygf-powers
1. Let $z = \sinh t$, $s = -\sinh^2 t$ and $y(t) = F(a, -a; \frac12; s)$. Then $(\frac{ds}{dt})^2 = 4 \sinh^2 t \cosh^2 t = -4s (1 - s)$ and $\frac{d^2 s}{dt^2} = -2 (\cosh^2 t + \sinh^2 t) = -2 (1 - 2s)$. So
$$ y'' = -4 \Big( s (1 - s) F'' + \big( \tfrac12 - s \big) F' \Big) = -4 \cdot (-a^2) \, F = 4a^2 y , $$
by @eq:hygf-ode with $a + b + 1 = 1$. Also $y(0) = 1$ and $y'(0) = 0$. So $y = \cosh 2at = \frac12 (e^{2at} + e^{-2at})$, and $e^{\pm t} = \sqrt{1 + z^2} \pm z$.
2. The same computation with $s = \sin^2 \varphi$ gives $y'' = 4ab \, y = -4a^2 y$, so $y = \cos 2a\varphi$. For $|\varphi| < \frac\pi2$ the variable $s$ is in $[0, 1)$.
3. We take $a = n$ and $\frac\varphi2$ in place of $\varphi$, with $\sin^2 \frac\varphi2 = \frac{1 - \cos \varphi}{2}$. This proves the formula for $|\varphi| < \pi$. Both sides are holomorphic functions of $\varphi \in \mathbb{C}$, since $F$ is a polynomial here. So the formula holds for all $\varphi$. For $n = 3$ the polynomial is $1 - 18s + 48s^2 - 32s^3$ with $s = \frac{1 - x}{2}$, and this is $4x^3 - 3x$ for $x = \cos \varphi$.
:::

::: solution exr:hygf-ellipse
1. As in @sec:hygf-opening, the binomial series gives $\sqrt{1 - k^2 \sin^2 \varphi} = \sum \frac{(-1/2)_n}{n!} k^{2n} \sin^{2n} \varphi$. The integral of $\sin^{2n} \varphi$ is $\frac\pi2 \cdot \frac{(1/2)_n}{n!}$. So $E(k) = \frac\pi2 F(-\frac12, \frac12; 1; k^2)$.
2. We use @thm:hygf-quadratic with $a = -\frac12$, $b = \frac12$ and $z = h$. We have $1 + h = \frac{2\alpha}{\alpha + \beta}$ and
$$ \frac{4h}{(1 + h)^2} = \frac{4 (\alpha - \beta)}{\alpha + \beta} \cdot \frac{(\alpha + \beta)^2}{4 \alpha^2} = \frac{\alpha^2 - \beta^2}{\alpha^2} = e^2 . $$
So $F(-\frac12, \frac12; 1; e^2) = (1 + h)^{-1} F(-\frac12, -\frac12; 1; h^2)$, and $\frac{2 \pi \alpha}{1 + h} = \pi (\alpha + \beta)$.
3. Here $h^2 = \frac19$, and $3 \pi \big( 1 + \frac14 \cdot \frac19 + \frac{1}{64} \cdot \frac{1}{81} + \frac{1}{256} \cdot \frac{1}{729} \big) = 9.6884459$. The value is $9.6884482$. For $\beta \to 0$ we have $h \to 1$. By @thm:hygf-gauss the function is continuous at 1, with the value $\frac4\pi$ of @ex:hygf-gauss-values. So the length tends to $\pi \alpha \cdot \frac4\pi = 4\alpha$. The ellipse becomes a segment of length $2\alpha$, passed twice.
:::

::: solution exr:hygf-kummer-sum
Let $c = a - b + 1$.

1. We write the value as $F(b, a; c; -1)$. Then $c - a = 1 - b$, and Euler's integral converges. With $u = t^2$ it is
$$ \frac{\Gamma(c)}{\Gamma(a) \Gamma(1 - b)} \int_0^1 t^{a-1} (1 - t^2)^{-b} \, dt = \frac{\Gamma(c)}{\Gamma(a) \Gamma(1 - b)} \cdot \frac12 \cdot \frac{\Gamma(\frac a2) \, \Gamma(1 - b)}{\Gamma(\frac a2 - b + 1)} . $$
Now $\frac12 \Gamma(\frac a2) = \frac1a \Gamma(\frac a2 + 1)$ and $a \Gamma(a) = \Gamma(a + 1)$.
2. The duplication formula (@thm:gz-duplication) says $\Gamma(a + 1) = \frac{2^a}{\sqrt\pi} \, \Gamma(\frac{a+1}{2}) \, \Gamma(\frac a2 + 1)$. So the result of part 1 has the form @eq:hygf-kummer-sum. First we fix $a$ with $\operatorname{Re} a > 0$. By part 2 of @thm:hygf-continuation, both sides are holomorphic in $b$ on the plane without $a + 1, a + 2, \dots$. They agree for $\operatorname{Re} b < 1$, so they agree for all these $b$. Then we fix $b$. Both sides are holomorphic in $a$ on the plane without $b - 1, b - 2, \dots$, and they agree for $\operatorname{Re} a > 0$.
3. The sum is $F(-n, -n; 1; -1) = \frac{\sqrt\pi \; 2^n}{\Gamma(\frac{1 - n}{2}) \, \Gamma(\frac n2 + 1)}$. For odd $n$ this is 0. For $n = 2m$ the reflection formula gives $\Gamma(\frac12 - m) = \frac{(-1)^m \pi}{\Gamma(m + 1/2)}$, and the sum is $(-1)^m \, \frac{4^m (1/2)_m}{m!} = (-1)^m \binom{2m}{m}$.
:::

::: solution exr:hygf-gauss-second
1. Let $c = \frac{a + b + 1}{2}$ and $b' = c - b = \frac{a - b + 1}{2}$. At $z = \frac12$ the variable in @eq:hygf-pfaff is $\frac{z}{z - 1} = -1$, so $F(a, b; c; \frac12) = 2^a F(a, b'; c; -1)$. We have $a - b' + 1 = c$, so @eq:hygf-kummer-sum applies with $b'$ in place of $b$. Since $\frac a2 - b' + 1 = \frac{b + 1}{2}$, this is the claim.
2. $K(\frac{1}{\sqrt2}) = \frac\pi2 F(\frac12, \frac12; 1; \frac12) = \frac{\pi^{3/2}}{2 \, \Gamma(3/4)^2} = 1.8540746773$.
:::

::: solution exr:hygf-binomial
Let $m \ge r$. The first term is $\binom mr$, and the quotient of two terms is $\frac{(k - n)(k + m + 1)}{(k + 1)(k + m - r + 1)}$. By @eq:hygf-vandermonde the sum is
$$ \binom mr F(-n, m + 1; m - r + 1; 1) = \binom mr \, \frac{(-r)_n}{(m - r + 1)_n} . $$
For $n > r$ it is 0. For $n \le r$ we have $(-r)_n = \frac{(-1)^n r!}{(r - n)!}$ and $(m - r + 1)_n = \frac{(m - r + n)!}{(m - r)!}$, and the sum is $\frac{(-1)^n m!}{(r - n)! \, (m - r + n)!} = (-1)^n \binom{m}{r - n}$.

For $m < r$ the quotient cannot be used, because some terms are 0. But $\binom{m + k}{r}$ and $\binom{m}{r - n}$ are polynomials in $m$. For fixed $n$ and $r$ both sides are polynomials in $m$ that agree for all $m \ge r$, so they agree for all $m$.
:::

::: solution exr:hygf-wronskian
1. By @lem:gmfn-parameter we can differentiate under the integral: $U'(a, c, z) = -\frac{1}{\Gamma(a)} \int_0^\infty e^{-zt} t^a (1 + t)^{c-a-1} \, dt = -\frac{\Gamma(a + 1)}{\Gamma(a)} U(a + 1, c + 1, z)$. From the series, $M' = \frac ac M(a + 1, c + 1, z)$.
2. Let $W = MU' - M'U$. Then $z W' = M \cdot zU'' - zM'' \cdot U = (z - c) W$ by @eq:hygf-kummer-equation. So $W = C z^{-c} e^z$. As $x \to \infty$, @thm:hygf-confluent-asymptotic gives
$$ M' U \sim \frac ac \cdot \frac{\Gamma(c + 1)}{\Gamma(a + 1)} \, e^x x^{a-c} \cdot x^{-a} = \frac{\Gamma(c)}{\Gamma(a)} \, e^x x^{-c} , \qquad M U' \sim -\frac{\Gamma(c)}{\Gamma(a)} \, a \, e^x x^{-c-1} . $$
So $C = -\frac{\Gamma(c)}{\Gamma(a)}$.
3. The Wronskian is not 0, so $w = \alpha M + \beta U$ on $(0, \infty)$. We multiply by $e^{-x} x^{c-a}$ and let $x \to \infty$. The term with $U$ tends to 0, and the term with $M$ tends to $\alpha \frac{\Gamma(c)}{\Gamma(a)}$. So $\alpha = 0$.
:::

::: solution exr:hygf-legendre-relation
We write $K, E$ for the values at $k$ and $K', E'$ for the values at $k'$. Here the prime is not a derivative.

1. Differentiation under the integral gives
$$ \frac{dE}{dk} = -\int_0^{\pi/2} \frac{k \sin^2 \varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} \, d\varphi = \frac1k \int_0^{\pi/2} \frac{(1 - k^2 \sin^2 \varphi) - 1}{\sqrt{1 - k^2 \sin^2 \varphi}} \, d\varphi = \frac{E - K}{k} . $$
For $K$ we use the third formula of @eq:hygf-neighbors with $a = b = \frac12$, $c = 1$ and $z = k^2$. Then $\theta = \frac k2 \frac{d}{dk}$. We multiply by $\frac\pi2$ and get $\frac12 E = k'^2 \cdot \frac k2 \frac{dK}{dk} + \frac12 k'^2 K$.
2. Since $\frac{dk'}{dk} = -\frac{k}{k'}$, part 1 at $k'$ gives $\frac{dE'}{dk} = -\frac{k (E' - K')}{k'^2}$ and $\frac{dK'}{dk} = -\frac{E' - k^2 K'}{k k'^2}$. The derivative of the left side, times $k k'^2$, is
$$ \begin{aligned} & k'^2 (E - K) K' - E (E' - k^2 K') - k^2 (E' - K') K + E' (E - k'^2 K) \\ & \quad - (E - k'^2 K) K' + K (E' - k^2 K') . \end{aligned} $$
The coefficient of $EK'$ is $k'^2 + k^2 - 1 = 0$, and that of $E'K$ is $-k^2 - k'^2 + 1 = 0$. The coefficient of $KK'$ is $-k'^2 + k^2 + k'^2 - k^2 = 0$, and $EE'$ cancels.
3. The left side is $(E - K) K' + E' K$. As $k \to 0$ we have $E - K = O(k^2)$ from the series, and $K' = O(|\ln k|)$ by @eq:hygf-k-logarithm. So the first term tends to 0. Also $E' \to E(1) = 1$ and $K \to \frac\pi2$.
4. For $k = k'$ the relation is $2EK - K^2 = \frac\pi2$. So $E(\frac{1}{\sqrt2}) = \frac{\pi/2 + K^2}{2K} = 1.3506438810$.
:::

::: solution exr:hygf-cubes
1. Let $P = T_C(k)$. For each integer $m$ we have $\frac{1}{m!} = \frac{m + 1}{(m + 1)!}$, also for negative $m$. So $T_c(k) = (C + k)(C - k) P$. In the same way $(a + k + 1)(b + k + 1)(C + k + 1) \, T_C(k + 1) = -(a - k)(b - k)(C - k) P$. This gives $G(k + 1) = \frac12 (a - k)(b - k)(C - k) P$ and
$$ G(k + 1) - G(k) = \tfrac12 P \big( (a - k)(b - k)(C - k) + (a + k)(b + k)(C + k) \big) = P \big( abC + k^2 (a + b + C) \big) . $$
The left side of the claim is $P$ times $C (a + C)(b + C) - (a + b + C)(C^2 - k^2)$, and this is $abC + k^2 (a + b + C)$ too.
2. We sum over all $k \in \mathbb{Z}$. Only finitely many $G(k)$ are not 0, so the right side gives 0. For $S_c = \sum_k T_c(k)$ this says $S_C = \frac{a + b + C}{C (a + C)(b + C)} \, S_c$. The formula in the claim satisfies the same recurrence. For $c = 0$ only the term $k = 0$ remains. It is $\frac{1}{(a!)^2 (b!)^2}$, and the formula gives the same.
3. For $a = b = c = n$ we have $T_n(k) = \frac{(-1)^k}{((2n)!)^3} \binom{2n}{n + k}^3$. So $\sum_k (-1)^k \binom{2n}{n + k}^3 = \frac{(3n)!}{(n!)^3}$. With $n + k$ in place of $k$ the sign changes by $(-1)^n$.
:::

::: solution exr:hygf-triangle
We have $c - a - b = \mu$, $a - b = \nu$ and $1 - c = \lambda$, and all three are in $(0, 1)$. Also $0 < b < a < c < 1$, because $c - a = \frac12 (1 - \lambda + \mu - \nu) > 0$.

1. *No zeros.* Euler's integral writes $f(z)$ as a positive constant times $\int_0^1 t^{b-1} (1 - t)^{c-b-1} (1 - zt)^{-a} \, dt$. For $z \in \mathbb{H}$ the argument of $(1 - zt)^{-a}$ is between $0$ and $\pi a < \pi$. So $\operatorname{Im} f > 0$ on $\mathbb{H}$, and $\arg f$ is in $(0, \pi a)$. On $(-\infty, 1)$ the integrand is positive, so $f > 0$. *Limits.* At points of $(-\infty, 1)$ the function $f$ is holomorphic. At 1 the limit $C_1 > 0$ comes from @eq:hygf-connection-one, since $\mu > 0$. At $x > 1$ all functions in @eq:hygf-connection-infinity have continuous limits. The limit of $f$ there is not 0: for $\frac1x < t < 1$ the integrand has a limit with the argument $\pi a$, so by Fatou's lemma the imaginary part of the limit is positive. The function $g$ is $z^\lambda$ times a function of the same type, with the parameters $a + \lambda$, $b + \lambda$, $1 + \lambda$ and the same $\mu$ and $\nu$. So it has continuous limits too, and $g(0) = 0$. *Infinity.* Since $b < a$, the second term of @eq:hygf-connection-infinity is the larger one. For $z \in \mathbb{H}$ we have $z^\lambda = e^{i\pi\lambda} (-z)^\lambda$. So $f \sim B (-z)^{-b}$ and $g \sim e^{i\pi\lambda} B' (-z)^{-b}$ with
$$ B = \frac{\Gamma(c) \Gamma(\nu)}{\Gamma(a) \Gamma(c - b)} > 0 , \qquad B' = \frac{\Gamma(2 - c) \Gamma(\nu)}{\Gamma(a - c + 1) \Gamma(1 - b)} > 0 , $$
and $s(z) \to s(\infty) = e^{i\pi\lambda} \frac{B'}{B}$.

2. Let $W = fg' - f'g$. From @eq:hygf-ode, $\frac{W'}{W} = -\frac{c - (a + b + 1) z}{z (1 - z)} = -\frac cz - \frac{\mu - 1}{1 - z}$. So $W$ is a constant times $z^{-c} (1 - z)^{\mu - 1}$, and the limit $z \to 0$ gives the constant $1 - c = \lambda$. Hence
$$ s'(z) = \frac{W}{f^2} = \frac{\lambda \, z^{-c} (1 - z)^{\mu - 1}}{f(z)^2} . $$
On $(0, 1)$ this is positive. So $s$ increases from $0$ to $s(1)$, and the image is the segment between them. For $z = -r$ with $r > 0$ and $\arg z = \pi$ we have $s = e^{i\pi\lambda} \rho(r)$ with a real function $\rho$, and the formula for $s'$ gives $\rho'(r) > 0$. So the image of $(-\infty, 0)$ is the segment from $0$ to $s(\infty)$, on the ray with the angle $\pi\lambda$.

3. *A circle.* On $(1, \infty)$ the equation has the real solutions $G_1 = F(a, b; 1 - \mu; 1 - z)$ and $H = (z - 1)^\mu F(c - a, c - b; 1 + \mu; 1 - z)$. Since $1 - \mu > b > 0$, Euler's integral shows $G_1 > 0$. On $\mathbb{H}$ the functions $f$ and $g$ are independent combinations of $G_1$ and $H$ with complex constants. So $s$ is a Möbius transformation of the real function $\frac{H}{G_1}$. The derivative of $\frac{H}{G_1}$ is a Wronskian divided by $G_1^2$, so it has one sign. By @thm:conf-circles the image is an arc of a circle or a segment, and $s$ is one to one on $(1, \infty)$. *The turn.* For $x > 1$ the limit of $\arg(1 - z)$ from $\mathbb{H}$ is $-\pi$. So $\arg s'(x) = \pi (1 - \mu) - 2 \arg f(x)$. At $x = 1$ we have $\arg f = 0$. As $x \to \infty$, $\arg f$ tends to $\pi b$, because $f \sim B (-z)^{-b}$ and $\arg f$ stays in $[0, \pi a]$. So the direction goes from $\pi (1 - \mu)$ to
$$ \pi (1 - \mu) - 2 \pi b = \pi (\lambda + \nu) . $$
The tangent turns by $-2\pi b = -\pi (1 - \lambda - \mu - \nu)$. This is not 0, so the image is not a segment.

4. *The boundary curve.* Let $\Gamma$ be the image of the real line with the point $\infty$. It consists of the segment from $0$ to $s(1)$, the arc from $s(1)$ to $s(\infty)$, and the segment back to $0$. Along the arc the direction is in $[\pi (\lambda + \nu), \pi (1 - \mu)]$, which is a part of $(0, \pi)$. So $\operatorname{Im} s$ increases along the arc from $0$ to $\operatorname{Im} s(\infty) =: h$. In the same way the direction minus $\pi\lambda$ is in $(0, \pi)$. So $\operatorname{Im}(e^{-i\pi\lambda} s)$ increases to its value $0$ at $s(\infty)$, and the arc is to the right of the second segment. Let $T$ be the region with $0 < \operatorname{Im} w < h$ between the second segment and the arc. A horizontal ray to the right from a point of $T$ crosses $\Gamma$ once, on the arc and upward. From other points $w \notin \Gamma$ at a height in $(0, h)$ it crosses $\Gamma$ twice in opposite directions, or never. So $n(\Gamma, w) = 1$ for $w \in T$ and $n(\Gamma, w) = 0$ for these other points. At the other heights the index is 0 too, since it is locally constant.

*The count.* Let $\phi$ be a Möbius transformation of the unit disc onto $\mathbb{H}$, and $S = s \circ \phi$. By part 1, $S$ is continuous on the closed disc, and it runs through $\Gamma$ on the circle. Let $w \notin \Gamma$. For $r$ close to 1 the image of the circle $|\zeta| = r$ has the same index with respect to $w$ as $\Gamma$. By @eq:argp-winding this index is the number of solutions of $S(\zeta) = w$ with $|\zeta| < r$. So $s$ takes each value in $T$ exactly once, and no value outside $T \cup \Gamma$. It takes no value on $\Gamma$ either. Otherwise, by the open mapping theorem (@thm:argp-open-mapping), it takes all values near this point, and some of them are outside $T \cup \Gamma$.

*The angles.* At $s(0) = 0$ the angle is $\pi\lambda$. At $s(1)$ the direction changes from $0$ to $\pi (1 - \mu)$, so the interior angle is $\pi\mu$. At $s(\infty)$ it changes from $\pi (\lambda + \nu)$ to $\pi (1 + \lambda)$, so the interior angle is $\pi\nu$.
:::

::: solution exr:hygf-apery
1. The quotient $\frac{\lambda(n, k + 1)}{\lambda(n, k)}$ is $\frac{(n - k)^2 (n + k + 1)^2}{(k + 1)^4}$. So $u_n = {}_4F_3(-n, -n, n + 1, n + 1; 1, 1, 1; 1)$.
2. Let $N = 2n + 1$ and $p = 34n^3 + 51n^2 + 27n + 5$. For $k = 0$ all three $\lambda$ are 1, and both sides are $-4N^3$. Let $1 \le k \le n + 1$ and $P = \Big( \frac{(n + k - 1)!}{(k!)^2 \, (n + 1 - k)!} \Big)^2$. Then
$$ \begin{aligned} \lambda(n + 1, k) &= P (n + k)^2 (n + k + 1)^2 , & \lambda(n, k) &= P (n + k)^2 (n + 1 - k)^2 , \\ \lambda(n - 1, k) &= P (n - k)^2 (n + 1 - k)^2 , & \lambda(n, k - 1) &= P k^4 . \end{aligned} $$
What remains is an identity between polynomials. Let $u = n (n + 1)$, $x = u + k^2$ and $v = u - k^2 + k$. Then
$$ (n + k)(n + k + 1) = x + Nk , \quad (n - k)(n + 1 - k) = x - Nk , \quad (n + k)(n + 1 - k) = v , \quad N^2 = 4u + 1 , $$
$$ (n + 1)^3 + n^3 = N (u + 1) , \qquad (n + 1)^3 - n^3 = 3u + 1 , \qquad p = N (17u + 5) . $$
So the left side, divided by $PN$, is $(u + 1)(x^2 + N^2 k^2) + 2 (3u + 1) xk - (17u + 5) v^2$. The right side, divided by $PN$, is $4 (2k^2 + k - N^2) v^2 - 4 (2k^2 - 3k + 1 - N^2) k^4$. If we put in $x$, $v$ and $N^2$, both are
$$ -16u^3 + (40k^2 - 28k - 4) u^2 - (16k^4 - 40k^3 + 8k) u - 4k^4 + 12k^3 - 4k^2 . $$
3. We sum over $k$ from 0 to $n + 1$. On the right remains $B(n, n + 1) - B(n, -1) = 0$. From $u_0 = 1$ and $u_1 = 5$ we get $8u_2 = 117 \cdot 5 - 1$, so $u_2 = 73$. Then $27 u_3 = 535 \cdot 73 - 8 \cdot 5$ gives $u_3 = 1445$, and $64 u_4 = 1463 \cdot 1445 - 27 \cdot 73$ gives $u_4 = 33001$.
4. Let $r_n = \frac{u_{n+1}}{u_n}$. Then $r_n = \frac{p}{(n + 1)^3} - \frac{n^3}{(n + 1)^3} \cdot \frac{1}{r_{n-1}}$. For $n \ge 1$ we have $p - 14 (n + 1)^3 = 20n^3 + 9n^2 - 15n - 9 > 0$. Since $r_0 = 5$, induction gives $r_n \ge 5$ for all $n$. The number $r = (1 + \sqrt2)^4 = 17 + 12 \sqrt2$ satisfies $r = 34 - \frac1r$. We subtract the two equations:
$$ |r_n - r| \le \varepsilon_n + \Big| \frac{1}{r_{n-1}} - \frac1r \Big| \le \varepsilon_n + \frac{|r_{n-1} - r|}{25} , \qquad \varepsilon_n = \Big| \frac{p}{(n + 1)^3} - 34 \Big| + \Big( 1 - \frac{n^3}{(n + 1)^3} \Big) \frac15 . $$
Here $\varepsilon_n \to 0$. The sequence $r_n$ is bounded, so the upper limit $q$ of $|r_n - r|$ is finite, and $q \le \frac{q}{25}$. Therefore $q = 0$.
:::

::: solution exr:hygf-circle
1. The absolute values are 1 for $z$ and $\frac1z$. They are $2 \sin \frac\varphi2$ for $1 - z$ and $1 - \frac1z$, and $\frac{1}{2 \sin(\varphi/2)}$ for $\frac{z}{z - 1}$ and $\frac{1}{1 - z}$. So one of them is less than 1 for all $\varphi$ except $60^\circ$.
2. The conditions of the table hold, since $a - b = \frac16$ and $c - a - b = \frac{5}{12}$. The function `F` of the package takes $1 - z$ or $1 - \frac1z$ for $15^\circ$, the Taylor series for $60^\circ$, and $\frac{z}{z - 1}$ or $\frac{1}{1 - z}$ for the other angles.

| $\varphi$ | $F(\frac12, \frac13; \frac54; e^{i\varphi})$ |
| --- | --- |
| $15^\circ$ | $1.1875244362 + 0.1549887179 \, i$ |
| $60^\circ$ | $1.0083229402 + 0.1414775747 \, i$ |
| $90^\circ$ | $0.9565006370 + 0.1091537178 \, i$ |
| $120^\circ$ | $0.9260538649 + 0.0735413682 \, i$ |
| $180^\circ$ | $0.9045815178$ |

3. By @eq:hygf-coefficient-size the coefficients are $u_n \approx 0.191 \, n^{-17/12}$. The terms $u_n z^n$ turn, and summation by parts shows that the error after $n$ terms is about $\frac{u_n}{|1 - z|}$. At the five angles this is $10^{-10}$ for a value of $n$ between 2 million and 10 million, which depends on the angle.
:::

::: solution exr:hygf-lean
The step is the formula $(k + 1) \, u_{k+1}(a, b, c) = \frac{ab}{c} \, u_k(a + 1, b + 1, c + 1)$. It follows from $(a)_{k+1} = a \, (a + 1)_k$. In Lean a division by 0 gives 0, so no hypothesis on $c$ is necessary.

```lean
import Mathlib.RingTheory.Polynomial.Pochhammer
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Analysis.SpecialFunctions.OrdinaryHypergeometric

open Polynomial Finset

variable {K : Type*} [Field K] [CharZero K]

/-- The coefficient of `z ^ n` in `F(a, b; c; z)`. -/
noncomputable def u (a b c : K) (n : ℕ) : K :=
  (ascPochhammer K n).eval a * (ascPochhammer K n).eval b /
    ((ascPochhammer K n).eval c * n.factorial)

omit [CharZero K] in
theorem poch_succ (a : K) (n : ℕ) :
    (ascPochhammer K (n + 1)).eval a = a * (ascPochhammer K n).eval (a + 1) := by
  rw [ascPochhammer_succ_left, eval_mul, eval_X, eval_comp, eval_add, eval_X, eval_one]

theorem u_succ (a b c : K) (n : ℕ) :
    u a b c (n + 1) * (n + 1) = a * b / c * u (a + 1) (b + 1) (c + 1) n := by
  have h : (n : K) + 1 ≠ 0 := by exact_mod_cast n.succ_ne_zero
  simp only [u, poch_succ, Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ]
  rw [div_mul_div_comm, ← mul_div_mul_right _ (c * _) h, div_mul_eq_mul_div]
  congr 1 <;> ring

theorem derivative_partial_sum (a b c : K) (n : ℕ) :
    derivative (∑ k ∈ range (n + 1), C (u a b c k) * X ^ k)
      = C (a * b / c) * ∑ k ∈ range n, C (u (a + 1) (b + 1) (c + 1) k) * X ^ k := by
  rw [derivative_sum, sum_range_succ', mul_sum]
  simp only [pow_zero, mul_one, derivative_C, add_zero]
  refine sum_congr rfl fun k _ => ?_
  rw [derivative_C_mul_X_pow, Nat.add_sub_cancel, ← mul_assoc, ← C_mul,
    Nat.cast_succ, u_succ]

omit [CharZero K] in
/-- For `a = -n` the coefficients after the index `n` are 0. -/
theorem u_eq_zero (b c : K) {n k : ℕ} (h : n < k) : u (-(n : K)) b c k = 0 := by
  rw [u, ascPochhammer_eval_neg_natCast_of_lt h, zero_mul, zero_div]
```
:::
