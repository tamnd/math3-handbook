---
title: Solutions
---

## Check yourself

::: answer chk:anxf-opening
1. The period is $\frac{2\pi}{100} = 0.0628$. The amplitude is $\frac{2}{|\rho|} = 0.0200$, times $\sqrt x$.
2. One period is the factor $e^{0.4445} = 1.56$, and $20.05 \cdot 1.56 = 31.3$.
3. Like $x^{0.9}$: its size is $\frac{2 x^{0.9}}{|\rho|}$.
:::

::: answer chk:anxf-perron
1. The bound is $\frac{2}{80 \pi \log 2} = 0.0115$. The true difference in the table is $0.0052$.
2. Here $a_n = 1$, so the sum counts the numbers $1, \dots, 6$ and one half of $7$. It is $6\frac12$.
3. Put $u = xv$. Then $\int_0^\infty w(\frac ux) \, u^{s - 1} \, du = x^s \, W(s)$.
:::

::: answer chk:anxf-counting
1. $S(30)$ is near $3 - 3.5647 = -0.5647$.
2. It falls by the growth of the smooth part between $\gamma_1$ and $\gamma_2$. At $\gamma_2$ it jumps up by the order of the zero.
3. The main term is $\frac{10}{\pi} \log \frac{1009 \cdot 10}{2\pi e} = 20.3$. So there are about $20$ zeros, up to an error $O(\log 10090)$.
:::

