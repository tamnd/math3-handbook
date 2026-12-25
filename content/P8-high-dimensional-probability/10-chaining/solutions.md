---
title: Solutions
---

## Check yourself

::: answer chk:chn-opening
1. $\frac58 = 5 \cdot 2^{-3}$ has an odd numerator, so $t_2 = \frac48 = \frac12$. This point is in $D_1$, so $t_1 = \frac12$. Its parent is $t_0 = 0$.
2. We need $2 m \log 2 > 4.90^2$, that is, $m \ge 18$. The grid $D_{18}$ has $262{,}145$ points.
3. No. The bound for step $k$ becomes $\frac1k \sqrt{2 \log(2^{k-1} + 1)}$, which has the order $1/\sqrt k$. The sum over $k$ is infinite.
:::

::: answer chk:chn-increments
1. $X_s - X_t = (s - t) g$ has the variance $(s - t)^2$. So the distance is $\lvert s - t \rvert$.
2. $X_{f+1} - X_f = 0$, because $P_N$ and $P$ agree on constants. The distance $\lVert f - h \rVert_\infty$ gives a correct bound, but it can be much larger than needed. The number $\inf_c \lVert f - h - c \rVert_\infty$ also works.
3. $\sup_{t \in D} Y_t$ is $1$ if $U \in D$ and $0$ otherwise. As $D$ is countable, $\mathbb{P}(U \in D) = 0$ and the mean is $0$.
:::

::: answer chk:chn-dudley
1. For $\varepsilon \le 1$ an open ball of radius $\varepsilon$ holds only its centre, so $N = M$. For $\varepsilon > 1$ one ball is enough. The integral is $\sqrt{\log M}$.
2. The step from $X_t - X_{t_0}$ to $X_t$ uses $\mathbb{E} X_{t_0} = 0$. Also @eq:chn-links needs increments with the mean $0$.
3. All distances between different points are $1$. So $N(\varepsilon) = \infty$ for $\varepsilon \le 1$, and the integral is $\infty$. The supremum is also $\infty$ almost surely, since the $g_t$ are independent and not bounded.
:::

::: answer chk:chn-tails
1. $2 e^{-u^2} \le 0.001$ for $u \ge \sqrt{\log 2000} = 2.757$.
2. Each level then has an exception of probability $2 e^{-u^2}$, and the sum over all levels is infinite.
3. Here $I = \Delta \sqrt{\log 2}$, so the bound is $19 K \Delta ( u + 0.833 )$. Statement (1) with $t = K \Delta u$ gives $K \Delta u$ for the same exception. The theorem loses a constant factor and a constant term.
:::

::: answer chk:chn-continuity
1. A continuous version agrees with $Y$ at all rational points almost surely, and there $Y_t = 0$ almost surely. So it is the process $X_t = 0$, up to an event of probability $0$.
2. Yes. A ball of radius $\varepsilon$ is an interval of length $2 \varepsilon^{10}$. So $\log N$ has the order $10 \log(1/\varepsilon)$, and its root has a finite integral. A path that is continuous for $d$ is continuous for $\lvert s - t \rvert$.
3. The number $\omega(\delta)$ does not increase when $\delta$ falls. So for each path the limit exists and is at most $\omega(\delta)$ for every $\delta$. Its mean is at most $\mathbb{E} \omega(\delta) \to 0$, and a variable that is at least $0$ with the mean $0$ is $0$ almost surely.
:::

::: answer chk:chn-smooth
1. For $0 \le t < 1$ we have $F(t) = \frac12$ and $F_N(t) = N_0/N$ with the number $N_0$ of points at $0$. So the value is $\lvert \frac{N_0}{N} - \frac12 \rvert$.
2. For $a < 2$, since then the integral of $\varepsilon^{-a/2}$ at $0$ is finite.
3. $N^{-1/10} = 0.1$ needs $N = 10^{10}$ points.
:::

::: answer chk:chn-vc
1. By the factor $4$.
2. In the sup norm two different sets have the distance $1$. So for $\varepsilon \le 1$ the covering number is the number of all sets in $\mathcal{A}$, which can be infinite.
3. It is enough that the mean is at most $\frac\eta2$ and that $e^{-N(\eta/2)^2/2} \le \rho$. This holds for $N \ge 9216 \, d/\eta^2$ and $N \ge 8 \log(1/\rho)/\eta^2$.
:::

