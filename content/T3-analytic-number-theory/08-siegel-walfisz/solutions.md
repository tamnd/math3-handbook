---
title: Solutions
---

## Check yourself

::: answer chk:ansg-opening
1. $\log x = 230.26$, so $\log^2 x = 53019$ and $e^{\sqrt{\log x}} = e^{15.17} \approx 3.9 \cdot 10^6$. Here the order of the two functions is the one for large $x$.
2. For $q = x$ each class contains exactly one number $n \le x$. So $\psi(x; q, a) = \Lambda(n)$ is $0$ for most classes and a logarithm for the others. It cannot be near the same share for all of them.
:::

::: answer chk:ansg-exceptional-term
1. The sum of $\chi_1(a)$ over the classes is $0$, because $\chi_1 \neq \chi_0$. So the bad terms cancel, and the sum of the main terms is $x$.
2. They come from the factors $1 - \chi^*(p) p^{-s}$. The proof does not use them as zeros. Their part of $\psi(x, \chi)$ is in the extra term $O(\log q \log x)$ of @eq:anxf-imprimitive.
3. We need $(1 - \beta_1) \log x = \log 10$, so $x = 10^{1/(1 - \beta_1)}$. For $\beta_1 = 0.99$ this is $10^{100}$.
:::

::: answer chk:ansg-siegel
1. Then $\chi_1 \chi = \chi_1^2$ is principal, and $L(s, \chi_1^2)$ has a pole at $1$. The product has a double pole there, and @lem:ansg-disc does not apply.
2. No. Any fixed choice that does not depend on $\chi$ gives a constant. The least modulus only makes the choice definite.
3. The coefficient $\chi_1(p) + \chi_2(p) + \chi_1 \chi_2(p)$ of the product can be $-1$, so the coefficients are not all $\ge 0$. Moreover there is no pole at $1$, so $\lambda$ does not enter.
:::

::: answer chk:ansg-ineffective
1. For example "$2^n > n^2$ for all $n \ge n_0$". One finds $n_0 = 5$ by a check of $n = 5$ and induction. So the proof itself gives the number.
2. For $\varepsilon \ge \frac14$. Then $\delta \ge \frac{1}{96}$, the zero is in $[1 - \delta, 1)$, and case 2 has known numbers $q_1$ and $\beta_1$. For smaller $\varepsilon$ the zero may be outside the interval.
3. No. The theorem allows one exception, and it does not say that $\chi_{-163}$ is not the exception. But we know the value $L(1, \chi_{-163}) = 0.2461$ directly.
:::

::: answer chk:ansg-zero
1. By @eq:ansg-value-from-zero, $1 - \beta \ge \frac{1}{30 \log^3 q}$ if $1 - \beta \le \frac{1}{\log q}$. For the other zeros $1 - \beta$ is even larger.
2. The step needs $L(1 - \eta, \chi) > 0$. We know $L(1, \chi) > 0$, and the sign stays the same if there is no zero in between. With a zero in between, $L(1 - \eta, \chi)$ can be negative, and then the product with $\zeta(1 - \eta)$ is positive.
:::

::: answer chk:ansg-siegel-walfisz
1. It is $\psi(x) = x + O(x e^{-\kappa \sqrt{\log x}})$, the prime number theorem with an error term. Modulo $1$ there is no exceptional zero, so for $q = 1$ the constant can be computed.
2. For $q = (\log x)^3$ the effective bound gives only $(1 - \beta_1) \log x \ge \frac{c_1 (\log x)^{-1/2}}{27 (\log \log x)^3}$. This tends to $0$, so $x^{\beta_1 - 1}$ need not be small.
3. The quotient of the error and the share is at most a constant times $(\log x)^A e^{-\kappa \sqrt{\log x}}$, and this tends to $0$.
:::

::: answer chk:ansg-class-number
1. From $a \le \sqrt 5$ we get $a \le 2$, and $b$ is odd. So $b = \pm 1$ and $ac = 4$. The forms are $(1, 1, 4)$ and $(2, 1, 2)$. The triple $(2, -1, 2)$ is not reduced, because $a = c$ and $b < 0$. So $h(-15) = 2$.
2. From $1 \ge \frac{1}{10} |D|^{1/4}$ we get $|D| \le 10^4$.
3. We have $\lfloor 2 \sqrt p \rfloor \le 2 \sqrt p < p + 1$, because $(\sqrt p - 1)^2 > 0$. So each factor is positive.
:::

::: answer chk:ansg-applications
1. The primes below $30$ give $28$, $27$, $25$, $23$, $19$, $17$, $13$, $11$, $7$, $1$. The first three have a square factor. So there are $7$ ways: $30 = 7 + 23 = 11 + 19 = 13 + 17 = 17 + 13 = 19 + 11 = 23 + 7 = 29 + 1$. The main term is $0.944731 \cdot 11.98 = 11.3$. For such a small $n$ the two numbers are not yet close.
2. The theorem needs a modulus $d^2$ that is at most a fixed power of $\log n$. For $d$ near $\sqrt n$ the modulus is almost $n$.
3. For $\varepsilon > \frac12$ the exponent $A = \frac1\varepsilon$ is less than $2$. Section 8.6 has an effective theorem for this range, with an error such as $x \exp(-(\log x)^\delta)$. For large $x$ this is still smaller than $\frac xq$.
:::

::: answer chk:ansg-computing
1. For $a = 1$ the triples are $(1, 0, 1)$, $(1, 0, 2)$, $(1, 1, 1)$ and $(1, 1, 2)$ with $n = 4, 8, 3, 7$. For $a = 2$ we have $n \ge 12$. So $h(-3) = h(-4) = h(-7) = h(-8) = 1$.
2. For $b \le a \le c$ we have $n = 4ac - b^2 \ge 4a^2 - a^2 = 3a^2$.
3. $\frac{\sqrt{991027}}{\pi} = 316.9$, so about $317$.
:::

## Exercises

::: solution exr:ansg-range
We have $\log^2 x = 530.19$, so the largest modulus is $q = 530$. The modulus $1000$ needs $\log x \ge \sqrt{1000} = 31.62$, so $x \ge 5.42 \cdot 10^{13}$.
:::

