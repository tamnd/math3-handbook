---
title: Solutions
---

## Check yourself

::: answer chk:anbv-opening
1. The classes are 1 and 5, with 11 and 12 primes. The expected number is 14.54, and the largest error is 3.54.
2. The counts over the classes prime to $q$ add up to the number of primes $p \le x$ with $p \nmid q$. There are $\varphi(q)$ classes, so the expected numbers add up to $\operatorname{li}(x)$.
:::

::: answer chk:anbv-reduction
1. There are four characters modulo 8. The principal one has the conductor 1, and the one with $\chi(3) = \chi(7) = -1$ has the conductor 4. The other two are primitive.
2. Here $\chi^* = 1$, so every power of a prime $p \mid q$ contributes $\log p$ to the difference, with the same sign.
3. The left side is $\frac12 + \frac12 + \frac16 + \frac14 = 1.417$. The right side is $\frac12 (1 + 1 + \frac12 + \frac12) = 1.5$. They differ in $q = 9$, since $\varphi(9) = 6 > \varphi(3)^2$.
:::

::: answer chk:anbv-mean-value
1. The terms are $10^{12}$, $10^{10} \cdot 10^3 = 10^{13}$ and $10^6 \cdot 10^6 = 10^{12}$. The second one is the largest.
2. In Steps 4 and 5 it uses the inequality of Pólya and Vinogradov for a character that is not principal. In all steps with the large sieve the characters must be primitive.
3. For $U = 1$ the largest terms are $xQ$ and $x^{1/2} Q^2$. For $Q = x^\delta$ with $0 < \delta \le \frac12$ this is better than $x Q^2$ by the factor $Q$. But in the next section we divide by $Q$, and $x$ for one block is not enough.
:::

::: answer chk:anbv-theorem
1. $B = 8$. For $x = e^{400}$ we have $\sqrt x = e^{200}$ and $400^8 = e^{47.9}$, so $Q \le e^{152}$.
2. The first term of @eq:anbv-large-conductors would be $x L^5$, which is more than the trivial bound. The large sieve gives nothing for a bounded number of characters.
3. By the theorem with $A = 1$ the sum is $O\big( \frac{x}{\log x} \big)$. So there are $O\big( \frac{Q}{\sqrt{\log x}} \big)$ such moduli.
:::

::: answer chk:anbv-forms
1. For $y = 2$, odd $q$ and $a = 2$ there is one prime, and the expected number is 0. So the largest error for each odd $q$ is at least 1. In total this is only $O(Q) = O(\sqrt x)$.
2. Here $r = 1$, and $d$ runs over $1, 2, 3, 4, 6$. The sum is $M(6) + M(3) + M(2) + M(1) + M(1) = -1 - 1 + 0 + 1 + 1 = 0$. The definition gives $\mu(1) + \mu(5) = 0$.
:::

::: answer chk:anbv-mean-square
1. The errors are $-2.27$, $-0.27$, $-0.27$ and $-2.27$. The sum of the squares is 10.45.
2. Only the principal character. All other $\psi(x, \chi)$ are 0, by the orthogonality of the characters.
:::

::: answer chk:anbv-titchmarsh
1. They are $(1, 12), (2, 6), (3, 4), (4, 3), (6, 2), (12, 1)$. The formula counts those with $d = 1, 2, 3$.
2. The sum of $\frac xd$ over the gap is about $x \log \frac{\sqrt x}{D_0} = 6x \log L$. This is larger than the main term. The primes give the missing factor $\frac 1L$.
3. The same main term and the same error. Now $d \mid p + 1$ is the class $-1$ modulo $d$, which is also prime to $d$.
:::

::: answer chk:anbv-level
1. Let $\varepsilon > 0$ and $\varepsilon_1 = \varepsilon + \theta - \theta'$. Then $x^{\theta' - \varepsilon} = x^{\theta - \varepsilon_1}$, and the claim for $\theta'$ and $\varepsilon$ is the claim for $\theta$ and $\varepsilon_1$.
2. It bounds the mean of the squares over all classes. The worst class of each $q$ can have a large error and change this mean by little.
3. For $x^{0.99}$ the sum of the largest errors should be $O_A(x (\log x)^{-A})$ for every $A$. For $x (\log x)^{-10}$ this is false.
:::

::: answer chk:anbv-computing
1. $78498 \cdot 1000$, about 78 million.
2. It counts them in the class $p \bmod q$, which is not prime to $q$. Step 3 does not look at this counter.
:::

## Exercises

