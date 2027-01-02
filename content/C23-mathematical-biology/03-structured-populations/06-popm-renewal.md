---
title: Continuous ages and the renewal equation
---

A Leslie matrix counts the animals in classes of one year. Many species have births at all times of the year, and classes of one year hide how these births spread out. Sharpe and Lotka in 1911, and McKendrick in 1926, took the age as a continuous variable [@bacaer2008, Chapters 18 and 24]. Then the births satisfy one integral equation. Do they grow at an exponential rate, and does the age structure settle down?

## The model

::: definition def:popm-maternity (Survival, fertility and maternity) {lean="none: a model of the handbook, with no counterpart in Mathlib"}
Let $\ell : [0, \infty) \to [0, 1]$ be nonincreasing with $\ell(0) = 1$, and let $f : [0, \infty) \to [0, \infty)$ be measurable. The number $\ell(a)$ is the chance that a newborn female lives to the age $a$, and $f(a)$ is the rate of daughters of a female of age $a$. The product
$$ k(a) = \ell(a) f(a) $$ {#eq:popm-maternity}
is the **maternity function**. Let $n_0 \ge 0$ be measurable on $[0, \infty)$, with $n_0(b) = 0$ where $\ell(b) = 0$. For a measurable function $B \ge 0$ on $[0, \infty)$, the age density at the time $t \ge 0$ is
$$ n(t, a) = \begin{cases} B(t - a) \, \ell(a) , & 0 \le a < t , \\ n_0(a - t) \, \ell(a) / \ell(a - t) , & a \ge t , \end{cases} $$ {#eq:popm-age-density}
where the second line is $0$ if $\ell(a - t) = 0$. The function $B$ is the birth rate of the model if $B(t) = \int_0^\infty f(a) \, n(t, a) \, da$ for all $t \ge 0$.
:::

The number $k(a) \, da$ is the mean number of daughters that a newborn female has between the ages $a$ and $a + da$. So $R_0 = \int_0^\infty k(a) \, da$ is the mean number of daughters in a whole life, as in @eq:popm-r0-leslie. The first line of @eq:popm-age-density counts the females born at the time $t - a$ that are still alive. The second line counts the females of age $b = a - t$ at the time $0$: each lives on to the age $a$ with the chance $\ell(a) / \ell(b)$. For $\ell(a) = \exp(-\int_0^a \mu)$ with a continuous death rate $\mu$, every $C^1$ solution of McKendrick's equation @eq:pfo-age has this form, by part 1 of @prop:pfo-population. We take @eq:popm-age-density as the model, so $\ell$ needs no derivative.

Put @eq:popm-age-density into the birth rate. For $a < t$ the integrand is $k(a) B(t - a)$. For $a \ge t$ put $b = a - t$, and use $f(a) \ell(a) = k(a)$. Then
$$ B(t) = G(t) + \int_0^t k(a) \, B(t - a) \, da , \qquad G(t) = \int_0^\infty n_0(b) \, \frac{k(b + t)}{\ell(b)} \, db , $$ {#eq:popm-lotka-renewal}
with the integrand $0$ where $\ell(b) = 0$. The function $G(t)$ is the birth rate at the time $t$ from the females that were alive at the time $0$. This is the renewal equation of Lotka. If the integral runs over all $a \ge 0$ and $G$ is absent, then $B(t) = e^{rt}$ solves $B(t) = \int_0^\infty k(a) B(t - a) \, da$ if and only if
$$ \psi(r) = \int_0^\infty e^{-ra} \, k(a) \, da = 1 . $$ {#eq:popm-lotka}
This is the Euler-Lotka equation in continuous time. Replace $k$ by point masses $\ell_i f_i$ at the ages $i = 1, \ldots, m$, and put $\lambda = e^r$. Then @eq:popm-lotka becomes @eq:popm-euler-lotka. For a root $r$, let
$$ \kappa = \int_0^\infty a \, e^{-ra} \, k(a) \, da . $$ {#eq:popm-kappa}
This is the mean age of the mothers at the births in a population that grows at the rate $r$, the continuous form of $\bar T$ in @eq:popm-leslie-vectors.

## When the rate exists

Let $I = \{ s \in \mathbb{R} : \psi(s) < \infty \}$. For a Leslie matrix, @eq:popm-euler-lotka has a positive root by @prop:popm-euler-lotka. In continuous time the equation can fail to have a root.

::: lemma lem:popm-lotka-root (The root of the Euler-Lotka equation) {lean="none: Mathlib has the integrals, but this statement on the Laplace transform of a maternity function is not in it"}
Let $k \ge 0$ be measurable, not $0$ almost everywhere, and let $I$ be nonempty.

1. The set $I$ is an interval that is unbounded to the right. On $I$ the function $\psi$ is continuous and strictly decreasing, and $\psi(s) \to 0$ as $s \to \infty$.
2. The equation @eq:popm-lotka has at most one root. It has a root if and only if $\psi(s) \ge 1$ for some $s \in I$. If $r$ is the root and $I$ has a point $s < r$, then $\kappa < \infty$.
3. If $r$ is a root, then $r > 0$ if and only if $R_0 > 1$, $r = 0$ if and only if $R_0 = 1$, and $r < 0$ if and only if $R_0 < 1$.
4. If $R_0 < \infty$ and $k = 0$ almost everywhere outside an interval $[0, A]$, then $I = \mathbb{R}$, the root $r$ exists, and $\kappa < \infty$.
:::

::: proof
*Part 1.* Let $s \in I$ and $s' > s$. For $a \ge 0$ we have $e^{-s'a} k(a) \le e^{-sa} k(a)$, so $s' \in I$. For $s < s'$ in $I$, the function $(e^{-sa} - e^{-s'a}) k(a)$ is $\ge 0$, and it is $> 0$ on the set $\{ a > 0 : k(a) > 0 \}$. This set has positive measure, so $\psi(s) > \psi(s')$.

Let $s_n \to s$ with $s_n, s \in I$. If $I$ has a point $s_1 < s$, then $s_n > s_1$ for large $n$. If not, $s$ is the least point of $I$, so $s_n \ge s$ and we put $s_1 = s$. In both cases $e^{-s_n a} k(a) \le e^{-s_1 a} k(a)$ for large $n$, and the bound is integrable. By dominated convergence, $\psi(s_n) \to \psi(s)$. For $s \to \infty$ the integrand tends to $0$ at each $a > 0$, with the same bound, so $\psi(s) \to 0$.

*Part 2.* A strictly decreasing function takes the value $1$ at most once. If $\psi(s) \ge 1$ for an $s \in I$, then $\psi$ is continuous on $[s, \infty)$ and tends to $0$, so it takes the value $1$ by the intermediate value theorem. The converse is clear. Let $s < r$ with $s \in I$. Since $x e^{-x} \le 1/e$ for $x \ge 0$,
$$ a \, e^{-ra} = a \, e^{-(r - s) a} \, e^{-sa} \le \frac{e^{-sa}}{e \, (r - s)} , $$
so $\kappa \le \psi(s) / (e (r - s)) < \infty$.

*Part 3.* Note that $\psi(0) = R_0$, possibly $\infty$. If $r > 0$, then either $0 \notin I$ and $R_0 = \infty$, or $0 \in I$ and $R_0 = \psi(0) > \psi(r) = 1$. If $r = 0$, then $R_0 = 1$. If $r < 0$, then $0 \in I$ by part 1, and $R_0 < \psi(r) = 1$. The three cases for $r$ exclude each other and cover all cases, and so do the three cases for $R_0$. So the three implications are equivalences.

*Part 4.* For $s \in \mathbb{R}$ and $0 \le a \le A$ we have $e^{-sa} \le e^{\lvert s \rvert A}$, so $\psi(s) \le e^{\lvert s \rvert A} R_0 < \infty$ and $I = \mathbb{R}$. As $\varepsilon \downarrow 0$, $\int_\varepsilon^A k \to R_0 > 0$, so $c = \int_\varepsilon^A k > 0$ for some $\varepsilon > 0$. For $s < 0$, $\psi(s) \ge e^{-s \varepsilon} c$, which tends to $\infty$ as $s \to -\infty$. So part 2 gives the root, and $r - 1 \in I$ gives $\kappa < \infty$.
:::

::: example ex:popm-no-root (No rate)
Let $k(a) = c \, e^{-a} / (1 + a^2)$ with $c > 0$. Then $I = [-1, \infty)$, and $\psi$ is largest at $-1$, with $\psi(-1) = c \int_0^\infty (1 + a^2)^{-1} \, da = c \pi / 2$. For $c < 2/\pi$ the equation @eq:popm-lotka has no root. For $c = 2 / \pi$ the root is $r = -1$, the end of $I$, and $\kappa = c \int_0^\infty a / (1 + a^2) \, da = \infty$. So part 2 needs a point of $I$ below $r$.
:::

## Births grow at the rate $r$

Plan of the proof. Multiply @eq:popm-lotka-renewal by $e^{-rt}$. The new kernel $e^{-ra} k(a)$ is a probability density with the mean $\kappa$. So the new equation is a renewal equation of P4 for a gap with this density. P4 gives one locally bounded solution and, by the key renewal theorem, its limit. A density has no atoms, so the gap law is non-arithmetic.

::: theorem thm:popm-renewal (Births grow at the rate $r$) {lean="none: the proof uses the key renewal theorem of P4, which has no Lean proof in this handbook"}
Let $k \ge 0$ be measurable, let $r$ be a real root of @eq:popm-lotka, and let $\kappa < \infty$. Let $G : [0, \infty) \to \mathbb{R}$ be measurable and locally bounded, and let $z(t) = e^{-rt} G(t)$ be directly Riemann integrable (@def:renw-dri). Then:

1. The equation $B(t) = G(t) + \int_0^t k(a) B(t - a) \, da$ for $t \ge 0$ has exactly one measurable, locally bounded solution $B$.
2. As $t \to \infty$,
$$ e^{-rt} B(t) \to c^* = \frac{1}{\kappa} \int_0^\infty e^{-rt} G(t) \, dt . $$ {#eq:popm-renewal-limit}
:::

::: proof
Let $\tilde k(a) = e^{-ra} k(a)$. Then $\tilde k \ge 0$, $\int_0^\infty \tilde k = \psi(r) = 1$ and $\int_0^\infty a \tilde k(a) \, da = \kappa$. Let $X$ have the density $\tilde k$. A single point has measure $0$, so $\mathbb{P}(X > 0) = 1$, and $\mathbb{E} X = \kappa \in (0, \infty)$. The i.i.d. gaps $X_1, X_2, \ldots$ with the law of $X$ form a renewal process (@def:renw-process).

For a measurable, locally bounded $B$, put $Z(t) = e^{-rt} B(t)$. Since $e^{-rt} = e^{-ra} e^{-r(t - a)}$, we have $e^{-rt} k(a) B(t - a) = \tilde k(a) Z(t - a)$. So $B$ solves the equation of part 1 if and only if
$$ Z(t) = z(t) + \int_0^t \tilde k(a) \, Z(t - a) \, da = z(t) + \mathbb{E}\big[ Z(t - X) \, \mathbf{1}_{\{X \le t\}} \big] , $$
which is @eq:renw-equation. The functions $e^{rt}$ and $e^{-rt}$ are bounded on each $[0, T]$, so $B \mapsto Z$ is a bijection of the measurable, locally bounded functions. Since $G$ is measurable and locally bounded, so is $z(t) = e^{-rt} G(t)$. By @prop:renw-equation there is exactly one measurable, locally bounded $Z$, and this proves part 1.

For part 2, let $d > 0$. The set $\{d, 2d, \ldots\}$ is countable, so it has probability $0$ under a density, and the law of $X$ is not arithmetic (@def:renw-arithmetic). Part 1 of @thm:renw-key gives $Z(t) \to \frac{1}{\kappa} \int_0^\infty z$.
:::

The proof uses $k$ only through the density $\tilde k$: it needs $k$ measurable, $\psi(r) = 1$ and $\kappa < \infty$. It needs no continuity of $k$, not even almost everywhere, and no bound on $f$. The condition of regularity falls on $G$, through direct Riemann integrability. For a continuous death rate and a bounded, piecewise continuous $f$ that is $0$ above some age, @prop:pfo-population of N9 finds the exponential solutions and the sign of the rate. The theorem adds the limit for every start.

To check direct Riemann integrability we use a bound of the kind of @lem:renw-dri-monotone.

::: lemma lem:popm-dri-bound (A bound for direct Riemann integrability) {lean="none: direct Riemann integrability is not in Mathlib"}
Let $z : [0, \infty) \to \mathbb{R}$ be continuous, and let $\lvert z \rvert \le M$, where $M : [0, \infty) \to [0, \infty)$ is nonincreasing with $\int_0^\infty M < \infty$. Then $z$ is directly Riemann integrable.
:::

::: proof
Let $\delta > 0$, and let $\overline z_k$ and $\underline z_k$ be the supremum and the infimum of $z$ on $[k\delta, (k+1)\delta)$. Since $M$ is nonincreasing, $\sup \lvert z \rvert \le M(k\delta)$ there, and $\delta M(k \delta) \le \int_{(k-1)\delta}^{k\delta} M$ for $k \ge 1$. So
$$ \delta \sum_{k \ge 0} M(k\delta) \le \delta M(0) + \int_0^\infty M < \infty . $$
Let $\varepsilon > 0$, and choose $T$ with $\int_T^\infty M < \varepsilon$. Let $\delta \le 1$. For $k \delta \ge T + 1$ we have $\overline z_k - \underline z_k \le 2 M(k\delta)$ and $(k - 1)\delta \ge T$, so these $k$ give at most $2 \int_T^\infty M < 2 \varepsilon$ in $\delta \sum_k (\overline z_k - \underline z_k)$. The function $z$ is uniformly continuous on $[0, T + 2]$. So there is $\eta \in (0, 1]$ with $\lvert z(s) - z(u) \rvert < \varepsilon / (T + 2)$ for $s, u \in [0, T + 2]$ with $\lvert s - u \rvert \le \eta$. Let $\delta \le \eta$. For $k \delta < T + 1$ the interval $[k\delta, (k+1)\delta)$ lies in $[0, T + 2]$, so $\overline z_k - \underline z_k \le \varepsilon / (T + 2)$. There are at most $(T + 1)/\delta + 1$ such $k$, so they give at most $(T + 1 + \delta) \, \varepsilon / (T + 2) \le \varepsilon$. Hence $\delta \sum_k (\overline z_k - \underline z_k) < 3 \varepsilon$ for all $\delta \le \eta$, and @eq:renw-dri holds.
:::

## The stable age distribution

The theorem speaks of births. The age density follows from @eq:popm-age-density. Let $\tilde\ell(a) = e^{-ra} \ell(a)$ and $W = \int_0^\infty \tilde\ell$. A start of the form $n_0 = h \, \tilde\ell$, with $h$ bounded, is at most a multiple of the stable shape.

::: corollary cor:popm-stable-age (The ages settle down) {lean="none: the proof uses the key renewal theorem of P4, which has no Lean proof in this handbook"}
Let $\ell$, $f$ and $k$ be as in @def:popm-maternity. Let $r$ be a real root of @eq:popm-lotka with $\kappa < \infty$, and let $W < \infty$. Let $n_0(b) = h(b) \, e^{-rb} \ell(b)$, where $h$ is measurable with $0 \le h \le C$. Let $\tilde k(a) = e^{-ra} k(a)$ and $\tilde K(b) = \int_b^\infty \tilde k$.

1. The equation @eq:popm-lotka-renewal has exactly one measurable, locally bounded solution $B$. It is $\ge 0$, and $e^{-rt} B(t) \to c^*$ with
$$ c^* = \frac{1}{\kappa} \int_0^\infty h(b) \, \tilde K(b) \, db \in [0, C] . $$ {#eq:popm-stable-constant}
2. With $n$ from @eq:popm-age-density, $\int_0^\infty \lvert e^{-rt} n(t, a) - c^* e^{-ra} \ell(a) \rvert \, da \to 0$ as $t \to \infty$.
3. Let $N(t) = \int_0^\infty n(t, a) \, da$. If $c^* > 0$, then $N(t) > 0$ for large $t$, and $n(t, \cdot) / N(t)$ tends in $L^1$ to the stable age distribution $e^{-ra} \ell(a) / W$.
:::

::: proof
*The function $z$.* Where $\ell(b) > 0$, the integrand of $G$ is $h(b) e^{-rb} k(b + t)$. Where $\ell(b) = 0$, also $\ell(b + t) = 0$, so $k(b + t) = 0$ and $n_0(b) = 0$. Hence
$$ z(t) = e^{-rt} G(t) = \int_0^\infty h(b) \, \tilde k(b + t) \, db , \qquad 0 \le z(t) \le C \int_t^\infty \tilde k = C \, \tilde K(t) . $$
The function $\tilde K$ is nonincreasing with $\tilde K(0) = 1$, and by Tonelli's theorem $\int_0^\infty \tilde K(t) \, dt = \int_0^\infty \tilde k(a) \int_0^a dt \, da = \kappa$.

*Continuity.* Extend $\tilde k$ by $0$ to $\mathbb{R}$, so that $\tilde k \in L^1(\mathbb{R})$. For $t, t' \ge 0$, with $x = b + t'$,
$$ \lvert z(t) - z(t') \rvert \le C \int_0^\infty \lvert \tilde k(b + t) - \tilde k(b + t') \rvert \, db \le C \int_{\mathbb{R}} \lvert \tilde k(x + t - t') - \tilde k(x) \rvert \, dx . $$
By @prop:lsp-translation with $p = 1$, the right side tends to $0$ as $t - t' \to 0$. So $z$ is continuous.

*The births.* By @lem:popm-dri-bound with $M = C \tilde K$, the function $z$ is directly Riemann integrable. The function $G = e^{rt} z$ is continuous, so it is measurable and locally bounded. @thm:popm-renewal gives $B$ and the limit, and by Tonelli's theorem $\int_0^\infty z = \int_0^\infty h(b) \tilde K(b) \, db$. Since $\int \tilde K = \kappa$, we get $c^* \le C$. The solution is @eq:renw-solution for $Z = e^{-rt} B$, a mean of sums of values of $z \ge 0$, so $B \ge 0$.

*The ages.* Let $Z(t) = e^{-rt} B(t)$ and $\tilde\ell(a) = e^{-ra} \ell(a)$. For $a < t$, @eq:popm-age-density gives $e^{-rt} n(t, a) = Z(t - a) \, \tilde\ell(a)$. For $a \ge t$ with $\ell(a - t) > 0$, it gives $e^{-rt} h(a - t) e^{-r(a - t)} \ell(a) = h(a - t) \, \tilde\ell(a)$. If $\ell(a - t) = 0$, then $\ell(a) = 0$, and both sides are $0$. So the integral of part 2 is
$$ \int_0^t \lvert Z(t - a) - c^* \rvert \, \tilde\ell(a) \, da + \int_t^\infty \lvert h(a - t) - c^* \rvert \, \tilde\ell(a) \, da . $$
For $a > t$: both $h$ and $c^*$ lie in $[0, C]$, so the second integral is at most $C \int_t^\infty \tilde\ell$, which tends to $0$ since $W < \infty$. For $a < t$: $Z$ is locally bounded and has a limit, so $\lvert Z \rvert \le M_Z$ for a number $M_Z$. Let $t_n \to \infty$. The functions $g_n(a) = \mathbf{1}_{\{a < t_n\}} \lvert Z(t_n - a) - c^* \rvert \, \tilde\ell(a)$ tend to $0$ at each $a$, and $g_n \le (M_Z + C) \, \tilde\ell$. By dominated convergence $\int g_n \to 0$. This proves part 2.

*The shares.* Let $u = e^{-rt} n(t, \cdot) \ge 0$ and $v = c^* \tilde\ell$, with the $L^1$ norms $\lVert u \rVert = e^{-rt} N(t)$ and $\lVert v \rVert = c^* W > 0$. By part 2, $\lVert u - v \rVert \to 0$, so $\lVert u \rVert \to \lVert v \rVert$ and $N(t) > 0$ for large $t$. Then
$$ \Big\lVert \frac{u}{\lVert u \rVert} - \frac{v}{\lVert v \rVert} \Big\rVert \le \frac{\lVert u - v \rVert}{\lVert v \rVert} + \lVert u \rVert \, \Big\lvert \frac{1}{\lVert u \rVert} - \frac{1}{\lVert v \rVert} \Big\rvert \le \frac{2 \lVert u - v \rVert}{\lVert v \rVert} \to 0 . $$
:::

The corollary needs no bound on $f$ and no continuity of $k$. The survival $\ell$ may reach $0$ at a greatest age. The condition $W < \infty$ holds if $r > 0$, since then $W \le 1/r$. It also holds if $r = 0$ and $\int_0^\infty \ell < \infty$, or if $\ell = 0$ above some age. By @eq:popm-stable-constant, $c^* > 0$ if and only if the ages $b$ with $h(b) > 0$ and $\tilde K(b) > 0$ have positive measure: some females of the start can still have daughters.

::: example ex:popm-gamma-births (A maternity function of gamma form)
Let $\ell(a) = (1 + a) e^{-a}$ and $f(a) = c a / (1 + a)$ with $c > 0$. Then $\ell$ is nonincreasing, since $\ell'(a) = -a e^{-a}$, and $k(a) = c \, a e^{-a}$. For $s > -1$, $\psi(s) = c / (1 + s)^2$, and $I = (-1, \infty)$. So $R_0 = c$, $r = \sqrt c - 1$, and $\kappa = 2 c / (1 + r)^3 = 2 / \sqrt c$. The equation $c / (1 + s)^2 = 1$ has the second root $s = -1 - \sqrt c$, but it is not in $I$.

Take $c = 2.25$ and $\beta = \sqrt c = 1.5$. Then $r = 0.5$, $\kappa = 4/3$, $W = 1/\beta + 1/\beta^2 = 10/9$, and the stable age density is $0.9 \, (1 + a) e^{-1.5 a}$. Here $\tilde k(a) = \beta^2 a e^{-\beta a}$ and $\tilde K(t) = (1 + \beta t) e^{-\beta t}$. Start with the stable shape on the ages below $1$: $h = \mathbf{1}_{[0, 1)}$ and $C = 1$. Then $z(t) = \tilde K(t) - \tilde K(t + 1)$, and @eq:popm-stable-constant gives
$$ c^* = \frac{1}{\kappa} \int_0^1 \tilde K = 1 - e^{-\beta} \big( 1 + \tfrac{\beta}{2} \big) = 0.60952 . $$
The program below solves @eq:popm-lotka-renewal by the trapezoid rule with the step $0.002$:

| $t$ | $e^{-rt} B(t)$ | $e^{-rt} G(t)$ |
| --- | --- | --- |
| 0 | 0.4422 | 0.4422 |
| 0.5 | 0.5722 | 0.4841 |
| 1 | 0.6012 | 0.3587 |
| 2 | 0.6091 | 0.1381 |
| 3 | 0.6095 | 0.0438 |
| 4 | 0.6095 | 0.0127 |

The error $c^* - e^{-rt} B(t)$ is $0.0083$ at $t = 1$ and $0.0004$ at $t = 2$, a factor of about $20$. Here the exact solution is known,
$$ e^{-rt} B(t) = c^* - \tfrac{\beta}{2} e^{-\beta} e^{-2 \beta t} = 0.60952 - 0.16735 \, e^{-3t} , $$
as one checks by putting it into the equation, and $e^3 \approx 20.1$. The rate $2\beta$ comes from the second root: the formula $\beta^2 / (\beta + p)^2$ for the Laplace transform of $\tilde k$ is $1$ at $p = 0$ and, continued to $p < -\beta$, again at $p = -2\beta$. The total size satisfies $e^{-rt} N(t) \to c^* W = 0.6772$. @fig:popm-births shows both columns of the table as curves.
:::

```go file=examples/C23/structured/renewal.go region=renewal
// Renewal solves Z(t) = z(t) + int_0^t k(a) Z(t - a) da on the grid t = 0, h, ..., n h by
// the trapezoid rule. The kernel k must have k(0) h / 2 < 1.
func Renewal(z, k func(float64) float64, h float64, n int) []float64 {
    zs := make([]float64, n+1)
    ks := make([]float64, n+1)
    for i := range n + 1 {
        ks[i] = k(float64(i) * h)
    }
    for i := range n + 1 {
        s := z(float64(i) * h)
        for j := 1; j < i; j++ {
            s += h * ks[j] * zs[i-j]
        }
        if i > 0 {
            s += h / 2 * ks[i] * zs[0]
        }
        zs[i] = s / (1 - h/2*ks[0])
    }
    return zs
}
```

The program needs $k(0) h / 2 < 1$, since it solves for the new value at each step. The test `TestRenewal` compares its last value with $c^*$.

::: figure fig:popm-births {fig=c23-popm-births width=0.7}
The births of @ex:popm-gamma-births with $k(a) = 2.25 \, a e^{-a}$, both divided by $e^{rt}$ with $r = 0.5$. The births of the model, $e^{-rt} B(t)$, rise to the limit $c^* = 0.6095$, the dashed line. The births to the females of the start, $e^{-rt} G(t)$, fall to $0$.
:::

::: pitfall pit:popm-immortal (Females that never die)
Let $\ell \equiv 1$ and $f = 0.5$ on $[0, 1]$, with $f = 0$ elsewhere. Then $R_0 = 0.5$, and $\psi(r) = (1 - e^{-r}) / (2r)$ for $r \ne 0$. The root is $r = -1.2564$, since $x = 1.2564$ solves $e^x = 1 + 2x$. Part 4 of @lem:popm-lotka-root gives $\kappa < \infty$, and @thm:popm-renewal gives $e^{-rt} B(t) \to c^*$: the births fall like $e^{-1.2564 \, t}$. But the population does not. The females never die, so $N(t) \ge N(0)$ for all $t$. For each age $A$ and $t > A$, the number of females younger than $A$ is $\int_{t - A}^t B$, which tends to $0$. So all the mass moves to old ages, and there is no stable age distribution. @cor:popm-stable-age does not apply, since $W = \int_0^\infty e^{1.2564 \, a} \, da = \infty$. The rate of the births is the rate of the population only when $W < \infty$.
:::

::: check chk:popm-renewal
1. For $k(a) = c \, a e^{-a}$, why is $s = -1 - \sqrt c$ not a rate of the population?
2. Let $\ell(a) = e^{-a}$, and let $f = 3$ on $[1, 2]$ and $0$ elsewhere. Is $r > 0$?
3. Where does the proof of @cor:popm-stable-age use $h \le C$, and where does it use $W < \infty$?
4. Where does the proof of @thm:popm-renewal use that the law of $X$ has a density?
:::
