---
title: Solutions
---

## Check yourself

::: answer chk:anrh-opening
1. The points $0.6 - 100i$, $0.4 - 100i$ and $0.4 + 100i$ would also be zeros.
2. A zero off the line would come with a second one at the same height, and then two zeros would be missing. So the missing zero is on the line, and it is simple. The function $Z$ changes its sign there. Between two neighbors with equal signs the number of zeros is even. So the program left a gap, for example at one end of the range.
:::

::: answer chk:anrh-equivalents
1. The integral is at most $C \int_1^\infty x^{-\sigma - 1/2} \, dx = \frac{C}{\sigma - \frac12}$. If $\frac12 + i\gamma$ were a zero of order $m$, the left side would grow like $(\sigma - \frac12)^{-m}$ for $s = \sigma + i\gamma$ and $\sigma \to \frac12$. So $m = 1$.
2. The bound of Step 1 gives only $\frac{1}{\zeta(s)} = O_\delta(|t|^A)$ with some fixed $A$. The new vertical side would then be $O(x^{1/2 + \varepsilon + A})$.
3. $\sigma(12) = 1 + 2 + 3 + 4 + 6 + 12 = 28$. The right side of @eq:anrh-robin is $19.45$, so the inequality fails, but $12$ is not above 5040. The right side of @eq:anrh-lagarias is $28.32$ with $H_{12} = 3.1032$, so this inequality holds.
:::

::: answer chk:anrh-hardy
1. The integral is $22.615 + 8.924 = 31.539$. The integral of $Z$ is $22.615 - 8.924 = 13.691$. If $Z$ had one sign, the two numbers would have the same modulus.
2. In Step 5. For a real function with one sign $\int |Z| = \big| \int Z \big|$, and a sign change of a real continuous function is a zero. Both are false for complex functions.
3. $F'(t) = \frac12 \log \frac{t}{2\pi} - \log n$ is $0$ at $t = 2\pi n^2$. So these are the $n$ with $T \le 2\pi n^2 \le 2T$.
:::

::: answer chk:anrh-density
1. $2\pi (0.8 - 0.5) = 1.885$.
2. Then $P = 1$ and $f = \zeta - 1$. The first term in @eq:anrh-density-balance is $T \log^4 T$, and we save no power of $T$.
3. $3(3 + 5\sigma) = 15(2 - \sigma)$ gives $30\sigma = 21$, so $\sigma = \frac{7}{10}$.
:::

::: answer chk:anrh-short
1. In Step 2, for the upper limit $1 - \eta$ of the integral. Near $\sigma = 1$ the density estimate allows $\log^6 T$ zeros. A zero with $\beta_\rho$ close enough to 1 contributes $x^{\beta_\rho - 1} \approx 1$, and this does not tend to $0$.
2. From $1 - \frac1A$ we get $\theta > \frac{7}{12}$ and $\theta > \frac{17}{30}$.
3. Every $\theta > 1 - \frac{0.1}{6.4} = \frac{63}{64} = 0.984375$.
:::

::: answer chk:anrh-lindelof
1. The convexity gives $\mu_\zeta(\frac34) \le \frac{1}{12}$. So $\mu_\zeta(\frac14) = \frac14 + \mu_\zeta(\frac34) \le \frac13$.
2. The lemma needs $\sigma \ge \frac12 + 2\delta$, and its constants depend on $\delta > 0$. At $\sigma = \frac12$ the function $\log \zeta$ has singularities. The continuity of $\mu_\zeta$ closes this gap.
:::

::: answer chk:anrh-turing
1. $N(g_n) = 1 + n$.
2. $N(1000)$ is 648 or 649. In the second case one zero is missing. It is on the line and simple, because zeros off the line come in pairs of the same height. So the list is not proved to be complete.
3. The number $2 + \frac15 \log x_m$ is divided by $x_m - x_0$, and it grows more slowly than this length.
:::