::: answer chk:chn-gap
1. The distance is $\sqrt{1 + 1/(1 + \log 2)} = 1.261$. By the first answer for @sec:chn-dudley the integral is $1.261 \sqrt{\log 2} = 1.050$.
2. No. For $x_k = \sqrt{2 \log k}$ the sum of $\mathbb{P}(\lvert g_k \rvert \ge x_k)$ has terms of the order $1/(k \sqrt{\log k})$ and is infinite. The variables are independent, so $\lvert g_k \rvert \ge x_k$ for infinitely many $k$. For these $k$ the number $\lvert X_k \rvert$ is near $\sqrt2$ or larger.
3. For the sets in parts 1 to 4. For the ball and the cube a radius of a small constant times $\Delta(T)$ gives $\log N \ge cn$, by volume. The vertices of the $\ell^1$ ball have distances of at least $\sqrt2$, so an open ball of radius $\frac{1}{\sqrt2}$ holds at most one of them, and $S \ge \sqrt{\frac12 \log(2n)}$. In part 4 there are many sets of $s$ coordinates with few common members, and they give the right order. We do not prove this. Part 5 has only an upper bound.
:::

::: answer chk:chn-computing
1. The centres are $0$, $3$ and $1$ with $\rho_1 = 3$, $\rho_2 = 1$ and $\rho_3 = 0$. So $Q = 2 \sqrt{\log 2} + \sqrt{\log 3} = 2.713$.
2. All $\rho_j$ are doubled, so $Q$ is doubled. The width is doubled as well.
:::

## Exercises

::: solution exr:chn-two-points
$X_s - X_t \sim N(0, a^2)$, so $\mathbb{E} \max(X_s, X_t) = \frac12 \mathbb{E} \lvert X_s - X_t \rvert = a/\sqrt{2 \pi} = 0.399 a$. We have $N(\varepsilon) = 2$ for $\varepsilon \le a$ and $N(\varepsilon) = 1$ for $\varepsilon > a$. The bound with the integral to $\Delta/2$ is $4 \sqrt2 \cdot \frac a2 \sqrt{\log 2} = 2.355 a$, and the other bound is $4.71 a$. The first one is $5.9$ times too large.
:::

::: solution exr:chn-line
1. $N = \lfloor 2 \rfloor + 1 = 3$. A ball of radius $\frac12$ is an open interval of length $\frac12$, and two of them miss a point. The centres $\frac16, \frac12, \frac56$ work, because each point has a distance of at most $\frac16 < \frac14$ from one of them.
2. A ball of radius $\varepsilon$ is an open interval of length $2r$ with $r = \varepsilon^{1/b}$. As before, $N$ balls are enough if and only if $2 N r > A$. So $N([0, A], d, \varepsilon) = \lfloor \frac{A}{2 \varepsilon^{1/b}} \rfloor + 1$. For $\varepsilon \le 1$ this is at most $(1 + \frac A2) \varepsilon^{-1/b}$, and
$$ \sqrt{\log N} \le \sqrt{\log(1 + \tfrac A2)} + \sqrt{\tfrac1b \log \tfrac1\varepsilon} . $$
The right side has a finite integral over $(0, 1)$. For $\varepsilon \ge 1$ the integrand is bounded, and it is $0$ for $\varepsilon > A^b$.
:::

::: solution exr:chn-zero
1. $\lVert X_s - X_t \rVert_{\psi_2} \le K \cdot 0 = 0$, so $\mathbb{P}(\lvert X_s - X_t \rvert \ge u) \le 2 e^{-u^2/\kappa^2}$ for all $\kappa > 0$ and $u > 0$. Let $\kappa \to 0$. Then $X_s = X_t$ almost surely.
2. Only for countable $T$ in general. In @ex:chn-bad-version the process $(Y_t)$ has sub-Gaussian increments for $d = 0$. But for each outcome $Y_U = 1$, and $Y_t = 0$ for all other $t$.
:::

::: solution exr:chn-diameter
Put $\Delta = \Delta(T)$. For $\varepsilon > \Delta$ one ball is enough, so the integrand is $0$. The function $N(T, d, \varepsilon)$ does not increase in $\varepsilon$, so the integral over $(\Delta/2, \Delta)$ is at most the integral over $(0, \Delta/2)$. For two points with the distance $\Delta$ the integrand is $\sqrt{\log 2}$ on all of $(0, \Delta]$, and the two integrals are equal.
:::

