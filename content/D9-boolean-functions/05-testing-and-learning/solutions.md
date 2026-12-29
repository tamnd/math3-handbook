---
title: Solutions
---

## Check yourself

::: answer chk:tlrn-opening

1. $xy = (-1, 1, -1)$. Then $\chi_{\{1, 2\}}$ has the values $-1$ at $x$, $1$ at $y$ and $-1$ at $xy$, and the product is $1$. So it passes.
2. $(-\chi_S(x))(-\chi_S(y))(-\chi_S(xy)) = -\chi_S(x) \chi_S(y) \chi_S(x) \chi_S(y) = -1$ for every pair.
3. $2^{100} \approx 1.3 \cdot 10^{30}$ entries. The test reads $3$ of them.
:::

::: answer chk:tlrn-blr

1. $x_1 x_2$ has the single coefficient $1$, so the acceptance is $\frac{1}{2} + \frac{1}{2} = 1$. $-x_1$ has the single coefficient $-1$, so the acceptance is $0$.
2. Take $\delta = 0.1$. Then $f$ is $0.1$-close to some parity.
3. $f$ differs from $x_1$ at one of $4$ points, so $\operatorname{dist}(f, x_1) = \frac{1}{4}$. The change adds $\pm 2$ times the indicator of a point, whose coefficients are $\pm \frac{1}{4}$. So all four coefficients of $f$ are $\pm \frac{1}{2}$, with $\hat{f}(\{1\}) = 1 - 2 \cdot \frac{1}{4} = \frac{1}{2}$. The largest coefficient is $\frac{1}{2}$, and by @prop:tlrn-distance the distance to the parities is $\frac{1}{4}$.
:::

::: answer chk:tlrn-correction

1. By @prop:tlrn-self-correction, at least $1 - 2 \cdot 0.1 = 0.8$.
2. For $\delta = \frac{1}{4}$ the bound $1 - 2\delta$ is $\frac{1}{2}$. One vote may then be no better than a coin, and the majority of the votes may have nothing to amplify.
3. By Parseval's identity, $k$ such coefficients give $0.09 k \le 1$. So $k \le 11$.
:::

::: answer chk:tlrn-dictators

1. The BLR test accepts every parity with probability $1$. The constant $\chi_\emptyset$ and the parity $\chi_{[n]}$ with $n \ge 2$ pass, and they are at distance $\frac{1}{2}$ from every dictator.
2. With $\delta = 0.05 < \frac{1}{8}$, @thm:tlrn-dictator gives a dictator $x_i$ with $\operatorname{dist}(f, x_i) \le 0.05$.
3. By @prop:tlrn-noise-test, $\frac{1}{2} + \frac{1}{2} \cdot \frac{1}{8} = \frac{9}{16}$.
:::

::: answer chk:tlrn-concentration

1. @prop:tlrn-influence gives degree $3 / 0.1 = 30$. But a function on $20$ bits has no sets of size more than $20$, so it is $0.1$-concentrated up to degree $20$ for any reason. The bound says nothing new here.
2. If an index appears twice, the product contains $x_i^2 = 1$. Then the $2^\ell$ products are not the characters of $2^\ell$ distinct sets, and the coefficients can add or cancel.
3. No. Its weight above degree $n - 1$ is $\hat{f}([n])^2 = 1 > \varepsilon$.
:::

::: answer chk:tlrn-low-degree

1. $\frac{2}{0.0025} \ln 200 = 800 \ln 200 \approx 4238.7$, so $4239$ examples.
2. The mean square error contains the sum of the $N$ squared errors of the estimates. With $\gamma^2 = \varepsilon / N$ this sum is below $\varepsilon$ for every $N$.
3. Yes: $(f - g)(x)^2 = (-1 - 0)^2 = 1$. This is an error point, since $\operatorname{sgn} 0 = 1 \ne -1$.
:::

::: answer chk:tlrn-classes

1. $\mathbf{I}[f] \le \sqrt{49} = 7$, by @cor:tlrn-monotone.
2. $\mathbf{I}[f] \le 2 \cdot 3 \cdot \frac{1}{4} = \frac{3}{2}$, by @prop:tlrn-dnf-influence.
3. No. A change of $x_4$ changes only the second and the third term. The first term stays true, so the formula stays true.
:::