::: answer chk:anrh-consequences
1. If the least nonresidue were $n = ab$ with $1 < a, b < n$, then $a$ and $b$ would be residues, and so would $n$.
2. In Step 2. For $\chi_0$ the function $\frac{L'}{L}$ has a pole at $1$, which gives the main term $y$. Then both sides of the comparison agree.
3. None of it, even under the Riemann hypothesis. The theorem is about $F(\alpha, T)$ for $|\alpha| < 1$, and the density needs all $\alpha$.
:::

::: answer chk:anrh-computing
1. The bound $U = 650.0475$ does not exclude $N(1000) = 650$.
2. Above the pair the list has $K \le N(T) - 2$ entries. The bound satisfies $U \ge N(T) \ge K + 2$ for all points $x_j$. So step 3 of @alg:anrh-turing never returns "complete", and we must search with a smaller step.
:::

## Exercises

::: solution exr:anrh-four-points
Let $\rho = \beta + i\gamma$. There are no real zeros in the strip by @eq:anzf-negative, so $\gamma \neq 0$. The heights of $\rho$ and $1 - \bar\rho = 1 - \beta + i\gamma$ are $\gamma$, and those of $\bar\rho$ and $1 - \rho$ are $-\gamma$. The two numbers with the same height are equal if and only if $\beta = \frac12$. So there are two numbers for $\beta = \frac12$ and four otherwise.
:::

::: solution exr:anrh-modulus
For $\rho = \beta + i\gamma$ we have $|\rho|^2 - |1 - \rho|^2 = \beta^2 - (1 - \beta)^2 = 2\beta - 1$. This is $0$ if and only if $\beta = \frac12$.
:::

::: solution exr:anrh-robin-values
For $5040$ the example gives $19\,344 > 19\,237.1$. For $10\,080 = 2^5 \cdot 3^2 \cdot 5 \cdot 7$ we have $\sigma = 63 \cdot 13 \cdot 6 \cdot 8 = 39\,312$, and the right side is $39\,877.5$. So the inequality holds for $10\,080$. It fails for $5040$, but Robin's criterion speaks only about $n > 5040$. Neither number disproves the hypothesis.
:::

::: solution exr:anrh-sign-change
Between $a$ and $b$ the function $Z$ has finitely many zeros. If $Z$ kept its sign at each of them, then $Z(a) Z(b) > 0$. So $Z$ changes its sign at some $t$. Near this $t$ we have $Z(u) = (u - t)^m g(u)$ with $g(t) \neq 0$, and $m$ is odd. Since $Z(u) = e^{i\vartheta(u)} \zeta(\frac12 + iu)$ and $\vartheta$ is analytic, $m$ is the order of the zero $\frac12 + it$ of $\zeta$. Zeros of even order give no sign change. No such zero is known.
:::

::: solution exr:anrh-lcm
By @exr:cheb-lcm part 4 says $\psi(n) = n + O(\sqrt n \log^2 n)$ for integers $n \ge 2$. This is part 2 for $x = n$. In the other direction let $x \ge 2$ and $n = \lfloor x \rfloor$. Then $\psi(x) = \psi(n)$ and $|x - n| < 1$. So $\psi(x) = x + O(1) + O(\sqrt x \log^2 x)$. The same argument works with $O_\varepsilon(n^{1/2 + \varepsilon})$.
:::

::: solution exr:anrh-liouville
Both sides of $\lambda(n) = \sum_{d^2 \mid n} \mu(\frac{n}{d^2})$ are multiplicative. For $n = p^k$ the sum is $\sum_{2j \le k} \mu(p^{k - 2j})$, which is $1$ for even $k$ and $-1$ for odd $k$. Summation over $n \le x$ gives the first formula. For the second one insert it:
$$ \sum_{d \le \sqrt x} \mu(d) L\Big( \frac{x}{d^2} \Big) = \sum_{d, e} \mu(d) M\Big( \frac{x}{d^2 e^2} \Big) = \sum_{m \le \sqrt x} M\Big( \frac{x}{m^2} \Big) \sum_{d \mid m} \mu(d) = M(x) . $$
If one of the functions is $O_\varepsilon(x^{1/2 + \varepsilon})$, then the other one is at most a constant times $\sum_{d \ge 1} \big( \frac{x}{d^2} \big)^{1/2 + \varepsilon} = \zeta(1 + 2\varepsilon) \, x^{1/2 + \varepsilon}$. Now use @thm:anrh-mobius.
:::

::: solution exr:anrh-hardy-interval
Let $H = T^a \le T$. In Step 1 the main term is now $H$, and the errors do not change: $\int_T^{T+H} |Z| \, dt \ge H - O(T^{1/2})$. The bounds in Steps 3 and 4 hold for every subinterval of $[T, 2T]$, so $\int_T^{T+H} Z \, dt = O(T^{7/8})$. If $Z$ has no sign change, then $T^a = O(T^{7/8})$. This is false for $a > \frac78$ and large $T$. So every $a$ with $\frac78 < a < 1$ works. The interval $[T, 2T]$ contains at least $\frac12 T^{1 - a}$ such intervals without common points. So $N_0(T) \ge c_a T^{1 - a}$ with some $c_a > 0$, that is, almost $T^{1/8}$.
:::

::: solution exr:anrh-few-zeros
Take $f = \zeta$, $a = \frac12 + \frac\delta2$, $b = 3$ and $T_1 = 2$. Let $T_2$ be a number in $[T, T + 1]$ that is not the height of a zero. Each zero that we count contributes at least $2\pi \cdot \frac\delta2$ to the left side of @eq:anrh-littlewood. On the right side the logarithm is concave, so Jensen's inequality and @thm:anzf-mean-square give
$$ \int_2^{T_2} \log |\zeta(a + it)| \, dt \le \frac{T_2 - 2}{2} \log\Big( \frac{1}{T_2 - 2} \int_2^{T_2} |\zeta(a + it)|^2 \, dt \Big) = O_\delta(T) . $$
On $\sigma = 3$ we have $\big| \log |\zeta| \big| \le \log \zeta(3)$, which gives $O(T)$. The proof of @prop:anxf-s-bound shows $\arg \zeta(\sigma + iT_2) = O(\log T)$ for $\frac12 \le \sigma \le 3$. So the right side is $O_\delta(T)$, and $N(\frac12 + \delta, T) = O_\delta(T)$. Since $N(T)$ is about $\frac{T}{2\pi} \log T$, almost all zeros lie to the left of $\frac12 + \delta$.
:::

::: solution exr:anrh-density-exponent
Choose $a$ with $1 - \theta < a < \frac1A \le \frac12$, and $T = x^a$. Step 1 of the proof of @thm:anrh-hoheisel does not change. In Step 2 the zeros with $\beta_\rho \le \frac12$ contribute $O(x^{a - 1/2} \log x) = o(1)$. The number $N(\frac12, T) x^{-1/2}$ has the same bound. In the integral
$$ N(u, T) \, x^{u - 1} = O\big( x^{-(1 - Aa)(1 - u)} \log^B T \big) , \qquad 1 - Aa > 0 . $$
So the second term is $O_a\big( x^{-(1 - Aa)\eta} \log^B T \big)$. In the region of Vinogradov and Korobov $\eta \log x$ is at least $c'' (\log T)^{1/3} (\log\log T)^{-1/3}$, so $x^{-(1 - Aa)\eta}$ is smaller than each power of $\frac{1}{\log T}$. Step 4 does not change. For $A = \frac{12}{5}$ we get every $\theta > \frac{7}{12}$.
:::

::: solution exr:anrh-lindelof-density
*Step 1: a convex function.* Let $F$ be holomorphic for $\frac12 \le \sigma \le 2$, with $F(s) = O(\frac{1}{1 + t^2})$. The theory of the Fourier transform gives $F(\sigma + it) = \int g(u) e^{(\sigma + it)u} \, du$ with one function $g$ for all $\sigma$. So $I(\sigma) = \int |F(\sigma + it)|^2 \, dt = 2\pi \int |g(u)|^2 e^{2\sigma u} \, du$, and $\log I(\sigma)$ is convex by Hölder's inequality.

*Step 2: two mean squares.* Take
$$ F(s) = f(s) \, \frac{s - 1}{s + 1} \, \exp\Big( \Big( \frac{s - \frac32 iT}{T} \Big)^2 \Big) , \qquad f = \zeta P - 1 , \quad X = T . $$
The fraction removes the pole of $\zeta$. The last factor is bounded from below for $T - 1 \le t \le 2T + 1$, and it decays fast for $|t| \ge 4T$. On $\sigma = \frac12$ the Lindelöf hypothesis gives $\zeta = O_\varepsilon((1 + |t|)^\varepsilon)$, and the mean square of $P$ over an interval of length $V \ge T$ is $O(V \log T)$ by @thm:anls-mean-value. So $I(\frac12) = O_\varepsilon(T^{1 + 2\varepsilon})$. On $\sigma_2 = 1 + \frac{1}{\log T}$ we have $f = \sum_{n > T} c_n n^{-s}$ with $|c_n| \le \tau(n)$. The mean value theorem gives
$$ I(\sigma_2) = O\Big( \sum_{n > T} \frac{\tau(n)^2}{n^{2\sigma_2}} (T + n) \Big) = O\big( \zeta(1 + \tfrac{2}{\log T})^4 \big) = O(\log^4 T) . $$

*Step 3: between the lines.* For $\frac12 \le \sigma_0 \le 1$ the convexity gives $I(\sigma_0) \le I(\frac12)^\lambda I(\sigma_2)^{1 - \lambda}$ with $\lambda = \frac{\sigma_2 - \sigma_0}{\sigma_2 - \frac12} \le 2(1 - \sigma_0) + \frac{2}{\log T}$. So $\int_{T-1}^{2T+1} |f(\sigma_0 + it)|^2 \, dt = O_\varepsilon(T^{2(1 - \sigma_0) + 3\varepsilon})$.

*Step 4: the zeros.* For $\sigma \ge \frac12 + \frac{1}{\log T}$ put $\sigma_0 = \sigma - \frac{1}{\log T}$. Steps 2, 4 and 5 in the proof of @thm:anrh-density work with $X = T$. There the line $\sigma = 3$ contributes $O(T^{-3} \log^2 T)$. So each block has $O_\varepsilon(T^{2(1 - \sigma) + 4\varepsilon})$ zeros. For smaller $\sigma$ the bound $O(T \log T)$ for all zeros is enough. This is the density hypothesis for all $\sigma$. Ingham did the same with $\mu_\zeta(\frac12) \le c$ and found $A = 2 + 4c$ [@ingham1937].
:::

::: solution exr:anrh-least-prime
Let $x = C \varphi(q)^2 \log^4 q$ with $C \ge 10$. Since $\varphi(q)^2 \ge \frac q2$ and $\log^4 2 > 0.23$, we have $x \ge q$. The prime powers $p^k \le x$ with $k \ge 2$ contribute $O(\sqrt x)$ to $\psi(x; q, a)$. So
$$ \sum_{p \le x, \ p \equiv a \, (q)} \log p = C \varphi(q) \log^4 q + O\big( \sqrt C \, \varphi(q) \log^2 q \, \log^2 x \big) . $$
Here $\log x = O\big( (1 + \log C) \log q \big)$. So the quotient of the error and the main term is $O\big( (1 + \log C)^2 / \sqrt C \big)$. For a large absolute $C$ it is less than 1, and the sum is positive.
:::

::: solution exr:anrh-moments
Let $0 < \eta \le \min(\sigma - \frac12, \frac12)$ with $\sigma - \eta \neq 1$, and let $1 \le t \le T$. By Mellin inversion $e^{-u} = \frac{1}{2\pi i} \int \Gamma(w) u^{-w} \, dw$ over $\operatorname{Re} w = 2$. So
$$ D(s) = \sum_{n = 1}^\infty \frac{d_k(n)}{n^s} \, e^{-n/N} = \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} \Gamma(w) \, \zeta(s + w)^k N^w \, dw . $$
Move the line to $\operatorname{Re} w = -\eta$, where $\operatorname{Re}(s + w) \ge \frac12$. The pole at $w = 0$ gives $\zeta(s)^k$. The pole of $\zeta^k$ at $w = 1 - s$ gives $O(N e^{-t})$, because $\Gamma$ decays like $e^{-\pi |\operatorname{Im} w|/2}$ up to a power. On the new line $\zeta(s + w) = O_\varepsilon((t + |w| + 1)^\varepsilon)$ by the Lindelöf hypothesis and @prop:anrh-growth-exponent. So $\zeta(s)^k = D(s) + E(s)$ with $E(s) = O_\varepsilon(N^{-\eta} T^\varepsilon + N e^{-t})$.