::: answer chk:anxf-local
1. By the theorem $N(T + 1) - N(T)$ is the growth of the smooth part plus $S(T + 1) - S(T) + O(\frac1T)$. The smooth part has the derivative $\frac{1}{2\pi} \log \frac{T}{2\pi}$, so each part is $O(\log T)$.
2. The sum $\sum_\rho \frac{1}{s - \rho}$ does not converge absolutely, because $\sum \frac{1}{|\rho|}$ diverges. The second fraction makes the terms as small as $\frac{1}{|\rho|^2}$.
3. The cotangent has a pole at $-4$. This is the trivial zero, and there $\frac{\zeta'}{\zeta}$ itself has a pole.
:::

::: answer chk:anxf-explicit
1. The number $6$ is not a prime power, so the left side is $\psi(6) = \log 60$. At $7$ it is the middle of the jump, $\log 60 + \frac12 \log 7$.
2. The reader with $T = 5000$: here $\frac xT = 0.02$ is smaller than the distance $0.5$. For $T = 50$ it is $2$.
3. In the bound $|W(s)| \le \frac{C_w}{|s(s + 1)|}$ of @prop:anxf-mellin-inversion. It makes the sum over the zeros and the integrals over the lines converge absolutely.
:::

::: answer chk:anxf-error
1. $O\big( x \exp(-c' (\log x)^{2/3}) \big)$.
2. Take $\eta = 0.1$ and $T = x^{0.1}$, or any larger $T \le x$. The error is $O(x^{0.9} \log^2 x)$.
3. Then $\eta$ is about $\frac{c}{\log x}$ and $x^{-\eta} = e^{-c}$ is a constant. The bound is $O(x \log^2 x)$, which is worse than the trivial one.
:::

::: answer chk:anxf-characters
1. We lose the prime powers $2, 4, 8, 3, 9$. So the difference is $-(3 \log 2 + 2 \log 3) = -\log 72 = -4.28$.
2. The sum $\sum_{|\gamma_\rho| \le 1} \frac1\rho$ and a part of the error term. Both come from $-\frac{L'}{L}(0, \chi)$. There is no term with $\log x$, since $a = 1$.
3. One of these zeros may be an exceptional zero $\beta_1$ close to $1$. Its term has the size $x^{\beta_1}$, which can be much larger than $\sqrt x$.
:::

::: answer chk:anxf-riemann
1. The integral in @eq:anxf-difference-integral converges for $\sigma > 0.6$. So no zero has $\sigma > 0.6$, and by symmetry no nontrivial zero has $\sigma < 0.4$.
2. In step 1: a zero on $(\frac12, 1)$ would be a real singularity, and the lemma of Landau would stop there. In step 2: a zero at $\frac12$ would add to the residue $c$.
3. Nothing of interest. The main term is $\frac{x}{\varphi(x)}$, and the error term is larger. The class contains at most one number $n \le x$, so the left side is at most $\log x$.
:::

::: answer chk:anxf-computing
1. The argument of $\zeta$ can change fast where $|\zeta|$ is small. A step in proportion to $|\zeta|$ keeps $\frac wv$ in the disc around $1$ with the radius $\frac12$.
2. The count gives $N(100) = 29$, so two zeros are missing. They may be a close pair on the line between two points of the grid, or a pair off the line. A finer grid decides.
3. The error term in @eq:anxf-truncated has no explicit constant. So the output has no proved distance from $\psi_0(x)$.
:::

## Exercises

::: solution exr:anxf-kernel-one
On the segment $s = b + it$ and $ds = i \, dt$. So the value is
$$ \frac{1}{2\pi} \int_{-T}^T \frac{b - it}{b^2 + t^2} \, dt = \frac1\pi \arctan \frac Tb , $$
because the odd part cancels. For $T \to \infty$ the arctangent tends to $\frac\pi2$, and the value tends to $\frac12$. For $b = 1$ and $T = 5$ we get $\frac{1.3734}{\pi} = 0.4372$, as in the table.
:::

::: solution exr:anxf-residues
At $0$ the function $\frac{x^s}{s}$ has the residue $1$, and $-\frac{\zeta'}{\zeta}$ is holomorphic. The residue is $-\frac{\zeta'}{\zeta}(0) = -\log 2\pi$. At $-2k$ the zeta function has a simple zero, so $-\frac{\zeta'}{\zeta}$ has the residue $-1$. The residue of the product is $-\frac{x^{-2k}}{-2k} = \frac{x^{-2k}}{2k}$.

For $x = 2$ the first three are $\frac18 + \frac1{64} + \frac1{384} = 0.143229$. The sum of all is $-\frac12 \log \frac34 = 0.143841$.
:::

::: solution exr:anxf-amplitudes
The amplitude is $\frac{2}{|\rho|} = \frac{2}{\sqrt{1/4 + \gamma_\rho^2}}$, and the period is $\frac{2\pi}{\gamma_\rho}$.

| zero | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amplitude | $0.0657$ | $0.0607$ | $0.0532$ | $0.0489$ | $0.0462$ | $0.0417$ | $0.0402$ |
| period | $0.2065$ | $0.1908$ | $0.1672$ | $0.1536$ | $0.1450$ | $0.1309$ | $0.1262$ |
:::

::: solution exr:anxf-unbounded
Suppose that $N(T + 1) - N(T) \le C$ for all $T \ge 0$. Add these inequalities for $T = 0, 1, \dots, n - 1$. Then $N(n) \le Cn$ for every $n$. But by @thm:anxf-riemann-von-mangoldt and @prop:anxf-s-bound $\frac{N(n)}{n}$ is $\frac{1}{2\pi} \log \frac{n}{2\pi e} + O\big( \frac{\log n}{n} \big)$, and this tends to infinity.
:::

::: solution exr:anxf-perron-mobius
Here $F(s) = \frac{1}{\zeta(s)}$, $|a_n| \le 1$, $b < 3$ and $x^b = ex$. We estimate the three parts of @eq:anxf-perron-clean.

- The first sum is at most $\zeta(b) \le 1 + \frac{1}{b - 1} = 1 + \log x$. This part is $O\big( \frac{x \log x}{T} \big)$.
- In the second sum the nearest integer on each side of $x$ gives at most $1$. The others on each side have distances of at least $1, 2, 3, \dots$ from $x$. They give at most $\frac xT \sum_{j \le x} \frac1j = O\big( \frac{x \log x}{T} \big)$.
- The last part is at most $\frac1T$.

Also $|M(x) - A_0(x)| \le \frac12$. So
$$ M(x) = \frac{1}{2\pi i} \int_{b - iT}^{b + iT} \frac{x^s}{s \, \zeta(s)} \, ds + O\Big( \frac{x \log x}{T} + 1 \Big) . $$
:::

::: solution exr:anxf-log-mean
The coefficients $a_n = \frac{\Lambda(n)}{n}$ have the series $-\frac{\zeta'}{\zeta}(s + 1)$, which converges absolutely for $\sigma > 0$. By @eq:anxf-perron-limit with $b = 1$ the left side is $\frac{1}{2\pi i} \int -\frac{\zeta'}{\zeta}(s + 1) \frac{x^s}{s} \, ds$. The residues are these.

- Near $0$ we have $-\frac{\zeta'}{\zeta}(s + 1) = \frac1s - \gamma + O(|s|)$ and $\frac{x^s}{s} = \frac1s + \log x + O_x(|s|)$. The residue of the product is $\log x - \gamma$.
- At $s = \rho - 1$ it is $-\frac{x^{\rho - 1}}{\rho - 1}$ for each copy of $\rho$.
- At $s = -2k - 1$ it is $-\frac{x^{-2k - 1}}{-2k - 1} = \frac{x^{-2k - 1}}{2k + 1}$.

The integral moves to the left as in the proof of @thm:anxf-explicit. At good heights $\pm T_1$ the horizontal sides give $O_x\big( \frac{\log^2 T_1}{T_1} \big)$. The left side at $\sigma = -U$ with an even $U$ tends to $0$ for $U \to \infty$. The $O(\log T)$ zeros with $T < |\gamma_\rho| \le T_1$ give terms of size at most $\frac1T$. For $T \to \infty$ all these errors vanish. As a check, for $x = 20.5$ the left side is $2.4749$, and $10$ pairs of zeros give $2.4942$.
:::

::: solution exr:anxf-psi-integral
The left side is $\sum_{n \le x} \Lambda(n)(x - n)$, because each $n$ counts from $t = n$ to $t = x$.

*The kernel.* Since $\frac{1}{s(s + 1)} = \frac1s - \frac{1}{s + 1}$, @lem:anxf-perron-kernel gives for $y > 0$
$$ \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} \frac{y^s}{s(s + 1)} \, ds = \delta(y) - \frac{\delta(y)}{y} = \max\Big( 0, 1 - \frac1y \Big) . $$
This integral converges absolutely. Put $y = \frac xn$, multiply by $x \Lambda(n)$ and add over $n$:
$$ \int_1^x \psi(t) \, dt = \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} -\frac{\zeta'}{\zeta}(s) \, \frac{x^{s + 1}}{s(s + 1)} \, ds . $$

*The residues.* At $1$ it is $\frac{x^2}{2}$, at $\rho$ it is $-\frac{x^{\rho + 1}}{\rho(\rho + 1)}$, and at $0$ it is $-x \log 2\pi$. At $-1$ the factor $\frac{1}{s(s + 1)}$ has the residue $-1$, so we get $\frac{\zeta'}{\zeta}(-1)$. At $-2k$ we get $-\frac{x^{1 - 2k}}{(-2k)(1 - 2k)} = -\frac{x^{1 - 2k}}{2k(2k - 1)}$.

*The other sides.* The horizontal sides at good heights give $O_x\big( \frac{\log^2 T_1}{T_1^2} \big)$. On $\sigma = -U$ with odd $U \ge 3$ the integrand is $O\big( x^{1 - U} \frac{\log 2|s|}{|s|^2} \big)$, and its integral tends to $0$ for $U \to \infty$. The sum over the zeros converges absolutely, since $\sum |\rho|^{-2} < \infty$.

As a check take $x = 20.5$. The left side is $175.4695$. The right side with $10$ pairs of zeros is $175.5991$, where $\frac{\zeta'}{\zeta}(-1) = 1.985054$.
:::

::: solution exr:anxf-square-sum
1. By @eq:anzf-b-sum and @eq:anzf-b-value we have $2 \sum_\rho \operatorname{Re} \frac1\rho = -2B = 2 + \gamma - \log 4\pi$. If $\beta_\rho = \frac12$, then $2 \operatorname{Re} \frac1\rho = \frac{2\beta_\rho}{|\rho|^2} = \frac{1}{|\rho|^2}$.
2. Let $R = \sum_{|\gamma_\rho| > T} 2 \operatorname{Re} \frac1\rho$. By part 1 and the hypothesis $R = a - \sum_{|\gamma_\rho| \le T} \frac{1}{|\rho|^2}$. The zero $1 - \bar\rho$ has the same height and the same order as $\rho$. So we may replace $2 \operatorname{Re} \frac1\rho$ by the sum of the two real parts:
$$ R = \sum_{|\gamma_\rho| > T} \Big( \frac{\beta_\rho}{\beta_\rho^2 + \gamma_\rho^2} + \frac{1 - \beta_\rho}{(1 - \beta_\rho)^2 + \gamma_\rho^2} \Big) \ge \sum_{|\gamma_\rho| > T} \frac{1}{1 + \gamma_\rho^2} . $$
For $|\gamma_\rho| > T$ the last term is at least $\frac{1}{\gamma_\rho^2} \big( 1 + \frac{1}{T^2} \big)^{-1}$.
3. $(1 + 10^{-6})(0.0461914 - 0.0442601) = 0.0019313$. The bound needs that all zeros up to $1000$ are on the line, which Section 7.9 checks.
:::

::: solution exr:anxf-mobius-error
Let $c$ be the constant of @prop:anzr-bounds, $2 \le T$, $\sigma_1 = 1 - \frac{c}{2 \log(T + 2)}$ and $b = 1 + \frac{1}{\log x}$. Take the rectangle with $\sigma_1 \le \sigma \le b$ and $|t| \le T$. For $|t| \ge 2$ it has no zero of $\zeta(s)$ by the proposition, and for $|t| \le 2$ there is none by @prop:anzf-no-low-zero. At $s = 1$ the function $\frac{1}{\zeta(s)}$ has a zero, not a pole. So $\frac{x^s}{s \, \zeta(s)}$ is holomorphic in the rectangle, and the integral over the right side is the integral over the three other sides.

- On the horizontal sides $\frac{1}{\zeta(s)} = O(\log T)$ and $|x^s| \le ex$. They give $O\big( \frac{x \log T}{T} \big)$.
- On the left side $\frac{1}{\zeta(s)}$ is bounded for $|t| \le 2$, because these $s$ lie in a compact set without zeros. For $|t| \ge 2$ it is $O(\log|t|)$. This side gives $O\big( x^{\sigma_1} \big( 1 + \int_2^T \frac{\log t}{t} \, dt \big) \big) = O(x^{\sigma_1} \log^2 T)$.

With @exr:anxf-perron-mobius
$$ M(x) = O\Big( x^{\sigma_1} \log^2 T + \frac{x \log x + x \log T}{T} + 1 \Big) . $$
Now let $T = e^{\sqrt{\log x}}$. For $x \ge 2$ this is larger than $2$, and $\log(T + 2) \le 2 \log T = 2 \sqrt{\log x}$. So $x^{\sigma_1} \le x \exp\big( -\frac c4 \sqrt{\log x} \big)$ and $\frac xT = x \exp( -\sqrt{\log x} )$. The factors $\log x$ go into the exponential, and we get the claim for each constant below $\frac c4$.
:::

::: solution exr:anxf-jump
By @eq:anxf-explicit $f(x) = x - \log 2\pi - \frac12 \log(1 - x^{-2}) - \psi_0(x)$ for $x > 1$. The first three terms are continuous. Let $g$ be their value at $p^k$. The function $\psi_0$ has the limit $\psi(p^k) - \log p$ from the left, the limit $\psi(p^k)$ from the right, and the mean of the two at $p^k$. So $f$ falls at $p^k$ from $g - \psi(p^k) + \log p$ to $g - \psi(p^k)$, and its value there is the mean of these two numbers.

Each partial sum is a finite sum of continuous functions. If the convergence were uniform on an interval around $p^k$, then $f$ would be continuous there. It is not.
:::

::: solution exr:anxf-landau-sum
Let $T_1 \in [T, T + 1]$ be a good height. All zeros have $|\gamma_\rho| > 14$, so by the residue theorem the integral of $\frac{1}{2\pi i} \frac{\zeta'}{\zeta}(s) x^s$ around the rectangle is $\sum_{0 < \gamma_\rho \le T_1} x^\rho$.

*The right side.* On $\sigma = 2$ the series of $\frac{\zeta'}{\zeta}$ converges uniformly, and we get
$$ - \frac{1}{2\pi} \sum_{n = 1}^\infty \Lambda(n) \Big( \frac xn \Big)^2 \int_1^{T_1} \Big( \frac xn \Big)^{it} dt . $$
The term with $n = x$, if there is one, is $-\frac{T_1 - 1}{2\pi} \Lambda(x)$. For $n \neq x$ the integral is at most $\frac{2}{|\log(x/n)|}$. These numbers are bounded for fixed $x$, so the other terms add to $O_x(1)$.

*The top and the bottom.* At the good height $\frac{\zeta'}{\zeta} = O(\log^2 T)$, so the top gives $O_x(\log^2 T)$. The bottom does not depend on $T$.

*The left side.* On $s = -1 + it$ we use @eq:anxf-left. We have to integrate each term times $x^{it}$ over $[1, T_1]$.

- The cotangent is a constant plus $O(e^{-\pi t})$. Together with $\log 2\pi$ this gives $O_x(1)$, because $\int x^{it} dt$ is bounded.
- $-\frac{\zeta'}{\zeta}(2 - it) = \sum \Lambda(n) n^{-2} n^{it}$, and $\int (xn)^{it} dt$ is at most $\frac{2}{\log x}$. The sum is $O_x(1)$.
- $\frac{\Gamma'}{\Gamma}(2 - it) = \log(2 - it) + O(\frac1t)$ by @eq:anzf-digamma. The rest gives $O(\log T)$. We integrate $\log(2 - it) \, x^{it}$ by parts. The boundary terms are $O_x(\log T)$, and the new integral is at most $\frac{1}{\log x} \int_1^{T_1} \frac{dt}{t}$.

So the left side is $O_x(\log T)$. Going from $T_1$ back to $T$ costs $O(\log T)$ terms of size at most $x$, and $\frac{T_1 - T - 1}{2\pi} \Lambda(x) = O_x(1)$. This proves the formula. For $T = 1000$ and $x = 5$ the real part of the sum is $-252.1$, and $-\frac{1000}{2\pi} \log 5 = -256.1$. For $x = 6$ it is $4.8$.
:::

::: solution exr:anxf-half-plane
1. If $\psi(x) - x = O(x^\theta)$, then the integral in @eq:anxf-difference-integral converges absolutely and uniformly on $\sigma \ge \theta + \varepsilon$ for each $\varepsilon > 0$. So its value is holomorphic for $\sigma > \theta$. The left side has a pole at each zero of $\zeta(s)$. Hence there is no zero with $\sigma > \theta$, and $\Theta \le \theta$.
2. Take $T = x$ and $\eta = 1 - \Theta$ in part 1 of @prop:anxf-region-to-error. The error is $O\big( (x^\Theta + 1) \log^2 x \big)$.
3. By part 1 only $\theta \ge \Theta$ are possible, and by part 2 every $\theta > \Theta$ is possible. We know that $\frac12 \le \Theta \le 1$. But no refereed proof of $\Theta < 1$ is known as of December 2026. So no number $\theta < 1$ is proved to be possible. (@sec:anzr-general names a preprint that claims $\Theta \le \frac78$. This answer does not use it.)
:::

::: solution exr:anxf-region-from-error
Let $\psi(u) = u + E(u)$ with $|E(u)| \le K u e^{-c\sqrt{\log u}}$ for $u \ge 2$. The constants below depend only on $c$ and $K$. Let $\tau = |t| + 2$.

1. The terms with $n \le X$ give at most $\sum_{n \le X} \frac{\Lambda(n)}{n} = O(\log X)$ by @eq:ands-mertens-first. Partial summation for the rest gives
$$ \sum_{n > X} \frac{\Lambda(n)}{n^s} = \frac{X^{1 - s}}{s - 1} - \frac{E(X)}{X^s} + s \int_X^\infty \frac{E(u)}{u^{s + 1}} \, du . $$
The first term is at most $\frac{1}{|t|}$ and the second at most $K$. In the last one put $v = \log u$. It is at most
$$ |s| \, K \int_{\log X}^\infty e^{-c \sqrt v} \, dv = \frac{2 |s| K}{c} \Big( \sqrt{\log X} + \frac1c \Big) e^{-c \sqrt{\log X}} . $$
With $\sqrt{\log X} = \frac2c \log \tau$ the exponential is $\tau^{-2}$, and $|s| \le \tau$. So the last term is $O\big( \frac{\log \tau}{\tau} \big) = O(1)$. Together we get $O(\log X) = O(\log^2 \tau) = O(\log^2|t|)$.
2. Let $\rho = \beta_\rho + i\gamma_\rho$ be a zero and $s = \sigma + i\gamma_\rho$ with $1 < \sigma \le 2$. Take real parts in @eq:anxf-local-sum. Every term $\operatorname{Re} \frac{1}{s - \rho'}$ is positive, and the term of $\rho$ is $\frac{1}{\sigma - \beta_\rho}$. So
$$ \frac{1}{\sigma - \beta_\rho} \le \operatorname{Re} \frac{\zeta'}{\zeta}(s) + O(\log|\gamma_\rho|) \le C \log^2|\gamma_\rho| . $$
Let $\sigma \to 1$. Then $1 - \beta_\rho \ge \frac{1}{C \log^2|\gamma_\rho|}$.
3. The region that gave this error has the width $\frac{c_0}{\log|\gamma_\rho|}$. We get back only $\frac{c'}{\log^2|\gamma_\rho|}$, which is narrower. If we put this region into @prop:anxf-region-to-error, then $\alpha = 2$ gives the exponent $\frac13$ and not $\frac12$. So this road back loses something.
:::

::: solution exr:anxf-short-gaps
Let $m(T) = \frac{T}{2\pi} \log \frac{T}{2\pi e}$. By @thm:anxf-riemann-von-mangoldt and @prop:anxf-s-bound there is a $K$ with $|N(T) - m(T)| \le K \log T$ for $T \ge 2$. The derivative $m'(T) = \frac{1}{2\pi} \log \frac{T}{2\pi}$ increases, and for $T \ge 40$ it is at least $\frac{1}{4\pi} \log T$, since $40 > 4\pi^2$. Let $C \ge 2$. Then $\log(T + C) \le \log T + \log C$, and for $T \ge 40$
$$ N(T + C) - N(T) \ge \frac{C}{4\pi} \log T - K \log T - K \log(T + C) \ge \Big( \frac{C}{4\pi} - 2K \Big) \log T - K \log C . $$
We choose $C \ge 41$ so large that $\frac{C}{4\pi} - 2K \ge K \log C + 1$. Then the right side is at least $1$, because $\log T > 1$. So $(T, T + C]$ contains a height. For $0 \le T < 40$ the interval $[T, T + C]$ contains the height $40.9187$.
:::

::: solution exr:anxf-mean-square
Let $U = \log X$ and $g(u) = (\psi(e^u) - e^u) e^{-u/2}$. We need $\frac1U \int_{\log 2}^U g(u)^2 \, du$.

*The formula.* For $\log 2 \le u \le U$, @eq:anxf-truncated with $T = X^2$ gives $g(u) = -s(u) + E(u)$ with
$$ s(u) = \sum_{|\gamma_\rho| \le X^2} \frac{e^{i\gamma_\rho u}}{\rho} , \qquad E(u) = O\Big( u e^{-u/2} + X^{-3/2} \log^2 X \Big) . $$
The first part of $E$ contains the constants, the last logarithm, the term with $\langle x \rangle$ and the difference between $\psi$ and $\psi_0$. So $\int_{\log 2}^U |E(u)|^2 \, du = O(1)$.

*The square of the sum.* The function $s(u)$ is real. We write it as a sum over the different zeros with the factors $m_\rho$ and multiply $s \bar s$ out. The pairs of equal zeros give
$$ (U - \log 2) \sum_{|\gamma_\rho| \le X^2} \frac{m_\rho^2}{|\rho|^2} . $$
The series over all zeros converges, because $m_\rho = O(\log|\gamma_\rho|)$ by @lem:anxf-unit-interval. For two different zeros $\big| \int_{\log 2}^U e^{i(\gamma_\rho - \gamma_{\rho'})u} \, du \big| \le \min\big( U, \frac{2}{|\gamma_\rho - \gamma_{\rho'}|} \big)$. So after the division by $U$ the other pairs give at most
$$ \sum_{\rho \neq \rho'} \frac{m_\rho m_{\rho'}}{|\rho \rho'|} \min\Big( 1, \frac{2}{U |\gamma_\rho - \gamma_{\rho'}|} \Big) . $$

*This tends to $0$.* For $U \ge 1$ each term is at most its value at $U = 1$. We show that the series at $U = 1$ converges. Fix $\rho$ with the height $\gamma_\rho$. There are $O(\log n)$ zeros with $n \le |\gamma_{\rho'}| < n + 1$. Those with $|\gamma_{\rho'} - \gamma_\rho| \le \frac12 |\gamma_\rho|$ add to $O\big( \frac{\log|\gamma_\rho|}{|\gamma_\rho|} \sum_{j \le |\gamma_\rho|} \frac1j \big)$. The smaller ones and the ones with the other sign add to at most this size, and the larger ones to $O\big( \sum_{n > |\gamma_\rho|} \frac{\log n}{n^2} \big)$. So the sum over $\rho'$ is $O\big( \frac{\log^2|\gamma_\rho|}{|\gamma_\rho|} \big)$, and $\sum_\rho \frac{\log^2|\gamma_\rho|}{|\gamma_\rho|^2}$ converges.

Now let $\varepsilon > 0$. Finitely many terms of the series at $U = 1$ have a sum that differs from the whole by less than $\varepsilon$. In the sum with $U$ each of these finitely many terms tends to $0$ for $U \to \infty$. So the whole sum is less than $2\varepsilon$ for large $U$.

*The end.* So $\frac1U \int |s|^2 \, du$ tends to $\sum \frac{m_\rho^2}{|\rho|^2}$. By the Cauchy-Schwarz inequality the mixed term $\frac2U \int |s E| \, du$ is $O\big( \frac{1}{\sqrt U} \big)$. If all zeros are simple, then the limit is $0.0462$ by @exr:anxf-square-sum. The convergence is slow: for $X = 10^6$ the mean is still $0.156$, because small $x$ add a bounded amount to the integral.
:::

::: solution exr:anxf-von-mangoldt
Notes for the reading. An account in English is in [@edwards1974, Chapter 3].

1. From Hadamard's paper of 1893 he takes the product of $\xi(s)$ over the zeros, and with it the convergence of $\sum |\rho|^{-2}$. He proves that the number of zeros with $T \le \gamma_\rho \le T + 1$ is $O(\log T)$. This is our @lem:anxf-unit-interval, with the same idea: the real part of the sum over the zeros at $\sigma = 2$.
2. He does not move a line to the left past the zeros. He puts the sum over the zeros for $\frac{\zeta'}{\zeta}(s)$ into the integral and integrates term by term. The term $\frac{1}{s - \rho} + \frac1\rho = \frac{s}{\rho(s - \rho)}$ gives $\frac{x^\rho}{\rho}$ by the integral of @lem:anxf-perron-kernel with $s - \rho$ in place of $s$. The hard part is the exchange of the sum and the limit $T \to \infty$, and there he needs the number of zeros in short intervals. Our proof needs the same number for the good heights. It gives an error term for each $T$ at once.
3. The same way gives a formula for $\sum_{n \le x} \Lambda(n) n^{-r}$ with a parameter $r \ge 0$, $r \neq 1$. The terms are $\frac{x^{1 - r}}{1 - r}$, $-\frac{x^{\rho - r}}{\rho - r}$, $\frac{x^{-2k - r}}{2k + r}$ and $-\frac{\zeta'}{\zeta}(r)$. Now $\int_0^\infty n^{-r} \, dr = \frac{1}{\log n}$. So the integral over $r$ turns the left side into $\sum_{n \le x} \frac{\Lambda(n)}{\log n}$, which counts a prime power $p^k$ with the weight $\frac1k$. The terms on the right become Riemann's logarithmic integrals. The number of primes then follows by Möbius inversion.
:::

::: solution exr:anxf-compute
The function `PsiFromZeros` in `examples/T3/explicit/psi.go` computes the sum, and `Heights` in `zeros.go` finds the zeros. The first $300$ zeros have heights up to $541.8$. In the folder `examples` run:

```sh
go test -count=1 -timeout 30m -v -run TestExerciseCompute ./T3/explicit -args -long
```

The largest error is $4.945$, at $x = 823.1$. This point is $0.1$ to the right of the prime $823$, and $\frac12 \log 823 = 3.36$ is already half of the jump. At a distance of at least $\frac12$ from all prime powers the largest error is $4.017$, at $x = 823.5$. There $\frac xT = 1.52$. So the sharpness $\frac xT$ is larger than $\frac12$, and the sum with $300$ pairs still sees the jump at $823$ as a slope. For $x \le 100$, where $\frac xT < 0.19$, the largest error at this distance is $0.486$.
:::

::: solution exr:anxf-lean
The rectangle is a product of two closed intervals, so it is compact. The set of zeros in it is the intersection with `riemannZetaZeros`. The number $N(T)$ counts a part of this finite set, with finite orders.

```lean
import Mathlib

open Complex

theorem finite_zeros_in_rectangle (T : ℝ) :
    {s : ℂ | riemannZeta s = 0 ∧ 0 ≤ s.re ∧ s.re ≤ 1 ∧ |s.im| ≤ T}.Finite := by
  have hK : IsCompact (Set.Icc (0 : ℝ) 1 ×ℂ Set.Icc (-T) T) :=
    isCompact_Icc.reProdIm isCompact_Icc
  refine hK.inter_riemannZetaZeros_finite.subset ?_
  rintro s ⟨hs, h0, h1, ht⟩
  exact ⟨⟨⟨h0, h1⟩, abs_le.mp ht⟩, hs⟩
```
:::
