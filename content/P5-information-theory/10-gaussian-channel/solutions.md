---
title: Solutions
---

## Check yourself

::: answer chk:gchn-opening
1. $\frac12 \log 16 = 2$ bits.
2. Take the bits as the binary digits after the point. Without noise the receiver reads all of them. So the limit comes from the noise.
3. The line carried 30,898 bits. With twice the power it is $6200 \cdot \frac12 \log 2001 = 33{,}996$ bits. The gain is 3098 bits in a second, about 10 percent.
:::

::: answer chk:gchn-entropy
1. $h(X) = \log 1 = 0$. The rounded number has about $0 + 10 = 10$ bits. Here this is exact, because all $2^{10}$ cells have the same chance.
2. @eq:gchn-normal-entropy gives $\frac12 \log(8 \pi e) = 3.047$. And $X = 2U$ with a standard normal $U$, so $h(X) = 2.047 + \log 2 = 3.047$.
3. Yes, a uniform law on an interval of $\frac14$ mm has this value. In micrometres the numbers are 1000 times as large, so $h$ is $-2 + \log 1000 = 7.966$.
4. The third one: $\int_1^\infty x^2 \cdot \frac1{x^2} \, dx$ is infinite. The density is bounded by 1 and has only one jump.
:::

::: answer chk:gchn-maximum
1. $\frac12 \log \big( 2 \pi e \cdot \frac14 \big) = 1.047$.
2. In @eq:gchn-normal-divergence take $\mu = s = t = 1$. The result is $\frac{\log e}2 = 0.721$.
3. $-\log g(x)$ for the density $g$ of $\mathcal{N}(0, \sigma^2)$ has a constant and a term with $x^2$, but no term with $x$.
4. Yes. $\log g$ must be a constant plus a multiple of $|x|$. So $g(x) = \frac12 e^{-|x|}$, and the largest value is $\log 2 + \log e = 2.443$.
:::

::: answer chk:gchn-channel
1. The sum of the squares may be at most 4. The first two words have the sum 4 and are allowed. The third one has the sum 5 and is not.
2. $\frac PN = 100$. With half the noise the ratio is 200, and $C$ grows from 3.329 to $\frac12 \log 201 = 3.826$, by nearly half a bit.
3. All values become 1000 times as large. By @prop:gchn-scaling both entropies grow by $\log 1000$, and the difference stays.
4. $P = \frac14 (9 + 1 + 1 + 9) = 5$ and $C = \frac12 \log 6 = 1.292$.
:::

::: answer chk:gchn-coding
1. $(1 + 3)^{50} = 2^{100}$.
2. The sum of the squares has a mean of $n$ times the mean square. With the mean square $P$ this is the border $nP$ itself, and a large share of the drawn words would break the constraint. With $P - \delta$ this share goes to 0.
3. The input alphabet would be infinite. @cor:ccth-real-output is for a finite input alphabet, where the tables of words are a finite set.
4. In the two uses of Chebyshev's inequality. The numbers $J$, $\varepsilon$, $v$ and $s$ depend on the levels. Since they are fixed, $\frac v{n \varepsilon^2}$ and $\frac s{n \delta^2}$ go to 0.
:::

::: answer chk:gchn-converse
1. $R - C - \delta = 0.1$. The bound is $2^{-1000} + \frac{0.7805}{10000 \cdot 0.01}$, which is less than 0.0079.
2. For $P = N$ it is $\frac{(\log e)^2}2 \cdot \frac34 = 0.781$. For $\frac PN \to 0$ it goes to 0.
3. All divergences are 0, so $(1 - e) \log M \le 1$ and $e \ge 1 - \frac1{\log M}$. The output says nothing about the message, and the true least error is $1 - \frac1M$. So the bound is right, but not sharp.
4. In the mean and the variance of $S$. Both bounds use $\sum_i x_i^2 \le nP$ for the word of the message $m$. For a word with more power the mean of $S$ can be above $nC$.
:::