::: solution exr:chn-sum-integral
Let $N_k = N(T, d, \varepsilon_k)$.

1. The bound $S \le 2J$ is in the proof of @thm:chn-dudley. For $\varepsilon > \varepsilon_{k+1}$ we have $N(T, d, \varepsilon) \le N_{k+1}$. So
$$ J \le \sum_{k=1}^\infty ( \varepsilon_k - \varepsilon_{k+1} ) \sqrt{\log N_{k+1}} = \sum_{k=1}^\infty \varepsilon_{k+1} \sqrt{\log N_{k+1}} \le S . $$
2. Now $\varepsilon_{k-1} = \varepsilon_k/q$ and $\varepsilon_k = (\varepsilon_k - \varepsilon_{k+1})/(1 - q)$. The two steps of the proof give the factor $\frac{\sqrt2}{q (1 - q)}$ in front of the integral over $(0, q \Delta)$. The product $q(1 - q)$ is largest at $q = \frac12$, and the factor is then $4 \sqrt2$.
:::

::: solution exr:chn-separable
1. Let $V_m$ be the closure in $[-\infty, \infty]$ of the values $X_s(\omega)$ with $s \in D$ and $d(s, t) < \frac1m$. This set is not empty, because $D$ is dense, and it is compact. The sets $V_m$ decrease, and $C_t(\omega) = \bigcap_m V_m$: from a point of the intersection we get a sequence with one $s_m$ for each $m$. So $C_t(\omega)$ is closed and not empty. Let $s_k \in D$ with $s_k \to t$. Then $X_{s_k} \to X_t$ in probability, and a subsequence converges almost surely (@prop:lsp-riesz-subsequence). So $X_t \in C_t$ almost surely.
2. The event $X_t \in C_t$ means that for all $m$ and $j$ there is an $s \in D$ with $d(s, t) < \frac1m$ and $\lvert X_s - X_t \rvert < \frac1j$. It is built from countably many events. The largest element of $C_t$ is $\inf_m \sup \{ X_s : s \in D, \, d(s, t) < \frac1m \}$. So $\tilde X_t$ is a random variable, and $\tilde X_t = X_t$ almost surely by part 1. For $t \in D$ the constant sequence shows $X_t \in C_t$, so $\tilde X_t = X_t$ for every outcome. Hence $\tilde X_t \in C_t(\omega)$ is always a limit of values $\tilde X_{s_k}(\omega)$ with $s_k \in D$ and $s_k \to t$.
3. Let $F_1 \subseteq F_2 \subseteq \cdots$ be finite and nonempty with the union $D$. The maxima over $F_n$ increase to $\sup_D X_t = \sup_T \tilde X_t$, and they are at least the integrable $\max_{F_1} X_t$. By monotone convergence $\mathbb{E} \sup_T \tilde X_t = \lim_n \mathbb{E} \max_{F_n} X_t$, which is at most the number in @eq:chn-sup-finite. Conversely, for a finite $F \subseteq T$ we have $\mathbb{E} \max_F X_t = \mathbb{E} \max_F \tilde X_t \le \mathbb{E} \sup_T \tilde X_t$.
:::

::: solution exr:chn-lipschitz-lower
The height is $\frac{1}{2m} \le \frac12$ and the slopes are $\pm 1$. So each of the $2^m$ sums of tents belongs to $\mathcal{F}$. Two different ones differ at the top of some tent by $\frac{1}{2m} \ge 2 \varepsilon$. An open ball of radius $\varepsilon$ holds at most one of them, so $N(\mathcal{F}, \lVert \cdot \rVert_\infty, \varepsilon) \ge 2^m$. For $x \ge 1$ we have $\lfloor x \rfloor \ge x/2$, and therefore $m \ge \frac{1}{8 \varepsilon}$.
:::

