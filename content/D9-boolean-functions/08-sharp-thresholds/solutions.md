---
title: Solutions
---

## Check yourself

::: answer chk:shth-opening

1. Here $\mu_p(A) = p^2$, since only $x_1$ and $x_2$ matter. So $p_t = \sqrt{t}$, $p_c = 2^{-1/2} = 0.7071$ and $W(0.1) = \sqrt{0.9} - \sqrt{0.1} = 0.6325$, for each $n \ge 2$.
2. The sum over $x \in A$ has no terms, so it is $0$. Then no $p$ has $\mu_p(A) = t$ for $0 < t < 1$, and $p_t$ does not exist. For $A = \{0, 1\}^n$ the measure is $1$ for all $p$, and the same problem occurs.
3. Here $p_t = 1 - (1 - t)^{1/10}$. So $p_c = 1 - 2^{-1/10} = 0.06697$, $p_{0.1} = 0.01048$ and $p_{0.9} = 0.20567$. Then $W(0.1)/p_c = 2.915$, a little below the limit $\ln 9/\ln 2 = 3.170$.
:::

::: answer chk:shth-basis

1. Here $\sigma = \sqrt{3}/4$, and $\varphi(x_1) = (x_1 - p)/\sigma$ gives $x_1 = p + \sigma \varphi(x_1)$. So $a = \frac{1}{4}$ and $b = \sqrt{3}/4$.
2. Coordinate $1$ is a pivotal coordinate exactly when $x_2 = 0$. So $\operatorname{Inf}_1^{(p)}[A] = 1 - p$, and by symmetry $\mathbf{I}^{(p)}[A] = 2(1 - p)$. This is the derivative of $\mu_p(A) = 2p - p^2$.
3. For $p = 0$ all mass is on the point $0$, so $\mathbb{E}_{\mu_0}[f^2] = f(0)^2$. A function $f \ne 0$ with $f(0) = 0$ has norm $0$. The proof uses $0 < p < 1$ for $\sigma > 0$, so that $\varphi$ is defined, and for $\mathbb{E}[X_i^2] = p(1 - p)/\sigma^2 = 1$.
:::

::: answer chk:shth-russo

1. Coordinate $1$ is a pivotal coordinate when $x_2 = x_3 = 1$ fails, so $\operatorname{Inf}_1^{(p)} = 1 - p^2$. Coordinate $2$ is one when $x_1 = 0$ and $x_3 = 1$, so $\operatorname{Inf}_2^{(p)} = p(1 - p)$, and the same holds for $3$. The sum is $1 + 2p - 3p^2$. Also $\mu_p(A) = p + (1 - p) p^2 = p + p^2 - p^3$, whose derivative is $1 + 2p - 3p^2$.
2. In Part 2: $x^{i \to 0} \le x^{i \to 1}$, so $x^{i \to 0} \in A$ gives $x^{i \to 1} \in A$. Hence $1_A(x^{i \to 1}) - 1_A(x^{i \to 0})$ is never $-1$.
3. The odds bound with $\varepsilon = 0.1$ gives $p_{0.9}/(1 - p_{0.9}) \le 9 \cdot (0.01/0.99) = \frac{1}{11}$. So $p_{0.9} \le \frac{1}{12} = 0.0833$. In the same way $p_{0.1} \ge \frac{1}{892}$.
:::

::: answer chk:shth-kkl

1. Here $L = \ln 2$ and $K = \ln(10^6)/(40 \ln 2) = 0.498$. Part 1 gives $\frac{1}{4} \mathbf{I} \ge 0.498 \cdot \frac{1}{4}$, so $\mathbf{I} \ge 0.498$. Poincaré gives $\mathbf{I} \ge 1$, which is better. The theorem gives more than Poincaré only for $K > 1$, that is, for $n > 2^{40}$.
2. In Step 2, through @lem:shth-equal, which gives $\delta_i = I/n$. Without it, Step 2 gives the bound $\sigma^2 \sum_i \delta_i^{3/2} \le \sigma^2 I \, (\max_i \delta_i)^{1/2}$. The argument then shows that some coordinate has a large influence, and not that $I$ is large.
3. The left side tends to $\frac{1}{2} \ln 2 = 0.347$, as at the start of @sec:shth-kkl. On the right, $\mu(1 - \mu) = \frac{1}{4}$ and $p_c \approx \ln 2/n$, so $L/\ln n \to 1$, and the right side tends to $\frac{1}{160} = 0.00625$. The inequality holds with a large margin.
:::

