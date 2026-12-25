---
title: Solutions
---

## Check yourself

::: answer chk:lcvx-examples
1. $g(x) = 2 f(x - 1)$ with $f(x) = \frac12 |x|$. The substitution $x = y + 1$ and @eq:lcvx-corner for $\varphi(\cdot + 1)$ give $\int g \, \varphi'' \, dx = 2 \int f(y) \, \varphi''(y + 1) \, dy = 2 \varphi(1)$.
2. No. It is a seminorm, but it is $0$ for each constant function, and for each $C^1$ function that vanishes on $[-1, 1]$.
3. $g' = 2 x$ and $g'' = 2$. So $q_0(g) = 1$, $q_1(g) = \max(1, 2) = 2$ and $q_2(g) = \max(1, 2, 2) = 2$.
:::

::: answer chk:lcvx-seminorms
1. Yes: $|(x_1 + y_1) - (x_2 + y_2)| \le |x_1 - x_2| + |y_1 - y_2|$, and $p(c x) = |c| \, p(x)$. It is not a norm, since $p(1, 1) = 0$. The set $p < 1$ is the open strip between the lines $x_2 = x_1 - 1$ and $x_2 = x_1 + 1$, around the diagonal. It is convex but not bounded.
2. $T$ is linear, and $p_k(T g) = \sup_{|x| \le k} |g(2 x)| = \sup_{|y| \le 2 k} |g(y)| = p_{2 k}(g)$. So @eq:lcvx-bound holds with $C = 1$ and the one seminorm $p_{2 k}$, and $T$ is continuous by @prop:lcvx-continuity.
3. Yes. $\big| \int_0^5 g \, dx \big| \le 5 \sup_{0 \le x \le 5} |g(x)| \le 5 \, p_5(g)$, so $C = 5$ with the seminorm $p_5$.
:::

::: answer chk:lcvx-frechet
1. For $x = (1, 1, \ldots)$, $d(0, x) = \sum_{k \ge 1} 2^{-k} = 1$. For $x = (0, 5, 0, \ldots)$ only $k = 2$ counts, and $d(0, x) = 2^{-2} \min(1, 5) = \frac14$.
2. No. The seminorm $p_1$ is continuous, so a convergent subsequence would have convergent first coordinates, but these are $j \to \infty$. Yet $d(0, x_j) = \frac12$ for all $j$, so the sequence is bounded for the metric. Each $d$ of this kind is at most $1$, so a bound in $d$ says little.
3. Yes. $p_k(g_j) = \sup_{|x| \le k} |x|/j = k/j \to 0$ for each $k$, so $g_j \to 0$, although the convergence is not uniform on $\mathbb{R}$.
:::

::: answer chk:lcvx-test-functions
1. $P_1(s) = s^2 (1 - 0) = s^2$, so $h'(t) = t^{-2} e^{-1/t}$. Then $P_2(s) = s^2 (s^2 - 2 s) = s^4 - 2 s^3$.
2. Neither converges. All $\varphi_j$ have support in $[-1, 1]$ and tend to $0$ uniformly, so the only possible limit is $0$, and then each derivative must tend to $0$ uniformly. In the first sequence, $\varphi_j' = \psi' \sin(j x)/j + \psi \cos(j x)$, and $\varphi_j'(0) = \psi(0) = 1/e$ for all $j$. In the second, the Leibniz rule gives $\varphi_j^{(5)}(0) = \sum_i \binom{5}{i} \psi^{(5 - i)}(0) \, j^{i - 5} \sin^{(i)}(0)$. The term $i = 5$ is $\psi(0) = 1/e$, and the terms $i = 1$ and $i = 3$ tend to $0$. So the derivatives of order $5$ do not tend to $0$.
3. $\varphi(x) = \psi(2 x - 1) + \psi(2 x - 5)$. The first term is positive exactly when $|2 x - 1| < 1$, that is $0 < x < 1$, and the second exactly when $2 < x < 3$.
:::

::: answer chk:lcvx-distributions
1. The first is not linear: $2 \varphi$ gives $4 \varphi'(0)^2$. The second is $\varphi(1) - \varphi(0) = \langle \delta_1 - \delta_0, \varphi \rangle$. It is linear with $|\cdot| \le 2 \, p_0(\varphi)$, so it is a distribution.
2. $[0, 1] \cup \{3\}$. The distribution vanishes on the open set $\mathbb{R} \setminus ([0, 1] \cup \{3\})$. Near a point of $[0, 1]$ or near $3$, a test function $\varphi \ge 0$ with $\varphi > 0$ at that point and with small support has a positive value.
3. $0$. For even $\varphi$ the function $\varphi(x)/x$ is odd, so each integral over $|x| \ge \varepsilon$ in @eq:lcvx-pv is $0$.
:::