::: answer chk:tlrn-goldreich-levin

1. $W_{\{1\} \mid 1}[x_1] = \sum_{T \subseteq \{2, \dots, n\}} \hat{f}(\{1\} \cup T)^2 = \hat{f}(\{1\})^2 = 1$.
2. On $G$ every estimate is within $\frac{\theta^2}{4}$ of its true value. So a kept prefix has weight more than $\frac{\theta^2}{2} - \frac{\theta^2}{4} = \frac{\theta^2}{4}$. The weights at one level have the sum $1$ by @lem:tlrn-prefix, part 4. So fewer than $4/\theta^2$ prefixes are kept.
3. $m = \lceil 32 \ln 1600 \rceil = \lceil 236.09 \rceil = 237$.
:::

::: answer chk:tlrn-one-norm

1. The coefficients of $\mathrm{Maj}_3$ are $\frac{1}{2}$ at the three singletons and $-\frac{1}{2}$ at $\{1, 2, 3\}$. So $\lVert \hat{f} \rVert_1 = 2$.
2. By @lem:tlrn-small-coefficients, at most $0.01 \cdot 3 = 0.03$.
3. The estimate is a mean of $f(x) \chi_S(x) = \chi_{T \mathbin{\triangle} S}(x)$. This is a uniform sign only if $T \mathbin{\triangle} S \ne \emptyset$, that is, $S \ne T$. The condition $\lvert S \rvert \le d < k = \lvert T \rvert$ ensures this.
:::

## Exercises

::: solution exr:tlrn-and-two
$\mathrm{AND}_2 = 1 - \frac{1}{2}(1 - x_1)(1 - x_2) = \frac{1}{2} + \frac{1}{2} x_1 + \frac{1}{2} x_2 - \frac{1}{2} x_1 x_2$. So $\sum_S \hat{f}(S)^3 = \frac{3}{8} - \frac{1}{8} = \frac{1}{4}$, and the acceptance is $\frac{1}{2} + \frac{1}{8} = \frac{5}{8}$, as for $\mathrm{Maj}_3$. The integers $c_S = 4 \hat{f}(S)$ are $2, 2, 2, -2$. The formula of @exr:tlrn-lean-two-bits gives $8A = 64 + 8 + 8 + 8 - 8 = 80$, so $A = 10$ of the $16$ pairs pass. By @prop:tlrn-distance, $\operatorname{dist}(f, \chi_S) = \frac{1}{2}(1 - \hat{f}(S))$. So $\chi_\emptyset$, $x_1$ and $x_2$ are at distance $\frac{1}{4}$, and $x_1 x_2$ is at distance $\frac{3}{4}$. `TestBLRExamples` checks the value $\frac{5}{8}$.
:::

::: solution exr:tlrn-two-parities
$\chi_S \chi_T = \chi_{S \Delta T}$ with $S \Delta T \ne \emptyset$, so $\mathbb{E}[\chi_S \chi_T] = 0$. The two functions agree where the product is $1$, at half of the points. For the second claim, let $f$ be $\delta$-close to $\chi_S$ and to $\chi_T$ with $S \ne T$. The triangle inequality for the distance gives $\frac{1}{2} = \operatorname{dist}(\chi_S, \chi_T) \le 2\delta$, so $\delta \ge \frac{1}{4}$.
:::

::: solution exr:tlrn-acceptance-one
Each pair $(x, y)$ has the probability $4^{-n} > 0$. So $f(x) f(y) f(xy) = 1$ for every pair. Multiply by $f(xy)$ and use $f(xy)^2 = 1$: then $f(xy) = f(x) f(y)$. By @prop:wcub-homomorphisms, $f = \chi_S$ for some $S$.

With the formula: $\sum_S \hat{f}(S)^3 = 1$. Also $\sum_S \hat{f}(S)^3 \le \max_S \lvert \hat{f}(S) \rvert \sum_S \hat{f}(S)^2 = \max_S \lvert \hat{f}(S) \rvert \le 1$. So some $\lvert \hat{f}(S) \rvert = 1$, and Parseval's identity gives $f = \pm \chi_S$. The sign is $+$, since $-\chi_S$ has $\sum \hat{f}^3 = -1$.
:::