::: solution exr:anbv-trivial
1. This is the trivial bound $E^*(x, q) \le C_1 \frac{x \log x}{q}$ in the proof of @cor:anbv-weighted. The sum of $\frac1q$ over $q \le Q$ is $O(\log x)$.
2. For $y \le x$ we have $\pi(y; q, a) \le \pi(x; q, a) = O\big( \frac{x}{\varphi(q) \log x} \big)$, since $\frac xq \ge \sqrt x$. Prime powers $p^j$ with $j \ge 2$ add $O(\sqrt x)$ to $\psi$. So $\psi(y; q, a) = O\big( \frac{x}{\varphi(q)} + \sqrt x \big)$, and $E^*(x, q)$ has the same bound. We sum over $q \le Q \le \sqrt x$, use @lem:anbv-phi-sum and get $O(x \log x)$. The theorem must save the power $(\log x)^{A + 1}$ and a constant.
:::

::: solution exr:anbv-from-grh
By @eq:anbv-under-grh the sum is $O(Q \sqrt x \log^2 x)$ with an absolute constant. For $Q \le \sqrt x \, (\log x)^{-A - 2}$ this is $O(x (\log x)^{-A})$.
:::

::: solution exr:anbv-totient-sum
Every $q \le Q$ is a product of powers of primes $p \le Q$, and $\frac1\varphi$ is multiplicative. So
$$ \sum_{q \le Q} \frac{1}{\varphi(q)} \le \prod_{p \le Q} \Big( 1 + \sum_{j \ge 1} \frac{1}{p^{j - 1}(p - 1)} \Big) \le \exp\Big( \sum_{p \le Q} \frac{p}{(p - 1)^2} \Big) . $$
Since $\frac{p}{(p - 1)^2} = \frac1p + O(p^{-2})$, the exponent is $\log\log Q + O(1)$ by @thm:ands-mertens.
:::

::: solution exr:anbv-zeta-product
We have $p^2 - p + 1 = \frac{p^3 + 1}{p + 1} = \frac{p^6 - 1}{(p^3 - 1)(p + 1)}$. So
$$ 1 + \frac{1}{p(p - 1)} = \frac{p^6 - 1}{p (p^3 - 1)(p^2 - 1)} = \frac{1 - p^{-6}}{(1 - p^{-2})(1 - p^{-3})} . $$
The products over all $p$ of the three factors converge absolutely and are $\frac{1}{\zeta(6)}$, $\zeta(2)$ and $\zeta(3)$. The product over $p \le 7$ is $\frac32 \cdot \frac76 \cdot \frac{21}{20} \cdot \frac{43}{42} = 1.88125$.
:::

::: solution exr:anbv-theta-cost
1. The difference is the sum of $\log p$ over the $p^j \le y$ with $j \ge 2$ in the class. There are at most $\sqrt x$ primes $p \le \sqrt x$, and each gives at most $\log x$. The bound $\pi(\sqrt x) = O\big( \frac{\sqrt x}{\log x} \big)$ of Chebyshev saves the logarithm.
2. Every odd square is 1 modulo 8, and the squares give the main part. For $x = 10^6$ the difference is 1102.4 for $q = 1$ and 1010.3 for $q = 8$ and $a = 1$. In the class 3 only odd powers with $j \ge 3$ occur. They give about $\frac14 x^{1/3} = 25$. The true value is 29.7.
:::

::: solution exr:anbv-abel
Put $c_q = \frac{q}{\varphi(q)} f(q)$ and use partial summation with the factor $\frac1t$:
$$ \sum_{R < q \le Q} \frac{f(q)}{\varphi(q)} = \sum_{R < q \le Q} \frac{c_q}{q} = \frac{F(Q)}{Q} - \frac{F(R)}{R} + \int_R^Q \frac{F(t)}{t^2} \, dt . $$
For $f(q) = \sum^*_{\chi} \max_y |\psi(y, \chi)|$ the theorem gives $F(t) \le C_2 (x + x^{5/6} t + x^{1/2} t^2) L^4$ with $L = \log x$. We leave out the negative term. The terms with $x$ give $\frac xQ + x \big( \frac1R - \frac1Q \big) = \frac xR$, the next ones $x^{5/6} \big( 1 + \log \frac QR \big)$, and the last ones at most $2 x^{1/2} Q$. With $R = R_1$ and the factor $C(1 + L)$ this is @eq:anbv-large-conductors.
:::