::: answer chk:gchn-parallel
1. With one wet channel $\nu = 1 + 2 = 3$, which is below 4. So the shares are 2 and 0. The second channel gets power if the level is above 4, so for each budget above 3.
2. For $\nu \le \min_j N_j$ all terms $\max(\nu - N_j, 0)$ are 0, but the budget is positive.
3. $0.5 < 0.693$. So for no rate and no band can the error go to 0 in this model.
4. The ratio $\frac P{N_0 W}$ stays the same, so $C_W$ becomes twice as large.
:::

::: answer chk:gchn-epi
1. $X + Y$ has the law $\mathcal{N}(0, 2)$. In @eq:gchn-sum the numbers are $\frac12 \log(4 \pi e) = 2.547$ and 2.047. In @eq:gchn-epi both sides are $4 \pi e = 34.16$.
2. The bounds are 1 and $\frac12 \log(4 + 1) = 1.161$.
3. $f_S$ can be 0 on an interval or can fall to 0 fast, and then nothing bounds the integral of $f_X(s - y) \, |\log f_S(s)|$. The density $g$ is positive, and $|\log g|$ is at most $a + b s^2$.
4. $X + Y = 0$ has no density, so $h(X + Y)$ does not exist. The variables are not independent.
:::

## Exercises

::: solution exr:gchn-triangle
**1.** By symmetry and with $t = \frac{c - |x|}c$ the variable $T = \frac{c - |X|}c$ has the density $2t$ on $[0, 1]$. And $f = \frac tc$. So $h(X) = \log c - \mathbb{E} \log T$. Here $\mathbb{E} \ln T = \int_0^1 2t \ln t \, dt = \big[ t^2 \ln t - \frac{t^2}2 \big]_0^1 = -\frac12$. Hence $h(X) = \log c + \frac12 \log e$.

**2.** The uniform law has $\log(2c) = \log c + 1$. The triangle has $\log c + 0.721$. This is less, as it must be for a law on the same interval (@exr:gchn-interval).
:::

::: solution exr:gchn-units
**1.** By @prop:gchn-scaling the values are $1.5 + 1 = 2.5$, then 1.5, and $1.5 - 2 = -0.5$.

**2.** $1.5 + \log \frac95 = 2.348$.

**3.** With $\Delta = 2^{-8}$ in degrees Celsius it is about $1.5 + 8 = 9.5$ bits, by @thm:gchn-quantization for a density that is continuous on an interval. If Fahrenheit values are stored with 8 binary digits, it is 10.3 bits. The reason is that the cells are then finer. For the same cells the bits do not depend on the unit.
:::

::: solution exr:gchn-ratios
**1.** $\frac PN = 2^{2C} - 1$, so the ratios are 1, 3, 15 and 63.

**2.** From 3 to 63, so by the factor 21.

**3.** One more bit changes $1 + \frac PN$ by the factor 4. For a high ratio the 1 does not matter, so $\frac PN$ grows by nearly the factor 4, which is $10 \log_{10} 4 = 6.02$ dB.
:::

::: solution exr:gchn-equal-channels
**1.** $2(\nu - 1) = 6$, so $\nu = 4$. Each channel gets 3, and the sum is $2 \cdot \frac12 \log 4 = 2$ bits. One channel with all the power has $\frac12 \log 7 = 1.404$.

**2.** The level is $N + \frac Pk$ and the sum is $\frac k2 \log \big( 1 + \frac P{kN} \big)$. Since $\frac{\ln(1 + t)}t \to 1$ for $t \to 0$, the limit is $\frac P{2N} \log e$. This is the computation of @cor:gchn-band.
:::

::: solution exr:gchn-infinite-value
**1.** $f$ is not bounded near 0, and it has no finite limit there from the right. So conditions 2 and 1 fail, while 3 holds. The variable $X = U^2$ has $\mathbb{P}(X \le x) = \sqrt x$, so its density is $f$. We have $-\ln f(x) = \ln 2 + \frac12 \ln x$, and $\mathbb{E} \ln X = 2 \, \mathbb{E} \ln U = -2$. The integral of $f \, |\ln x|$ is 2, so $h(X)$ exists. Its value is $\log 2 + \frac12 (-2) \log e = 1 - \log e = -0.443$.