::: solution exr:chn-cross
The set $K$ is the convex hull of the $2n$ points $\pm e_i$ and has the diameter $2$. We apply @lem:gcp-maurey to $\frac12 K$ with the radius $\frac\varepsilon2$. For $\varepsilon \le 1$
$$ \log N(K, \varepsilon) \le \Big\lceil \frac{4}{\varepsilon^2} \Big\rceil \log(2n) \le \frac{5 \log(2n)}{\varepsilon^2} . $$
For $\varepsilon > 1$ one ball is enough. So the integral over $\varepsilon \ge \frac1n$ is at most $\sqrt{5 \log(2n)} \int_{1/n}^1 \frac{d\varepsilon}{\varepsilon} = \sqrt{5 \log(2n)} \, \log n$. For $\varepsilon \le \frac1n$ we use $N(K, \varepsilon) \le (1 + \frac2\varepsilon)^n \le (\frac3\varepsilon)^n$ and put $\varepsilon = \frac vn$. The root is concave and $\int_0^1 \log \frac1v \, dv = 1$, so
$$ \int_0^{1/n} \sqrt{n \log(3/\varepsilon)} \, d\varepsilon = \frac{1}{\sqrt n} \int_0^1 \sqrt{\log(3n) + \log(1/v)} \, dv \le \sqrt{\frac{\log(3n) + 1}{n}} \le 1.2 . $$
Since $\log(2n) \le 2 \log n$, the sum is at most $C (\log n)^{3/2}$. The width is at most $\sqrt{2 \log(2n)}$ (@prop:gcp-width-table). So this bound is larger by a factor of the order $\log n$.
:::

::: solution exr:chn-monotone
1. For $a \in (0, 1]$ the function $\mathbf{1}\{x \ge a\}$ is in $\mathcal{M}$, and two of them have the distance $1$. An open ball of radius $\varepsilon \le \frac12$ holds at most one of these infinitely many functions.
2. For fixed $u$ the set $\{ f > u \}$ is empty or it is $[c, 1]$ or $(c, 1]$ for some $c$. Let $F$ and $F_N$ be the distribution functions of $P$ and $P_N$. The errors of these sets are $F(c^-) - F_N(c^-)$ and $F(c) - F_N(c)$. So each absolute value is at most $Z = \sup_x \lvert F_N(x) - F(x) \rvert$. By the theorem of Fubini for the product of $P_N - P$ and $du$
$$ \lvert P_N f - Pf \rvert = \Big\lvert \int_0^1 ( P_N(f > u) - P(f > u) ) \, du \Big\rvert \le Z . $$
The functions $\mathbf{1}_{(c, 1]}$ are in $\mathcal{M}$, so the supremum over $\mathcal{M}$ is equal to $Z$. By @eq:vcu-dkw-mean, which rests on the inequality of Dvoretzky, Kiefer and Wolfowitz with its best constant, $\mathbb{E} Z \le \sqrt{\pi/(2N)} \le 1.26/\sqrt N$.
:::

::: solution exr:chn-two-sided
If $\Delta = 0$, both sides are $0$.

1. For $\varepsilon < \Delta/2$ the points of an open ball of radius $\varepsilon$ have distances less than $2 \varepsilon < \Delta$, so one ball is not enough. Then $S \ge \varepsilon \sqrt{\log 2}$ for all $\varepsilon < \Delta/2$.
2. $T$ lies in a closed ball of radius $\Delta$ around one of its points. By @prop:rmn-volume, after a translation and a change of the scale, $N(T, \varepsilon) \le (1 + 2\Delta/\varepsilon)^n \le (3 \Delta/\varepsilon)^n$ for $\varepsilon \le \Delta$. As in @exr:chn-cross,
$$ \int_0^{\Delta/n} \sqrt{\log N(T, \varepsilon)} \, d\varepsilon \le \Delta \sqrt{\frac{\log(3n) + 1}{n}} \le 1.2 \, \Delta \le 3 S , $$
because the root is largest for $n = 2$ and part 1 gives $\Delta \le 2.41 \, S$. For the other scales $\sqrt{\log N(T, \varepsilon)} \le S/\varepsilon$, and $\int_{\Delta/n}^{\Delta/2} \frac{d\varepsilon}{\varepsilon} = \log \frac n2 \le \log n$.

By @thm:chn-dudley $w(T) \le 4 \sqrt2 \, S (3 + \log n)$, and $3 \le 5 \log n$ for $n \ge 2$.
:::