::: solution exr:ansg-upper-l-one
The first $q$ terms add at most $\sum_{n \le q} \frac1n \le \log q + 1$. By @eq:anch-l-tail with $s = 1$ and $x = q$ the rest is at most $q \cdot \frac1q = 1$.
:::

::: solution exr:ansg-small-class-numbers
By @eq:ansg-class-formula, $h(D) = \frac{\sqrt{|D|}}{\pi} L(1, \chi_D)$. This gives $0.84217 \cdot 1.187410 = 1.0000$, $1.23281 \cdot 1.622311 = 2.0000$ and $1.52656 \cdot 1.965202 = 3.0000$. So the class numbers are $1$, $2$ and $3$.
:::

::: solution exr:ansg-two-cases
*Case 1:* $a$ is rational. Then $u = v = \sqrt 2$ is such a pair. *Case 2:* $a$ is irrational. Then $u = a$ and $v = \sqrt 2$ is such a pair, because $a^{\sqrt 2} = \sqrt 2^{\, 2} = 2$.

The proof does not say which case is true. So it gives two candidates and no pair. This is the same situation as in Siegel's theorem. (Here it is known today, by a much harder theorem, that $a$ is irrational.)
:::

::: solution exr:ansg-local-factors
Let $u = p^{-s}$, $e_1 = \chi_1(p)$ and $e_2 = \chi_2(p)$. The factor of $p$ in the Euler product of $F$ is
$$ \sum_{k \ge 0} b(p^k) u^k = \frac{1}{(1 - u)(1 - e_1 u)(1 - e_2 u)(1 - e_1 e_2 u)} . $$

- For $e_1 = e_2 = 1$ it is $(1 - u)^{-4}$, and $b(p^k) = \binom{k + 3}{3}$.
- If $e_1, e_2 \in \{1, -1\}$ are not both $1$, then two of the four numbers $1, e_1, e_2, e_1 e_2$ are $1$ and two are $-1$. The factor is $(1 - u^2)^{-2}$. So $b(p^k) = \frac k2 + 1$ for even $k$, and $b(p^k) = 0$ for odd $k$.
- If one of them is $0$ and the other is $1$, the factor is $(1 - u)^{-2}$, and $b(p^k) = k + 1$.
- If one of them is $0$ and the other is $-1$, it is $(1 - u^2)^{-1}$. Then $b(p^k)$ is $1$ for even $k$ and $0$ for odd $k$.
- For $e_1 = e_2 = 0$ it is $(1 - u)^{-1}$, and $b(p^k) = 1$.

All these numbers are $\ge 0$. The product of the four Euler products converges absolutely, so $b$ is multiplicative, and $b(n) \ge 0$ for all $n$ with $b(1) = 1$. For $D = -3$ and $D = -4$ the prime $5$ has $e_1 = -1$ and $e_2 = 1$, so $b(5) = 0$ and $b(25) = 2$.
:::

::: solution exr:ansg-way-back
Let $\eta = \min\big( \frac C2 q^{-\varepsilon}, \frac18 \big)$. Each real zero satisfies $\beta \le 1 - C q^{-\varepsilon} < 1 - \eta$. So $L(s, \chi)$ has no zero for $1 - \eta \le s \le 1$, and it is positive at $1$, so $L(1 - \eta, \chi) > 0$. Since $\zeta(1 - \eta) < 0$, the left side of @eq:ansg-two-below is negative at $s = 1 - \eta$. Hence
$$ L(1, \chi) \ge \frac \eta2 \, (256 \, q)^{-6 \eta} . $$
We have $256^{-6\eta} \ge 256^{-3/4} = \frac{1}{64}$. The function $q^{-\varepsilon} \log q$ is at most $\frac{1}{e \varepsilon}$, so $6 \eta \log q \le \frac{3C}{e\varepsilon} \le \frac{3}{e \varepsilon}$. Also $\eta \ge \frac C8 q^{-\varepsilon}$. Together
$$ L(1, \chi) \ge \frac{C}{1024} \, e^{-3/(e\varepsilon)} \, q^{-\varepsilon} . $$
If one can compute $C$, one can compute this constant too.
:::

::: solution exr:ansg-pi-form
Let $L = \log x$. For $L < 2^{A + 1} + 2$ both sides are bounded by a constant that depends on $A$. So let $L \ge 2^{A + 1} + 2$ and $q \le L^A$. Partial summation gives
$$ \pi(x; q, a) = \frac{\theta(x; q, a)}{\log x} + \int_2^x \frac{\theta(t; q, a)}{t \log^2 t} \, dt . $$

*The range of $t$.* For $\sqrt x \le t \le x$ we have $\log t \ge \frac L2 \ge 2^A$. So $q \le L^A \le 2^A (\log t)^A \le (\log t)^{A + 1}$. The formula for $\theta$ with $A + 1$ in place of $A$ gives $\theta(t; q, a) = \frac{t}{\varphi(q)} + O_A\big( t e^{-\kappa \sqrt{\log t}} \big)$. The constant $\kappa$ is the same for $A$ and $A + 1$.

*Small $t$.* For $2 \le t \le \sqrt x$ both $\theta(t; q, a)$ and $\frac{t}{\varphi(q)}$ are $O(t)$. So this part of the integral, with either of them, is $O\big( \int_2^{\sqrt x} \frac{dt}{\log^2 t} \big) = O(\sqrt x)$.

*The error for large $t$.* It is at most a constant times $\int_{\sqrt x}^x e^{-\kappa \sqrt{\log t}} \, dt$. The function $\sqrt t \, e^{-\kappa \sqrt{\log t}}$ is increasing there: its logarithm is $\frac v2 - \kappa \sqrt v$ with $v = \log t \ge 1$, and the derivative $\frac12 - \frac{\kappa}{2 \sqrt v}$ is positive. So
$$ \int_{\sqrt x}^x e^{-\kappa \sqrt{\log t}} \, dt \le \sqrt x \, e^{-\kappa \sqrt L} \int_0^x \frac{dt}{\sqrt t} = 2 x e^{-\kappa \sqrt L} . $$