::: answer chk:shth-friedgut-kalai

1. Here $\lambda_c = \frac{1}{2}$, and the bound is $320 \ln 10 \cdot \frac{1}{2} \ln 2/\ln(10^9) = 12.3$. Each window is at most $1$, so the bound says nothing at this $n$.
2. In this case $p_c < \delta \Lambda < \delta \ln(1/\varepsilon)$, so $\delta \ln(1/\varepsilon)/p_c > 1$ and $k \ge 2$. @lem:shth-union needs an integer $k \ge 1$. The number $kq$ can be larger than $1$, and $\mu_p$ is defined only for $p \le 1$, so the lemma uses $\min(1, kq)$.
3. For the majority, $\bar{x} \notin A$ means that $\bar{x}$ has at most one $1$, that is, $x$ has at least two. So $A^* = A$. For $A = \{x_1 = x_2 = 1\}$, $\bar{x} \notin A$ means that $x_1 = x_2 = 0$ fails. So $A^* = \{ x : x_1 = 1 \text{ or } x_2 = 1 \}$.
:::

::: answer chk:shth-coarse

1. With $n = 100$, $c_{1/2}^3 = 6 \ln 2 = 4.159$ and $c_{1/2} = 1.6081$. So $p_c \ge 0.016081 \, (1 + 4.159 \cdot 10^{-6})^{-1/3}$, and $p_c(T_{100}) \ge 0.016081$ to five figures.
2. The proof uses $p_{1 - \varepsilon} \le p_c + W \le (1 + 1/\gamma) W$, and this needs $W \ge \gamma p_c$. With $\lambda_c$ the lemma fails. The AND of $n$ bits has $W(\varepsilon)/\lambda_c$ bounded below by @rem:shth-d4. But $p \, \mathbf{I}^{(p)} = n p^n = n \mu_p \ge n \varepsilon$ in the window, which tends to $\infty$.
3. Take one term $x_{uv} \wedge x_{uw}$ for each vertex $u$ and each pair $\{v, w\}$ of other vertices. A graph satisfies this formula exactly when some vertex $u$ has two neighbours.
:::

::: answer chk:shth-known

1. Hamilton cycles have $p_c \sim \ln n/n$ (@prop:gnp-hamilton). So $\ln(1/p_c)/\ln N \to \frac{1}{2}$, and the theorem gives only a constant bound on $W(\varepsilon)/p_c$. D4 states the limit law without proof, and the law gives a sharp threshold.
2. The coordinate $x_1$ stays with probability $\rho$ and is fresh otherwise, so $T_\rho F = \rho x_1 + (1 - \rho) p$. Also $\lVert F \rVert_2 = \sqrt{p}$, since $F^2 = F$. On $x_1 = 1$, $T_\rho F \ge \rho$. So $\lVert T_\rho F \rVert_4 \ge p^{1/4} \rho > p^{1/4} p^{1/4} = \sqrt{p}$.
3. By @pit:shth-normalization, O'Donnell's total influence is $4p(1 - p) \mathbf{I}^{(p)}[A]$, twice the quantity of Liu and Meng. So the condition reads $\mathbf{I}[f^{(p)}] \le 2K$.
:::

## Exercises

::: solution exr:shth-and
Here $\mu_p(A) = p^n$, with derivative $n p^{n - 1}$. Coordinate $i$ is a pivotal coordinate exactly when the other $n - 1$ bits are $1$, so $\operatorname{Inf}_i^{(p)} = p^{n - 1}$, and the sum is $n p^{n - 1}$. Next, $p_t = t^{1/n}$, $p_c = 2^{-1/n} \ge \frac{1}{2}$ and $\lambda_c = 1 - 2^{-1/n}$. Also $W(\varepsilon) = (1 - \varepsilon)^{1/n} - \varepsilon^{1/n}$. With $a^{1/n} = 1 + (\ln a)/n + O(1/n^2)$, $n W(\varepsilon) \to \ln((1 - \varepsilon)/\varepsilon)$ and $n \lambda_c \to \ln 2$. Divide.
:::

