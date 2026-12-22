---
title: Solutions
---

## Check yourself

::: answer chk:anch-opening
1. Choose $\chi(2) = z$. Then $\chi(1) = \chi(4) = z^2$ must be $1$. So $z = 1$ or $z = -1$: there are two functions, $1, 1, 0$ and $1, -1, 0$ at $n = 1, 2, 3$.
2. The conjugates of the values $z^2$ at $4$ for the four rows: $1, -1, 1, -1$.
3. It is negative.
:::

::: answer chk:anch-characters
1. $\varphi(24) = 8$ characters. Each unit $n$ modulo $24$ has $n^2 \equiv 1$, so the values are $0$, $1$ and $-1$.
2. For $\varphi(q) = 1$, so for $q = 1$ and $q = 2$.
3. $\chi(n)^2 = \chi(n^2)$. For $n = 2$ the class of $4$ is not $1$, so the sum is $0$. For $n = 4$ we have $16 \equiv 1$, so the sum is $4$.
:::

::: answer chk:anch-primitive-characters
1. Not $3$: $7 \equiv 1$ modulo $3$, but $\chi(7) \neq 1$. The conductor is $5$. The numbers $n$ prime to $15$ with $n \equiv 1$ modulo $5$ are $1$ and $11$, and $\chi$ is $1$ at both. The conductor is not $1$, because $\chi \neq \chi_0$.
2. $\varphi^*(9) = 9 (1 - \frac13)^2 = 4$, $\varphi^*(16) = 16 \cdot \frac14 = 4$, and $\varphi^*(45) = 4 \cdot 3 = 12$.
3. $\bar\chi$ is always primitive, since the test @eq:anch-induced-test is the same for $\chi$ and $\bar\chi$. But $\chi^2$ is not, for example if the factor modulo $5$ is the Legendre symbol. Its square is principal.
:::

::: answer chk:anch-real
1. $-20 = (-4) \cdot 5$ is one. $20 = 4 \cdot 5$ with $5 \equiv 1 \pmod 4$ is not, and $-12 = 4 \cdot (-3)$ with $-3 \equiv 1 \pmod 4$ is not.
2. $21 \equiv 5 \pmod 8$, so $\chi_{21}(2) = -1$. Next $\chi_{21}(5) = \big( \frac{21}{5} \big) = \big( \frac15 \big) = 1$. Since $21 > 0$, $\chi_{21}(-1) = 1$.
3. All $8$ are real. They are $\chi_0$ and the characters induced from $\chi_D$ with $D = -3, -4, 8, -8, 12, 24, -24$.
:::

::: answer chk:anch-gauss-sums
1. It is $\chi_{12}$, and $12 > 0$. So $g(\chi) = \sqrt{12} = 2 \sqrt3$.
2. The terms for $a$ and $-a$ cancel, since $\chi(-a) = -\chi(a)$ and the cosine is even.
3. If the interval has $N$ integers and only one of the values $1$ and $-1$ is taken, the sum has absolute value at least $N - 1$, because at most one of fewer than $1009$ integers in a row is divisible by $1009$. The bound is $219.7$. So $N \ge 221$ is enough.
:::

::: answer chk:anch-l-functions
1. From the sum: $L(0, \chi) = -\frac16 (1 - 5) = \frac23$. From @eq:anch-l-induced: $L(0, \chi_{-3}) (1 - \chi_{-3}(2)) = \frac13 \cdot 2 = \frac23$.
2. The bound is $\frac{4 |s|}{\sigma x} = \frac4x$ for $s = 1$. So it asks for all $n \le 4 \cdot 10^6$.
3. The residues are $1$ for all $a$, so in the sum with the weights $\chi(a)$ they give $\sum_a \chi(a) = 0$.
:::

::: answer chk:anch-functional
1. At $t = 1$ we get $\theta(1, \chi) = -\theta(1, \chi)$, so $\theta(1, \chi) = 0$. At $s = \frac12$ we get $\xi(\frac12, \chi) = 0$, so $L(\frac12, \chi) = 0$. By @cor:anch-real-root-number this case does not happen.
2. $\xi(1, \chi) = \frac3\pi \Gamma(1) L(1, \chi) = \frac{1}{\sqrt3}$ and $\xi(0, \chi) = \big( \frac3\pi \big)^{1/2} \sqrt\pi \, L(0, \chi) = \sqrt3 \, L(0, \chi)$. They are equal, so $L(0, \chi) = \frac13$.
3. The identity $\sum_r \chi(r) e(\frac{mr}{8}) = \bar\chi(m) g(\chi)$ fails. Here $g(\chi) = 0$, but for $m = 2$ the left side is $\sum_r \chi(r) e(\frac r4) = 4i$.
:::