**2.** The function $-\frac1{\ln x}$ has the derivative $f(x)$. It is 1 at $\frac1e$ and tends to 0 for $x \to 0$. So $\int f = 1$. Put $u = -\ln x$. Then $\ln f = u - 2 \ln u$, which is positive for $u \ge 1$, and
$$ \int f \ln f \, dx = \int_1^\infty \frac{u - 2 \ln u}{u^2} \, du = \infty , $$
because $\int \frac{du}u$ diverges and $\int \frac{\ln u}{u^2} \, du$ converges. So a variable on a bounded interval can have an entropy of $-\infty$. It is not in the class of this book, since $f$ is not bounded.
:::

::: solution exr:gchn-interval
**1.** Let $g = \frac1{b - a}$ on $[a, b]$. By @lem:gchn-divergence $0 \le D(f \,\Vert\, g) = -h(X) + \log(b - a)$. Equality means that $f = g$ wherever both are continuous.

**2.** Try a density that is constant on both parts: $g = \frac\theta{c - a}$ on $[a, c]$ and $g = \frac{1 - \theta}{b - c}$ on $(c, b]$. For each allowed $f$
$$ -\int f \log g = \theta \log \frac{c - a}\theta + (1 - \theta) \log \frac{b - c}{1 - \theta} . $$
This number does not depend on $f$, and $g$ itself is allowed. By @lem:gchn-divergence it is at least $h(X)$, with equality only for the law of $g$. So it is the largest entropy.
:::

::: solution exr:gchn-exponential
**1.** Let $g(x) = \frac1m e^{-x/m}$ for $x \ge 0$, and 0 for $x < 0$. The density $f$ of $X$ is 0 for $x < 0$ at all places where it is continuous, and we may change it at the others. Then $-\int f \log g = \log m + \frac{\mathbb{E} X}m \log e = \log(em)$. By @lem:gchn-divergence this is at least $h(X)$, with equality exactly if $X$ has the density $g$.

**2.** The whole part of $\frac X\Delta$ is $k$ with the chance $q (1 - q)^k$, where $q = 1 - e^{-\Delta}$. Its mean is $\frac{1 - q}q$, so
$$ H = -\log q - \frac{1 - q}q \log(1 - q) . $$
For $\Delta = 1$ this is 1.501, against $\log e = 1.443$. For $\Delta = 0.1$ it is 4.7652, against $\log(10 e) = 4.7646$.
:::

::: solution exr:gchn-two-antennas
**1.** The mean is $x + \frac12 (Z_1 + Z_2)$, with a normal noise of the variance $\frac N2$. By @thm:gchn-coding it reaches each rate below $C_2 = \frac12 \log(1 + \frac{2P}N)$.

**2.** Put $U = \frac{Y_1 + Y_2}{\sqrt 2} = \sqrt 2 \, x + \frac{Z_1 + Z_2}{\sqrt 2}$ and $V = \frac{Y_1 - Y_2}{\sqrt 2} = \frac{Z_1 - Z_2}{\sqrt 2}$. The receiver can compute $(U, V)$ from $(Y_1, Y_2)$ and back.

We show that the two new noises are independent with the law $\mathcal{N}(0, N)$. It is enough to do this for $N = 1$. Let $A = \frac{Z_1 + Z_2}{\sqrt 2}$ and $B = \frac{Z_1 - Z_2}{\sqrt 2}$. By part 3 of @prop:jd-bivariate-normal the pair $(Z_1, A)$ has the density $f_\rho$ with $\rho = \frac1{\sqrt 2}$. In particular $A$ is standard normal, by part 2. The density is symmetric in its two variables, so $(A, Z_1)$ has it too. Now let $G$ be standard normal and independent of $A$. By the same part 3 the pair $\big( A, \frac{A + G}{\sqrt 2} \big)$ also has the density $f_\rho$. So $(A, Z_1)$ and this pair have the same law. We have $B = \sqrt 2 \, Z_1 - A$, and the same formula turns the second pair into $\sqrt 2 \cdot \frac{A + G}{\sqrt 2} - A = G$. Hence $(A, B)$ has the law of $(A, G)$, that is, of two independent standard normal variables. The pairs of different uses are independent, so all $2n$ noises of a word are independent.