::: solution exr:shth-dictator
Here $1_A = x_1 = p + \sigma \varphi(x_1)$. So $\hat{f}(\emptyset) = p$, $\hat{f}(\{1\}) = \sigma$, and the other coefficients are $0$. Coordinate $1$ is a pivotal coordinate at each point, and no other coordinate is one. So $\operatorname{Inf}_1^{(p)} = 1$, $\operatorname{Inf}_i^{(p)} = 0$ for $i \ne 1$, and $\sum_{S \ni 1} \hat{f}(S)^2 = \sigma^2$, as the corollary says. Last, $\mu = p$ and $\mu' = 1$, so $p(1 - p) \mu' = p(1 - p) = \mu(1 - \mu)$.
:::

::: solution exr:shth-phi
Here $\sigma = \sqrt{3}/4$ and $x_i = \frac{1}{4} + \sigma \varphi(x_i)$. So
$$ x_1 x_2 = \tfrac{1}{16} + \tfrac{\sqrt{3}}{16} \varphi_{\{1\}} + \tfrac{\sqrt{3}}{16} \varphi_{\{2\}} + \tfrac{3}{16} \varphi_{\{1, 2\}} . $$
The sum of squares is $(1 + 3 + 3 + 9)/256 = \frac{1}{16}$. Also $\mathbb{E}[(x_1 x_2)^2] = \Pr[x_1 = x_2 = 1] = \frac{1}{16}$.
:::

::: solution exr:shth-or-coefficients
Here $f = 1 - \prod_i (1 - x_i) = 1 - \prod_i ((1 - p) - \sigma \varphi(x_i))$. Expand the product. Then $\hat{f}(\emptyset) = 1 - (1 - p)^n$, and for $S \ne \emptyset$
$$ \hat{f}(S) = (-1)^{\lvert S \rvert + 1} \sigma^{\lvert S \rvert} (1 - p)^{n - \lvert S \rvert} . $$
Fix $i$ and write $\lvert S \rvert = j + 1$, where $j$ counts the other members of $S$. Then
$$ \begin{aligned} \sum_{S \ni i} \hat{f}(S)^2 &= \sigma^2 \sum_{j = 0}^{n - 1} \binom{n - 1}{j} \sigma^{2j} (1 - p)^{2(n - 1 - j)} \\ &= \sigma^2 \big( \sigma^2 + (1 - p)^2 \big)^{n - 1} . \end{aligned} $$
Since $\sigma^2 + (1 - p)^2 = (1 - p)(p + 1 - p) = 1 - p$, this is $\sigma^2 (1 - p)^{n - 1}$. Coordinate $i$ is a pivotal coordinate exactly when all other bits are $0$, so $\operatorname{Inf}_i^{(p)} = (1 - p)^{n - 1}$, as the corollary says.
:::

::: solution exr:shth-signed
For a bit, $\frac{d}{dp} \big( p^b (1 - p)^{1 - b} \big) = \frac{b - p}{p(1 - p)} \, p^b (1 - p)^{1 - b}$, for $b = 0$ and for $b = 1$. By the product rule,
$$ \begin{aligned} \frac{d}{dp} \mu_p(A) &= \sum_{x} f(x) \, \mu_p(x) \sum_{i = 1}^n \frac{x_i - p}{\sigma^2} \\ &= \sum_{i = 1}^n \frac{\mathbb{E}[f \cdot \sigma \varphi(x_i)]}{\sigma^2} = \frac{1}{\sigma} \sum_{i = 1}^n \hat{f}(\{i\}) . \end{aligned} $$
For the exclusive OR, $\mathbb{E}[f (x_1 - p)] = p(1 - p)(1 - p) - (1 - p) p \, p = \sigma^2 (1 - 2p)$, from the points $10$ and $01$. So $\hat{f}(\{1\}) = \sigma(1 - 2p)$, the same holds for $\{2\}$, and the formula gives $2 - 4p$. This is the derivative of $2p(1 - p)$.
:::

::: solution exr:shth-union
For the OR, $1 - \mu_r = (1 - r)^n = (1 - q)^{kn} = (1 - \mu_q)^k$. For $A = \{x_1 = x_2 = 1\}$, $k = 2$ and $q = \frac{1}{2}$, we get $r = \frac{3}{4}$. Then $1 - \mu_r = 1 - \frac{9}{16} = \frac{7}{16}$, and $(1 - \mu_q)^2 = \frac{9}{16}$.
:::