::: answer chk:anch-zeros
1. $\bar\chi$ is even and primitive too. So they are $0, -2, -4, \dots$
2. $1 - \bar\rho = 0.4 + 7i$ for $L(s, \chi)$, and $\bar\rho = 0.6 - 7i$ and $1 - \rho = 0.4 - 7i$ for $L(s, \bar\chi)$.
3. $\chi_5(2) = -1$, so the zeros come from $2^{s} = -1$. The heights are the odd multiples of $\frac{\pi}{\log 2} = 4.5324$.
:::

::: answer chk:anch-computing
1. Take $N = 60$ and $K = 20$, for example. There are $\varphi(100) = 40$ classes, so about $40 \cdot 80 = 3200$ steps.
2. The zeros of $L(s, \chi)$ are not symmetric about the real axis. Those below it are the conjugates of the zeros of $L(s, \bar\chi)$ above it.
3. It stores integers $h(n)$ with $\chi(n) = e(\frac{h(n)}{m})$. The question is whether $2h(n) \equiv 0 \pmod m$ for all $n$ prime to $q$.
:::

## Exercises

::: solution exr:anch-mod-eight
1. All units have $n^2 \equiv 1$, so $\chi(3), \chi(5) = \pm 1$, and $\chi(7) = \chi(3) \chi(5)$. This gives four functions, and by @thm:anch-count there are four characters. The units $n \equiv 1$ modulo $4$ are $1$ and $5$. So $\chi$ is induced from $4$ if and only if $\chi(5) = 1$. The two characters with $\chi(5) = -1$ are primitive: a smaller modulus would divide $4$. They are $\chi_8$ with $\chi(3) = -1$ and $\chi_{-8}$ with $\chi(3) = 1$.
2. $\chi$ is induced from $8$ if and only if $\chi(9) = 1$, and $9 \equiv 5^2$. So $\chi$ is primitive if and only if $\chi(5)^2 \neq 1$, that is $\chi(5) = \pm i$. Together with $\chi(-1) = \pm 1$ there are four primitive characters.
:::

::: solution exr:anch-values
If $\gcd(n, q) = 1$, then $n^{\varphi(q)} \equiv 1$, so $\chi(n)^{\varphi(q)} = \chi(1) = 1$, and the order of $\chi(n)$ divides $\varphi(q)$. The other values are $0$. For $q = 63 = 9 \cdot 7$ both $\varphi(9)$ and $\varphi(7)$ are $6$. So $n^6 \equiv 1$ modulo $9$ and modulo $7$, and hence modulo $63$. This gives $\chi(n)^6 = 1$. A smaller $m$ does not work, since a character modulo $7$ has the value $e(\frac16)$ at $3$. So $m = 6$, and $\varphi(63) = 36$.
:::

::: solution exr:anch-two-m
Let $\gcd(n, 2m) = 1$ and $n \equiv 1 \pmod m$. Then $n$ is odd, so $n \equiv 1$ modulo $2$ and modulo $m$, and hence modulo $2m$. So $\chi(n) = 1$. By @lem:anch-induced, $\chi$ is induced from the modulus $m$.
:::

::: solution exr:anch-mean-square
Expand the square: $\sum_\chi \sum_{a, b} c_a \bar c_b \, \chi(a) \overline{\chi(b)}$. Terms with $\gcd(b, q) > 1$ are $0$. For the other $b$ the sum over $\chi$ is $\varphi(q)$ if $a = b$ and $0$ otherwise, by @eq:anch-orthogonality-chi. This gives the formula. With $c_a = 1$ for $1 \le a \le N$ and $0$ otherwise, the right side is the number of $a \le N$ prime to $q$, and this is at most $N$. So a sum of length $N$ has the size $\sqrt N$ in the mean.
:::