::: solution exr:chn-cube
1. Let $m = \lceil 3/\varepsilon \rceil$ and $h = \frac1m$. The cube has $m^3$ cells with the side $h$ and the centres $x_c$. For $f \in \mathcal{F}_3$ put $v_c = h \lfloor f(x_c)/h \rfloor$. Go through all cells so that two neighbours in this order share a face. Then $f(x_c)$ changes by at most $h$ in one step, and $v_c$ changes by $-h$, $0$ or $h$. In the first cell, at the corner $0$, $\lvert f(x_c) \rvert \le \frac{\sqrt3}{2} h < h$, so $v_c$ is $-h$ or $0$. This gives at most $3^{m^3}$ families $(v_c)$. If $f$ and $\tilde f$ have the same family, then for $x$ in the cell $c$
$$ \lvert f(x) - \tilde f(x) \rvert \le 2 \cdot \tfrac{\sqrt3}{2} h + \lvert f(x_c) - \tilde f(x_c) \rvert < (\sqrt3 + 1) h < 3h \le \varepsilon . $$
One function for each family gives a net. Since $m \le (3 + \sqrt3)/\varepsilon < 5/\varepsilon$, we get $\log N \le 125 \log 3 \cdot \varepsilon^{-3}$.
2. Let $\Delta$ be the diameter of $\mathcal{F}_n$. It is at most $2 \sqrt n$, since $\lvert f(x) \rvert \le \lvert x \rvert$. Let $\varepsilon_k = 2^{-k} \Delta$, and choose $m \ge 1$ with $\varepsilon_m \le a < \varepsilon_{m-1}$. If $a \ge \Delta$, compare each $f$ with one fixed function. Otherwise the chain of $f$ ends at $f_m$ with $\lVert f - f_m \rVert_\infty < \varepsilon_m$, and the errors of $f$ and $f_m$ differ by less than $2a$. The links for $k \le m$ cost, as in the proof of @thm:chn-dudley, at most $\frac{4 \sqrt2}{\sqrt N}$ times the integral over $(\varepsilon_{m+1}, \Delta/2)$. Here $\varepsilon_{m+1} = \frac14 \varepsilon_{m-1} > \frac a4$. This is @eq:chn-truncated. For $n = 3$ the integral is at most $\sqrt C \int_{a/4}^\infty \varepsilon^{-3/2} \, d\varepsilon = 4 \sqrt{C/a}$. With $a = N^{-1/3}$ both terms have the order $N^{-1/3}$. For $E_N$ we subtract $f(0)$, and we use that $-f \in \mathcal{F}_3$ for $f \in \mathcal{F}_3$.
3. The function $f(x) = \min_i \lvert x - \xi_i \rvert$ is $1$-Lipschitz, and $P_N f = 0$. The set $\{ f < r \}$ lies in $N$ balls, so its probability is at most $\frac{4 \pi}{3} N r^3$. This is $\frac12$ for $r = ( \frac{3}{8 \pi N} )^{1/3} = 0.492 \, N^{-1/3}$. So $Pf \ge \frac r2 \ge 0.24 \, N^{-1/3}$ for every sample.
:::

::: solution exr:chn-psi1
1. The norm $\lVert \cdot \rVert_{\psi_1}$ is the Orlicz norm for $\psi(x) = e^x - 1$, with $\psi^{-1}(N) = \log(1 + N)$. So @prop:sgv-orlicz-maximum replaces @eq:chn-links by the bound $K r \log(1 + M)$. In the proof of @thm:chn-dudley the first term still tends to $0$ for $m \to \infty$. So
$$ \mathbb{E} \sup_t X_t \le \sum_{k=1}^\infty K \varepsilon_{k-1} \log(1 + N_k) = 2K \sum_{k=1}^\infty \varepsilon_k \log(1 + N_k) \le 4 K \int_0^{\Delta(T)/2} \log ( 1 + N(T, d, \varepsilon) ) \, d\varepsilon . $$
2. For $a < 1$, since the integrand has at most the order $\varepsilon^{-a}$. Dudley's integral is finite for $a < 2$. The heavier tails of the increments need a smaller set.
3. Let $\xi_1, \ldots, \xi_M$ be independent with $\mathbb{P}(\xi_i > x) = e^{-x}$, and $X_i = \xi_i - 1$. All norms $\lVert X_i - X_j \rVert_{\psi_1}$ are equal to the same number for $i \ne j$, so with $K = 1$ all distances are equal. The mean of $\max_i \xi_i$ is $1 + \frac12 + \cdots + \frac1M \ge \log M$. So the mean of the maximum grows like $\log M$, while $\sqrt{\log M}$ is of a smaller order.
:::

