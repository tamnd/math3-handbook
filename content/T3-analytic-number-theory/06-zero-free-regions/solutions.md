---
title: Solutions
---

## Check yourself

::: answer chk:anzr-opening
1. $10^{12 (\beta - 1)} = 10^{-1}$, so $\beta = 1 - \frac{1}{12} = 0.9166\ldots$
2. All waves have the size at most $x^{\beta - 1} \le x^{-0.01}$. So the relative error is $x^{-0.01}$ up to powers of $\log x$, and this is far better than @eq:anzr-error-shape for large $x$.
3. No. This zero gives $\frac12 \le 1 - \frac{c}{\log 14.1347}$, so $c \le \frac12 \log 14.1347 = 1.324\ldots$
:::

::: answer chk:anzr-lemmas
1. With $A = R = 1$ and $r = \frac13$ the bound is $\frac{2/3}{2/3} = 1$. The function $\frac{2z}{1 + z}$ has the value $-1$ at $-\frac13$, so $1$ is reached.
2. On the circle of radius $R$ we need $|s - \rho| \ge |s_0 - \rho|$. This follows from $|s - \rho| \ge \frac R2 \ge |s_0 - \rho|$. A zero near the circle would make a factor $\frac{s_0 - \rho}{s - \rho}$ that is large there.
3. The terms of the zeros have one sign. If we drop a zero, the bound from above stays true, but a bound from below does not. Near a zero $\rho$ the value $-\operatorname{Re} \frac1{s - \rho}$ goes to $-\infty$ as $s \to \rho$ from the right.
:::

::: answer chk:anzr-classical
1. For a zero, $\cos(\gamma \log p)$ would have to be near $-1$ for most primes. The function at the height $2\gamma$ measures $\cos(2\gamma \log p)$, which would then be near $1$, like at the pole. Without this term we have only $1 + \cos\theta \ge 0$, and this gives $\frac{1}{\delta + 1 - \beta} \le \frac1\delta + \dots$, which is always true.
2. It says $\frac{3}{\delta + 1 - \beta} < \frac3\delta + 32(\dots)$. This is true for all $\beta < 1$, so we learn nothing. We need $a_1 > a_0$.
3. Now $M = O(\sqrt{\log|t|})$ with $R = \frac12$. So the width is a constant over $\sqrt{\log|t|}$.
:::

::: answer chk:anzr-bounds
1. A near zero can have $\beta = 1 - \eta$ or nearly so, and then $\sigma - \beta$ can be $0$. The quotient $\frac{|s' - \rho|}{|s - \rho|}$ has no bound, and @eq:anzr-compare fails.
2. The interval is short. Its length is at most $1.5 \eta = \frac{1.5 c}{\ell}$, and the integrand is $O(\ell)$.
:::

::: answer chk:anzr-characters
1. The last one. Modulo $5$ there is only one real character different from $\chi_0$, the Legendre symbol.
2. Let $\chi'$ modulo $3q$ be induced by $\chi$. By @eq:anch-l-induced, $L(s, \chi')$ is $L(s, \chi)$ or $L(s, \chi) (1 - \chi(3) 3^{-s})$. So $\beta_1$ is a zero of it. But the limit is now $1 - \frac{c}{\log 6q}$, and this is larger than $1 - \frac{c}{\log 2q}$. So perhaps $\beta_1$ is not exceptional for the modulus $3q$.
3. A zero at $s = \frac12$ has $\sigma = \frac12$, so it does not contradict the hypothesis.
:::

::: answer chk:anzr-rare
1. Yes. If $\chi^*$ modulo $f$ has the zero, then so have the characters that it induces, and these have the moduli $f, 2f, 3f, \dots$ For the first multiples $\beta_1$ can still be in the region.
2. @thm:anzr-landau has $\log(q_1 q_2)$, and $q_1 q_2$ can be nearly $Q^2$. This gives $2 \log Q$ in the denominator.
:::