::: solution exr:anch-primitive-count
1. Möbius inversion gives $\varphi^*(q) = \sum_{d \mid q} \mu(d) \varphi(\frac qd)$. For $q = q_1 q_2$ with coprime factors, each $d \mid q$ is $d_1 d_2$ in one way, and $\mu$ and $\varphi$ are multiplicative. So the sum is a product of the sums for $q_1$ and $q_2$.
2. Only $d = 1$ and $d = p$ count for $q = p^k$. So $\varphi^*(p) = (p - 1) - 1 = p (1 - \frac2p)$, and for $k \ge 2$
$$ \varphi^*(p^k) = p^{k - 1}(p - 1) - p^{k - 2}(p - 1) = p^{k - 2} (p - 1)^2 = p^k \Big( 1 - \frac1p \Big)^2 . $$
The product over the prime powers in $q$ is @eq:anch-primitive-count.
:::

::: solution exr:anch-gauss-induced
Remove the condition $\gcd(n, q) = 1$ with @prop:arf-mobius-sum:
$$ g(\chi) = \sum_{e \mid q} \mu(e) \chi^*(e) \sum_{m \bmod q/e} \chi^*(m) \, e\Big( \frac{m}{q/e} \Big) . $$
A term with $\gcd(e, f) > 1$ is $0$. If $\gcd(e, f) = 1$, then $e \mid r$, and $\frac qe = f \cdot \frac re$. Write $m = m_0 + f j$ with $j$ modulo $\frac re$. The sum of $e(\frac{j}{r/e})$ over $j$ is $0$ unless $e = r$. For $e = r$ the inner sum is $g(\chi^*)$. If $\gcd(r, f) > 1$, there is no such term, and $\chi^*(r) = 0$ too.

So $g(\chi) = 0$ exactly when $r$ is not squarefree or has a common factor with $f$. For $\chi_0$ we have $f = 1$ and $g(\chi^*) = 1$. So $\sum_{\gcd(n, q) = 1} e(\frac nq) = \mu(q)$.
:::

::: solution exr:anch-power-solutions
1. Let $g$ be a primitive root and $\chi(g) = e(\frac{j}{p - 1})$. Then $\chi^k = \chi_0$ means $(p - 1) \mid kj$, that is $\frac{p - 1}{d} \mid j$. This holds for $d$ numbers $j$ modulo $p - 1$.
2. By @eq:anch-orthogonality-chi the number of solutions is
$$ \sum_{x \bmod p} \frac{1}{p - 1} \sum_\chi \chi(x^k) \overline{\chi(a)} = \sum_\chi \overline{\chi(a)} \cdot \frac{1}{p - 1} \sum_x \chi^k(x) = \sum_{\chi^k = \chi_0} \overline{\chi(a)} . $$
The set of these $\chi$ is closed under conjugation, so the bar can be left out. If $\psi(a) \neq 1$ for one of these characters, then replacing $\chi$ by $\psi\chi$ shows that the sum is $0$. Otherwise it is $d$. So the values are $0$ and $d$.
3. Here $d = 4$, so there are $\frac{12}{4} = 3$ classes $a \not\equiv 0$: they are $1$, $2^4 \equiv 3$ and $3^4 \equiv 3^2 = 9$. Also $a \equiv 0$ has the solution $x \equiv 0$.
:::

::: solution exr:anch-jacobi-sum
1. Sort the double sum by $c = a + b$:
$$ g(\chi) g(\psi) = \sum_{a, b} \chi(a) \psi(b) \, e\Big( \frac{a + b}{p} \Big) = \sum_{c \bmod p} e\Big( \frac cp \Big) \sum_{a \bmod p} \chi(a) \psi(c - a) . $$
For $c \neq 0$ put $a = cn$. The inner sum is $\chi(c) \psi(c) J(\chi, \psi)$. For $c = 0$ it is $\psi(-1) \sum_a \chi(a) \psi(a) = 0$. So $g(\chi) g(\psi) = g(\chi\psi) J(\chi, \psi)$. The three characters are primitive, so the absolute value is $\frac{\sqrt p \sqrt p}{\sqrt p}$.
2. There is a character $\chi$ of order $4$, since $4 \mid p - 1$. Then $\chi^2 \neq \chi_0$. The values of $\chi$ are $0, \pm 1, \pm i$, so $J(\chi, \chi) = a + bi$ with integers $a$ and $b$. By part 1, $a^2 + b^2 = p$.
3. The powers of $2$ modulo $13$ are $1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7$. The terms are $\chi(n(1 - n))$, and $n$ and $1 - n$ give the same one.