For $N = T^{1/4}$ we get $\int_1^T |E|^2 \, dt = O(T^{1 - \eta/2 + 2\varepsilon} + T^{1/2}) = o(T)$. Now @thm:anls-mean-value gives
$$ \int_1^T |D(\sigma + it)|^2 \, dt = \sum_{n = 1}^\infty \frac{d_k(n)^2}{n^{2\sigma}} \, e^{-2n/N} (T + O(n)) . $$
Since $d_k(n) = O_\varepsilon(n^\varepsilon)$, the terms with $O(n)$ add up to $O(N^{1 + \varepsilon}) = o(T)$. The other part is $T \big( \sum d_k(n)^2 n^{-2\sigma} + o(1) \big)$, because the series converges for $2\sigma > 1$. The inequality of Cauchy and Schwarz for $D \bar E$ finishes the proof.
:::

::: solution exr:anrh-hardy-theta
1. Let $\Lambda(s) = \pi^{-s/2} \Gamma(\frac s2) \zeta(s)$, so $H(t) = \Lambda(\frac12 + it)$. This function is real and even. We insert $e^{-u} = \frac{1}{2\pi i} \int \Gamma(w) u^{-w} \, dw$ with $u = \pi n^2 z$ and $w = \frac s2$. The sum over $n$ is
$$ \omega(z) = \frac{1}{4\pi i} \int_{2 - i\infty}^{2 + i\infty} \Lambda(s) \, z^{-s/2} \, ds \qquad (z > 0) . $$
Move the line to $\sigma = \frac12$. The pole at $1$ has the residue 1 and gives $\frac12 z^{-1/2}$. Since $H(t)$ decays like $e^{-\pi |t|/4}$ up to a power of $t$, both sides are holomorphic for $\operatorname{Re} z > 0$. For $z = e^{2i\alpha}$ we have $z^{-1/4 - it/2} = e^{-i\alpha/2} e^{\alpha t}$, and
$$ \omega(e^{2i\alpha}) = \tfrac12 e^{-i\alpha} + \frac{e^{-i\alpha/2}}{4\pi} \int_{-\infty}^\infty H(t) \, e^{\alpha t} \, dt . $$
The last integral is $2 \int_0^\infty H(t) \cosh(\alpha t) \, dt$. Multiply by $2\pi e^{i\alpha/2}$, and use $\pi e^{-i\alpha/2} = 2\pi \cos\frac\alpha2 - \pi e^{i\alpha/2}$.