::: solution exr:shth-transitive
1. Let $\{a, b\}$ and $\{c, d\}$ be pairs. Some permutation $\pi$ of the vertices has $\pi(a) = c$ and $\pi(b) = d$, since $a \ne b$ and $c \ne d$. It maps the first pair to the second.
2. A rotation keeps $v - u \bmod n$, so it keeps the distance $d = \min(\lvert u - v \rvert, n - \lvert u - v \rvert)$ of the pair $\{u, v\}$, with $1 \le d \le \lfloor n/2 \rfloor$. Conversely, a pair of distance $d$ is $\{u, u + d\}$ for some $u$, and the rotation by $-u$ maps it to $\{0, d\}$. So the orbits are the $\lfloor n/2 \rfloor$ values of $d$. The group is transitive on the pairs exactly when $n = 2$ or $n = 3$.
3. $N = n(n - 1)/2 < n^2/2$. Also $n(n - 1)/2 \ge n^2/4$ exactly when $2(n - 1) \ge n$, that is, $n \ge 2$. So $2 \ln n - \ln 4 \le \ln N < 2 \ln n$, and $\ln N/\ln n \to 2$.
:::

::: solution exr:shth-no-symmetry
Here $\mu = p^k$. Coordinate $i \le k$ is a pivotal coordinate exactly when the other $k - 1$ of the first $k$ bits are $1$, and $i > k$ never is. So $\mathbf{I}^{(p)} = k p^{k - 1}$ and $p(1 - p) \mathbf{I}^{(p)} = k(1 - p) p^k$. The quotient by $\mu(1 - \mu) = p^k(1 - p^k)$ is
$$ \frac{k(1 - p)}{1 - p^k} = \frac{k}{1 + p + \dots + p^{k - 1}} \le k . $$
The quotient does not depend on $n$, while @eq:shth-kkl asks for at least $\ln n/(40 L)$. So it fails for $n > (1/\lambda)^{40k}$. For $k < n$ the influences $p^{k - 1}$ and $0$ differ, so by @lem:shth-equal the set is not transitive. The proof breaks at Step 2, where @lem:shth-equal gives $\delta_i = I/n$. For fixed $k$, $\mu_p = p^k$ does not depend on $n$. So $p_t = t^{1/k}$, and $W(\varepsilon)/\lambda_c$ is a positive constant. The threshold is coarse.
:::

::: solution exr:shth-tribes
1. The equation $1 - (1 - p_t^w)^s = t$ gives $p_t^w = 1 - (1 - t)^{1/s}$. With $L_t = \ln(1/(1 - t))$, $s(1 - e^{-L_t/s}) \to L_t$, since $(1 - e^{-u})/u \to 1$ as $u \to 0$. So $s \, p_t^w \to L_t$, and
$$ \frac{p_t}{p_c} = \Big( \frac{s \, p_t^w}{s \, p_c^w} \Big)^{1/w} \to \Big( \frac{L_t}{\ln 2} \Big)^{1/w} = \big( \log_2(1/(1 - t)) \big)^{1/w} . $$
Take $t = 0.9$ and $t = 0.1$ and subtract. The limits are $3.1699$, $1.4327$ and $0.9584$ for $w = 1$, $2$ and $3$.
2. A coordinate is a pivotal coordinate exactly when the other $w - 1$ bits of its block are ones and no other block is full. So $\mu'(p) = w s \, p^{w - 1} (1 - p^w)^{s - 1}$. At $p_c$, $p_c^w = 1 - 2^{-1/s}$ and $(1 - p_c^w)^{s - 1} = 2^{1/s}/2$, so
$$ \mu'(p_c) = \frac{w s \, (1 - 2^{-1/s}) \, 2^{1/s}}{2 p_c} = \frac{w \, s (2^{1/s} - 1)}{2 p_c} . $$
Here $s(2^{1/s} - 1) \to \ln 2$. By part 1, $s \, p_c^w \to \ln 2$, so $w \ln(1/p_c) - \ln s \to -\ln \ln 2$. With $\ln n = \ln w + \ln s$, this gives $\ln(1/p_c)/\ln n \to 1/w$. So $p_c \ln(1/p_c) \, \mu'(p_c)/\ln n \to \frac{w \ln 2}{2} \cdot \frac{1}{w} = \frac{1}{2} \ln 2$.
:::

::: solution exr:shth-runs
For $n \ge 2$, $r \le n$, so the point $1$ is in $A$ and $0$ is not, and $A$ is a nontrivial up-set. The set $A$ is the union of the $n$ events "$r$ ones from position $j$". Each has probability $4^{-r}$ at $p = \frac{1}{4}$, and $4^{-r} \le 4^{-\log_2 n} = n^{-2}$. So $\mu_{1/4}(A) \le 1/n < \frac{1}{2}$ for $n \ge 3$. Since $\mu_p$ increases strictly, $p_c > \frac{1}{4}$.