::: solution exr:chn-moments
1. By Jensen's inequality $( \mathbb{E} \max_i \lvert Z_i \rvert )^p \le \mathbb{E} \max_i \lvert Z_i \rvert^p \le \sum_i \mathbb{E} \lvert Z_i \rvert^p \le M r^p$.
2. Take the nets $U_k$ with the radii $r_k = 2^{-k} \delta$ and the chains from $t \in F$ to $t_0 \in U_0$ from the proof of @thm:chn-continuity. Let $R$ be the sum of the largest absolute values of the links in the steps $1, \ldots, m$ and of the last step from $t_m$ to $t$. Then $\lvert X_t - X_{t_0} \rvert \le R$ for all $t \in F$. By part 1
$$ \mathbb{E} R \le \lvert F \rvert^{1/p} r_m + \sum_{k=1}^m ( A r_k^{-a} )^{1/p} r_{k-1} , \qquad \sum_{k=1}^\infty 2 A^{1/p} r_k^{1 - a/p} = C_1 \delta^{1 - a/p} . $$
The first term tends to $0$ for $m \to \infty$. For each pair $(u, v) \in U_0^2$ of the form $(s_0, t_0)$ with $s, t \in F$ and $d(s, t) < \eta$, choose one such pair $(s^{uv}, t^{uv})$. Then $\lvert X_u - X_v \rvert \le 2R + \lvert X_{s^{uv}} - X_{t^{uv}} \rvert$. So for all $s, t \in F$ with $d(s, t) < \eta$
$$ \lvert X_s - X_t \rvert \le 4R + \max_{u, v} \lvert X_{s^{uv}} - X_{t^{uv}} \rvert . $$
There are at most $( A \delta^{-a} )^2$ pairs. By part 1 the mean of the last maximum is at most $A^{2/p} \delta^{-2a/p} \eta$.
3. The bound does not depend on $F$, so it holds for a countable dense set $D$ in place of $F$. First choose $\delta$ so that the first term is small, and then $\eta$ so that the second one is small. So $\mathbb{E} \omega(\eta) \to 0$ for $\eta \to 0$, with $\omega$ from the proof of @thm:chn-continuity. The rest of that proof uses only this and convergence in probability.
:::

::: solution exr:chn-cosines
1. If $k \ge h^{-1/2}$, then $\log(k + 1) \ge \frac12 \log(1/h)$, and the claim holds with $C_\delta = 4 \cdot 2^{1 + \delta}$. If $k < h^{-1/2}$, then $k^2 h^2 \le h$ and $\log(k + 1) \ge \log 2$. Here the claim holds because $h (\log(1/h))^{1 + \delta}$ is bounded for $0 < h \le \frac12$.
2. Since $\lvert \cos ks - \cos kt \rvert \le \min(2, k \lvert s - t \rvert)$ and $\log(k + 1) \le 2 \log k$ for $k \ge 2$, part 1 gives, with the term $k = 1$ in the constant, for $h = \lvert s - t \rvert \le \frac12$
$$ d(s, t)^2 \le \sum_{k=1}^\infty a_k^2 \min(4, k^2 h^2) \le B^2 (\log(1/h))^{-(1 + \delta)} $$
with a finite $B > 0$. So $d(s, t) < \varepsilon$ if $h \le \frac12$ and $\log(1/h) > (B/\varepsilon)^{2/(1 + \delta)}$. Intervals of this length give $\log N([0, 2\pi], d, \varepsilon) \le C + (B/\varepsilon)^{2/(1 + \delta)}$ for a constant $C$. The root is at most $\sqrt C + (B/\varepsilon)^{1/(1 + \delta)}$. Its integral at $0$ is finite, because $\frac{1}{1 + \delta} < 1$. By @thm:chn-continuity there is a version with paths that are uniformly continuous for $d$. Since $d(s, t) \to 0$ for $\lvert s - t \rvert \to 0$, they are continuous on $[0, 2\pi]$.
3. The sum of $\frac1k (\log k)^{1 + \delta - 2b}$ is finite if and only if $2b - 1 - \delta > 1$. Such a $\delta > 0$ exists if and only if $b > 1$.
:::