::: solution exr:tlrn-dictator-concentration
1. $x_i$ has its whole weight at $\{i\}$. So $W^{>d}[x_i] = 0$ for $d \ge 1$, and $W^{>0}[x_i] = 1 > \varepsilon$. It is $\varepsilon$-concentrated exactly up to the degrees $d \ge 1$.
2. In the same way, exactly up to the degrees $d \ge k$.
3. $\mathbf{I}[\chi_S] = k$, so @prop:tlrn-influence gives degree $k / \varepsilon$. This is $\frac{1}{\varepsilon}$ times the true value $k$, and it is larger than $n$ when $\varepsilon < k/n$.
:::

::: solution exr:tlrn-and-norm
$\mathrm{AND}_n = 1 - 2 \prod_i \frac{1 - x_i}{2} = 1 - 2^{1-n} \sum_S (-1)^{\lvert S \rvert} \chi_S$. The coefficient at $\emptyset$ is $1 - 2^{1-n} \ge 0$, and each of the $2^n - 1$ other coefficients has the absolute value $2^{1-n}$. So the 1-norm is $1 - 2^{1-n} + (2^n - 1) 2^{1-n} = 3 - 2^{2-n}$. A decision tree asks $x_1, x_2, \dots$ in turn and stops at the first answer $1$. It has $n + 1$ leaves, and $3 - 2^{2-n} < n + 1$ for $n \ge 1$. So the bound of @prop:tlrn-one-norm is not sharp here.
:::

::: solution exr:tlrn-always-rejected
They are the functions $-\chi_S$, for all $S \subseteq [n]$. These are rejected at every pair, as in @chk:tlrn-opening. Conversely, rejection with probability $1$ means $\sum_S \hat{f}(S)^3 = -1$ by @lem:tlrn-blr-acceptance. Now $\sum_S \hat{f}(S)^3 \ge -\max_S \lvert \hat{f}(S) \rvert \sum_S \hat{f}(S)^2 = -\max_S \lvert \hat{f}(S) \rvert$. So some $\lvert \hat{f}(S) \rvert = 1$, and $f = \pm \chi_S$. The sign $+$ gives acceptance $1$, so $f = -\chi_S$. For $S = \emptyset$ this is the constant $-1$.
:::

::: solution exr:tlrn-random
1. If $x = \mathbf{1}$, the product is $f(\mathbf{1}) f(y)^2 = f(\mathbf{1})$. If $y = \mathbf{1}$, it is $f(\mathbf{1})$ again, and if $x = y$, it is $f(x)^2 f(\mathbf{1}) = f(\mathbf{1})$. Each has the mean $0$. Otherwise the three points are distinct, and the product of three independent fair signs has the mean $0$. So $\mathbb{E}[T] = 0$ and $\mathbb{E}[A] = \frac{1}{2}$.
2. $T^2 = 16^{-n} \sum_{x, y, x', y'} f(x) f(y) f(xy) f(x') f(y') f(x'y')$. Group the six factors by the point. A point with odd multiplicity leaves one fair sign that is independent of the rest, and the mean is $0$. Otherwise the product is $1$.
3. Let $R(x, y)$ be the set of points with odd multiplicity among $x, y, xy$. The multiplicities of the six points are all even exactly when $R(x, y) = R(x', y')$. By part 1, $R(x, y) = \{\mathbf{1}\}$ for the $3 \cdot 2^n - 2$ pairs with $x = \mathbf{1}$, or $y = \mathbf{1} \ne x$, or $x = y \ne \mathbf{1}$. The other $(2^n - 1)(2^n - 2)$ pairs give a set $\{a, b, ab\}$ of three distinct points, and each such set comes from exactly $6$ ordered pairs. So $c_n = (3 \cdot 2^n - 2)^2 + 36 \cdot \frac{(2^n - 1)(2^n - 2)}{6}$. Expanded, $c_n = 15 \cdot 4^n - 30 \cdot 2^n + 16 \le 15 \cdot 4^n$. Since $\mathbb{E}[T] = 0$, $\operatorname{Var}(A) = \frac{1}{4} \mathbb{E}[T^2] \le \frac{15}{4} \cdot 4^{-n}$. `TestRandomFunction` counts $c_n$ for $n \le 5$ and finds $16, 136, 736, 3376, 14416$, as the formula says.
4. By Chebyshev's inequality, the probability is at most $\frac{15}{4} \cdot 4^{-20} / 10^{-4} \approx 3.4 \cdot 10^{-8}$.
:::