Take $b = \lfloor n/r \rfloor$ disjoint blocks of $r$ consecutive positions. The events "the block is all ones" are independent, so $1 - \mu_{3/4}(A) \le (1 - (3/4)^r)^b \le \exp(-b (3/4)^r)$. Since $r < \log_2 n + 1$, $(3/4)^r > \frac{3}{4} n^{-0.416}$. Also $b > n/r - 1$. So $b (3/4)^r \to \infty$, and $\mu_{3/4}(A) > \frac{1}{2}$ for large $n$. Then $p_c < \frac{3}{4}$ and $\lambda_c > \frac{1}{4}$. Rotations keep $A$ and move each position to each other one, so $A$ is transitive. Since $\ln(1/\lambda_c) < \ln 4 = o(\ln n)$, @cor:shth-sharp gives a sharp threshold.
:::

::: solution exr:shth-hamilton-six
The program takes each $x < 2^{15}$ as a set of edges, tests all orders of the vertices for a Hamilton cycle, and counts by $\lvert x \rvert$. The test `TestHamiltonSix` in `examples/D9/threshold` does this. For $6$ to $15$ edges the counts are
$$ 60, \ 540, \ 1890, \ 3070, \ 2607, \ 1335, \ 455, \ 105, \ 15, \ 1 , $$
with sum $10078$, and there are none below $6$ edges. A graph with $6$ edges and a Hamilton cycle is the cycle. There are $6!/(6 \cdot 2) = 60$ cycles, since each has $6$ starting points and $2$ directions. On $5$ vertices there are $4!/2 = 12$. Then $\mu_p = \sum_k c_k p^k (1 - p)^{15 - k}$, and a root search gives $p_c = 0.5756$, $p_{0.1} = 0.3846$ and $p_{0.9} = 0.7543$. So $W(0.1) = 0.3697$ and $\lambda_c = 0.4244$.
:::

::: solution exr:shth-triangle-second
1. Let $Y_U$ be the indicator that the triple $U$ is a triangle. Then $\mathbb{E} X = M p^3$ and $\mathbb{E}[X^2] = \sum_{U, U'} \Pr[Y_U = Y_{U'} = 1]$. The pairs with $U = U'$ give $\mathbb{E} X$. The pairs that share two vertices share one edge and need $5$ edges; there are $M \cdot 3 (n - 3)$ of them. The pairs that share at most one vertex need $6$ edges, and there are at most $M^2$ of them. This gives the bound.
2. At $p = c/n$, $\mathbb{E} X = \binom{n}{3} c^3/n^3 \to a$, and $3M(n - 3) p^5 \le n^4 c^5/(2 n^5) \to 0$. So
$$ \liminf \mu_{c/n}(T_n) \ge \lim \frac{(\mathbb{E} X)^2}{\mathbb{E} X + 3M(n - 3) p^5 + (\mathbb{E} X)^2} = \frac{a^2}{a + a^2} = \frac{a}{1 + a} . $$
3. Let $c > b = (6\varepsilon/(1 - \varepsilon))^{1/3}$. Then $a/(1 + a) > \varepsilon$, so $\mu_{c/n} > \varepsilon$ and $n p_\varepsilon \le c$ for large $n$. So $\limsup n p_\varepsilon \le b$. Part 1 of @prop:shth-triangle gives $\liminf n p_{1 - \varepsilon} \ge c_{1 - \varepsilon} = (6 \ln(1/\varepsilon))^{1/3}$. Subtract. For $\varepsilon = 0.1$ the bound is $2.3995 - 0.8736 = 1.5259$. The case $a > 1$, that is $c > 6^{1/3} = 1.8171$, gives $\limsup n p_c \le 1.8171$. So $p_c \to 0$, $\lambda_c = p_c$ for large $n$, and $\liminf W(0.1)/\lambda_c \ge 1.5259/1.8171 = 0.840 > 0$.
:::

::: solution exr:shth-isoperimetric
By @thm:shth-margulis-russo, $\frac{d}{dp} \mu_p(A) = \mathbf{I}^{(p)}[A]$. Since $\ln p < 0$, the claim is $p \ln(1/p) \, \mathbf{I}^{(p)}[A] \ge h(\mu)$, with $h(u) = u \ln(1/u)$ and $h(0) = 0$. We prove this by induction on $n$.