| $n$ | $2, 12$ | $3, 11$ | $4, 10$ | $5, 9$ | $6, 8$ | $7$ |
|---|---|---|---|---|---|---|
| $n(1 - n)$ modulo $13$ | $11$ | $7$ | $1$ | $6$ | $9$ | $10$ |
| $\chi(n(1 - n))$ | $-i$ | $-i$ | $1$ | $i$ | $1$ | $-1$ |

The sum is $J(\chi, \chi) = 2(-i - i + 1 + i + 1) - 1 = 3 - 2i$, and $9 + 4 = 13$.
:::

::: solution exr:anch-lower-sum
Partial summation with $f(t) = e(\frac tq)$ gives $g(\chi) = S(q) f(q) - \int_0^q S(t) f'(t) \, dt$. Here $S(q) = 0$ and $f'(t) = \frac{2\pi i}{q} e(\frac tq)$. So
$$ \sqrt q = |g(\chi)| \le \frac{2\pi}{q} \int_0^q |S(t)| \, dt \le 2\pi \max_t |S(t)| . $$
:::

::: solution exr:anch-l-one-odd
Here $a = 1$ is the parity, so $\xi(1, \chi) = \frac q\pi L(1, \chi)$ and $\xi(0, \bar\chi) = \big( \frac q\pi \big)^{1/2} \sqrt\pi \, L(0, \bar\chi) = \sqrt q \, L(0, \bar\chi)$. The functional equation at $s = 1$ gives
$$ L(1, \chi) = \frac{\pi}{q} \cdot \frac{g(\chi)}{i \sqrt q} \cdot \sqrt q \, L(0, \bar\chi) = \frac{\pi \, g(\chi)}{iq} \, L(0, \bar\chi) , \qquad L(0, \bar\chi) = - \frac1q \sum_{a = 1}^q a \bar\chi(a) . $$
Since $-\frac1i = i$, this is the formula. For $D < 0$ we have $g(\chi_D) = i \sqrt{|D|}$, so
$$ L(1, \chi_D) = - \frac{\pi}{|D|^{3/2}} \sum_{a = 1}^{|D|} a \, \chi_D(a) . $$
For $D = -7$ the squares modulo $7$ are $1, 2, 4$. The sum is $(1 + 2 + 4) - (3 + 5 + 6) = -7$. So $L(1, \chi_{-7}) = \frac{\pi}{\sqrt7} = 1.187410\ldots$
:::

::: solution exr:anch-negative-values
Let the primitive character $\chi^*$ modulo $f$ induce $\chi$. It has the same parity. Use @eq:anch-l-induced.

1. The finite product has no pole, so for $f > 1$ it is enough that $L(-n, \chi^*) = 0$. This is part 2 of @prop:anch-zeros for $n \ge 1$, and for $n = 0$ it is @ex:anch-l-zero. For $f = 1$ the character is $\chi_0$, which is even, so $n$ is even. If $n \ge 2$, then $\zeta(-n) = 0$. If $n = 0$ and $q > 1$, the product has a factor $1 - p^{-0} = 0$. Only $q = 1$ is left, with $\zeta(0) = -\frac12$.
2. For $n \ge 1$ the point $-n$ lies outside the strip, and it is not a trivial zero of $L(s, \chi^*)$, since $n$ has the wrong parity. For $f = 1$ use @prop:anzf-zeros. The factors $1 - \chi^*(p) p^n$ are not $0$, because $|\chi^*(p) p^n|$ is $0$ or at least $2$.
3. For $n = 0$ a factor $1 - \chi^*(p)$ is $0$ if $\chi^*(p) = 1$. Take the character modulo $20$ induced from $\chi_{-4}$, since $\chi_{-4}(5) = 1$.
:::