*The main term.* We are left with $\frac{1}{\varphi(q)} \big( \frac{x}{\log x} + \int_2^x \frac{dt}{\log^2 t} \big)$. Integration by parts shows that the bracket is $\operatorname{li}(x) + \frac{2}{\log 2}$. The error $O(\sqrt x)$ is smaller than $x e^{-\kappa \sqrt L}$ up to a constant. This proves the formula.
:::

::: solution exr:ansg-mobius
Let $L = \log x$, $T = e^{\sqrt L}$ and $q \le L^A$. We may assume that $x$ is large, where "large" depends on $A$. For the other $x$ the sum is bounded. Then $\log(q(T + 2)) \le A \log L + \sqrt L + \log 2 \le 2 \sqrt L$.

*The integral for $\chi \neq \chi_0$.* The series $\frac{1}{L(s, \chi)} = \sum \mu(n) \chi(n) n^{-s}$ converges absolutely for $\sigma > 1$. Let $b = 1 + \frac1L$. The coefficients have absolute values of at most $1$. So the error of @exr:anxf-perron-mobius is the same here, with an absolute constant:
$$ \sum_{n \le x} \mu(n) \chi(n) = \frac{1}{2\pi i} \int_{b - iT}^{b + iT} \frac{x^s}{s \, L(s, \chi)} \, ds + O\Big( \frac{x L}{T} + 1 \Big) . $$

*The new line.* Let $\sigma_1 = 1 - \frac{c}{2 \log(q (T + 2))}$. For $|t| \le T$ and $\sigma \ge \sigma_1$ the number $s$ is in the region of @prop:anzr-bounds-l. In this region $L(s, \chi)$ has at most one zero, an exceptional zero $\beta_1$. If there is one, @cor:ansg-zero with $\varepsilon = \frac{1}{4A}$ gives $1 - \beta_1 \ge C L^{-1/4}$. On the other hand $\log(q(T + 2)) \ge \sqrt L$, so $1 - \sigma_1 \le \frac{c}{2 \sqrt L}$. For large $x$ we get
$$ \sigma_1 - \beta_1 \ge C L^{-1/4} - \frac{c}{2 \sqrt L} \ge \frac{c}{2 \sqrt L} . $$
So $\frac{x^s}{s \, L(s, \chi)}$ is holomorphic for $\sigma_1 \le \sigma \le b$, $|t| \le T$. In both parts of the proposition
$$ \frac{1}{L(s, \chi)} = O\Big( \log(q (T + 2)) + \frac{1}{\sigma_1 - \beta_1} \Big) = O(\sqrt L) , $$
where the second fraction is there only if $\beta_1$ exists.

*The three sides.* The horizontal sides give $O\big( \frac{x \sqrt L}{T} \big)$. On the left side $\int_{-T}^T \frac{dt}{|\sigma_1 + it|} = O(\sqrt L)$, so this side gives $O(x^{\sigma_1} L)$. Here
$$ x^{\sigma_1} = x \exp\Big( - \frac{c L}{2 \log(q (T + 2))} \Big) \le x e^{-\frac c4 \sqrt L} . $$
Since $\kappa \le \frac c8$ and $\kappa \le \frac14$, all factors $L$ go into the exponential, and the sum is $O_A(x e^{-\kappa \sqrt L})$.

*The principal character.* For $\sigma > 1$
$$ \frac{1}{L(s, \chi_0)} = \frac{1}{\zeta(s)} \prod_{p \mid q} \frac{1}{1 - p^{-s}} = \sum_{m = 1}^\infty \frac{\mu(m)}{m^s} \cdot \sum_{d \in \mathcal{D}} \frac{1}{d^s} , $$
where $\mathcal{D}$ is the set of the numbers $d \ge 1$ all of whose prime factors divide $q$. So
$$ \sum_{n \le x} \mu(n) \chi_0(n) = \sum_{d \in \mathcal{D}, \, d \le x} M\Big( \frac xd \Big) . $$
Let $d \le e^{\sqrt L}$. Then $\log \frac xd \ge L - \sqrt L \ge (\sqrt L - 1)^2$, and by @thm:anxf-prime-number-error $M(\frac xd) = O\big( \frac xd e^{-\kappa_0 (\sqrt L - 1)} \big)$. The sum of $\frac1d$ over $\mathcal{D}$ is $\prod_{p \mid q} \frac{p}{p - 1}$. The $i$-th prime factor is at least $i + 1$, so this product is at most $1 + \omega$, where $\omega$ is the number of prime factors of $q$, and $\omega = O(\log 2q)$. These $d$ give $O\big( x \log(2q) e^{-\kappa_0 \sqrt L} \big)$.

For $d > e^{\sqrt L}$ we use $|M(\frac xd)| \le \frac xd$ and $\frac1d \le e^{-\frac12 \sqrt L} d^{-1/2}$. The sum of $d^{-1/2}$ over $\mathcal{D}$ is $\prod_{p \mid q} (1 - p^{-1/2})^{-1} \le 4^\omega \le q^2$. So these $d$ give at most $x q^2 e^{-\frac12 \sqrt L}$. Since $q \le L^A$, $\kappa \le \frac{\kappa_0}{2}$ and $\kappa \le \frac14$, both parts are $O_A(x e^{-\kappa \sqrt L})$. For $q = 1$ only $d = 1$ occurs, and the sum is $M(x)$.

*The classes.* By @eq:anch-orthogonality-chi the sum of $\mu(n)$ over the class $a$ is $\frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \sum_{n \le x} \mu(n) \chi(n)$. This is an average of $\varphi(q)$ sums with the same bound.
:::