::: answer chk:anzr-siegel-zero
1. $1 - \beta \ge \frac{1}{355 \cdot 1000 \cdot 13.8155^3} = 1.07 \cdot 10^{-9}$, while $\frac{1}{\log q} = 0.0724$. The bound is smaller by a factor of about $7 \cdot 10^7$.
2. $L(1, \chi) > 0$, as the limit of the positive numbers $L(\sigma, \chi)$ for $\sigma \to 1$ from the right, and it is not $0$. Since $L(\beta, \chi) = 0$, the function has a positive mean slope between $\beta$ and $1$.
:::

::: answer chk:anzr-general
1. Take $\varphi(t) = \log\log t + C'$. Then the width is $\frac{c \theta}{\log\log t}$. This would be far more than what is known.
2. The proof uses $\zeta$ in a disc at the height $2\gamma$ too. There $\varphi$ is larger and $\theta$ is smaller. The points of both discs are below $2\gamma + 1$.
:::

::: answer chk:anzr-computing
1. The test $|\zeta(m)| > Dr + 3\varepsilon$ fails for each piece that contains the zero, since $\zeta$ comes as near to $0$ there as we like. The algorithm halves these pieces again and again. The program stops at the length $2 \cdot 10^{-9}$ and returns no result.
2. For $n = 1, \dots, 8$ the values are $1, 0, 1, 0, -1, 0, -1, 0$ and the sums are $1, 1, 2, 2, 1, 1, 0, 0$. None is negative, and the first one is positive. So the integral @eq:anzr-l-integral is positive for $\sigma > 0$.
3. Yes, up to the rounding errors. A real character $\chi \neq \chi_0$ modulo $q \le 10^4$ is induced by some $\chi_D$ with $1 < |D| \le q$ (@thm:anch-real-characters), and the additional zeros have $\sigma = 0$. An exceptional zero is greater than $\frac12$, since $c \le \frac{1}{4100}$.
:::

## Exercises

::: solution exr:anzr-borel-shift
Let $g = f - f(a)$. Then $g(a) = 0$, and $\operatorname{Re} g \le A + |f(a)|$ on the circle. By part 1, for $|z - a| \le r$,
$$ |f(z)| \le |f(a)| + \frac{2r (A + |f(a)|)}{R - r} = \frac{2r A}{R - r} + \frac{R + r}{R - r} |f(a)| . $$
Part 1 for $g$ would be false if its bound were negative. This does not happen: $\operatorname{Re} f(a)$ is the mean of $\operatorname{Re} f$ over the circle, so $\operatorname{Re} f(a) \le A$ and $A + |f(a)| \ge 0$. In the proof of part 1 this is the step $2\pi A \ge 0$ for the integral of $A - \operatorname{Re} f$.
:::

::: solution exr:anzr-borel-equality
1. $|2A - f|^2 - |f|^2 = 4A (A - \operatorname{Re} f) \ge 0$, and $2A - f$ has no zero because $\operatorname{Re} f \le A < 2A$. So $|F| \le 1$, and $F(0) = 0$. By the Schwarz lemma for $z \mapsto F(Rz)$, $|F(z)| \le \frac{|z|}{R}$. (If $|F| = 1$ at some point, $F$ would be constant by the maximum principle, but $F(0) = 0$.) From $f = \frac{2A F}{1 + F}$ we get
$$ |f(z)| \le \frac{2A |F|}{1 - |F|} \le \frac{2A |z|}{R - |z|} . $$
2. Here $2A - f = \frac{2AR}{R + z}$, so $F(z) = \frac zR$ and $\operatorname{Re} f \le A$. At $z = -r$ we have $f = -\frac{2Ar}{R - r}$. The derivative is $\frac{2AR}{(R + z)^2}$, and at $-r$ it is $\frac{2AR}{(R - r)^2}$. The function has a pole on the circle of radius $R$, but the bounds for each smaller circle and a limit cover this case too.
:::