::: solution exr:anch-pv-even
1. $\chi$ is even and $\chi(0) = 0$, so $S = \frac12 \sum_{|n| \le N} \chi(n)$. Insert @eq:anch-chi-expansion. The sum of $e(\frac{an}{q})$ over $|n| \le N$ is $\frac{\sin(\pi a m/q)}{\sin(\pi a/q)}$. The sines $\sin(\pi a m/q)$ are at most $1$ in absolute value, so $|S| \le \frac{1}{2\sqrt q} \sum_a \frac{1}{\sin(\pi a/q)}$. Step 2 of the proof of @thm:anch-polya-vinogradov bounds the last sum by $\frac{2q}{\pi} \log \frac{4q}{\pi}$.
2. Let $x_a = \frac{\pi a}{q}$ and $\Sigma = \sum_{a = 1}^{q - 1} \frac{1}{\sin x_a}$. The given series yields
$$ \sum_{a = 1}^{q - 1} \frac{|\sin m x_a|}{\sin x_a} = \frac2\pi \Sigma - \frac4\pi \sum_{k \ge 1} \frac{C_k}{4k^2 - 1} , \qquad C_k = \sum_{a = 1}^{q - 1} \frac{\cos 2km x_a}{\sin x_a} = \Sigma - 2 \sum_{a = 1}^{q - 1} \frac{\sin^2 km x_a}{\sin x_a} . $$
We bound $-C_k$ from above. The number $\sin^2 km x_a$ depends only on $\pm km$ modulo $q$, so replace $km$ by an integer $l$ with $0 \le l \le \frac q2$. The second given formula and $\sum_{a = 1}^{q - 1} \sin \frac{(2j - 1) \pi a}{q} = \cot \frac{(2j - 1)\pi}{2q}$ give
$$ 2 \sum_{a = 1}^{q - 1} \frac{\sin^2 l x_a}{\sin x_a} = 2 \sum_{j = 1}^l \cot \frac{(2j - 1) \pi}{2q} \le \frac{4q}{\pi} \sum_{j = 1}^l \frac{1}{2j - 1} \le \frac{2q}{\pi} (2 + \log q) . $$
On the other side $\frac{1}{\sin x} \ge \frac1x$. Using this for $a$ and $q - a$ we get $\Sigma \ge \frac{2q}{\pi} \sum_{1 \le a < q/2} \frac1a \ge \frac{2q}{\pi} \log \frac q2$. So $-C_k \le \frac{2q}{\pi}(2 + \log 2) < 2q$. Since $\sum_{k \ge 1} \frac{1}{4k^2 - 1} = \frac12$,
$$ |S| \le \frac{1}{2\sqrt q} \Big( \frac2\pi \Sigma + \frac{4q}{\pi} \Big) \le \frac{2}{\pi^2} \sqrt q \, \log \frac{4q}{\pi} + \frac2\pi \sqrt q . $$
:::

::: solution exr:anch-gauss-squares
1. We have $g(\chi)^2 = \sum_{a, b} \chi(ab) \, e(\frac{a + b}{p})$. Add over $\chi$. By @eq:anch-orthogonality-chi only the pairs with $ab \equiv 1$ are left, each with the factor $p - 1$.
2. The pairs are $(1, 1), (2, 4), (4, 2), (3, 5), (5, 3), (6, 6)$ with the sums $2, 6, 6, 1, 1, 5$ modulo $7$. So $K(1) = 2 \cos \frac{4\pi}{7} + 4 \cos \frac{2\pi}{7} = -0.4450 + 2.4940 = 2.0489$. The program finds $12.2935 = 6 \cdot 2.0489$ for the sum of the six squares $g(\chi)^2$.
3. Sorting by $c = ab$ gives $g(\chi)^2 = \sum_c K(c) \chi(c)$. By @exr:anch-mean-square, $\sum_c |K(c)|^2 = \frac{1}{p - 1} \sum_\chi |g(\chi)|^4$. For $\chi \neq \chi_0$ we have $|g(\chi)|^4 = p^2$, and $g(\chi_0) = -1$. So the sum is $\frac{(p - 2)p^2 + 1}{p - 1} = p^2 - p - 1$. Hence $|K(c)|^2 < p^2$, and the mean of $|K(c)|^2$ over the $p - 1$ classes is less than $p$ plus $1$. For $p = 7$ the sum is $41$.
:::