So a code of the length $n$ has $2n$ places with the noise $N$. Use @lem:gchn-product-bound with $\mathcal{N}(0, 2P + N)$ for the places of $U$ and $\mathcal{N}(0, N)$ for those of $V$. The divergences for $V$ are 0. For $U$ the letters $\sqrt 2 \, x_i$ have squares with a sum of at most $2nP$, so by @eq:gchn-normal-divergence the sum is at most $n C_2$. Hence $(1 - e) \log M - 1 \le n C_2$, and for a rate $R > C_2$ the error is at least $1 - \frac{C_2}R - \frac1{nR}$.

**3.** $\big( 1 + \frac PN \big)^2 = 1 + \frac{2P}N + \frac{P^2}{N^2} > 1 + \frac{2P}N$. For small $\frac PN$ the last term does not matter, and the second antenna nearly doubles the rate. For large $\frac PN$ it adds about half a bit.
:::

::: solution exr:gchn-normal-pair
**1.** The entropy does not change if we subtract the means, so let them be 0. The density of @def:bivariate-normal gives
$$ -\ln f(x, y) = \ln \big( 2 \pi \sigma_1 \sigma_2 \sqrt{1 - \rho^2} \big) + \frac1{2 (1 - \rho^2)} \Big( \frac{x^2}{\sigma_1^2} - \frac{2 \rho x y}{\sigma_1 \sigma_2} + \frac{y^2}{\sigma_2^2} \Big) . $$
The mean of the bracket is $1 - 2 \rho^2 + 1 = 2 (1 - \rho^2)$. So the last term has the mean 1, and $\log e$ comes in with this factor.

**2.** $h(X) + h(Y) = \log(2 \pi e \, \sigma_1 \sigma_2)$. The difference is $-\log \sqrt{1 - \rho^2}$.

**3.** Let $X$ have the law $\mathcal{N}(0, P)$ and $Y = X + Z$. The covariance is $P$, so $\rho^2 = \frac{P^2}{P (P + N)} = \frac P{P + N}$ and $1 - \rho^2 = \frac N{P + N}$. This gives $\frac12 \log \frac{P + N}N = C$. It is also $h(Y) - h(Z)$ for the normal input. So for this pair the formula of part 2 agrees with @eq:gchn-information.
:::

::: solution exr:gchn-bit-energy
**1.** $r < W \log(1 + \frac P{N_0 W})$ means $2^\rho < 1 + \frac P{N_0 W}$. And $P = E_b r$, so $\frac P{N_0 W} = \rho \, \frac{E_b}{N_0}$.

**2.** $\frac{2^\rho - 1}\rho = \ln 2 \int_0^1 2^{\rho s} \, ds$. The integral is strictly increasing in $\rho$ and tends to 1.

**3.** The numbers are $\frac{63}6 = 10.5$, 1.5, 1 and 0.718. In decibels they are 10.21, 1.76, 0 and $-1.44$.

**4.** 3 dB is the factor 1.995. The equation $\frac{2^\rho - 1}\rho = 1.995$ has the solution $\rho = 2.65$, found by halving an interval. By part 2 only smaller values of $\rho$ are possible.
:::

::: solution exr:gchn-uniform-noise
**1.** $X + Z$ has a piecewise constant density on $[-2, 2]$. By @exr:gchn-interval its entropy is at most $\log 4 = 2$, and $h(Z) = \log 2 = 1$. If $X$ is $1$ or $-1$ with equal chances, then $X + Z$ is uniform on $[-2, 2]$, and the difference is 1.

**2.** Take all $2^n$ words with the letters $1$ and $-1$. For $1$ the output is in $[0, 2]$, for $-1$ in $[-2, 0]$. The sign of the output gives the letter, and the output 0 has the chance 0.