::: solution exr:anzr-polynomials
1. $\cos 2\theta = 2x^2 - 1$ and $\cos 3\theta = 4x^3 - 3x$. The sum is $5 + 8x + 8x^2 - 4 + 4x^3 - 3x = 1 + 5x + 8x^2 + 4x^3 = (1 + x)(1 + 4x + 4x^2)$. Here $1 + x \ge 0$.
2. The factor in @eq:anzr-choice is now $(\sqrt8 - \sqrt5)^2 = 0.35088\ldots$ in place of $0.07179\ldots$ The errors have the weights $8 + 4 + 1 = 13$ in place of $4 + 1 = 5$. So the ratio is $\frac{0.35088}{13} : \frac{0.07179}{5} = 1.88$, and the constant for large heights is $\frac{975}{1.88} = 519$. (We need the local formula also at the height $3\gamma$, with all zeros dropped.)
:::

::: solution exr:anzr-low-heights
1. For $|t| \le 14$ the region lies in $\sigma \ge 1 - \frac{c}{\log 2} > 0$. The zeros with $\sigma > 0$ are the nontrivial ones, and by @prop:anzf-no-low-zero they have $|\gamma| > 14$.
2. The disc about $\frac{17}{16} + i\gamma$ contains the pole at $1$, so @lem:anzr-local does not apply to $\zeta$. And $-\operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + 2i\gamma)$ can be about $\frac1\delta$, so that the right side becomes $\frac4\delta + \dots$ and the inequality says nothing.
3. The function $(s - 1) \zeta(s)$ is continuous and has no zero on the segment $\sigma = 1$, $|t| \le 14$ (@thm:gz-no-zeros-line). The segment is compact, so the function has no zero with $1 - \varepsilon \le \sigma \le 1$, $|t| \le 14$ for some $\varepsilon > 0$. Put $c = \varepsilon \log 2$. This proof gives no number for $c$.
:::