::: solution exr:anch-hurwitz-functional
1. Take $K = 0$ and $N = 0$ in @eq:anch-hurwitz-em and use $v = u + a$. For $\sigma > -1$
$$ \zeta(s, a) = \frac{a^{1 - s}}{s - 1} + \frac{a^{-s}}{2} + \frac{s \, a^{-s - 1}}{12} - \frac{s(s + 1)}{2} \int_a^\infty \tilde B_2(v - a) \, v^{-s - 2} \, dv . $$
Since $\tilde B_2$ has the mean $0$ over a period, an integration by parts shows that the integral converges for $\sigma > -2$, locally uniformly in $s$. So the formula holds for $\sigma > -2$. For $0 < v < a$ we have $\tilde B_2(v - a) = (v - a)^2 + (v - a) + \frac16$. If $\sigma < -1$, two integrations by parts give
$$ - \frac{s(s + 1)}{2} \int_0^a \Big( (v - a)^2 + (v - a) + \frac16 \Big) v^{-s - 2} \, dv = \frac{s \, a^{-s - 1}}{12} + \frac{a^{-s}}{2} + \frac{a^{1 - s}}{s - 1} . $$
So the first three terms are the missing part of the integral.
2. On $[0, T]$ the series for $\tilde B_2$ converges uniformly and $v^{-\sigma - 2}$ is integrable, so we may integrate term by term. The integral of $\cos(2\pi n(v - a)) v^{-s - 2}$ over $[T, \infty)$ is $O_s(\frac{T^{-\sigma - 2}}{n})$ by an integration by parts. With the weights $n^{-2}$ these tails add to a quantity that tends to $0$. So we may integrate term by term over $[0, \infty)$. Write the cosine as $\frac12 (e(-na) e^{2\pi inv} + e(na) e^{-2\pi inv})$ and use the given integral with $w = -s - 1$:
$$ \zeta(s, a) = - \frac{s(s + 1)}{4\pi^2} \Gamma(-s - 1) \sum_{n = 1}^\infty \frac{(2\pi n)^{s + 1}}{n^2} \Big( e(-na) e^{-\pi i (s + 1)/2} + e(na) e^{\pi i (s + 1)/2} \Big) . $$
Here $s(s + 1) \Gamma(-s - 1) = \Gamma(1 - s)$ and $-e^{\pm \pi i (s + 1)/2} = e^{\mp \pi i (1 - s)/2}$. This is the formula.
3. Put $a = \frac rq$, multiply by $\chi(r) q^{-s}$ and add over $r$. By @eq:anch-l-hurwitz and @eq:anch-gauss-shift,
$$ L(s, \chi) = \frac{g(\chi)}{q} \Big( \frac{q}{2\pi} \Big)^{1 - s} \Gamma(1 - s) \Big( e^{-\pi i (1 - s)/2} + \chi(-1) e^{\pi i (1 - s)/2} \Big) L(1 - s, \bar\chi) . $$
For even $\chi$ the bracket is $2 \sin \frac{\pi s}{2}$, and for odd $\chi$ it is $-2i \cos \frac{\pi s}{2}$. By @thm:gz-duplication, $\Gamma(1 - s) = \frac{2^{-s}}{\sqrt\pi} \Gamma(\frac{1 - s}{2}) \Gamma(1 - \frac s2)$. By @thm:gz-reflection, $\Gamma(1 - \frac s2) \sin \frac{\pi s}{2} = \frac{\pi}{\Gamma(s/2)}$ and $\Gamma(\frac{1 - s}{2}) \cos \frac{\pi s}{2} = \frac{\pi}{\Gamma(\frac{1 + s}{2})}$. Insert these and $g(\chi) = i^a \sqrt q \, W(\chi)$. The result is @eq:anch-l-asymmetric for $-2 < \sigma < -1$, and @thm:cif-identity gives all $s$.
:::

::: solution exr:anch-off-line
1. $c_n$ is $\frac12 (1 - i\kappa) \chi(n)$ plus its conjugate, so $c_n = \operatorname{Re}((1 - i\kappa) \chi(n))$. This is $1$ at $1$, and $\operatorname{Re}(i + \kappa) = \kappa$ at $2$. The function $c_n$ is odd. Let $F(s) = \big( \frac5\pi \big)^{(s + 1)/2} \Gamma(\frac{s + 1}{2}) f(s)$. Then $F(s) = \frac{1 - i\kappa}{2} \xi(s, \chi) + \frac{1 + i\kappa}{2} \xi(s, \bar\chi)$. By the choice of $\kappa$ we have $W(\chi) = \frac{1 + i\kappa}{1 - i\kappa}$, so $(1 - i\kappa) \xi(s, \chi) = (1 + i\kappa) \xi(1 - s, \bar\chi)$. The second term behaves in the same way. Hence $F(s) = F(1 - s)$.
2. The program finds $s_0 = 0.808517 + 85.699348 i$ with $|f'(s_0)| = 1.256$. For the rectangle $0.7 \le \sigma \le 0.9$, $85.5 \le t \le 85.9$ it follows $f$ along the boundary, and $f$ goes around $0$ once. By @thm:argp-argument-principle there is one zero inside. The rectangle is far from the critical line, and by the symmetry $1 - \bar s_0$ is another zero. This is a computation and not a proof. For $N = 60$ and $K = 20$ the bound of @alg:anch-l-value for the error is below $10^{-27}$, but the rounding errors of the program are larger, and we have no bound for them. Interval arithmetic would make it a proof. Between two neighbouring points of the boundary the argument of $f$ changes by less than $0.1$ turns, so a wrong count is not to be expected.
3. $f$ has no Euler product. The coefficients are not multiplicative: $c_2 c_3 = -\kappa^2$, but $c_6 = c_1 = 1$. Titchmarsh describes this function in Section 10.25 of his book [@titchmarsh1986]. So a functional equation and real coefficients do not keep the zeros on the critical line, and a proof of a Riemann hypothesis for $L(s, \chi)$ must use the Euler product in some way.
:::