**3.** The density of the output word is at most $2^{-n}$, and it is 0 outside of $[-2, 2]^n$. Let $Q$ be the uniform law on $[-2, 2]^n$, with the density $4^{-n}$. By fact 2 of @sec:gchn-converse the chance of success for $m$ is at most $2^n Q(D_m)$. The numbers $Q(D_m)$ have a sum of at most 1, so the average is at most $\frac{2^n}M$.

**4.** Now $X + Z$ lies in $[-A - 1, A + 1]$, so the difference is at most $\log(2A + 2) - 1 = \log(A + 1)$. Equality holds for the $A + 1$ equally likely levels $-A, -A + 2, \ldots, A$, since the intervals of the outputs fit together without a gap. All words with these levels are a code of the rate $\log(A + 1)$ without error.
:::

::: solution exr:gchn-large-power
**1.** Let $\overline N$ be the mean of the $N_j$ and $\nu = \overline N + \frac Pk$. The condition says $P \ge k \max_i N_i - k \overline N$, that is $\nu \ge \max_i N_i$. So all terms $\nu - N_j$ are at least 0, and their sum is $k \nu - k \overline N = P$. Hence $P_j = \frac Pk + \overline N - N_j$.

**2.** Here $\overline N = \frac83$ and the condition is $P \ge 7$. For $P = 13$ the level is 7 and the shares are 6, 5 and 2. The sum is $\frac12 \log \big( 7 \cdot \frac72 \cdot \frac75 \big) = 2.550$. Equal shares give 2.489.

**3.** For large $P$ the difference is $\sum_j \frac12 \log \frac{\overline N + P/k}{N_j + P/k}$. Each quotient tends to 1.
:::

::: solution exr:gchn-worst-noise
**1.** $T$ is defined where $f(Z) > 0$, and this has the chance 1. The pair $(Z, Y)$ has the joint density $f(z) \, \varphi_P(y - z)$. The integrand is not negative, so we may integrate over $z$ first:
$$ \mathbb{E} T \le \int \frac{q(y)}{\varphi_{P + N}(y)} \Big( \int \varphi_N(z) \, \varphi_P(y - z) \, dz \Big) dy = \int q(y) \, dy = 1 . $$
The inner integral is $\varphi_{P + N}(y)$ by @ex:jd-normal-sum. The sign $\le$ is there because places with $f(z) = 0$ are left out.

**2.** The densities $q$ and $f$ are tame, so $\ln T$ has a finite mean, and $\mathbb{E} \ln T \le \mathbb{E} T - 1 \le 0$. Now $\mathbb{E} Z^2 = N$ and $\mathbb{E} Y^2 = P + N$, so the parts $\frac{Z^2}{2N}$ and $\frac{Y^2}{2(P + N)}$ both have the mean $\frac12$ and cancel:
$$ \mathbb{E} \ln \frac{\varphi_N(Z)}{\varphi_{P + N}(Y)} = \frac12 \ln \frac{P + N}N . $$
Hence $\mathbb{E} \log q(Y) - \mathbb{E} \log f(Z) + \frac12 \log \frac{P + N}N \le 0$, which is the claim.

**3.** Normal noise gives equality, so it is the worst one. The entropy power inequality gives $h(Y) - h(Z) \ge \frac12 \log \big( 1 + 2 \pi e P \, 2^{-2h(Z)} \big)$. Since $2^{2h(Z)} \le 2 \pi e N$, this is at least the bound of part 2. It is larger if the noise is not normal.
:::

::: solution exr:gchn-counting-questions
**1.** Let $U$ be uniform on $[0, 1]$ and independent of $K$. The density of $K + U$ is $\mathbb{P}(K = k)$ on the interval $(k, k + 1)$. So $h(K + U) = H(K)$. The variance is $\operatorname{Var} K + \frac1{12}$. Now use @thm:gchn-gaussian-maximum in the form for the variance.