::: solution exr:ansg-cubefree
A number $m$ is cubefree exactly if $\sum_{d^3 \mid m} \mu(d) = 1$, and otherwise the sum is $0$. Let $R_3(n)$ be the number of ways. The proof of @thm:ansg-prime-squarefree works with $d^3$ in place of $d^2$. Let $y = (\log n)^A$. For $d > y$ there are at most $\frac{n}{d^3}$ numbers $m < n$ with $d^3 \mid m$, together $O\big( \frac{n}{y^2} \big)$. For $d \le y$ the modulus $d^3$ is at most $(\log n)^{3A}$. Since $\varphi(d^3) = d^2 \varphi(d)$, the tail of the sum of $\frac{\mu(d)}{\varphi(d^3)}$ is $O(\frac1y)$. So for each $A \ge 1$
$$ R_3(n) = \operatorname{li}(n) \prod_{p \nmid n} \Big( 1 - \frac{1}{p^2 (p - 1)} \Big) + O_A\Big( \frac{n}{(\log n)^A} \Big) . $$
For $n = 10^6$ the product runs over $p \neq 2, 5$ and is $0.939396$. The main term is $73861.4$, and the count $73735$ is $0.17$ percent smaller. The product over all primes is $0.697501$, so every large $n$ has such a representation.
:::

::: solution exr:ansg-totient-mean
From $\varphi(m) = m \prod_{p \mid m} (1 - \frac1p)$ we get $\frac{\varphi(m)}{m} = \sum_{d \mid m} \frac{\mu(d)}{d}$. So
$$ \sum_{p \le x} \frac{\varphi(p - 1)}{p - 1} = \sum_{d < x} \frac{\mu(d)}{d} \, \pi(x; d, 1) . $$
Let $L = \log x$ and $y = L^2$. For $d > y$ we use $\pi(x; d, 1) \le \frac xd$. These $d$ add at most $x \sum_{d > y} d^{-2} = O\big( \frac{x}{L^2} \big)$. For $d \le y$ @thm:ansg-siegel-walfisz with $A = 2$ gives $\pi(x; d, 1) = \frac{\operatorname{li}(x)}{\varphi(d)} + O(x e^{-\kappa \sqrt L})$. The errors add to $O(x \log(2L) e^{-\kappa \sqrt L})$. The main terms are $\operatorname{li}(x)$ times the sum of $\frac{\mu(d)}{d \varphi(d)}$ over $d \le y$. The complete sum is $\prod_p \big( 1 - \frac{1}{p(p - 1)} \big)$, and its tail beyond $y$ tends to $0$. We divide by $\pi(x) \sim \operatorname{li}(x) \sim \frac xL$ and get the claim.

For $x = 10^3, 10^4, 10^5, 10^6$ the mean values are $0.38249$, $0.37498$, $0.37436$ and $0.37403$. The limit is $0.373956$.
:::

::: solution exr:ansg-shifted-squarefree
The count is $\sum_{d \le \sqrt{x + 2}} \mu(d) \, \# \{ p \le x : p \equiv -2 \; (\operatorname{mod} d^2) \}$. For even $d$ only $p = 2$ is possible, and $p + 2 = 4$ is one term. For odd $d$ the class $-2$ modulo $d^2$ is prime to $d^2$. As in @thm:ansg-prime-squarefree with $y = (\log x)^{2A}$, @thm:ansg-siegel-walfisz is used for $d \le y$, and for $d > y$ the bound $\frac{x + 2}{d^2}$ is enough. So for every $A \ge 1$ and $x \ge 3$ the count is
$$ \operatorname{li}(x) \prod_{p > 2} \Big( 1 - \frac{1}{p(p - 1)} \Big) + O_A\Big( \frac{x}{(\log x)^A} \Big) . $$
The product is $2 \cdot 0.373956 = 0.747912$. For $x = 10^6$ the main term is $58805.7$, and the count is $58692$.
:::

::: solution exr:ansg-tatuzawa
Let $C_0 = \frac{\varepsilon^3}{7776}$ and $\delta = \frac{\varepsilon}{48} \le \frac18$. Suppose that $\chi$ modulo $q$ *violates* the bound: $L(1, \chi) < C_0 q^{-\varepsilon}$. For $q < 8$ the real primitive characters are $\chi_D$ with $D = -3, -4, 5, -7$. Their values at $1$ are $0.6046$, $0.7854$, $0.4304$ and $1.1874$, all larger than $C_0$. So $q \ge 8$.

*A violator has a zero near 1.* Suppose that $L(s, \chi)$ has no zero in $[1 - \delta, 1)$. Then @eq:ansg-two-below at $s = 1 - \delta$ gives as in case 1 of Siegel's proof
$$ L(1, \chi) \ge \frac \delta2 \, (256 \, q)^{-6\delta} = \frac{\varepsilon}{96} \cdot 256^{-\varepsilon/8} q^{-\varepsilon/8} \ge \frac{\varepsilon}{192} \, q^{-\varepsilon} \ge C_0 q^{-\varepsilon} . $$
Here $256^{\varepsilon/8} \le 256^{1/8} = 2$. This is a contradiction. So a violator has a zero $\beta$ with $1 - \delta \le \beta < 1$.

*Two violators.* Suppose that $\chi_1 \neq \chi_2$ with moduli $q_1 \le q_2$ both violate the bound. Let $\beta_1 \in [1 - \delta, 1)$ be a zero of $L(s, \chi_1)$. By @eq:ansg-four-below at $s = \beta_1$
$$ \lambda = L(1, \chi_1) L(1, \chi_2) L(1, \chi_1 \chi_2) \ge \frac{1 - \beta_1}{2} \big( 256 \, (q_1 q_2)^2 \big)^{-\varepsilon/8} \ge \frac{1 - \beta_1}{4} \, q_2^{-\varepsilon/2} . $$
From above we have two bounds.

- $L(1, \chi_1) \le 3 (1 - \beta_1) \log^2 q_1$. For $1 - \beta_1 \le \frac{1}{\log q_1}$ this is @eq:ansg-value-from-zero. Otherwise the right side is larger than $3 \log q_1$, and this is at least $\log q_1 + 2$. Then @exr:ansg-upper-l-one gives the claim.
- $|L(1, \chi_1 \chi_2)| \le \log(q_1 q_2) + 2 \le 2 \log q_2 + 2 \le 3 \log q_2$, since $\log q_2 \ge \log 8 > 2$.