::: solution exr:tlrn-repeat
A parity passes every run, so the tester accepts it with probability $1$. Let $f$ be $\varepsilon$-far from the parities, so its distance to them is more than $\varepsilon$. By @thm:tlrn-blr, each run rejects with probability more than $\varepsilon$. The runs are independent, so all $k$ runs accept with probability less than $(1 - \varepsilon)^k \le e^{-\varepsilon k} \le e^{-\ln 3} = \frac{1}{3}$. Here we used $1 - t \le e^{-t}$. So $f$ is rejected with probability more than $\frac{2}{3}$.
:::

::: solution exr:tlrn-bent
1. All $4^k$ coefficients of $\mathrm{IP}_{2k}$ are $\pm 2^{-k}$, so all of them have $\lvert \hat{f}(S) \rvert \ge \theta$, and $4^k = 1/\theta^2$.
2. Let $\mathcal{L}$ be the list. By Parseval's identity, $1 \ge \sum_{S \in \mathcal{L}} \hat{f}(S)^2 \ge \lvert \mathcal{L} \rvert \theta^2 = 1$. So both inequalities are equalities: each $S \in \mathcal{L}$ has $\hat{f}(S)^2 = \theta^2$, and the sets outside $\mathcal{L}$ carry no weight.
3. By part 2 the four coefficients are $\pm \frac{1}{2}$. Then $4\hat{f}(\emptyset) = \sum_x f(x) = \pm 2$, so $f$ has one or three values $-1$. Conversely, $f = \pm(1 - 2 \cdot \mathbf{1}_{\{p\}})$ for a point $p$ has the coefficients $\pm \frac{1}{2}$. So the answer is the $8$ functions with an odd number of values $-1$.
:::

::: solution exr:tlrn-sign
1. Let $f = x_1$, and let $h = x_1$ where $x_1 = 1$ and $h = 0$ where $x_1 = -1$. Where $x_1 = -1$, $\operatorname{sgn} h = 1 \ne f$ and $(f - h)^2 = 1$. Elsewhere both are $0$. So both sides are $\frac{1}{2}$.
2. If $f(x) = 1$, then $\Pr[H(x) = -1] = \frac{1 - h(x)}{2} = \frac{\lvert f(x) - h(x) \rvert}{2}$. If $f(x) = -1$, then $\Pr[H(x) = 1] = \frac{1 + h(x)}{2} = \frac{\lvert f(x) - h(x) \rvert}{2}$. Take the mean over $x$. Then the Cauchy-Schwarz inequality gives $\mathbb{E}\lvert f - h \rvert \le \sqrt{\mathbb{E}[(f - h)^2]}$.
3. Write $e = \mathbb{E}[(f - h)^2]$. Then $\frac{1}{2} \sqrt{e} < e$ exactly when $e > \frac{1}{4}$. So the random signs give the better bound for $e > \frac{1}{4}$, and the plain sign for $e < \frac{1}{4}$.
:::