::: solution exr:anbv-sieve-weight
1. Each prime $p \mid q$ divides $d$ only, $d'$ only, or both. So there are $3^{\omega(q)}$ pairs.
2. We follow the proof of @cor:anbv-weighted with $L = \log x$. The sum with the square of the weight is $\sum \frac{\mu(q)^2 9^{\omega(q)}}{q} \le \prod_{p \le Q} \big( 1 + \frac9p \big) = O(L^9)$. By Cauchy's inequality the sum is $O_A\big( (x L^{10})^{1/2} (x L^{-A_1})^{1/2} \big)$ if $Q \le \sqrt x \, L^{-A_1 - 5}$. We need $A_1 = 2A + 10$, and then $A_1 + 5 = 2A + 15$.
:::

::: solution exr:anbv-squarefree-shift
From $\mu(m)^2 = \sum_{d^2 \mid m} \mu(d)$ the number is $\sum_{d < \sqrt x} \mu(d) \, \pi(x; d^2, 1)$. The moduli are squares. Let $L = \log x$, $B = A + 5$ and $D = x^{1/4} L^{-B/2}$. For $d \le D$ the moduli $d^2 \le \sqrt x \, L^{-B}$ are different numbers, so @cor:anbv-pi-form bounds the sum of their errors by $O_A(x L^{-A})$. For $d > D$ we use $\pi(x; d^2, 1) \le \frac{x}{d^2}$, and these $d$ give $O\big( \frac xD \big) = O(x^{3/4} L^{B/2})$. The main terms are $\operatorname{li}(x) \sum_{d \le D} \frac{\mu(d)}{\varphi(d^2)}$ with $\varphi(d^2) = d \, \varphi(d)$. The tail of this series is $O(D^{-1/2})$, and the complete sum is $\prod_p \big( 1 - \frac{1}{p(p - 1)} \big) = 0.373956$.

For $x = 10^6$ the number is 29397, and the main term is 29402.8.
:::

::: solution exr:anbv-omega-shift
Let $L = \log x$. The number $p - 1 < x$ has at most two prime factors above $x^{1/3}$. So the sum is $\sum_{\ell \le x^{1/3}} \pi(x; \ell, 1) + O(\pi(x))$ over primes $\ell$. For large $x$ we have $x^{1/3} \le \sqrt x \, L^{-6}$, and @cor:anbv-pi-form with $A = 1$ gives $\operatorname{li}(x) \sum_{\ell \le x^{1/3}} \frac{1}{\ell - 1} + O\big( \frac xL \big)$. By Mertens the last sum is $\log\log x + O(1)$. Finally $\operatorname{li}(x) = \pi(x) + O(x L^{-2})$. For $x = 10^6$ the mean of $\omega(p - 1)$ is 3.518, and $\log\log x = 2.626$.
:::

::: solution exr:anbv-phi-shift
As in @exr:ansg-totient-mean the sum is $\sum_{d < x} \frac{\mu(d)}{d} \pi(x; d, 1)$. Let $L = \log x$ and $D = \sqrt x \, L^{-A - 5}$. For $d \le D$ the errors add up to $O_A(x L^{-A})$ by @cor:anbv-pi-form. For $d > D$ the terms are at most $\frac{x}{d^2}$, and they add up to $O\big( \frac xD \big) = O(\sqrt x \, L^{A + 5})$. The main terms are $\operatorname{li}(x) \sum_{d \le D} \frac{\mu(d)}{d \, \varphi(d)}$, and the tail of the series is $O(D^{-1/2})$. For $x = 10^6$ the sum is 29360.9 and the main term 29402.8.
:::

::: solution exr:anbv-almost-all
Let $L = \log x$. We use @thm:anbv-bombieri-vinogradov with $2A$ in place of $A$, so $B = 2A + 5$. Let $Q_1 < q \le 2Q_1$ with $Q_1 = 2^{-j} Q$ and $j \ge 1$. An exception $q$ has $E^*(x, q) > \frac{x}{\varphi(q) L^A} \ge \frac{x}{2 Q_1 L^A}$. The sum of all $E^*(x, q)$ is $O_A(x L^{-2A})$. So the block has $O_A(Q_1 L^{-A})$ exceptions, and the sum over the blocks is $O_A(Q L^{-A})$.
:::

::: solution exr:anbv-fixed-class
No step gets easier. The class enters only in @eq:anbv-class-formula, by the factors $\overline{\chi(a)}$. The next line replaces them by their absolute value 1, and from there on the bound is the same for every $a$. For a single class one would have to use the cancellation between the numbers $\psi(y, \chi)$. This proof throws it away.
:::