2. Let $\theta = 1 + 2\omega$. Since $e^{-\pi i n^2} = (-1)^n$, we have $\omega(i + \delta) = 2\omega(4\delta) - \omega(\delta)$. So $\frac12 + \omega(i + \delta) = \theta(4\delta) - \frac12 \theta(\delta)$. By $\theta(\delta) = \delta^{-1/2} \theta(\frac1\delta)$ this is $\frac12 \delta^{-1/2} \big( \theta(\frac{1}{4\delta}) - \theta(\frac1\delta) \big)$, as we want. For $\alpha = \frac\pi4 - \kappa$ we have $e^{2i\alpha} = i e^{-2i\kappa} = i + \delta$ with $\delta = 2\kappa + O(\kappa^2)$. So $\operatorname{Re} \frac1\delta \to \infty$ like $\frac{1}{2\kappa}$, and $\omega(\frac{1}{4\delta})$ is exponentially small. The function and all its derivatives in $\alpha$ tend to $0$ for $\alpha \to \frac\pi4$.

3. Differentiate part 1 exactly $2n$ times in $\alpha$, and let $\alpha \to \frac\pi4$. If $H$ has one sign for $t \ge T_0$, monotone convergence allows the limit under the integral:
$$ \int_0^\infty H(t) \, t^{2n} \cosh\frac{\pi t}{4} \, dt = (-1)^{n + 1} \, 2\pi \, 4^{-n} \cos\frac\pi8 \qquad (n = 0, 1, 2, \dots) . $$
Suppose that $H \ge 0$ for $t \ge T_0$, and take $n$ even. The right side is negative, so
$$ \int_{T_0}^\infty H(t) \, t^{2n} \cosh\frac{\pi t}{4} \, dt \le \int_0^{T_0} |H(t)| \, t^{2n} \cosh\frac{\pi t}{4} \, dt \le K \, T_0^{2n} $$
with $K$ independent of $n$. But the left side is at least $m \, (2T_0)^{2n}$, where $m > 0$ is the integral of $H(t) \cosh\frac{\pi t}{4}$ over $[2T_0, 2T_0 + 1]$. This is false for large $n$. If $H \le 0$ for $t \ge T_0$, take $n$ odd. So $H$ changes its sign infinitely often, and so does $Z$.
:::