::: solution exr:tlrn-dnf-size
1. A term with $t > \log_2(s/\varepsilon)$ literals is true with probability $2^{-t} < \varepsilon / s$. The values of $f$ and $g$ differ only where a removed term is true. There are at most $s$ removed terms, so $\operatorname{dist}(f, g) \le s \cdot \frac{\varepsilon}{s} = \varepsilon$.
2. For each $S$, $\hat{f}(S) = \hat{g}(S) + \widehat{(f - g)}(S)$, and $(a + b)^2 \le 2a^2 + 2b^2$. Sum over $\lvert S \rvert > d$ and use Parseval's identity for $f - g$. Since $(f - g)^2$ is $4$ where $f \ne g$ and $0$ elsewhere, $W^{>d}[f] \le 2 W^{>d}[g] + 2 \mathbb{E}[(f - g)^2] = 2 W^{>d}[g] + 8 \operatorname{dist}(f, g)$.
3. The formula of $g$ has width $w \le \log_2(s/\varepsilon)$. By @prop:tlrn-dnf-influence, $W^{>d}[g] \le \varepsilon$ for $d = 2 \log_2(s/\varepsilon) / \varepsilon \ge 2w/\varepsilon$. If no term is left, $g$ is constant and $W^{>d}[g] = 0$. So $W^{>d}[f] \le 2\varepsilon + 8\varepsilon = 10\varepsilon$. With $\frac{\varepsilon}{10}$ in the place of $\varepsilon$, $f$ is $\varepsilon$-concentrated up to degree $20 \log_2(10 s/\varepsilon)/\varepsilon$.
:::

::: solution exr:tlrn-majority-five
1. Each coefficient of $\mathrm{Maj}_5$ at a singleton is $\binom{4}{2} 2^{-4} = \frac{3}{8}$, so $W^1[f] = 5 \cdot \frac{9}{64} = \frac{45}{64}$ and $W^{>1}[f] = \frac{19}{64} \approx 0.297$. The degree-1 part is $\frac{3}{8} \sum_{i \le 5} x_i$, and its sign is the majority of the five votes.
2. `TestMajorityFive` gives the estimates $0.383$, $0.411$, $0.362$, $0.362$ and $0.365$ at $\{1\}, \dots, \{5\}$. The largest estimate at $\{6\}, \dots, \{15\}$ has the absolute value $0.029$, and the estimate at $\emptyset$ is $-0.027$. The hypothesis $\operatorname{sgn} g$ is correct at all $2^{15}$ points.
3. The theorem promises only a distance less than $\frac{38}{64} \approx 0.59$. But the sum is odd, so $\lvert \sum_{i \le 5} x_i \rvert \ge 1$, and the degree-1 part of $f$ has absolute value at least $\frac{3}{8}$ at each point. The program finds $\sum_S \lvert a_S - \hat{f}(S) \rvert = 0.260$ over the $16$ sets. So $g$ differs from the degree-1 part by less than $\frac{3}{8}$ at each point, and the two have the same sign.
:::

::: solution exr:tlrn-halfspaces
1. Let $y$ be the noisy copy of $x$. If $f(x) \ne f(y)$, then $h_j(x) \ne h_j(y)$ for some $j$. The union bound gives the claim.
2. Let $\delta = 2\varepsilon^2 / (27 k^2) \le \frac{1}{2}$. By @thm:nstb-peres each $h_j$ has $\operatorname{NS}_\delta[h_j] \le \sqrt{3\delta/2} = \varepsilon / (3k)$. So $\operatorname{NS}_\delta[f] \le \frac{\varepsilon}{3}$. By @prop:tlrn-noise, $f$ is $2.3130 \cdot \frac{\varepsilon}{3}$-concentrated up to degree $1/\delta = 27k^2/(2\varepsilon^2)$, and $2.3130 / 3 < 1$.
3. $k = 2$ and $\varepsilon = 0.1$ give $\frac{27 \cdot 4}{0.02} = 5400$. So the low-degree algorithm learns such functions in time $n^{O(k^2/\varepsilon^2)} \log(1/\eta)$.
:::