::: answer chk:lcvx-derivatives
1. $\langle \delta'', \varphi \rangle = \varphi''(0)$. Then $\langle x \delta'', \varphi \rangle = (x \varphi)''(0) = \big( 2 \varphi'(x) + x \varphi''(x) \big) \big|_{x = 0} = 2 \varphi'(0) = - 2 \langle \delta', \varphi \rangle$. So $x \delta'' = - 2 \delta'$.
2. $|x| = 2 \cdot \frac12 |x|$, so $|x|'' = 2 \delta$ by @prop:lcvx-heaviside.
3. Both converge to $0$. $\langle \cos(n x), \varphi \rangle = - \frac1n \int \sin(n x) \, \varphi'(x) \, dx$, which is at most $\lVert \varphi' \rVert_1 / n$ in modulus. Next $n \cos(n x) = (\sin(n x))'$, and $\langle n \cos(n x), \varphi \rangle = - \int \sin(n x) \, \varphi'(x) \, dx \to 0$ by @prop:lcvx-limits applied to $\varphi'$.
:::

::: answer chk:lcvx-fundamental
1. $\frac12 \operatorname{sign} x = H - \frac12$ almost everywhere, so its derivative is $H' = \delta$ by @prop:lcvx-heaviside. Next $(c H + d)' = c \, \delta$. So $c H + d$ is a fundamental solution exactly when $c = 1$, for each $d$.
2. With $r^2 = x^2 + y^2$, $\partial_x \log r = x/r^2$ and $\partial_x^2 \log r = (r^2 - 2 x^2)/r^4 = (y^2 - x^2)/r^4$. In the same way $\partial_y^2 \log r = (x^2 - y^2)/r^4$. The sum is $0$.
3. $(H * f)(x) = \langle H, f(x - \cdot) \rangle = \int_0^\infty f(x - y) \, dy = \int_{-\infty}^x f(t) \, dt$. Its derivative is $f(x)$ by the fundamental theorem of calculus, as @prop:lcvx-solve predicts with $H' = \delta$.
:::

::: answer chk:lcvx-link-n5
1. $|e^z| = e^{\operatorname{Re} z}$, so $p_n(e^z) = e^n$, at $z = n$. Next $p_n(z^k) = n^k$.
2. Not in $H(\mathbb{C})$: $p_2(z^k) = 2^k$ is not bounded. In $H(D)$ it is bounded: each $K_n$ is a compact subset of $D$, so $K_n \subseteq \{ |z| \le r_n \}$ for some $r_n < 1$, and $p_n(z^k) \le r_n^k \le 1$.
3. Yes, $z^k \to 0$ in $H(D)$, since $p_n(z^k) \le r_n^k \to 0$ for each $n$.
:::

## Exercises

::: solution exr:lcvx-seminorm-examples
1. A seminorm: it is the sum of the moduli of two linear functionals. Not a norm: $f(x) = x^2$ gives $0$.
2. A seminorm, not a norm: it is $0$ for the constant functions.
3. Not a seminorm: $|2 f(0)|^2 = 4 |f(0)|^2$, so $p(2 f) \ne 2 p(f)$ when $f(0) \ne 0$.
4. A seminorm, since it is the modulus of a linear functional. Not a norm: $f(x) = x - \frac12$ gives $0$.

So three are seminorms, and none of them is a norm.
:::

::: solution exr:lcvx-jump
The function $\{ g' \}$ is bounded on each bounded interval, so it is locally integrable. Let $\varphi$ be a test function. On each interval $[a_i, a_{i+1}]$, integration by parts for the $C^1$ extension of $g$ gives
$$ - \int_{a_i}^{a_{i+1}} g \, \varphi' \, dx = g(a_i +) \, \varphi(a_i) - g(a_{i+1} -) \, \varphi(a_{i+1}) + \int_{a_i}^{a_{i+1}} \{ g' \} \, \varphi \, dx , $$
where the boundary terms at $\pm \infty$ are $0$ since $\varphi$ has compact support. The sum over $i = 0, \dots, k$ is
$$ \langle g', \varphi \rangle = - \int g \, \varphi' \, dx = \int \{ g' \} \, \varphi \, dx + \sum_{i = 1}^k \big( g(a_i +) - g(a_i -) \big) \, \varphi(a_i) . $$
For $g(x) = (x + 1) \mathbf{1}_{[0, 1]}(x)$, the points are $0$ and $1$, with jumps $1 - 0 = 1$ and $0 - 2 = -2$, and $\{ g' \} = \mathbf{1}_{(0, 1)}$. So $g' = \mathbf{1}_{(0, 1)} + \delta_0 - 2 \delta_1$.
:::

::: solution exr:lcvx-max
$\max(x, 0)$ is continuous, with pointwise derivative $H$ for $x \ne 0$. By @exr:lcvx-jump with no jump, its derivative is $H$. Then the second derivative is $H' = \delta$ by @prop:lcvx-heaviside, and the third is $\delta'$.
:::

::: solution exr:lcvx-delta-support
1. $\operatorname{supp} \delta_a = \{a\}$. If $\operatorname{supp} \varphi$ does not contain $a$, then $\langle \delta_a, \varphi \rangle = 0$. On each neighbourhood of $a$ the bump centred at $a$ with small radius gives $\varphi(a) > 0$. Next $\operatorname{supp} \delta' = \{0\}$. It vanishes off $0$ for the same reason, and $\varphi(x) = x \chi(x)$, with a cutoff $\chi = 1$ near $0$ and small support, gives $\langle \delta', \varphi \rangle = - \varphi'(0) = -1$. Last, $\operatorname{supp} H = [0, \infty)$. $H$ vanishes on $(-\infty, 0)$, and on each open set that meets $(0, \infty)$ a test function $\varphi \ge 0$, not $0$, with support in that set and in $(0, \infty)$ gives $\int H \varphi > 0$.
2. $\langle x \delta', \varphi \rangle = \langle \delta', x \varphi \rangle = - (x \varphi)'(0) = - \varphi(0)$, so $x \delta' = - \delta$. The function $a(x) = x$ vanishes on $\operatorname{supp} \delta' = \{0\}$, but $a \delta' \ne 0$.
:::

::: solution exr:lcvx-pv-derivative
By @eq:lcvx-derivative and @eq:lcvx-pv, $\langle (\operatorname{pv} \frac1x)', \varphi \rangle = - \lim_{\varepsilon \to 0} \int_{|x| \ge \varepsilon} \varphi'(x)/x \, dx$. Integration by parts on $[\varepsilon, \infty)$ and on $(-\infty, -\varepsilon]$ gives
$$ \int_{|x| \ge \varepsilon} \frac{\varphi'(x)}{x} \, dx = \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x^2} \, dx - \frac{\varphi(\varepsilon) + \varphi(-\varepsilon)}{\varepsilon} . $$
By Taylor's formula, $|\varphi(\varepsilon) + \varphi(-\varepsilon) - 2 \varphi(0)| \le \varepsilon^2 \sup |\varphi''|$. So $\varphi(\varepsilon) + \varphi(-\varepsilon)$ can be replaced by $2 \varphi(0)$ in the limit, and this gives the first formula.

For the second, $\int_{|x| \ge \varepsilon} \varphi/x^2 \, dx = \int_\varepsilon^\infty (\varphi(x) + \varphi(-x))/x^2 \, dx$ and $2 \varphi(0)/\varepsilon = \int_\varepsilon^\infty 2 \varphi(0)/x^2 \, dx$. So the expression in the limit is $\int_\varepsilon^\infty (\varphi(x) + \varphi(-x) - 2 \varphi(0))/x^2 \, dx$. The integrand is bounded by $\sup |\varphi''|$ near $0$ and by $4 \sup |\varphi| / x^2$ for large $x$. So it is integrable on $(0, \infty)$, and the limit is the integral over $(0, \infty)$.
:::

::: solution exr:lcvx-x-pv
$\langle x \operatorname{pv} \frac1x, \varphi \rangle = \langle \operatorname{pv} \frac1x, x \varphi \rangle = \lim_{\varepsilon \to 0} \int_{|x| \ge \varepsilon} \varphi(x) \, dx = \int \varphi \, dx$. So $x \operatorname{pv} \frac1x$ is the constant function $1$. Next $\langle x \delta, \varphi \rangle = (x \varphi)(0) = 0$, so $x \delta = 0$, and $x (\operatorname{pv} \frac1x + c \, \delta) = 1$.
:::

::: solution exr:lcvx-delta-prime-order
The order is at most $1$, since $|\langle \delta', \varphi \rangle| = |\varphi'(0)| \le p_1(\varphi)$. Suppose that it is $0$. Then for $K = [-1, 1]$ there is a $C$ with $|\varphi'(0)| \le C \, p_0(\varphi)$ for $\varphi \in \mathcal{D}_K$. Take a cutoff $\chi$ with support in $K$ and $\chi = 1$ near $0$, and let $\varphi_\lambda(x) = \chi(x) \sin(\lambda x)/\lambda$ for $\lambda \ge 1$. Then $p_0(\varphi_\lambda) \le \sup |\chi| / \lambda$, while $\varphi_\lambda'(0) = \chi(0) = 1$. So $1 \le C \sup |\chi| / \lambda$ for all $\lambda$, which is false.
:::

::: solution exr:lcvx-approx-identity
1. The substitution $x = \varepsilon y$ gives $\langle g_\varepsilon, \varphi \rangle = \int g(y) \, \varphi(\varepsilon y) \, dy$. As $\varepsilon \to 0$, $\varphi(\varepsilon y) \to \varphi(0)$ for each $y$, and $|g(y) \varphi(\varepsilon y)| \le \sup |\varphi| \, |g(y)|$. By dominated convergence the pairing tends to $\varphi(0) \int g = \varphi(0)$. The Gaussians of @fig:lcvx-delta are $g_s$ with $g(x) = e^{-x^2/2} / \sqrt{2 \pi}$, $\int g = 1$, and $\varepsilon = s$. So they tend to $\delta$ as $s \to 0$.
2. Let $M = \sup |\varphi''|$. Taylor's formula gives $\varphi(x) = \varphi(0) + x \varphi'(0) + r(x)$ with $|r(x)| \le M x^2 / 2$. So
$$ \int_{-1/n}^0 \varphi \, dx - \int_0^{1/n} \varphi \, dx = - \frac{\varphi'(0)}{n^2} + R_n , \qquad |R_n| \le \frac{M}{3 n^3} . $$
After the factor $n^2$ the pairing tends to $- \varphi'(0) = \langle \delta', \varphi \rangle$.
:::

::: solution exr:lcvx-smooth-no-norm
Suppose that a norm $\lVert \cdot \rVert$ gives the topology. The identity map is continuous in both directions, and $q_0 \le q_1 \le \cdots$. By @prop:lcvx-continuity there are $k$ and $C$ with $\lVert g \rVert \le C q_k(g)$, and then $C'$ with $q_{k+1}(g) \le C' \lVert g \rVert$. So $q_{k+1} \le C C' q_k$. For $g_j(x) = \sin(j x)$ with $j \ge 2$, $q_k(g_j) \le j^k$, and $q_{k+1}(g_j) \ge \sup_{0 \le x \le 1} |g_j^{(k+1)}(x)| = j^{k+1}$, since $|\sin|$ and $|\cos|$ take the value $1$ on $[0, j]$. So $j^{k+1} \le C C' j^k$ for all $j$, which is false.
:::

::: solution exr:lcvx-constant
Fix $\theta \in C_c^\infty(\mathbb{R})$ with $\int \theta = 1$. For a test function $\varphi$, let $\eta = \varphi - (\int \varphi) \theta$, so $\int \eta = 0$. Let $\chi(x) = \int_{-\infty}^x \eta(t) \, dt$. Then $\chi$ is smooth with $\chi' = \eta$. If $\varphi$ and $\theta$ vanish outside $[-R, R]$, then $\chi(x) = 0$ for $x < -R$, and $\chi(x) = \int \eta = 0$ for $x > R$. So $\chi$ is a test function, and
$$ \langle u, \eta \rangle = \langle u, \chi' \rangle = - \langle u', \chi \rangle = 0 . $$
Hence $\langle u, \varphi \rangle = \langle u, \theta \rangle \int \varphi \, dx$, and $u$ is the constant function $c = \langle u, \theta \rangle$.
:::

::: solution exr:lcvx-smooth-complete
The $q_k$ are norms, so the family is separating, and @thm:lcvx-frechet-metric gives a metric. Let $(g_j)$ be a Cauchy sequence. By part 3 of @thm:lcvx-frechet-metric, $q_k(g_i - g_j) \to 0$ for each $k$. So for each $m$ the derivatives $g_j^{(m)}$ form a uniform Cauchy sequence on $[0, 1]$, and they converge uniformly to a continuous function $G_m$. In
$$ g_j^{(m)}(x) = g_j^{(m)}(0) + \int_0^x g_j^{(m+1)}(t) \, dt $$
the limit $j \to \infty$ gives $G_m(x) = G_m(0) + \int_0^x G_{m+1}(t) \, dt$. So $G_m$ is $C^1$ with $G_m' = G_{m+1}$. By induction $G_0 \in C^\infty[0, 1]$ and $G_0^{(m)} = G_m$. Then $q_k(g_j - G_0) \to 0$ for each $k$, so $g_j \to G_0$ in the metric.
:::

::: solution exr:lcvx-density-c1
Let $g \in C^1_0(\mathbb{R})$. Step 1, a cutoff. Take a test function $\chi$ with $0 \le \chi \le 1$, $\chi = 1$ on $[-1, 1]$ and support in $[-2, 2]$, and let $g_R(x) = \chi(x/R) g(x)$. The difference $g - g_R$ vanishes on $[-R, R]$, and
$$ (g - g_R)' = (1 - \chi(x/R)) \, g' - \frac1R \chi'(x/R) \, g . $$
So $\sup |g - g_R| + \sup |(g - g_R)'| \le (2 + \sup |\chi'|) \big( \sup_{|x| \ge R} |g| + \sup_{|x| \ge R} |g'| \big)$, for $R \ge 1$, and this tends to $0$ as $R \to \infty$.

Step 2, a mollifier. Let $f = g_R$, a $C^1$ function with compact support. By @thm:lcvx-mollifier-density part 1, $f * \rho_\varepsilon$ is smooth with compact support. An integration by parts gives $(f * \rho_\varepsilon)' = f * \rho_\varepsilon' = f' * \rho_\varepsilon$. By part 2 for the continuous functions $f$ and $f'$ with compact support, $f * \rho_\varepsilon \to f$ and $f' * \rho_\varepsilon \to f'$ uniformly. So $f * \rho_\varepsilon \to g_R$ in the norm, and the two steps give the density.
:::

::: solution exr:lcvx-heat
Let $K_t(x) = (4 \pi t)^{-1/2} e^{-x^2/(4 t)}$ for $t > 0$. Then $E \ge 0$ and $\int K_t \, dx = 1$, so the integral of $E$ over $[0, T] \times \mathbb{R}$ is $T$, and $E$ is locally integrable. A direct computation gives
$$ \partial_t K_t = \partial_x^2 K_t = \Big( \frac{x^2}{4 t^2} - \frac{1}{2 t} \Big) K_t . $$
Let $\varphi$ be a test function on $\mathbb{R}^2$. By dominated convergence,
$$ \langle (\partial_t - \partial_x^2) E, \varphi \rangle = - \int_0^\infty \!\! \int K_t \, (\partial_t \varphi + \partial_x^2 \varphi) \, dx \, dt = - \lim_{\varepsilon \to 0} \int_\varepsilon^\infty \!\! \int K_t \, (\partial_t \varphi + \partial_x^2 \varphi) \, dx \, dt . $$
For $t \ge \varepsilon$, two integrations by parts in $x$ move $\partial_x^2$ to $K_t$, and one in $t$ gives a boundary term at $t = \varepsilon$. By the heat equation for $K_t$, the double integrals cancel, and
$$ \langle (\partial_t - \partial_x^2) E, \varphi \rangle = \lim_{\varepsilon \to 0} \int K_\varepsilon(x) \, \varphi(\varepsilon, x) \, dx . $$
Here $|\varphi(\varepsilon, x) - \varphi(0, x)| \le \varepsilon \sup |\partial_t \varphi|$, and $K_\varepsilon = g_s$ with $s = \sqrt{\varepsilon}$ and $g = K_1$, so @exr:lcvx-approx-identity gives $\int K_\varepsilon(x) \, \varphi(0, x) \, dx \to \varphi(0, 0)$. Hence $(\partial_t - \partial_x^2) E = \delta$.
:::

::: solution exr:lcvx-x-power
If $j < k$, each term of $(x^k \varphi)^{(j)}$ by the Leibniz rule has a factor $x^{k - i}$ with $i \le j < k$, so $\langle x^k \delta^{(j)}, \varphi \rangle = (-1)^j (x^k \varphi)^{(j)}(0) = 0$. So $u = \sum_{j < k} c_j \delta^{(j)}$ has $x^k u = 0$.

Conversely, let $x^k u = 0$. If $\operatorname{supp} \varphi$ does not contain $0$, then $\varphi / x^k$ is a test function, and $\langle u, \varphi \rangle = \langle x^k u, \varphi / x^k \rangle = 0$. So $\operatorname{supp} u \subseteq \{0\}$, and by @prop:lcvx-point-support $u = \sum_{j \le m} c_j \delta^{(j)}$. For $j \ge k$ only the term with $k$ derivatives on $x^k$ survives at $0$, and
$$ \langle x^k \delta^{(j)}, \varphi \rangle = (-1)^j \frac{j!}{(j - k)!} \varphi^{(j - k)}(0) , \qquad x^k \delta^{(j)} = (-1)^k \frac{j!}{(j - k)!} \delta^{(j - k)} . $$
So $0 = x^k u = \sum_{j = k}^m (-1)^k \frac{j!}{(j - k)!} c_j \delta^{(j - k)}$. The $\delta^{(i)}$ are linearly independent: with a cutoff $\chi = 1$ near $0$, $\langle \delta^{(l)}, x^i \chi \rangle$ is $(-1)^i i!$ for $l = i$ and $0$ otherwise. So $c_j = 0$ for $j \ge k$.
:::

::: solution exr:lcvx-schwartz1950
Let $I = (a, b)$ and $K = [a, b]$, with the length $|I| = b - a$. Let $C$ and $m$ be the constants of @eq:lcvx-distribution-bound for $K$. For $\varphi$ with support in $I$, $\varphi^{(j)}(x) = \int_a^x \varphi^{(j+1)}$, so $\sup |\varphi^{(j)}| \le \lVert \varphi^{(j+1)} \rVert_1 \le |I| \sup |\varphi^{(j+1)}|$. By induction $\sup |\varphi^{(j)}| \le |I|^{m - j} \lVert \varphi^{(m+1)} \rVert_1$ for $j \le m$, so
$$ |\langle u, \varphi \rangle| \le C' \lVert \varphi^{(m+1)} \rVert_1 , \qquad C' = C \max(1, |I|)^m . $$
If $\varphi^{(m+1)} = 0$, then $\varphi$ is a polynomial with compact support, so $\varphi = 0$. So $\ell(\varphi^{(m+1)}) = \langle u, \varphi \rangle$ is a well defined linear functional on a subspace of $L^1(I)$, with $|\ell| \le C' \lVert \cdot \rVert_1$. By @thm:hahn-complex it extends to $L^1(I)$ with the same bound. On the real space $L^1(I)$, the real and imaginary parts of the extension are bounded real linear functionals. By @thm:refl-l1-dual they are given by real $g_1, g_2 \in L^\infty(I)$, and $g = g_1 + i g_2$ gives the extension on the complex functions too, since it is complex linear. So
$$ \langle u, \varphi \rangle = \int_I g \, \varphi^{(m+1)} \, dx . $$
Let $g = 0$ outside $I$ and $G_1(x) = \int_a^x g$, a continuous function. Integration by parts gives $\int g \, \varphi^{(m+1)} = - \int G_1 \varphi^{(m+2)}$. With $N = m + 2$ and $G = (-1)^{m+1} G_1$, this is $(-1)^N \int G \varphi^{(N)} \, dx$. So $u = G^{(N)}$ on $I$.
:::

::: solution exr:lcvx-malgrange1956
1. $\langle (D - \lambda)(H e^{\lambda x}), \varphi \rangle = - \int_0^\infty e^{\lambda x} \varphi' \, dx - \lambda \int_0^\infty e^{\lambda x} \varphi \, dx$. Integration by parts turns the first term into $\varphi(0) + \lambda \int_0^\infty e^{\lambda x} \varphi \, dx$, so the result is $\varphi(0)$.
2. By @exr:lcvx-jump, $D(H y^{(j)}) = H y^{(j+1)} + y^{(j)}(0) \, \delta$. Since $y^{(j)}(0) = 0$ for $j \le k - 2$, induction gives $D^j (H y) = H y^{(j)}$ for $j \le k - 1$, and $D^k (H y) = H y^{(k)} + \delta$. With $a_k = 1$, $P(D)(H y) = \sum_j a_j D^j (H y) = H \, P(D) y + \delta = \delta$.
3. The function $y = \sum_j e^{\lambda_j x} / P'(\lambda_j)$ solves $P(D) y = 0$, and $y^{(i)}(0) = \sum_j \lambda_j^i / P'(\lambda_j)$. For a polynomial $Q$ of degree at most $k - 1$, Lagrange's formula is $Q(z) = \sum_j Q(\lambda_j) \prod_{l \ne j} (z - \lambda_l)/(\lambda_j - \lambda_l)$, and $\prod_{l \ne j} (\lambda_j - \lambda_l) = P'(\lambda_j)$. So the coefficient of $z^{k-1}$ in $Q$ is $\sum_j Q(\lambda_j) / P'(\lambda_j)$. For $Q = z^i$ it is $0$ for $i \le k - 2$ and $1$ for $i = k - 1$. So $y$ has the initial values of part 2, and it is the $y$ of part 2 by the uniqueness of the solution.
4. $P(z) = z^2 + 1$ has the roots $\pm i$ and $P'(z) = 2 z$. So $y = e^{i x}/(2 i) - e^{-i x}/(2 i) = \sin x$, and $H(x) \sin x$ is a fundamental solution of $D^2 + 1$.
:::

::: solution exr:lcvx-rates
1. The values, from Simpson's rule in double precision, are:

| $n$ | $a_n$ | $a_n - 1/e$ | $n^2 (a_n - 1/e)$ |
| --- | --- | --- | --- |
| $10$ | $0.366649488831658$ | $-1.229952 \times 10^{-3}$ | $-0.122995$ |
| $100$ | $0.367867178155515$ | $-1.226302 \times 10^{-5}$ | $-0.122630$ |
| $1000$ | $0.367879318544925$ | $-1.226265 \times 10^{-7}$ | $-0.122627$ |

Since $\psi$ is even, $\psi(x) = \psi(0) + \frac12 \psi''(0) x^2 + O(x^4)$, and $a_n = \psi(0) + \psi''(0)/(6 n^2) + O(n^{-4})$. With $\psi''(0) = -2/e$ the constant is $-1/(3 e) = -0.122626$. The slope of $\log |a_n - 1/e|$ against $\log n$ between $n = 10$ and $n = 1000$ is $-2.0007$.

2. $\psi$ is even and $\sin(n x)$ is odd, so $\int \psi(x) \sin(n x) \, dx = 0$ for every $n$. The product $x \psi(x) \sin(n x)$ is even, so it gives a nonzero test. The values, from the trapezoid rule, are:

| $n$ | $b_n$ | $k_n$ |
| --- | --- | --- |
| $20$ | $2.4305 \times 10^{-3}$ | $3.41$ |
| $40$ | $2.2788 \times 10^{-4}$ | $4.84$ |
| $80$ | $7.9508 \times 10^{-6}$ | $5.64$ |
| $160$ | $1.5960 \times 10^{-7}$ | $9.04$ |
| $320$ | $-3.0335 \times 10^{-10}$ | $11.00$ |
| $640$ | $-1.4851 \times 10^{-13}$ | |

Here $k_n$ compares $b_n$ with $b_{2n}$. Since $x \psi$ is a test function, $j$ integrations by parts give $|b_n| \le n^{-j} \lVert (x \psi)^{(j)} \rVert_1$ for every $j$. Suppose that $k_n \le k$ for all $n = 20 \cdot 2^i$. Then $|b_{2n}| \ge 2^{-k} |b_n|$, so $|b_n| \ge |b_{20}| \, (n/20)^{-k} = c \, n^{-k}$ along these $n$, with $c > 0$. For large $n$ this is against the bound with $j = k + 1$. So the $k_n$ are not bounded, and $b_n$ falls faster than each power of $n$. This is the speed of @prop:lcvx-limits part 1 for a smooth test function.
:::

::: solution exr:lcvx-lean
```lean
example {E : Type*} [AddCommGroup E] [Module ℝ E] (p : Seminorm ℝ E) (x y : E) :
    p (x + y) ≤ p x + p y :=
  map_add_le_add p x y

example {E : Type*} [AddCommGroup E] [Module ℝ E] (p : Seminorm ℝ E) : p 0 = 0 :=
  map_zero p
```
Both compile with Mathlib. The lemmas `map_add_le_add` and `map_zero` hold for each class of subadditive maps that send $0$ to $0$, and `Seminorm` is such a class.
:::