::: solution exr:anzr-product
Let $s = \sigma + it$ with $1 < \sigma \le 2$ and $t \ge 14$. Take the real part of @eq:anzf-log-derivative. By @eq:anzf-b-sum the constant $B$ and the sum of $\operatorname{Re} \frac1\rho$ cancel. By @eq:anzf-digamma, $\operatorname{Re} \frac{\Gamma'}{\Gamma}(\frac s2 + 1) \le \log t + O(1)$. So with an absolute constant $C$
$$ -\operatorname{Re} \frac{\zeta'}{\zeta}(s) \le \tfrac12 \log t + C - \sum_\rho \operatorname{Re} \frac{1}{s - \rho} , $$
and all terms of the sum are positive, since $\beta \le 1 < \sigma$. Let $\beta + i\gamma$ be a zero with $\gamma > 14$. Use @eq:anzr-three-four-one with $\sigma = 1 + \delta$ and $t = \gamma$. Keep one zero at the height $\gamma$ and none at the height $2\gamma$:
$$ \frac{4}{\delta + 1 - \beta} < \frac3\delta + 4 \cdot \tfrac12 \log\gamma + \tfrac12 \log 2\gamma + 5C = \frac3\delta + \tfrac52 \log\gamma + C' . $$
The choice @eq:anzr-choice with $E = \frac52 \log\gamma + C'$ in place of $288U$ gives $1 - \beta > \frac{(2 - \sqrt3)^2}{E}$. For large $\gamma$ this is greater than $\frac{c}{\log(\gamma + 2)}$ for each $c < \frac{(2 - \sqrt3)^2}{5/2}$. Below any fixed height there are finitely many zeros, and all have $\beta < 1$. So a smaller $c$ works for all heights.
:::

::: solution exr:anzr-log-zeta
Let $\ell$, $\eta$ and $s'$ be as in the proof of @prop:anzr-bounds. For $\sigma \ge 1 + \eta$ the Euler product gives $|\log \zeta(s)| \le \log \zeta(\sigma) \le \log(1 + \frac1\eta) = O(\log \ell)$, since $\ell \ge \log 4 > 1$ gives $\log \ell \ge 0.32$. For $1 - \frac\eta2 \le \sigma \le 1 + \eta$,
$$ |\log \zeta(s) - \log \zeta(s')| = \Big| \int_\sigma^{1 + \eta} \frac{\zeta'}{\zeta}(x + it) \, dx \Big| \le 1.5 \, \eta \cdot O(\ell) = O(1) . $$
Together $\log \zeta(s) = O(\log \ell)$. The segment contains no zero and no pole, so the branch is well defined.
:::

::: solution exr:anzr-complex
1. First let $\chi$ be primitive, so $q \ge 3$. In @eq:anch-log-derivative-real at $s = \sigma$ the number $\frac{\sigma + a}{2}$ is at most $1.1$. By @thm:anzf-stirling, $\frac{\Gamma'}{\Gamma}(x) < \log x - \frac{1}{2x}$ for $x > 0$, because $R(x)$ is decreasing. The right side grows with $x$, and at $1.1$ it is $-0.35\ldots$ So this term helps, and
$$ -\operatorname{Re} \frac{L'}{L}(\sigma, \chi) \le \tfrac12 \log \frac q\pi - \sum_\rho \operatorname{Re} \frac{1}{\sigma - \rho} . $$
Now let $\chi^*$ modulo $f > 1$ induce $\chi$ modulo $q$, and let $r$ be the product of the primes $p$ with $p \mid q$ and $p \nmid f$. The factors $1 - \chi^*(p) p^{-s}$ add at most $\sum_{p \mid r} \frac{\log p}{p - 1} \le \frac12 \log r + \frac12 \log 2$, since $\frac{1}{p - 1} \le \frac12$ for $p \ge 3$. We have $fr \le q$ and $2 < \pi$. So the bound $\frac12 \log q$ holds. The zeros with $0 < \sigma < 1$ are the same for $\chi$ and $\chi^*$.
2. Let $\beta$ be a real zero of $L(s, \chi)$. We may assume $\beta > 0$. Use @eq:anzr-three-characters at $t = 0$ with $\sigma = 1 + \delta$, $\delta \le 0.2$. The first term is less than $\frac3\delta$, and $\chi^2 \neq \chi_0$ allows part 1 for the third term:
$$ \frac{4}{\delta + 1 - \beta} < \frac3\delta + 4 \cdot \tfrac12 \log q + \tfrac12 \log q = \frac3\delta + \tfrac52 \log q . $$
Put $\delta = \frac{u}{2.5 \log q}$ with $u = \sqrt{12} - 3$. A complex character has $q \ge 5$, so $\delta < 0.12$. As in @eq:anzr-choice, $1 - \beta > \frac{(2 - \sqrt3)^2}{2.5 \log q} > \frac{1}{35 \log q}$.
:::

::: solution exr:anzr-entire
Since $f$ has no zero, $f = e^g$ with an entire function $g$. Order $1$ means that $\operatorname{Re} g(z) = \log|f(z)| \le |z|^{3/2}$ for all large $|z|$. Use part 2 of @lem:anzr-borel-caratheodory with the radii $r$ and $2r$ and $A = (2r)^{3/2}$. For large $r$ it gives $|g(z)| \le 2 (2r)^{3/2} + 3 |g(0)|$ on $|z| \le r$. By @eq:cif-estimates the coefficient of $z^n$ in $g$ is $O(r^{3/2 - n})$ for all large $r$. For $n \ge 2$ this goes to $0$ as $r \to \infty$. So $g(z) = a + bz$. This is the case without zeros of @thm:ent-hadamard.
:::

::: solution exr:anzr-powers
Since $q_2 > q_1$, both zeros are greater than $1 - \frac{c'}{\log q_1}$. By @thm:anzr-landau one of them is at most $1 - \frac{c}{\log(q_1 q_2)}$. So $\frac{c}{\log(q_1 q_2)} < \frac{c'}{\log q_1}$, which means $\log q_1 + \log q_2 > (A + 1) \log q_1$. Hence $q_2 > q_1^A$. For $A = 2$ the third such modulus is greater than $q_1^4$, the next one greater than $q_1^8$, and so on.
:::

::: solution exr:anzr-coefficients
1. The method gives $\frac{a_1}{\delta + 1 - \beta} \le \frac{a_0}{\delta} + E$ with some $E \ge 0$. If $a_1 \le a_0$, this is true for every $\beta < 1$ and every $\delta > 0$.
2. The integral of $T(\theta)(1 - \cos\theta)$ over $[0, 2\pi]$ is $2\pi a_0 - \pi a_1$. The integrand is continuous and not negative. If the integral is $0$, then $T(\theta) = 0$ for $0 < \theta < 2\pi$, so $T = 0$ and $a_0 = 0$. Hence $a_1 < 2a_0$.
3. Take the Fejér sums $T(\theta) = 1 + 2 \sum_{k = 1}^n \big( 1 - \frac{k}{n + 1} \big) \cos k\theta = \frac{1}{n + 1} \big| \sum_{j = 0}^n e^{ij\theta} \big|^2 \ge 0$. Here $\frac{a_1}{a_0} = 2 - \frac{2}{n + 1}$. But the other coefficients are then large too, and they multiply the error.
:::

::: solution exr:anzr-partial-sums
1. If no $S(n)$ is negative, the integral @eq:anzr-l-integral has an integrand that is not negative, and it is positive for $1 \le x < 2$. So $L(\sigma, \chi_D) > 0$ for all $\sigma > 0$, and there is no real zero $\beta > 0$.
2. For $D > 0$ the character is even, $\chi_D(D - m) = \chi_D(m)$, and $S(D - 1) = 0$. So $S(D - 2) = -\chi_D(D - 1) = -1$.
3. Add the terms in blocks of five. The block with $n = 5k + 1, \dots, 5k + 4$ gives $\big( (5k + 1)^{-\sigma} - (5k + 2)^{-\sigma} \big) - \big( (5k + 3)^{-\sigma} - (5k + 4)^{-\sigma} \big)$. The function $x^{-\sigma}$ is decreasing and strictly convex, so the first difference is greater than the second one. The terms go to $0$, so the blocks add up to $L(\sigma, \chi_5)$, and it is positive. But $S(3) = -1$.
:::

::: solution exr:anzr-small-l-one
Let $r(n) = \sum_{d \mid n} \chi(d)$. This function is multiplicative, and $r(p^k) = 1 - 1 + 1 - \dots$ for $p \le y$, which is $1$ for even $k$ and $0$ for odd $k$. So for $n \le y$ we have $r(n) = 1$ if $n$ is a square, and $r(n) = 0$ otherwise. Hence $\sum_{n \le y} r(n) \le \sqrt y$.

Now count in the second way. Let $P = 2 \sqrt q \log q$. By @thm:anch-polya-vinogradov each sum of $\chi$ over an interval is at most $P$ in absolute value. Let $U > 0$ and write $n = dm$. The terms with $d \le U$ give
$$ \sum_{d \le U} \chi(d) \Big\lfloor \frac yd \Big\rfloor = y L(1, \chi) - y \sum_{d > U} \frac{\chi(d)}{d} + E , \qquad |E| \le U , $$
and by partial summation the sum over $d > U$ is at most $\frac PU$ in absolute value. In the terms with $d > U$ we have $m < \frac yU$, and for each $m$ the sum over $d$ is at most $P$. So $\big| \sum_{n \le y} r(n) - y L(1, \chi) \big| \le U + \frac{2yP}{U}$, and $U = \sqrt{2yP}$ gives the error $2 \sqrt{2yP}$. Together
$$ L(1, \chi) \le \frac{1 + 2 \sqrt{2P}}{\sqrt y} = \frac{1 + 4 \sqrt{\sqrt q \log q}}{\sqrt y} \le \frac{5}{A} , $$
because $\sqrt y \ge A \sqrt{\sqrt q \log q}$ and $\sqrt q \log q \ge 1$.

For $q = 163$ we have $\sqrt q \log q = 65.03$, and the primes with the sign $-1$ stop at $37$. So the statement does not apply to it. No large $q$ with this property is known.
:::

::: solution exr:anzr-littlewood
We may assume $C \ge 1$. Write $v = \log\log t$, so $\theta = v^2 e^{-v}$, and put $\varphi = 5v + \log C$. Let $t_0 = e^{e^3}$, so $v \ge 3$ for $t \ge t_0$.

- $\varphi$ is increasing and at least $15$.
- $v^2 e^{-v}$ has the derivative $v (2 - v) e^{-v} < 0$, so $\theta$ is decreasing. At $v = 3$ it is $0.448\ldots$, so $\theta \le \frac12$.
- $\log\frac1\theta = v - 2 \log v \le \varphi$.
- The bound @eq:anzr-growth is the assumption.

So $\zeta$ has no zero for $t \ge t_0 + 1$ in the region @eq:anzr-general-region. Its width is $\frac{1}{5600} \cdot \frac{w^2 e^{-w}}{5w + \log C}$ with $w = \log\log(2t + 1)$. This is at least $\frac{1}{5600 (5 + \log C)} \, w e^{-w}$. Now $w \ge v$, and $e^w = \log(2t + 1) \le 2 \log t$. So the width is at least $\frac{c \log\log t}{\log t}$ with $c = \frac{1}{11200 (5 + \log C)}$. For $3 \le t \le t_0 + 1$ there are finitely many zeros, all with $\beta < 1$. So a smaller $c > 0$ works for $t \ge 3$.
:::

::: solution exr:anzr-l-one-lower
1. By part 1 of @prop:anzr-bounds-l at $s = 1$, $\frac{1}{L(1, \chi)} = O(\log 2q) = O(\log q)$. And $L(1, \chi) > 0$.
2. By @eq:anzr-bounds-l at $s = 1$, $\frac{1}{L(1, \chi)} = O\big( \log 2q + \frac{1}{1 - \beta_1} \big)$. Since $1 - \beta_1 \le \frac{c}{\log 2q}$, the first term is at most a constant times the second one. This is the lower bound. The upper bound is $L(1, \chi) = (1 - \beta_1) L'(\xi, \chi)$ with @eq:anzr-derivative-l, as in the proof of @prop:anzr-effective. The point $\xi > \beta_1$ is allowed, since $\frac{c}{\log 2q} < \frac{1}{\log q}$.
3. Leave out the one character of @thm:anzr-page, if it exists. If $L(s, \chi)$ has no exceptional zero, part 1 gives $L(1, \chi) \ge \frac{c'}{\log q} \ge \frac{c'}{\log Q}$. If it has one, then $1 - \beta_1 \ge \frac{c}{2 \log Q}$, and the lower bound of part 2 gives the claim. That lower bound did not need $q \ge 8$.
:::

::: solution exr:anzr-vallee-poussin
In Davenport's form the argument is that of @exr:anzr-product. It needs that $(s - 1) \zeta(s)$ is an entire function of order $1$, its product over all zeros, the functional equation and the size of $\frac{\Gamma'}{\Gamma}$. Our proof needs only a bound for $\zeta(s)$ in discs near $\sigma = 1$ and the Euler product. The product gives the better constant, because its error at one height is $\frac12 \log t$, while our error is $32 \cdot \frac{7}{16} \log t = 14 \log t$. The local formula is easier to carry over: @thm:anzr-general-region needs nothing but a bound, and it gains from each better bound. The product cannot gain in this way, since the term $\frac12 \log t$ comes from the gamma factor.
:::

::: solution exr:anzr-page-paper
1. Let $\beta_1$ be the zero. By @thm:anzr-page and @prop:anzr-effective
$$ \frac{c_1}{\sqrt{q_1} \, \log^3 q_1} \le 1 - \beta_1 < \frac{c}{2 \log Q} , \qquad \text{so} \qquad \sqrt{q_1} \, \log^3 q_1 > \frac{2 c_1}{c} \log Q . $$
If $q_1 \ge \log^2 Q = \log x$, the claim holds. Otherwise $\log q_1 < 2 \log\log Q$, and $q_1 \ge \big( \frac{c_1}{4c} \big)^2 \frac{\log^2 Q}{(\log\log Q)^6}$. Here $\log^2 Q = \log x$ and $\log\log Q = \frac12 \log\log x$.
2. In the form of Davenport's Chapter 20 and of Section 8.2: for all $q \le e^{c' \sqrt{\log x}}$ and $\gcd(a, q) = 1$, the primes in the class $a$ are counted by $\frac{x}{\varphi(q)}$ with an error $O(x e^{-c'' \sqrt{\log x}})$, except that the multiples of $q_1$ get the second term of @eq:anzr-two-terms. All constants are effective. In a sum over $q \le Q$ one leaves out the multiples of $q_1$ or bounds them apart. By part 1 there are few of them, at most $\frac{Q}{q_1}$.
:::

::: solution exr:anzr-compute
Run in the folder `examples/` the command `go test ./T3/regions -run RealZeros -timeout 5h -v -args -limit 10000`. It took about eleven minutes with three processes. No case fails.

| $\lvert D \rvert \le$ | discriminants | step 1 is enough | values of $L$ | most for one $D$ | least value of $L$ |
|---|---|---|---|---|---|
| $200$ | $122$ | $42$ | $346$ | $30$ at $-163$ | $0.0671$ at $-163$ |
| $1000$ | $607$ | $158$ | $2074$ | $30$ at $-163$ | $0.0671$ at $-163$ |
| $2000$ | $1218$ | $287$ | $4660$ | $67$ at $-1411$ | $0.0237$ at $-1411$ |
| $10000$ | $6086$ | $1157$ | $27299$ | $80$ at $7213$ | $0.0223$ at $-2787$ |

The least value falls slowly. A small value means a zero of $L(\frac12 + it, \chi_D)$ near the real axis, as in @ex:anzr-minus-163, and small steps. The bounds of the text are proved. The rounding errors are covered by the allowance $10^{-10}$, which is not proved.
:::

::: solution exr:anzr-lean
Mathlib has the bound with $\|z\|$ in place of $r$. The expression $\frac{x}{R - x}$ grows with $x$ on $[0, R)$, and the tactic `gcongr` proves this step.

```lean
import Mathlib

open Metric

theorem real_part_bounds {f : ℂ → ℂ} {r R A : ℝ} {z : ℂ} (hr : 0 < r) (hrR : r < R)
    (hA : 0 < A) (hf : DifferentiableOn ℂ f (ball 0 R)) (hf0 : f 0 = 0)
    (hre : ∀ w ∈ ball (0 : ℂ) R, (f w).re ≤ A) (hz : ‖z‖ ≤ r) :
    ‖f z‖ ≤ 2 * r * A / (R - r) := by
  have hzR : z ∈ ball (0 : ℂ) R := mem_ball_zero_iff.mpr (hz.trans_lt hrR)
  have h : ‖f z‖ ≤ 2 * A * ‖z‖ / (R - ‖z‖) :=
    Complex.borelCaratheodory_zero hA hf hre (hr.trans hrR) hzR hf0
  calc ‖f z‖ ≤ 2 * A * ‖z‖ / (R - ‖z‖) := h
    _ ≤ 2 * A * r / (R - r) := by
      have : 0 < R - r := sub_pos.mpr hrR
      gcongr
    _ = 2 * r * A / (R - r) := by ring
```
:::