::: solution exr:tlrn-pairwise
1. Write $f = \chi_S \cdot e$, where $e(z) = -1$ for $z \in E$ and $1$ otherwise. Then $f(x) f(y) f(xy) = \chi_S(x) \chi_S(y) \chi_S(xy) \, e(x) e(y) e(xy) = e(x) e(y) e(xy)$. This is $-1$ exactly when an odd number of the three points lie in $E$.
2. For fixed $x$, the map $y \mapsto xy$ is a bijection of the cube, so $xy$ is uniform and independent of $x$. In the same way $xy$ is independent of $y$, and $x$, $y$ are independent by choice.
3. The inequality holds in the four cases: $0 \ge 0$, $1 \ge 1$, $0 \ge 2 - 2$ and $1 \ge 3 - 6$. Put $a = [x \in E]$, $b = [y \in E]$ and $c = [xy \in E]$ and take means. By part 2, $\mathbb{E}[ab] = \mathbb{E}[bc] = \mathbb{E}[ca] = \eta^2$. So $\Pr[\text{reject}] \ge 3\eta - 6\eta^2$.
4. $3\eta - 6\eta^2 > \eta$ exactly when $0 < \eta < \frac{1}{3}$. In this range, $\eta \ge \operatorname{dist}(f, \{\chi_T\})$, so the new bound is better than @thm:tlrn-blr. For $\mathrm{AND}_2$ and $S = \emptyset$, $\eta = \frac{1}{4}$, and the bound $\frac{3}{8}$ is the exact rejection. `TestBLRSampled` changes $\chi_{[10]}$ on $20$ bits at $\eta = 0.0501$ of the points. There the bound is $0.1352$, and the exact rejection is $0.1356$.
:::

::: solution exr:tlrn-constant
1. $\chi_{[k]}(y) \ne \chi_{[k]}(x)$ exactly when an odd number of the $k$ bits flip. Each flips with probability $\delta$, independently. So $\Pr[\text{odd}] = \frac{1}{2}\big(1 - \mathbb{E}[\prod_i z_i]\big)$, where $z_i = -1$ with probability $\delta$, and $\mathbb{E}[z_i] = 1 - 2\delta$.
2. Take $f = \chi_{[k]}$ and $\delta = \frac{1}{k}$. Then $W^{\ge k}[f] = 1$, so $1 \le \frac{C}{2}(1 - (1 - 2/k)^k)$. Now $k \ln(1 - 2/k) \to -2$ as $k \to \infty$, so $(1 - 2/k)^k \to e^{-2}$, and $C \ge \frac{2}{1 - e^{-2}}$.
3. With $\delta = 2/(2k - 1) \le \frac{1}{2}$, we get $1/\delta = k - \frac{1}{2} < k$, so $W^{>1/\delta}[f] = 1$. As in part 2, $C \ge 2 / (1 - (1 - \frac{4}{2k - 1})^k)$, and $k \cdot \frac{4}{2k - 1} \to 2$ gives the same limit.
:::

::: solution exr:tlrn-one-way
1. Let $a_x = \Pr_r[P(g(x), r) = \chi_{S(x)}(r)] \in [0, 1]$ and $q = \Pr_x[x \text{ good}]$. Then $\frac{1}{2} + \gamma \le \mathbb{E}[a_x] \le q + (1 - q)(\frac{1}{2} + \frac{\gamma}{2})$. So $q (\frac{1}{2} - \frac{\gamma}{2}) \ge \frac{\gamma}{2}$, and $q \ge \frac{\gamma}{1 - \gamma} \ge \gamma$.
2. $\hat{F}(S(x)) = \mathbb{E}_r[F(r) \chi_{S(x)}(r)] = \Pr[F = \chi_{S(x)}] - \Pr[F \ne \chi_{S(x)}] = 2 a_x - 1 \ge \gamma$.
3. Each query $F(r)$ is one call $P(g(x), r)$. Run the search of @thm:tlrn-goldreich-levin on $F$ with $\theta = \gamma$ and failure probability $\eta$. For each $U$ in the list, let $x_U$ be the point with $S(x_U) = U$, and output $x_U$ if $g(x_U) = g(x)$. For good $x$, part 2 and the theorem put $S(x)$ in the list with probability at least $1 - \eta$. So the success probability is at least $\gamma(1 - \eta)$. The search makes at most $(16 n / \gamma^2) m$ calls of $P$, with $m = \lceil (32/\gamma^4) \ln(16 n / (\gamma^2 \eta)) \rceil$, and at most $4/\gamma^2$ calls of $g$.
4. If a fast $P$ could guess the bit with advantage $\gamma$, part 3 would invert $g$ with probability about $\gamma$, in time polynomial in $n$ and $1/\gamma$. A one-way $g$ allows no such inverter. So every fast $P$ has a small advantage. The bit is then hard for the map $(x, r) \mapsto (g(x), r)$, which is again one-way.
:::