::: solution exr:chn-ellipsoid
1. The projection $\pi$ to the first $m$ coordinates does not increase distances. So a net of $\mathcal{E}$ gives a net of $\pi(\mathcal{E})$ with the same radius and not more points. The set $\pi(\mathcal{E})$ is the ellipsoid in $\mathbb{R}^m$ with the half-axes $1/\sqrt k$, $k \le m$. Its volume is $(m!)^{-1/2}$ times the volume of the unit ball. A ball of radius $\varepsilon$ has $\varepsilon^m$ times this volume.
2. As $m! \le m^m$, part 1 with $\varepsilon = \frac{1}{2 \sqrt m}$ gives $N \ge ( 2 \sqrt m )^m m^{-m/2} = 2^m$. For $\frac{1}{2 \sqrt n} \le \varepsilon \le \frac12$ let $m = \lfloor \frac{1}{4 \varepsilon^2} \rfloor$. Then $1 \le m \le n$, $\varepsilon \le \frac{1}{2 \sqrt m}$ and $m \ge \frac{1}{8 \varepsilon^2}$. So
$$ \int_0^\infty \sqrt{\log N(\mathcal{E}, \varepsilon)} \, d\varepsilon \ge \sqrt{\frac{\log 2}{8}} \int_{1/(2 \sqrt n)}^{1/2} \frac{d\varepsilon}{\varepsilon} = \sqrt{\frac{\log 2}{8}} \cdot \frac{\log n}{2} \ge 0.147 \log n . $$
:::

::: solution exr:chn-stationary
All sets are finite, so all numbers are finite. $F$ does not decrease, and $F \ge 0$.