**2.** The variance is $\frac14$. The left side is 1, the right side is $\frac12 \log \frac{2 \pi e}3 = 1.255$.

**3.** Let the coins be fair and independent. This is one possible law, and the method must work for all $2^k$ states. The coins have the entropy $k$. The answers $K_1, \ldots, K_s$ determine them, so $k \le H(K_1, \ldots, K_s) \le \sum_i H(K_i)$. If the set $i$ has $m$ coins, then $\operatorname{Var} K_i = \frac m4 \le \frac k4$. So each term is at most $\frac12 \log \big( 2 \pi e (\frac k4 + \frac1{12}) \big)$.

**4.** For $k = 100$ one answer has at most 4.371 bits, and $\frac{100}{4.371} = 22.9$. So at least 23 sets are needed. With $\log 101 = 6.658$ we only get $15.02$, so at least 16.
:::

::: solution exr:gchn-time-slots
**1.** Only $\frac n2$ uses count, and the output of the others says nothing. The letters of a word at the useful places have squares with a sum of at most $nP = \frac n2 \cdot 2P$. So a code is the same as a code of the length $\frac n2$ with the power constraint $2P$. Its border is $\frac12 \log(1 + \frac{2P}N)$ for each useful place by @cor:gchn-capacity, and half of this for each of the $n$ uses.

**2.** For 1000 the numbers are 2.742 and 4.984, so the switch costs nearly half. For 0.01 they are 0.00714 and 0.00718. At a high ratio the number of uses counts. At a low ratio the energy counts, and it is not lost.

**3.** Use $\lfloor \theta n \rfloor$ places with the power constraint $\frac P\theta$, and send 0 at the others. The sum of the squares is at most $nP$. By @thm:gchn-coding each rate below $\frac12 \log(1 + \frac P{\theta N})$ is possible at these places, and their share tends to $\theta$. Let $t = \frac P{\theta N}$. The derivative of $\theta \ln(1 + \frac P{\theta N})$ is $\ln(1 + t) - \frac t{1 + t}$. This is positive for $t > 0$, because it is 0 at $t = 0$ and has the derivative $\frac t{(1 + t)^2}$.

**4.** Each sender has the border $\frac14 \log(1 + \frac{2P}N)$ of part 1. The sum is $\frac12 \log(1 + \frac{2P}N)$, exactly the border of one sender with the power constraint $2P$. So turns lose nothing in the sum, if both save their power for their own turns.
:::

::: solution exr:gchn-two-levels
**1.** Here $q(y) = \frac12 \varphi_1(y - a) + \frac12 \varphi_1(y + a) = \varphi_1(y) \, e^{-a^2/2} \cosh(ay)$. For $x = \pm a$ we have $\varphi_1(y - x) = \varphi_1(y) \, e^{xy - a^2/2}$. So $\ln \frac{\varphi_1(y - x)}{q(y)} = xy - \ln \cosh(ay)$, and $\mathbb{E} XY = \mathbb{E} X^2 = a^2$. With @eq:gchn-mean-divergence this is the claim.

**2.** $\cosh t = \sum_k \frac{t^{2k}}{(2k)!}$ and $e^{t^2/2} = \sum_k \frac{t^{2k}}{2^k k!}$. And $(2k)! \ge 2^k k!$, because $(2k)!$ is the product of $k!$ and the $k$ factors $k + 1, \ldots, 2k$, which are at least 2 for $k \ge 1$.

**3.** Divide input and output by $\sqrt N$. This changes neither $I$ nor $C$, so let the noise power be 1 and $a^2 = u$. By part 2 $\ln \cosh(aY) \le \frac{a^2 Y^2}2$, and $\mathbb{E} Y^2 = 1 + a^2$. So
$$ I(X; Y) \ge \Big( u - \frac{u (1 + u)}2 \Big) \log e = \Big( \frac u2 - \frac{u^2}2 \Big) \log e . $$
And $C = \frac12 \ln(1 + u) \log e \le \frac u2 \log e$. The left inequality is @thm:gchn-capacity-formula.