::: solution exr:tlrn-amano
O'Donnell gives this proof as an exercise with steps and credits it to Amano [@odonnell2014, Exercise 4.17].

The sensitive edges have exactly one end in $A$, as in the proof of @prop:tlrn-dnf-influence. So $\mathbf{I}[f] = 2 \cdot 2^{-n} \sum_{y \in A} \operatorname{piv}(y)$.

1. A clause loses its last literal only at the step of that literal's coordinate, where it is a one-literal clause. There the step either stops or makes the literal true. So without a stop no clause becomes empty. At the end all coordinates are set, so every clause has been removed as true.
2. Fix $\pi$. First run the algorithm with $r = y$. By induction on the steps, the set coordinates agree with $y$. Indeed, a one-literal clause at step $i$ comes from a clause of $C$ whose other literals are false at $y$. Since $y \in A$, that literal is true at $y$. So there is no stop, a forced value is $y_i$, and a free value is $r_i = y_i$. Now let $r$ be arbitrary. The state before a step depends only on the values set so far. So the run with $r$ follows the run with $y$ as long as $r_i = y_i$ at the free steps, and it leaves $y$ at the first free step with $r_i \ne y_i$. Hence $R(\pi, r) = y$ exactly when $r$ agrees with $y$ at the free coordinates of the run with $y$. This has probability $2^{-(\text{number of free coordinates})} = \prod_j 2^{F_j(\pi, y) - 1}$. Take the mean over $\pi$.
3. $2^n p(y) = \mathbb{E}_\pi[2^{\sum_j F_j(\pi, y)}]$, and $2^t \ge 2t$ for every integer $t \ge 0$. This holds for $t = 0, 1, 2$, and $2^{t+1} = 2 \cdot 2^t \ge 4t \ge 2(t + 1)$ for $t \ge 1$.
4. Some clause $K$ is false at $y^{\oplus j}$. It is true at $y$, so its only true literal at $y$ is on the coordinate $j$. Suppose $j$ comes after the other coordinates of $K$ in $\pi$. In the run with $y$, those literals are set false first, and $K$ is not removed. So at step $j$ the clause $K$ is the one literal on $j$, and $j$ is forced. $K$ has at most $w$ coordinates, so this order has probability at least $1/w$.
5. The outputs $y$ are distinct events, so $\sum_{y \in A} p(y) \le 1$. By parts 3 and 4, $1 \ge 2^{1-n} \sum_{y \in A} \operatorname{piv}(y) / w$. So $\mathbf{I}[f] = 2^{1-n} \sum_{y \in A} \operatorname{piv}(y) \le w$. The parity $\chi_{[w]}$ reaches it: it has a DNF of width $w$ with one term per point where it is $-1$, and its total influence is $w$. `TestCNF` checks the bound on $3000$ random CNFs on at most $7$ bits.
:::

::: solution exr:tlrn-lean-two-bits
There are $16$ choices of $(a, b, c, d)$. For each one, both sides are sums over finite types of booleans, and integer equality is decidable. So `decide` evaluates both sides. `TestLeanTwoBits` checks the same identity for the $16$ functions in Go.

```lean
import Mathlib.Tactic

def sgnB (b : Bool) : ℤ := if b then -1 else 1

def tab (a b c d : Bool) : Bool × Bool → Bool
  | (false, false) => a
  | (false, true) => b
  | (true, false) => c
  | (true, true) => d

def mulPt (x y : Bool × Bool) : Bool × Bool := (xor x.1 y.1, xor x.2 y.2)

def coef (f : Bool × Bool → Bool) (S : Bool × Bool) : ℤ :=
  ∑ x : Bool × Bool, sgnB (f x) * sgnB (S.1 && x.1) * sgnB (S.2 && x.2)

def acc (f : Bool × Bool → Bool) : ℕ :=
  (Finset.univ.filter (fun p : (Bool × Bool) × (Bool × Bool) =>
    sgnB (f p.1) * sgnB (f p.2) * sgnB (f (mulPt p.1 p.2)) = 1)).card

example : ∀ a b c d : Bool,
    8 * (acc (tab a b c d) : ℤ) = 64 + ∑ S : Bool × Bool, coef (tab a b c d) S ^ 3 := by
  decide
```
:::