::: solution exr:anbv-least-prime
Let $Q_1$ be large, $x = Q_1^2 (\log Q_1)^{19}$ and $L = \log x$. Then $L \le 3 \log Q_1$, and $\frac{x}{L^{18}} \ge 3^{-18} Q_1^2 \log Q_1 \ge 4 Q_1^2$. So $2Q_1 \le \sqrt x \, L^{-9}$, and @exr:anbv-almost-all with $A = 2$ applies to the $q \le 2Q_1$. With at most $O(Q_1 L^{-2})$ exceptions we have $\theta(x; q, a) \ge \frac{x}{\varphi(q)} \big( 1 - \frac{1}{L^2} \big) - O(\sqrt x)$ for all $a$ prime to $q$. The last term is smaller than half of the first, because $\frac{x}{\varphi(q)} \ge \sqrt x \, L^9$. So the class $a$ contains a prime $p \le x$. For $q > Q_1$ this is at most $q^2 (\log q)^{19}$.

Now take $Q_1 = 2^{-j} Q$ with $j \ge 1$ and $Q_1 > \sqrt Q$. There $L \ge \log Q$, and the exceptions add up to $O\big( \frac{Q}{\log^2 Q} \big)$. The $q \le 2 \sqrt Q$ can all be exceptions.
:::

::: solution exr:anbv-prime-plus-product
$R(n) = \sum_{p < n} \tau(n - p)$. Let $L = \log n$ and $D_0 = \sqrt n \, L^{-6}$. The constant $c_1$ below is absolute.

*Primes that divide $n$.* There are $O(L)$ of them, and $\tau(m) = O(m^{1/4})$. They give $O(\sqrt n)$. For $p \nmid n$ every divisor $d$ of $n - p$ is prime to $n$, because a common prime would divide $p$.

*Symmetry.* As in @eq:anbv-symmetry we count the $d$ with $d^2 < n - p$ twice:
$$ R(n) = 2 \sum_{\substack{d < \sqrt n \\ \gcd(d, n) = 1}} \pi(n - d^2; d, n) + O(\sqrt n) . $$
Here the length $n - d^2$ depends on $d$. So for $d \le D_0$ we need @cor:anbv-pi-form with the maximum over $y$. The errors add up to $O\big( \frac nL \big)$. We replace $\operatorname{li}(n - d^2)$ by $\operatorname{li}(n)$. This costs $O\big( \sum_{d \le D_0} \frac{d^2}{\varphi(d)} \big) = O(D_0^2)$. The gap $D_0 < d < \sqrt n$ gives $O\big( \frac{n \log L}{L} \big)$, as in @eq:anbv-gap.

*The sum over $d$.* It remains to find $G = \sum \frac{1}{\varphi(d)}$ over $d \le D_0$ with $\gcd(d, n) = 1$. The function $f(d) = \frac{d}{\varphi(d)}$ for $\gcd(d, n) = 1$ and $f(d) = 0$ otherwise is multiplicative with $f(p^j) = f(p)$. So $f = \mathbf 1 * g$, where $g$ is 0 at numbers that are not squarefree, $g(p) = \frac{1}{p - 1}$ for $p \nmid n$ and $g(p) = -1$ for $p \mid n$. Then
$$ G = \sum_{d \le D_0} \frac{f(d)}{d} = \sum_{e \le D_0} \frac{g(e)}{e} \Big( \log \frac{D_0}{e} + O(1) \Big) = C(n) \log D_0 + O\Big( \sum_{e = 1}^\infty \frac{|g(e)|}{e} (1 + \log e) \Big) . $$
Here $\sum \frac{g(e)}{e} = C(n)$ is the Euler product, and its tail beyond $D_0$ times $\log D_0$ is part of the error term.

*The error.* Let $W = \sum \frac{|g(e)|}{e} \le C \prod_{p \mid n} \big( 1 + \frac1p \big) \le C \frac{n}{\varphi(n)} = O(\log\log n)$, by the lower bound for $\varphi(n)$ in Section 1.8. For squarefree $e$ we write $\log e = \sum_{p \mid e} \log p$. So
$$ \sum_e \frac{|g(e)|}{e} \log e \le W \sum_p \frac{|g(p)| \log p}{p} \le W \Big( c_1 + \sum_{p \mid n} \frac{\log p}{p} \Big) . $$
The primes $p \le L$ give at most $\log L + O(1)$ in the last sum. There are at most $\frac{L}{\log L}$ primes $p > L$ that divide $n$, and each gives at most $\frac{\log L}{L}$. So the error is $O((\log\log n)^2)$.