::: solution exr:anch-schur
1. The sum in @eq:anch-pv-first has equal terms at $a$ and $q - a$, so only $a \le \frac q2$ is needed, with the factor $2$. Let $q$ be even and $a = \frac q2$. By @prop:anch-primitive-count, $4 \mid q$. So $\gcd(\frac q2, q) = \frac q2 \ge 2$, and the factor $\bar\chi(\frac q2)$ in @eq:anch-chi-expansion is $0$.
2. The sine is concave on $[0, \frac\pi2]$, which gives $\sin \pi x \ge 2x$. The series $\log \frac{1 + x}{1 - x} = 2(x + \frac{x^3}{3} + \cdots)$ at $x = \frac{1}{2a}$ gives the second inequality. Let $A$ be the largest integer below $\frac q2$. Then
$$ |S| \le \frac{2}{\sqrt q} \sum_{a = 1}^A \frac{q}{2a} < \sqrt q \sum_{a = 1}^A \log \frac{2a + 1}{2a - 1} = \sqrt q \, \log(2A + 1) \le \sqrt q \, \log q . $$
The proof is shorter and gives the constant $1$ at once. Our proof uses the size of the sine near $0$, where $\sin \pi x$ is about $\pi x$ and not $2x$. So it has the smaller constant $\frac2\pi$ in @eq:anch-pv-sharp.
:::

::: solution exr:anch-compute
The sums up to $x$ and up to $p - 1 - x$ have the same absolute value, so $x \le \frac p2$ is enough. The $9591$ primes need about $2.3 \cdot 10^8$ additions (`LegendreMax` in the program).

| | value |
|---|---|
| smallest | $0.4472$ at $p = 5$ |
| median | $0.8047$ |
| largest | $2.0322$ at $p = 88919$ |
| mean for $4k + 1$ | $0.6818$ |
| mean for $4k + 3$ | $1.1499$ |

The ratio stays far below $\log p$. The two classes differ because of the parity. For $p = 4k + 1$ the symbol is even, so $\sum_{n < p/2} \big( \frac np \big) = 0$, and the path of the partial sums comes back to $0$ in the middle. @exr:anch-pv-even also gains a factor $2$ for even characters. For $p = 4k + 3$ the symbol is odd, and the terms on $[0, \frac p2]$ do not cancel. The sums then move around a mean value that is not $0$.
:::

::: solution exr:anch-lean
If $\chi(b) = 1$ for all units $b$, then $\chi$ is the principal character. So there is a unit $b$ with $\chi(b) \neq 1$. Multiplication by $b$ permutes the classes, and the sum is equal to $\chi(b)$ times itself. Mathlib has the result as `MulChar.sum_eq_zero_of_ne_one`.

```lean
import Mathlib

theorem sum_character {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) (h : χ ≠ 1) :
    ∑ a : ZMod q, χ a = 0 := by
  obtain ⟨b, hb⟩ : ∃ b : (ZMod q)ˣ, χ b ≠ 1 := by
    by_contra hall
    push_neg at hall
    exact h (MulChar.ext fun b => by rw [hall b, MulChar.one_apply_coe])
  have key : χ b * ∑ a : ZMod q, χ a = ∑ a : ZMod q, χ a := by
    simp_rw [Finset.mul_sum, ← map_mul]
    exact Fintype.sum_bijective _ (Units.mulLeft_bijective b) _ _ fun _ => rfl
  have : (χ b - 1) * ∑ a : ZMod q, χ a = 0 := by rw [sub_mul, one_mul, key, sub_self]
  exact (mul_eq_zero.mp this).resolve_left (sub_ne_zero.mpr hb)
```
:::