We divide. The unknown factor $1 - \beta_1$ cancels, and with $q_1 \le q_2$
$$ L(1, \chi_2) \ge \frac{q_2^{-\varepsilon/2}}{36 \log^3 q_2} . $$
From $\log y \le y$ with $y = q_2^{\varepsilon/6}$ we get $\log^3 q_2 \le \frac{216}{\varepsilon^3} \, q_2^{\varepsilon/2}$. So $L(1, \chi_2) \ge \frac{\varepsilon^3}{36 \cdot 216} q_2^{-\varepsilon} = C_0 q_2^{-\varepsilon}$. This contradicts the choice of $\chi_2$. So there is at most one violator.
:::

::: solution exr:ansg-grh-class-number
Let $\chi = \chi_D$ and $q = |D| \ge 3$. Put $\eta = \frac{1}{6 \log(256 q)}$, so that $\eta < \frac18$. By the hypothesis $L(s, \chi)$ has no zero for $1 - \eta \le s \le 1$, so $L(1 - \eta, \chi) > 0$. Since $\zeta(1 - \eta) < 0$, @eq:ansg-two-below gives
$$ L(1, \chi) \ge \frac \eta2 \, (256 \, q)^{-6\eta} = \frac{1}{12 e \log(256 q)} . $$
By @eq:ansg-class-formula $h(D) \ge \frac{\sqrt{|D|}}{\pi} L(1, \chi_D)$ for all $D < 0$. So
$$ h(D) \ge \frac{\sqrt{|D|}}{12 \pi e \, \log(256 |D|)} . $$
For $|D| \ge 3$ we have $\log(256 |D|) \le \big( 1 + \frac{\log 256}{\log 3} \big) \log |D| \le 6.05 \log |D|$, and $12 \pi e < 102.5$. So $c = \frac{1}{621}$ is possible.

The proof uses only that there are no real zeros in $[\frac78, 1)$. Under this hypothesis $h(D) = 1$ gives $\sqrt{|D|} \le 102.5 \log(256 |D|)$, and this is false for $|D| \ge 5 \cdot 10^6$. So a finite search would find all $D$ with class number $1$.
:::

::: solution exr:ansg-heilbronn
A zero with positive real part of $L(s, \chi_1)$ is a zero of the L-function of the primitive character that induces $\chi_1$. So let $\chi_1$ be primitive modulo $k$. For $k = 1$ the function is $\zeta(s)$. By the zero-free regions $\sigma_0 = \operatorname{Re} \rho$ satisfies $\frac12 < \sigma_0 < 1$. Suppose that $h(D) \le H$ for a fixed $H$ and infinitely many $D$. We consider only these $D$, let $|D| \to \infty$, and look for a contradiction. Constants may depend on $\chi_1$, $\rho$ and $H$. Let $\chi = \chi_D$, $x = |D|$ and
$$ T = \sum_{n = 1}^\infty \chi_1(n) \, r(n) \, n^{-\rho} e^{-n/x} . $$

*First way: $T \to 0$.* We have $\sum \chi_1(n) r(n) n^{-s} = L(s, \chi_1) L(s, \chi_1 \chi)$ for $\sigma > 1$. For $u > 0$ the function $e^{-u}$ is $\frac{1}{2\pi i} \int \Gamma(w) u^{-w} \, dw$ over the line $\operatorname{Re} w = 2$: moving the line to the left gives the residues $\frac{(-u)^m}{m!}$. So
$$ T = \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} L(\rho + w, \chi_1) \, L(\rho + w, \chi_1 \chi) \, \Gamma(w) \, x^w \, dw . $$
By @cor:anzf-gamma-size the function $\Gamma(w)$ falls exponentially in vertical strips, and the L-functions grow at most like a power. So we may move the line to $\operatorname{Re} w = -\sigma_0 > -1$. For $|D| > k$ the characters $\chi$ and $\overline{\chi_1}$ are different and primitive, so $\chi_1 \chi$ is not principal. The poles in between are these.

- At $w = 0$ the function $\Gamma(w)$ has a simple pole, but $L(\rho, \chi_1) = 0$. So there is no residue. Here the hypothesis is used.
- If $k = 1$, then $L(s, \chi_1) = \zeta(s)$ has a pole at $w = 1 - \rho$. The residue is $L(1, \chi) \Gamma(1 - \rho) x^{1 - \rho}$. Since $L(1, \chi) = \frac{\pi h(D)}{\sqrt{|D|}}$, it is $O(|D|^{\frac12 - \sigma_0})$ and tends to $0$.

On the new line the argument is $s = \rho + w = i\tau$. Let $\eta = \frac{\sigma_0 - 1/2}{4}$. By @prop:anch-convexity and @thm:anzf-convexity $L(i\tau, \chi_1)$ is at most a constant times a power of $|\tau| + 2$. The primitive character that induces $\chi_1 \chi$ has a modulus of at most $k|D|$. For each prime $p \mid kD$ there may be one more factor $1 - \psi(p) p^{-i\tau}$, with an absolute value of at most $2$. The product of these factors is at most the number of divisors of $kD$, and this number is $O_\eta(|D|^\eta)$. So $L(i\tau, \chi_1 \chi)$ is $O\big( |D|^{\frac12 + 2\eta} \big)$ times a power of $|\tau| + 2$. The integral over the new line is therefore $O\big( |D|^{\frac12 + 2\eta - \sigma_0} \big)$, and this tends to $0$.

*Second way: the forms.* By the fact in the exercise, $T$ is half the sum of $\chi_1(m) m^{-\rho} e^{-m/x}$ with $m = f(u, v)$ over all reduced forms $f = (a, b, c)$ and all $(u, v) \neq (0, 0)$. There are at most $H$ forms, and $a \le \sqrt{|D|/3}$.