1. For $M = 1$ the claim is $F(r) \ge F(\sigma a)$. Let $M \ge 2$, and let $Y_i$ be the maximum of $X_t - X_{t_i}$ over $t \in t_i + B(\sigma a)$. The processes on $t_i + B(\sigma a)$ and on $B(\sigma a)$ have the same distances. So $\mathbb{E} Y_i = F(\sigma a)$ by @thm:gcp-sudakov-fernique in both directions. As a function of a standard Gaussian vector, $Y_i$ is Lipschitz with the constant $\sigma a$. By @thm:lsi-herbst and @prop:sgv-maximum
$$ \mathbb{E} \max_i \lvert Y_i - F(\sigma a) \rvert \le \sigma a \sqrt{2 \log(2M)} \le 2 \sigma a \sqrt{\log M} . $$
All sets $t_i + B(\sigma a)$ lie in $B(r)$, since $\frac r2 + \sigma a \le r$. So $F(r)$ is at least the mean of $\max_i (X_{t_i} + Y_i) \ge \max_i X_{t_i} + F(\sigma a) - \max_i \lvert Y_i - F(\sigma a) \rvert$. By @thm:gcp-sudakov for the points $t_i$ and the radius $a$, $\mathbb{E} \max_i X_{t_i} \ge c \, a \sqrt{\log M}$.
2. Cover $T$ with $e^{L(r/2)}$ balls of radius $\frac r2$, and each of them with translates of a net of $B(r/2)$ with the radius $a$. So $e^{L(a)} \le e^{L(r/2)} N(B(r/2), d, a)$. By @prop:rmn-packing $B(r/2)$ has at least $N(B(r/2), d, a)$ points with distances of at least $a$. Take $\sigma = \min(\frac14, \frac c4)$ in part 1, so $c' = \frac c2$.
3. Put $q = \frac\sigma4$. Then $\sigma a = 4 q^2 r$. Let $r_0 > 2 \Delta(T)$ and $r_j = (4q^2)^j r_0$, and for the second run $r_j' = 2 q r_j$. Part 2 for all $j$ and $F \ge 0$ give
$$ c' q \sum_j r_j \sqrt{A_j} \le F(r_0) , \quad c' q \sum_j r_j' \sqrt{A_j'} \le F(r_0') , \quad A_j = L(q r_j) - L(\tfrac{r_j}{2}) , \; A_j' = L(q r_j') - L(\tfrac{r_j'}{2}) . $$
Now $q r_j = \frac12 r_j'$ and $q r_j' = 2 q^2 r_j = \frac12 r_{j+1}$, so there are no gaps: $L(\frac12 r_{j+1}) = \sum_{i \le j} ( A_i + A_i' )$, because $L(\frac12 r_0) = 0$. Hence
$$ \int_0^\infty \sqrt{L(\varepsilon)} \, d\varepsilon \le \sum_{j=0}^\infty \frac{r_j}{2} \sqrt{L(\tfrac12 r_{j+1})} \le \sum_{j=0}^\infty \frac{r_j}{2} \sum_{i \le j} \big( \sqrt{A_i} + \sqrt{A_i'} \big) \le \sum_{i=0}^\infty r_i \big( \sqrt{A_i} + \sqrt{A_i'} \big) , $$
since $\sum_{j \ge i} r_j \le 2 r_i$. The last sum is at most $\frac{1}{c' q} ( 1 + \frac{1}{2q} ) \, \mathbb{E} \sup_t X_t$.
4. Here $d(s, t)^2 = \sum_k 2 a_k^2 (1 - \cos k(s - t))$ depends only on $s - t$ and is continuous. Let $G_n$ be the group of the $n$ multiples of $\frac{2 \pi}{n}$ modulo $2 \pi$. For large $n$ each $t$ has a point of $G_n$ at a distance less than $\varepsilon$, and then $N(T, d, 2 \varepsilon) \le N(G_n, d, \varepsilon)$. By Fatou's lemma (@thm:mct-fatou) and part 3
$$ \frac12 \int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon = \int_0^\infty \sqrt{\log N(T, d, 2 \varepsilon)} \, d\varepsilon \le C \, \mathbb{E} \sup_{t \in T} X_t . $$
:::

::: solution exr:chn-compute
1. For $j \ne k$ we have $d(j, k)^2 = a_j^2 + a_k^2 \ge a_k^2 + a_n^2$ if $j, k < n$. So if $a_k^2 + a_n^2 \ge \varepsilon^2$, then $k$ is in no ball around another point and must be a centre. The point $n$ is in none of the balls around these centres, so one more ball is needed. The ball around $n$ also holds all other points $k < n$. With $b_k = \sqrt{a_k^2 + a_n^2}$ for $k < n$ and $b_n = 0$ the integral is $\sum_{k=1}^{n-1} ( b_k - b_{k+1} ) \sqrt{\log(k + 1)}$.
2. $\mathbb{E} \max_{k \le n} X_k = \int_0^\infty ( 1 - \prod_k \Phi(u/a_k) ) \, du - \int_0^\infty \prod_k ( 1 - \Phi(u/a_k) ) \, du$.
3. Add the logarithms of the factors, and use one value for a block of neighbours $k$, since $a_k$ changes slowly. The functions `GapMean` and `GapIntegral` in `examples/P8/chaining/` do this:

| $n$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
|---|---|---|---|---|---|---|
| Mean | $1.043$ | $1.287$ | $1.376$ | $1.419$ | $1.444$ | $1.460$ |
| Integral | $1.547$ | $1.852$ | $2.037$ | $2.169$ | $2.274$ | $2.360$ |
:::

::: solution exr:chn-lean-link
Choose for each $s \in B$ a point $p(s) \in A$ with $d(s, p(s)) < \varepsilon$. Then $x(s) = x(p(s)) + ( x(s) - x(p(s)) )$, and each term is at most its maximum.

```lean
example {α : Type*} [MetricSpace α] (x : α → ℝ) (A B : Finset α)
    (hA : A.Nonempty) (hB : B.Nonempty) (ε : ℝ)
    (h : ∀ s ∈ B, ∃ t ∈ A, dist s t < ε) :
    ∃ p : α → α, (∀ s ∈ B, p s ∈ A ∧ dist s (p s) < ε) ∧
      B.sup' hB x ≤ A.sup' hA x + B.sup' hB (fun s => x s - x (p s)) := by
  classical
  have h' : ∀ s, ∃ t, s ∈ B → t ∈ A ∧ dist s t < ε := fun s => by
    by_cases hs : s ∈ B
    · obtain ⟨t, ht⟩ := h s hs
      exact ⟨t, fun _ => ht⟩
    · exact ⟨s, fun hs' => absurd hs' hs⟩
  choose p hp using h'
  refine ⟨p, hp, Finset.sup'_le hB x fun s hs => ?_⟩
  have h1 := Finset.le_sup' x (hp s hs).1
  have h2 := Finset.le_sup' (fun s => x s - x (p s)) hs
  linarith
```
:::