*Together.* $R(n) = 2 \big( \frac nL + O\big( \frac{n}{L^2} \big) \big) \big( C(n) (\frac L2 - 6 \log L) + O(\log^2 L) \big) + O\big( \frac{n \log L}{L} \big)$. Since $C(n) \le C$, this is the claim. The convergence is slow: for the prime $n = 999983$ the quotient $\frac{R(n)}{n}$ is 1.958 and $C(n) = 1.944$, but for $n = 10^6$ they are 0.604 and 0.494.
:::

::: solution exr:anbv-bdh-asymptotic
Let $L = \log x$.

1. The square is $\psi(x; q, a)^2 - \frac{2x}{\varphi(q)} \psi(x; q, a) + \frac{x^2}{\varphi(q)^2}$. By @lem:anbv-small-conductors $\psi(x) = x + O\big( \frac xL \big)$. The sum of $\psi(x; q, a)$ over the classes is $\psi(x) + O(L^2)$. So the last two terms give $-\frac{x^2}{\varphi(q)} \big( 1 + O\big( \frac1L \big) \big)$. By @lem:anbv-phi-sum their sum over $q \le x$ is $-Cx^2 L + O(x^2)$. The first term is the sum over pairs with $m \equiv n$.

2. For $m = n = p^j$ there are $x - \frac xp + O(1)$ numbers $q \le x$ that are prime to $p$. From $\psi(x) = x + O\big( \frac xL \big)$ and partial summation we get $\sum_{n \le x} \Lambda(n)^2 = xL + O(x)$. By @thm:ands-mertens the part with $\frac xp$ is at most $x \sum_{p^j \le x} \frac{\log^2 p}{p} = O(xL^2)$.

3. For $m < n$ the $q$ are the divisors of $n - m$, and $q \le x$ holds for all of them. If $\gcd(q, mn) > 1$, a prime divides $q$, $m$ and $n$, so $m$ and $n$ are powers of the same prime $p \le \sqrt x$. There are $O(\sqrt x \, L^2)$ such pairs, and each has the weight $O(L^2 x^{1/8})$. Without them we have $\tau(n - m)$, and with them the change is $O(x)$.

4. As in @eq:anbv-symmetry $\tau(n - m)$ is twice the number of $q \mid n - m$ with $q^2 < n - m$, plus 1 for a square. The squares give at most $\sum_m \Lambda(m) \sqrt x \, L = O(x^{3/2} L)$. So the sum of step 3 is
$$ 4 \sum_{m \le x} \Lambda(m) \sum_{q^2 < x - m} \big( \psi(x; q, m) - \psi(m + q^2; q, m) \big) + O(x^2) . $$
By step 3 we may ask for $\gcd(q, m) = 1$. Let $Q_0 = \sqrt x \, L^{-6}$.

 *Moduli $q \le Q_0$.* The bracket is $\frac{x - m - q^2}{\varphi(q)}$ with an error of at most $2E^*(x, q)$. By @thm:anbv-bombieri-vinogradov with $A = 1$ these errors add up to $O\big( \frac xL \big)$, for all $m$ with the same constant. The sum over $m$ gives $O\big( \frac{x^2}{L} \big)$.

 *Moduli $Q_0 < q < \sqrt x$.* By @thm:anls-brun-titchmarsh the bracket is $O\big( \frac{x}{\varphi(q)} + \sqrt x \big)$. By @eq:anbv-gap these $q$ give $O(x \log L)$ for each $m$, and $O(x^2 \log L)$ in total.

 *The main term.* It is $4 \sum_m \Lambda(m) \sum_q \frac{x - m - q^2}{\varphi(q)}$ over $q \le Q_0$ with $q^2 < x - m$ and $\gcd(q, m) = 1$. We drop three things. The terms with $q^2$ are $O(Q_0^2)$ for each $m$. The $q$ with $p \mid q$ for $m = p^j$ give at most $4x \sum_{p^j \le x} \log p \cdot \frac{C(1 + L)}{p - 1} = O(xL^3)$. The condition $q^2 < x - m$ matters only for $x - m \le Q_0^2 = x L^{-12}$, where the inner sum is $O(x L^{-11})$. What is left is
$$ 4 \Big( \frac{CL}{2} + O(\log L) \Big) \sum_{m \le x} \Lambda(m) (x - m) = 4 \Big( \frac{CL}{2} + O(\log L) \Big) \Big( \frac{x^2}{2} + O\Big( \frac{x^2}{L} \Big) \Big) = Cx^2 L + O(x^2 \log L) . $$
The sum over $m$ is the integral $\int_0^x \psi(u) \, du$.