**4.** Now $u = \frac P{N_0 W}$, and each word of these levels has the power $P$ exactly. For a fixed $W$ the random code of @cor:ccth-real-output reaches each rate below $I$ for each sample, as in the proof of @thm:gchn-coding. In a second this is each rate below $2W I \ge \frac P{N_0} \log e \cdot (1 - \frac P{N_0 W})$. So for each $r < \frac P{N_0} \log e$ there is a band that is wide enough. Two levels come as near to the limit $-1.59$ dB as we like.
:::

::: solution exr:gchn-mean-power
**1.** Let $M' = \lceil 2^{nR} \rceil$. By @thm:gchn-coding there are codes with $M'$ words, the power constraint $2P$ and maximal errors $\lambda_n \to 0$, since $R < C(2P)$. Add $M'$ more messages, and give each of them the word 0. The mean of the powers is at most $\frac12 \cdot 2P = P$. The decoder stays as it was. The new messages may be lost, so the average error is at most $\frac12 (\lambda_n + 1)$, and this tends to $\frac12$.

@thm:gchn-strong-converse asks each word to have at most the power $P$. Here half of the words may have $2P$. For such a word the mean of $S$ can be above $nC(P)$, and the proof fails.

**2.** We may take $R > 0$. The function $C$ is continuous, so there is an $\varepsilon'$ with $0 < \varepsilon' < \varepsilon$ and $R < C\big( \frac P{1 - \varepsilon'} \big)$. Take codes with $M' = \lceil 2^{nR} \rceil$ words, the power constraint $\frac P{1 - \varepsilon'}$ and maximal errors $\lambda_n \to 0$. Add $s = \big\lceil \frac{\varepsilon'}{1 - \varepsilon'} M' \big\rceil$ messages with the word 0. Then $M' + s \ge \frac{M'}{1 - \varepsilon'}$, so the mean of the powers is at most $\frac{M'}{M' + s} \cdot \frac P{1 - \varepsilon'} \le P$. The average error is at most $\lambda_n + \frac s{M' + s}$. The second term tends to $\varepsilon'$, because $M' \to \infty$. So the sum is below $\varepsilon$ for all large $n$.

**3.** The condition $0.6 < \frac12 \log \big( 1 + \frac1{1 - \varepsilon} \big)$ means $\frac1{1 - \varepsilon} > 2^{1.2} - 1 = 1.297$. So each $\varepsilon > 0.2293$ works. The bound @eq:gchn-weak tends to $1 - \frac{0.5}{0.6} = 0.167$ and forbids only smaller errors. The theorem from the thesis closes this gap: 0.229 is the true border.

**4.** Take a number $p > P$ with $R > C(p)$. In a code with the limit @eq:gchn-mean-power fewer than $\frac Pp M$ messages have words with a power above $p$, because otherwise the mean would be above $P$. So more than $(1 - \frac Pp) M$ messages have words with a power of at most $p$. Keep only these. They are a code with the power constraint $p$ and a rate of at least $R - \frac an$, where $a = -\log(1 - \frac Pp)$. For large $n$ this rate is above a fixed number that is larger than $C(p)$. By @thm:gchn-strong-converse the average error of the kept messages tends to 1. The maximal error of the whole code is not smaller.

So the average error forgives a lost share of the messages, and the maximal error does not.
:::

::: solution exr:gchn-many-levels
**1.** Let $d_k = x_j - x_k$. Then $J_j(z) = -\ln \frac1m \sum_k e^{-d_k^2/2 - d_k z}$. The term $k = j$ is 1, so $J_j \le \ln m$. Each exponent is $\frac{z^2}2 - \frac{(d_k + z)^2}2 \le \frac{z^2}2$, so $J_j \ge -\frac{z^2}2$. Let $w_k$ be the terms of the sum, divided by the sum. These weights are a law on the levels. The derivative $J_j'$ is the mean of $d_k$ under the weights, and $|d_k| \le 2A$. And $J_j''$ is minus the variance of $d_k$ under the weights. The $d_k$ lie in an interval of the length $2A$, so the variance is at most $A^2$.

**2.** The three bounds hold for the mean $J$ too. We have $G'' = \varphi_1'' J + 2 \varphi_1' J' + \varphi_1 J''$, with $\varphi_1' = -z \varphi_1$ and $\varphi_1'' = (z^2 - 1) \varphi_1$. The integrals are
$$ \int |\varphi_1''| \, dz = 4 \varphi_1(1) < 1 , \quad \int |\varphi_1''| \, \frac{z^2}2 \, dz \le \frac12 (3 + 1) = 2 , \quad \int |\varphi_1'| \, dz = 2 \varphi_1(0) < 0.8 . $$
With $|J| \le \ln m + \frac{z^2}2$ the sum is at most $\ln m + 2 + 2 \cdot 0.8 \cdot 2A + A^2$.

**3.** On a cell $[b, b + s]$ integrate by parts twice:
$$ \frac s2 \big( G(b) + G(b + s) \big) - \int_b^{b + s} G \, dz = \int_b^{b + s} \frac{(z - b)(b + s - z)}2 \, G''(z) \, dz . $$
The factor is at most $\frac{s^2}8$. Add over all cells.

**4.** The program of @sec:gchn-channel gives these values at 10 dB, where $C = 1.730$.

| levels | 2 | 4 | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- | --- | --- |
| bits | 0.997 | 1.582 | 1.634 | 1.642 | 1.644 | 1.644 |

For $m = 64$ we have $A = 5.39$. With $s = 0.001$ the error is less than 0.00001 bits. The part of the sum outside of $[-10, 10]$ is less than $10^{-18}$.

The values do not tend to $C$. For many levels the input comes near to the uniform law on $[-\sqrt{3P}, \sqrt{3P}]$, and by @thm:gchn-capacity-formula only the normal law reaches $C$. By @ex:gchn-uniform-input the loss for the uniform input is less than 0.255 bits. Here it is 0.086 bits. The sums of signs in @lem:gchn-levels have no such loss, because their law is not flat.
:::

::: solution exr:gchn-lean-water
As in the proof of @thm:gchn-water-filling, $\ln \frac{N + P}\nu \le \frac{N + P}\nu - 1$ for each of the two channels. The sum of the right sides is at most 0, because $N_1 + P_1 + N_2 + P_2 \le 2 \nu$.

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

theorem water_two (N₁ N₂ ν P₁ P₂ : ℝ) (h₁ : 0 < N₁) (h₂ : 0 < N₂)
    (hν₁ : N₁ ≤ ν) (hP₁ : 0 ≤ P₁) (hP₂ : 0 ≤ P₂)
    (hsum : P₁ + P₂ ≤ (ν - N₁) + (ν - N₂)) :
    Real.log (1 + P₁ / N₁) + Real.log (1 + P₂ / N₂)
      ≤ Real.log (ν / N₁) + Real.log (ν / N₂) := by
  have hν : 0 < ν := by linarith
  have step : ∀ N P : ℝ, 0 < N → 0 ≤ P →
      Real.log (1 + P / N) ≤ Real.log (ν / N) + ((N + P) / ν - 1) := by
    intro N P hN hP
    have h := Real.log_le_sub_one_of_pos (show 0 < (N + P) / ν by positivity)
    have e : 1 + P / N = ν / N * ((N + P) / ν) := by field_simp
    rw [e, Real.log_mul (by positivity) (by positivity)]
    linarith
  have a := step N₁ P₁ h₁ hP₁
  have b := step N₂ P₂ h₂ hP₂
  have c : (N₁ + P₁) / ν + (N₂ + P₂) / ν ≤ 2 := by
    rw [← add_div, div_le_iff₀ hν]
    linarith
  linarith
```

The proof uses only $\nu > 0$ and the sum of the shares. If $N_2 > \nu$, then $\ln \frac\nu{N_2}$ is negative, and the hypothesis on the sum asks for $P_1 < \nu - N_1$. So the inequality stays true, but its right side is no longer reached with shares that are allowed.
:::