::: solution exr:anrh-log-zeta-sharp
Let $0 < \varepsilon \le 1 - \sigma$. Take Step 2 in the proof of @lem:anrh-log-zeta with a $\delta < \frac\varepsilon4$ that is also less than $\frac12(\sigma - \frac12)$. For $\sigma_1 \to \infty$ the number $\lambda$ tends to $2(1 + \delta - \sigma) = 2 - 2\sigma + 2\delta$. So some fixed $\sigma_1$ has $\lambda \le 2 - 2\sigma + \varepsilon$. Then $M_2 \le M_1^{1 - \lambda} M_3^\lambda$ with a constant $M_1$ and $M_3 = O_\delta(\log t)$ gives the claim for large $t$. For $t$ in a bounded range the function is bounded.
:::

::: solution exr:anrh-argument
Let $L = \log t$, so $y = \sqrt L$ and $\log y = \frac12 \log\log t$. It is enough to look at large $t$ that are not heights of zeros. Under the hypothesis
$$ f(\sigma) = \sum_\rho \frac{\sigma - \frac12}{(\sigma - \frac12)^2 + (t - \gamma_\rho)^2} . $$

*Part 1.* For $u > 0$ the integral $\frac{1}{2\pi i} \int u^w w^{-2} \, dw$ over $\operatorname{Re} w = 2$ is $\max(\log u, 0)$. So the integral in the exercise gives $\sum_n \Lambda(n) k(n) n^{-s}$ with $k(n) = 1$ for $n \le y$, $k(n) = \frac{\log(y^2/n)}{\log y}$ for $y \le n \le y^2$ and $k(n) = 0$ for $n > y^2$. Move the line to $\operatorname{Re}(s + w) = -\frac12$, where $\frac12 < \sigma \le 2$. At $w = 0$ the residue is $-\frac{\zeta'}{\zeta}(s)$. The pole of $\zeta$ gives $O(\frac{y}{t^2})$. On the new line $|y^w| \le \frac1y$ and $\frac{\zeta'}{\zeta}(s + w) = O(\log(t + |w|))$, so the integral is $O(\frac Ly)$. Therefore
$$ -\frac{\zeta'}{\zeta}(s) = \sum_{n \le y^2} \frac{\Lambda(n) k(n)}{n^s} + \sum_\rho \frac{y^{2(\rho - s)} - y^{\rho - s}}{(\rho - s)^2 \log y} + O(\sqrt L) . $$

*Part 2.* Each term of the sum over $\rho$ is at most $\frac{2 y^{1/2 - \sigma}}{\log y} \cdot \frac{1}{|\rho - s|^2}$. So the sum is at most $\frac{2 y^{1/2 - \sigma}}{(\sigma - \frac12) \log y} f(\sigma)$. At $\sigma_1$ this is $e^{-2} f(\sigma_1)$. The sum over $n$ is $O\big( \sum_{n \le y^2} \Lambda(n) n^{-1/2} \big) = O(y)$. With $s_1 = \sigma_1 + it$ we have $\big| \frac{\zeta'}{\zeta}(s_1) \big| \le e^{-2} f(\sigma_1) + O(\sqrt L)$. The real part of @eq:anzf-log-derivative and Stirling's formula give
$$ f(\sigma_1) = \tfrac12 L + \operatorname{Re} \frac{\zeta'}{\zeta}(s_1) + O(1) \le \tfrac12 L + e^{-2} f(\sigma_1) + O(\sqrt L) . $$
So $f(\sigma_1) = O(L)$. The quotient $\frac{f(\sigma)}{\sigma - 1/2}$ decreases in $\sigma$. Hence for $\sigma_1 \le \sigma \le 2$ the sum over $\rho$ is at most $y^{1/2 - \sigma} f(\sigma_1) = O(y^{1/2 - \sigma} L)$.

*Part 3.* We have $\pi S(t) = -\int_{1/2}^\infty \operatorname{Im} \frac{\zeta'}{\zeta}(\sigma + it) \, d\sigma$, and the part $\sigma \ge 2$ is $O(1)$. For $\sigma_1 \le \sigma \le 2$ the three terms give
$$ O\Big( \sum_{n \le y^2} \frac{\Lambda(n)}{\sqrt n \, \log n} \Big) + O\Big( \frac{L}{\log y} \Big) + O(\sqrt L) = O\Big( \frac{L}{\log L} \Big) . $$
Let $a = \sigma_1 - \frac12 = \frac{2}{\log y}$. For $\frac12 < \sigma \le \sigma_1$ put $v = \sigma - \frac12$, and compare with $s_1$. By @eq:anzf-log-derivative
$$ \operatorname{Im} \frac{\zeta'}{\zeta}(s) = \operatorname{Im} \frac{\zeta'}{\zeta}(s_1) - \sum_\rho \frac{(t - \gamma_\rho)(a^2 - v^2)}{(v^2 + (t - \gamma_\rho)^2)(a^2 + (t - \gamma_\rho)^2)} + O(1) . $$
The first term is $O(L)$, and its integral over an interval of length $a$ is $O(\frac{L}{\log L})$. For one zero $\int_0^\infty \frac{|t - \gamma|}{v^2 + (t - \gamma)^2} \, dv = \frac\pi2$. So the sum contributes at most $\frac\pi2 \sum_\rho \frac{a^2}{a^2 + (t - \gamma_\rho)^2} = \frac\pi2 \, a \, f(\sigma_1) = O(\frac{L}{\log L})$.
:::

::: solution exr:anrh-montgomery
1. $\int_0^\infty e^{-2v} (e^{iuv} + e^{-iuv}) \, dv = \frac{1}{2 - iu} + \frac{1}{2 + iu} = \frac{4}{4 + u^2}$. With $u = \gamma - \gamma'$ the double sum is
$$ \int_{-\infty}^\infty e^{-2|v|} \, \Big| \sum_{0 < \gamma \le T} T^{i\alpha\gamma} e^{i\gamma v} \Big|^2 \, dv \ge 0 . $$
The exchange of $\gamma$ and $\gamma'$ replaces $\alpha$ by $-\alpha$ and does not change the sum.

2. This is a reading task. The outline is as follows. Near $\alpha = 0$ the function $F(\alpha, T)$ has a peak with the integral 1, which the limit for a fixed $\alpha \neq 0$ does not show. Multiply $F$ by $\frac1\lambda \max\big( 0, 1 - \frac{|\alpha|}{\lambda} \big)$ with $0 < \lambda < 1$, and integrate. The peak gives $\frac1\lambda$, and $|\alpha|$ gives $\frac\lambda3$. On the other side stands a sum over pairs of zeros with the weight $\big( \frac{\sin x}{x} \big)^2 \frac{4}{4 + (\gamma - \gamma')^2} \ge 0$, where $x = \frac{\lambda}{2} (\gamma - \gamma') \log T$. The pairs with $\gamma = \gamma'$ give $\sum_\rho m_\rho$, where $m_\rho$ is the order of $\rho$ and each zero is counted with its order. So $\sum_\rho m_\rho \le \big( \frac1\lambda + \frac\lambda3 + o(1) \big) N(T)$. For $\lambda \to 1$ the bound is $\frac43 N(T)$. Since $2 - m_\rho \le 0$ for $m_\rho \ge 2$, the number of simple zeros is at least $\sum_\rho (2 - m_\rho) \ge \big( \frac23 - o(1) \big) N(T)$.
:::

::: solution exr:anrh-compute
| $T$ | Sign changes up to $T$ | $x_m$ | $U$ |
| --- | --- | --- | --- |
| 200 | 79 | 210 | 79.8075 |
| 300 | 138 | 315 | 138.6915 |
| 1000 | 649 | 1010 | 649.8188 |

In each row $U < K + 1$, so the list is complete. For $T = 1000$ the point $x_m = 1005$ gives 650.0475 and is too close. The package `examples/T3/critical` contains these programs. The other points $x_j$ lie between neighboring zeros above $T$.
:::

::: solution exr:anrh-lean
In Mathlib the statement has two exceptions: the trivial zeros $s = -2(n + 1)$ and the point $s = 1$. The first ones have a negative real part, and the second one has the real part 1. So neither is in the open strip.

```lean
import Mathlib

theorem re_eq_half (h : RiemannHypothesis) {s : ℂ} (hs : riemannZeta s = 0)
    (h0 : 0 < s.re) (h1 : s.re < 1) : s.re = 1 / 2 := by
  refine h s hs ?_ ?_
  · rintro ⟨n, rfl⟩
    norm_num at h0
    have := n.cast_nonneg (α := ℝ)
    linarith
  · rintro rfl
    simp at h1
```
:::