*The terms with $v \neq 0$.* We have $f(u, v) = a \big( u + \frac{bv}{2a} \big)^2 + Q$ with $Q = \frac{|D| v^2}{4a}$. For fixed $v$ the numbers $u + \frac{bv}{2a}$ have the distance $1$ from each other. So the sum over $u$ is at most
$$ e^{-Q/x} \Big( 2 Q^{-\sigma_0} + \int_{-\infty}^\infty (a y^2 + Q)^{-\sigma_0} \, dy \Big) = e^{-v^2/(4a)} \, O\big( Q^{-\sigma_0} + a^{-\frac12} Q^{\frac12 - \sigma_0} \big) , $$
and the integral converges because $2\sigma_0 > 1$. Now we sum over $v \ge 1$. The first part gives $O\big( (a/|D|)^{\sigma_0} \big) = O(|D|^{-\sigma_0/2})$. For the second part
$$ \sum_{v \ge 1} v^{1 - 2\sigma_0} e^{-v^2/(4a)} \le \int_0^\infty v^{1 - 2\sigma_0} e^{-v^2/(4a)} \, dv = O(a^{1 - \sigma_0}) . $$
Together with $a^{-\frac12} (|D|/a)^{\frac12 - \sigma_0}$ all powers of $a$ cancel, and we get $O(|D|^{\frac12 - \sigma_0})$. So the terms with $v \neq 0$ tend to $0$.

*The terms with $v = 0$.* Here $f(u, 0) = a u^2$, and $u$ and $-u$ give the same. So these terms are the sum over the forms of $\chi_1(a) a^{-\rho} \sum_{u \ge 1} \chi_1(u)^2 u^{-2\rho} e^{-a u^2/x}$. Since $\frac ax \le \frac{1}{\sqrt{3|D|}}$ tends to $0$ and $\sum u^{-2\sigma_0}$ converges, the inner sum tends to $L(2\rho, \chi_1^2)$, uniformly in the forms. This number is not $0$, because $\operatorname{Re} 2\rho > 1$. Since $T \to 0$, we have shown
$$ P(D) = \sum_{(a, b, c)} \chi_1(a) \, a^{-\rho} \to 0 , $$
with one term for each reduced form. Now we show that $P(D)$ cannot tend to $0$.

*Primes that do not divide $D$.* Let $p \mid a$ and $p \nmid D$. From $D = b^2 - 4ac$ we get $\chi_D(p) = 1$. For such a prime and every $j \ge 1$ the congruence $b^2 \equiv D \pmod{4 p^j}$ has a solution, by Hensel's lemma for odd $p$, and for $p = 2$ because $D \equiv 1 \pmod 8$. With $b$ also $b + 2p^j$ is a solution, so we may take $-p^j < b \le p^j$. If $p^j < \frac12 \sqrt{|D|}$, then $c = \frac{b^2 + |D|}{4p^j} > p^j$, and $(p^j, b, c)$ is reduced. Different $j$ give different forms, so fewer than $H$ values of $j$ are possible. Hence each such $p$ is at least $\big( \frac12 \sqrt{|D|} \big)^{1/H}$, and this tends to infinity. The forms for which $a$ has such a prime factor add $o(1)$ to $P(D)$.

*Primes that divide $D$.* In the other forms all prime factors of $a$ divide $D$. Then $a$ is squarefree. For if $p$ is odd and $p^2 \mid a$, then $p \mid b$ and $p^2 \mid D$, which is impossible for a fundamental $D$. If $4 \mid a$ and $D = 4g$, then $b$ is even and $g \equiv (\frac b2)^2 \pmod 4$, but $g \equiv 2$ or $3$. Conversely let $a$ be a product of different primes that divide $D$. Then $b^2 \equiv D \pmod{4a}$ has exactly one solution modulo $2a$: for odd $p \mid a$ it says $p \mid b$, and the condition for the prime $2$ fixes $b$ modulo $2$, or modulo $4$ if $a$ is even. Take $b$ with $-a < b \le a$. Since $-b$ is also a solution, $b = 0$ or $b = a$. So for each such $a$ there is one candidate $(a, b, c)$, and it is reduced exactly if $c \ge a$. This is true for $a < \frac12 \sqrt{|D|}$, because $c \ge \frac{|D|}{4a}$.

*The number of primes.* Let $\omega$ be the number of primes that divide $D$, and let $D_0$ be their product. For $|D| > 24$ the largest of them is $p \ge 5$. The number $D_0/p$ has $2^{\omega - 1}$ divisors, and they form pairs with the product $D_0/p$. The smaller one of a pair is at most $\sqrt{|D|/5} < \frac12 \sqrt{|D|}$, so it gives a reduced form. Hence $2^{\omega - 2} \le H$.

*The end.* The candidates that are not reduced have $a \ge \frac12 \sqrt{|D|}$. There are at most $2^\omega \le 4H$ of them. So we may add their terms, with an error $O(|D|^{-\sigma_0/2})$, and
$$ P(D) = \prod_{p \mid D} \big( 1 + \chi_1(p) \, p^{-\rho} \big) + o(1) . $$
Each factor has an absolute value of at least $1 - 2^{-1/2}$. So the product is at least $(1 - 2^{-1/2})^{\omega}$ in absolute value, and $\omega$ is bounded. This contradicts $P(D) \to 0$. So $h(D) \to \infty$.

Together with @exr:ansg-grh-class-number we have a proof of $h(D) \to \infty$ in two cases: the generalized Riemann hypothesis is true or it is false. Neither case needs to be known. This was the first proof, and it came before Siegel's theorem.
:::