The terms $Cx^2 L$ of step 1 and step 4 cancel, and $x^2 L$ of step 2 remains.
:::

::: solution exr:anbv-gallagher
1. Expand: $\frac{L'}{L}(1 - 2LG + L^2G^2) = \frac{L'}{L} - 2L'G + L'LG^2$.
2. Let $\sigma = 1 + \frac{1}{\log x}$. For $\operatorname{Re} s = \sigma$ we have $L(s, \chi) G(s, \chi) = \sum_n c(n) \chi(n) n^{-s}$ with $c(n) = \sum_{d \mid n, \, d \le z} \mu(d)$. So $c(1) = 1$, $c(n) = 0$ for $1 < n \le z$, and $|c(n)| \le \tau(n)$. We cut $n > z$ into blocks $N < n \le 2N$ with $N = 2^i z$. By @thm:anls-multiplicative and @eq:anbv-three-bounds the mean square of one block is at most
$$ (N + R^2) \sum_{N < n \le 2N} \frac{\tau(n)^2}{n^{2\sigma}} = O\Big( \Big( 1 + \frac{R^2}{N} \Big) (1 + \log N)^3 N^{-2/\log x} \Big) . $$
The triangle inequality for the square roots gives $\big( 1 + \frac{R}{\sqrt z} \big) \sum_i (1 + \log N)^{3/2} N^{-1/\log x}$. With $N = 2^i z$ the last sum is $O(\log^{5/2} x)$. We square it.
3. This is a reading task. The first part is small to the right of 1 by part 2. The other two have no $L$ in a denominator, so the line can move into the critical strip, and no zeros matter. There one needs mean values of $L$, $L'$ and $G$.
:::

::: solution exr:anbv-compute
There are $664579$ primes up to $10^7$.

| $Q$ | Sum of the largest errors for $q \le Q$ | Share of $\pi(10^7)$ | Share for $x = 10^6$ |
| --- | --- | --- | --- |
| 10 | 2441 | 0.4 percent | 1.1 percent |
| 100 | 12217 | 1.8 percent | 5.9 percent |
| 1000 | 73059 | 11.0 percent | 35.0 percent |
| 3162 | 172293 | 25.9 percent | |

For the same $Q$ the share falls by a factor of about $\sqrt{10} = 3.16\dots$ from $10^6$ to $10^7$. At $Q = \sqrt x$ it is 35.0 percent for $10^6$ and 25.9 percent for $10^7$. The command `go test -v ./T3/average -run TestLevel -args -level 10000000` in the folder `examples` prints this table.
:::

::: solution exr:anbv-lean
The difference of the sums is one sum, and we compare it term by term with the sum on the right. For $\gcd(n, q) = 1$ the step `h1` is $\chi^*(n) = \chi(n)$. Otherwise `h0` says $\chi(n) = 0$, and $|\chi^*(n)| \le 1$ is enough.

```lean
import Mathlib
open Finset ArithmeticFunction

theorem change {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) (N : ℕ) :
    ‖∑ n ∈ Icc 1 N, (vonMangoldt n : ℂ) * χ n -
        ∑ n ∈ Icc 1 N, (vonMangoldt n : ℂ) * χ.primitiveCharacter n‖ ≤
      ∑ n ∈ Icc 1 N with ¬ n.Coprime q, vonMangoldt n := by
  rw [← sum_sub_distrib, sum_filter]
  refine (norm_sum_le _ _).trans (sum_le_sum fun n _ => ?_)
  by_cases h : n.Coprime q
  · have h1 : χ.primitiveCharacter n = χ n := by
      simpa using χ.primitiveCharacter_apply_of_isCoprime
        (Nat.isCoprime_iff_coprime.2 h)
    rw [ite_eq_right (not_not.2 h)]
    exact le_of_eq (by rw [h1, sub_self, norm_zero])
  · have h0 : χ n = 0 := χ.map_nonunit fun u => h ((ZMod.isUnit_iff_coprime n q).1 u)
    rw [ite_eq_left h, h0, mul_zero, zero_sub, norm_neg, norm_mul, Complex.norm_real,
      Real.norm_of_nonneg vonMangoldt_nonneg]
    exact mul_le_of_le_one_right vonMangoldt_nonneg (DirichletCharacter.norm_le_one _ _)
```
:::