1. For $n = 0$, $A$ is empty or full, $\mathbf{I}^{(p)} = 0$, and $h(0) = h(1) = 0$.
2. Let $A_b = \{ y : (y, b) \in A \}$ for $b = 0, 1$. They are up-sets, and $A_0 \subseteq A_1$ since $(y, 0) \le (y, 1)$. Then $\mu = (1 - p) a + p b = m$. For $i < n$, $\operatorname{Inf}_i^{(p)}[A] = (1 - p) \operatorname{Inf}_i^{(p)}[A_0] + p \operatorname{Inf}_i^{(p)}[A_1]$. Coordinate $n$ is a pivotal coordinate at $(y, \cdot)$ exactly when $y \in A_1 \setminus A_0$, so $\operatorname{Inf}_n^{(p)}[A] = b - a$. With the induction hypothesis for $A_0$ and $A_1$,
$$ p \ln(1/p) \, \mathbf{I}^{(p)}[A] \ge (1 - p) h(a) + p \, h(b) + p (b - a) \ln(1/p) . $$
The right side minus $h(m)$ is $D(a)$.
3. At $a = b$, $m = b$ and $D(b) = b \ln b \, (1 - (1 - p) - p) = 0$. At $a = 0$, $m = pb$ and $D(0) = pb \ln(pb) - pb \ln b - pb \ln p = 0$. On $(0, b]$,
$$ \begin{aligned} D''(a) &= \frac{(1 - p)^2}{m} - \frac{1 - p}{a} = \frac{(1 - p)((1 - p) a - m)}{m a} \\ &= -\frac{p (1 - p) b}{m a} \le 0 . \end{aligned} $$
The function $D$ is continuous on $[0, b]$ and concave, and it is $0$ at both ends. So $D \ge 0$ on $[0, b]$. If $b = 0$, then $a = 0$ and $D(0) = 0$.
4. For $\lvert S \rvert = k$, $\mu = p^k$ and $\mathbf{I}^{(p)} = k p^{k - 1}$. Both sides are $k p^k$.
:::

::: solution exr:shth-compare
Let $\psi(p) = \ln \mu_p/\ln p$, which is defined since $1 \in A$ gives $\mu_p > 0$. Then
$$ \psi'(p) = \frac{p \, \mu' \ln p - \mu \ln \mu}{p \, \mu \, (\ln p)^2} \le 0 , $$
since $p \mu' \ge \mu \ln \mu/\ln p$ and $\ln p < 0$. So $\psi(p) \ge \psi(q)$, that is, $\ln \mu_p \le (\ln p/\ln q) \ln \mu_q$, which is the claim.

For $p = q^2$ the exponent is $2$, so $\mu_{q^2}(A) \le \mu_q(A)^2$. For $A = \{ x : x_i = 1 \text{ for } i \in S \}$ both sides are $q^{2 \lvert S \rvert}$. Since $\psi$ does not increase, equality holds exactly when $\psi$ is constant on $[p, q]$, that is, when $\mu_t = t^c$ for a constant $c$ and all $t$ there. A polynomial can do this only if $c = k$ is an integer $\ge 0$, and then $\mu_t = t^k$ for all $t$. As $t \to 0$, the lowest power shows that $A$ has exactly one point of weight $k$ and none of smaller weight. Let $S$ be the set of ones of this point. Then $A$ contains the up-set $\{ x : x_i = 1 \text{ for } i \in S \}$, which already has measure $t^k$, so the two are equal. So these sets are the only cases of equality.
:::

::: solution exr:shth-lean
The function is affine in $p$. Rewrite it, then use the derivative of the identity.

```lean
theorem russo_two_bits (a b c d q p : ℝ) :
    HasDerivAt (fun p => mu2 a b c d p q) ((1 - q) * (b - a) + q * (d - c)) p := by
  have h : (fun p => mu2 a b c d p q) =
      fun p => ((1 - q) * (b - a) + q * (d - c)) * p + ((1 - q) * a + q * c) := by
    funext p
    unfold mu2
    ring
  rw [h]
  simpa using
    ((hasDerivAt_id p).const_mul ((1 - q) * (b - a) + q * (d - c))).add_const
      ((1 - q) * a + q * c)
```

The derivative is $(1 - q)(b - a) + q(d - c)$. This is $\Pr[x^{1 \to 1} \in A] - \Pr[x^{1 \to 0} \in A]$ of @thm:shth-margulis-russo, for the function with these four values.
:::