::: solution exr:ansg-class-number-sum
Let $K = \frac{c'}{2}$. We show the claim with the error $O(X^{5/4} \log X)$. All sums over $D$ run over fundamental discriminants.

*Short sums.* By @eq:ansg-class-formula the sum of $h(D)$ is $\frac1\pi \sum \sqrt{|D|} \, L(1, \chi_D) + O(1)$. The error comes from $D = -3$ and $D = -4$. By @thm:anch-polya-vinogradov and partial summation the terms of $L(1, \chi_D)$ with $n > X$ add $O\big( \frac{\sqrt X \log X}{X} \big)$. For all $D$ together this costs $O(X \cdot \sqrt X \cdot X^{-1/2} \log X) = O(X \log X)$. So we need, for $1 \le Y \le X$, the sums
$$ S(Y) = \sum_{n \le X} \frac{1}{n} \, M(Y; n) , \qquad M(Y; n) = \sum_{-Y < D < 0} \chi_D(n) . $$

*The discriminants.* The fundamental $D < 0$ are $-k$ with $k \equiv 3 \pmod 4$, $-4k$ with $k \equiv 1 \pmod 4$, and $-8k$ with odd $k$, where $k \ge 1$ is odd and squarefree.

*Numbers $n$ that are not squares.* Let $n = 2^j m$ with odd $m$. For $D = -4k$ and $D = -8k$ we have $\chi_D(n) = 0$ if $j \ge 1$. If $j = 0$, then $n = m$ is not a square, and $\chi_D(n)$ is $\pm \big( \frac km \big)$, with a sign that does not depend on $k$. For $D = -k$ we have $\chi_D(n) = \chi_{-k}(2)^j \big( \frac{-1}{m} \big) \big( \frac km \big)$, and $\chi_{-k}(2)$ depends on $k$ modulo $8$. The conditions on $k$ modulo $4$ and the factor $\chi_{-k}(2)^j$ are combinations of the four characters modulo $8$ with coefficients of absolute value at most $1$. So $M(Y; n)$ is a sum of at most $12$ sums
$$ \sum_{k < Z} \mu(k)^2 \psi(k) \, \Big( \frac km \Big) , \qquad Z \le Y , $$
with characters $\psi$ modulo $8$. The product $\psi \cdot \big( \frac \cdot m \big)$ is not principal if $m$ is not a square, by @lem:anch-conductor-product. If $m$ is a square, then $j$ is odd, because $n$ is not a square. In this case only $D = -k$ occurs. The function $\chi_{-k}(2)$ is $1$ for $k \equiv 7$ and $-1$ for $k \equiv 3 \pmod 8$. Its sum over the classes is $0$, so $\psi$ is never principal. In all cases we have a character modulo $8m$ that is not principal. We write $\mu(k)^2 = \sum_{e^2 \mid k} \mu(e)$. By @thm:anch-polya-vinogradov each sum is
$$ O\Big( \sum_{e \ge 1} \min\Big( \frac{Z}{e^2} , W \Big) \Big) = O\big( \sqrt{Z W} \big) , \qquad W = \sqrt n \, \log 2n . $$
So $M(Y; n) = O\big( \sqrt Y \, n^{1/4} \log 2n \big)$, and all these $n \le X$ together add $O\big( \sqrt Y \, X^{1/4} \log X \big)$ to $S(Y)$.

*Squares.* Let $n = m^2$. Then $M(Y; n)$ is the number of $D$ with $-Y < D < 0$ and $\gcd(D, m) = 1$. Let first $m$ be odd. A fixed odd class modulo $4$ contains
$$ \frac Z4 \prod_{p > 2} \Big( 1 - \frac{1}{p^2} \Big) \prod_{p \mid m} \frac{1 - 1/p}{1 - 1/p^2} + O\big( 2^{\omega(m)} \sqrt Z \big) = \frac{2}{\pi^2} \, g(m) \, Z + O\big( 2^{\omega(m)} \sqrt Z \big) $$
squarefree numbers $k < Z$ that are prime to $m$, where $g(m) = \prod_{p \mid m} \frac{p}{p + 1}$ and $\omega(m)$ is the number of prime factors. The three types have $Z = Y$, $Z = \frac Y4$ and twice $Z = \frac Y8$, so the factor of $\frac{2}{\pi^2} g(m) Y$ is $1 + \frac14 + \frac14 = \frac32$. For even $m$ only the first type is left, and $1 = \frac32 \cdot \frac23$ is again right with the factor $\frac23$ of $p = 2$ in $g(m)$. So
$$ M(Y; m^2) = \frac{3}{\pi^2} \, g(m) \, Y + O\big( 2^{\omega(m)} \sqrt Y \big) . $$

*The sum.* We divide by $m^2$ and add over $m \le \sqrt X$. The complete sum has the Euler product
$$ \sum_{m = 1}^\infty \frac{g(m)}{m^2} = \prod_p \Big( 1 + \frac{p}{p + 1} \cdot \frac{1}{p^2 - 1} \Big) . $$
Since $\frac{3}{\pi^2} = \frac12 \prod_p (1 - p^{-2})$, and since $\big( 1 - \frac{1}{p^2} \big) \big( 1 + \frac{p}{(p + 1)(p^2 - 1)} \big) = 1 - \frac{1}{p^2} + \frac{1}{p(p + 1)} = 1 - \frac{1}{p^2(p + 1)}$, the main term is $K Y$. The tail costs $O(Y X^{-1/2})$. So $S(Y) = K Y + O\big( \sqrt Y \, X^{1/4} \log X \big)$ for $1 \le Y \le X$. Partial summation with $\sqrt{|D|}$ gives
$$ \sum_{-X < D < 0} \sqrt{|D|} \sum_{n \le X} \frac{\chi_D(n)}{n} = K X^{3/2} - \int_0^X \frac{K y}{2 \sqrt y} \, dy + O\big( X^{5/4} \log X \big) = \frac{2K}{3} X^{3/2} + O\big( X^{5/4} \log X \big) . $$
We divide by $\pi$, and $\frac{2K}{3\pi} = \frac{c'}{3\pi}$.

*Numbers.* Here $c' = 0.881514$ and $\frac{c'}{3\pi} = 0.0935315$. For $X = 10^6$ the formula gives $93531500$, and the sum of the class numbers is $93532818$.
:::

::: solution exr:ansg-goldfeld
This is a version with a contour integral. Goldfeld's note [@goldfeld1974] has the title "A simple proof of Siegel's theorem".

*The kernel.* For $y > 0$ let $k(y) = \frac{1}{2\pi i} \int \frac{y^s}{s(s + 1) \cdots (s + 4)} \, ds$ over the line $\sigma = 2$. For $y < 1$ we move the line to the right, and $k(y) = 0$. For $y \ge 1$ we move it to the left and collect the residues at $0, -1, \dots, -4$:
$$ k(y) = \sum_{j = 0}^4 \frac{(-1)^j y^{-j}}{j! \, (4 - j)!} = \frac{1}{24} \Big( 1 - \frac1y \Big)^4 . $$

*The setting.* Let $\delta = \min(\frac\varepsilon4, \frac18)$, and let $f(s) = \sum b_n n^{-s}$ have coefficients $b_n \ge 0$ with $b_1 = 1$. Let $\beta \in [1 - \delta, 1)$, and
$$ I = \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} f(s + \beta) \, \frac{x^s}{s(s + 1) \cdots (s + 4)} \, ds = \sum_{n \le x} \frac{b_n}{24 \, n^\beta} \Big( 1 - \frac nx \Big)^4 \ge \frac{1}{384} \qquad (x \ge 2) . $$
The last step keeps only $n = 1$. Now let $f$ be holomorphic for $\sigma \ge 0$ except for a simple pole at $1$ with the residue $\lambda$. We move the line to $\sigma = -\beta$, where $s + \beta = i\tau$. The pole at $s = 1 - \beta$ gives at most $\frac{\lambda x^{1 - \beta}}{1 - \beta}$, because the other factors of the denominator are larger than $1$. The pole at $s = 0$ gives $\frac{f(\beta)}{24}$. The point $-1$ is to the left of the new line.

*Case 1.* Suppose that no $L(s, \chi)$ with a real primitive $\chi$ has a zero in $[1 - \delta, 1)$. Take $f = \zeta(s) L(s, \chi)$ and $\beta = 1 - \delta$. Then $f(\beta) < 0$. By @prop:anch-convexity and @thm:anzf-convexity $f(i\tau) = O\big( q^{3/4} (|\tau| + 2)^{3/2} \big)$. The denominator is at least $c_\delta (|\tau| + 1)^5$ on the new line. So the new integral is $O_\delta(q^{3/4} x^{-7/8})$. For $x = Bq$ with a large $B$ that depends on $\delta$ it is less than $\frac{1}{768}$. This leaves $\frac{\lambda x^\delta}{\delta} \ge \frac{1}{768}$. So $L(1, \chi) \ge c(\varepsilon) q^{-\delta}$, with a constant that one can compute.

*Case 2.* Suppose that $L(\beta, \chi_1) = 0$ for a real primitive $\chi_1$ modulo $q_1$ and a $\beta \in [1 - \delta, 1)$. We fix $\chi_1$ and $\beta$. For a real primitive $\chi \neq \chi_1$ modulo $q$ let $f = F$ be the product of the four functions. By @lem:ansg-four-factors it has the properties that we need, and $F(\beta) = 0$. The character $\chi_1 \chi$ is induced by a primitive one with a modulus of at most $q_1 q$. The additional factors at the primes $p \mid q_1 q$ are at most $2$ each on the line $\sigma = 0$, together $O\big( (q_1 q)^{1/12} \big)$. So the convexity bounds with $\frac{1}{12}$ in place of $\varepsilon$ give $F(i\tau) = O_{q_1}\big( q^{5/4} (|\tau| + 2)^{7/3} \big)$. The new integral is $O_{q_1, \beta}(q^{5/4} x^{-7/8})$. For $x = Bq^2$ with a large $B$ that depends on $q_1$ and $\beta$ it is less than $\frac{1}{768}$. Hence
$$ L(1, \chi_1) \, L(1, \chi) \, L(1, \chi_1 \chi) = \lambda \ge \frac{1 - \beta}{768} \, (B q^2)^{-\delta} . $$
We divide by $L(1, \chi_1) L(1, \chi_1 \chi) = O_{q_1}(\log 2q)$, and $q^{-2\delta} \ge q^{-\varepsilon/2}$. So $L(1, \chi) \ge C q^{-\varepsilon}$. The character $\chi_1$ needs only a smaller constant.
:::

::: solution exr:ansg-compute
The command `go test -v ./T3/siegel -args -long` in `examples` computes all class numbers and checks this list.

| $D$ | $h(D)$ | $L(1, \chi_D)$ | $L(1, \chi_D) \log \log \lvert D \rvert$ |
|---|---|---|---|
| $-163$ | $1$ | $0.24607$ | $0.4006$ |
| $-991027$ | $63$ | $0.19881$ | $0.5219$ |
| $-462883$ | $46$ | $0.21241$ | $0.5456$ |
| $-427$ | $2$ | $0.30406$ | $0.5477$ |
| $-67$ | $1$ | $0.38381$ | $0.5512$ |
| $-222643$ | $33$ | $0.21971$ | $0.5516$ |
| $-111763$ | $24$ | $0.22553$ | $0.5533$ |
| $-958483$ | $66$ | $0.21179$ | $0.5555$ |
| $-166147$ | $29$ | $0.22351$ | $0.5558$ |
| $-546067$ | $51$ | $0.21682$ | $0.5596$ |

The number $-163$ is far below all others. The next values are spread over the whole range, between $0.52$ and $0.56$, and they show no fall for growing $|D|$. This agrees with a lower bound of the size $\frac{1}{\log \log |D|}$. A table up to $10^6$ does not prove such a bound, and $\log \log 10^6$ is only $2.63$.
:::

::: solution exr:ansg-lean
In the second case the smaller one of $C$ and $f(i_0)$ is a constant for all $i$.

```lean
import Mathlib

theorem constant_of_two_cases {ι : Type*} (f : ι → ℝ) (hf : ∀ i, 0 < f i) (A : Prop)
    (h₁ : A → ∃ C > 0, ∀ i, C ≤ f i)
    (h₂ : ¬A → ∃ i₀, ∃ C > 0, ∀ i, i ≠ i₀ → C ≤ f i) :
    ∃ C > 0, ∀ i, C ≤ f i := by
  by_cases hA : A
  · exact h₁ hA
  · obtain ⟨i₀, C, hC, h⟩ := h₂ hA
    refine ⟨min C (f i₀), lt_min hC (hf i₀), fun i => ?_⟩
    by_cases hi : i = i₀
    · subst hi
      exact min_le_right _ _
    · exact (min_le_left _ _).trans (h i hi)
```

The line `by_cases hA : A` uses that $A$ is true or false, for any statement $A$. In Lean this is the axiom of choice behind `Classical.em`. A program cannot follow this line, because it would have to decide $A$. This is why the proof gives no number.
:::
