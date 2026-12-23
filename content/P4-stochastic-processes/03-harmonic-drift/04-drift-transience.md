---
title: Transience by test functions
---

To prove transience with @thm:drift-recurrence-superharmonic we need a function that is superharmonic at every state. It is easier to check an inequality far out and to ignore a finite set of states near the origin. This section shows that a finite set does no harm.

::: proposition prop:drift-transience-criterion (Transience by a test function) {lean="none: the proof rests on superharmonic functions along a path, which is not in Lean yet"}
Let $P$ be irreducible. It is transient if and only if there are a finite nonempty set $F \subseteq S$ and a bounded function $f : S \to \mathbb{R}$ that is superharmonic on $S \setminus F$, with $f(x_0) < \min_F f$ for some $x_0 \notin F$.
:::

::: proof
Let $F$, $f$ and $x_0$ be given, and suppose that $P$ is recurrent. Let $|f| \le M$ and $V = f + M \ge 0$. By recurrence $\tau_F < \infty$ almost surely under $\mathbb{P}_{x_0}$. So @eq:drift-stopped gives
$$ \min_F V \le \mathbb{E}_{x_0}\big[V(X_{\tau_F})\big] \le V(x_0) < \min_F V , $$
a contradiction.

Conversely, let $P$ be transient. Fix a state $a$, and let $F = \{a\}$ and $f(x) = \mathbb{P}_x(\tau_a < \infty)$. This $f$ is bounded and harmonic off $a$, with $f(a) = 1$. If $f = 1$, then $\mathbb{P}_a(\tau_a^+ < \infty) = Pf(a) = 1$, and $a$ is recurrent. So $f(x_0) < 1$ for some $x_0 \ne a$.
:::

For $f \ge 0$ the inequality @eq:drift-stopped gives more, a bound for the probability to come to $F$ from any state:
$$ \mathbb{P}_x(\tau_F < \infty) \le \frac{f(x)}{\min_F f} . $$ {#eq:drift-escape}

## The random walk in space

P1 proved that the simple random walk on $\mathbb{Z}^3$ is transient, with bounds for the number of paths of each length (@thm:polya-recurrence). In @fig:drift-zd the fraction of simulated walks that are back at $0$ levels off for $d = 3$. A test function proves this without counting, and in every dimension $d \ge 3$ at once.

::: figure fig:drift-zd {fig=p4-drift-zd width=1.0}
The fraction of $20\,000$ simple random walks on $\mathbb{Z}^d$ from $0$ that are back at $0$ by the time $n$, for $d = 1$, $2$ and $3$, from numpy seed $11$. At $n = 10^4$ the fractions are $0.99$, $0.74$ and $0.34$. The dashed line is the return probability $0.3405$ in space (P1, Section 12.5).
:::

Where does the function come from? For the walk on $\mathbb{Z}^d$,
$$ Pf(x) - f(x) = \frac{1}{2d} \sum_{i=1}^{d} \big( f(x + e_i) + f(x - e_i) - 2 f(x) \big) , $$ {#eq:drift-discrete-laplacian}
where $e_1, \ldots, e_d$ are the unit vectors. Each term is a second difference, close to $\partial_i^2 f(x)$ when $f$ changes slowly. So $Pf - f$ is close to $\frac{1}{2d}$ times the Laplacian of $f$. For $g(z) = |z|^{-\alpha}$ on $\mathbb{R}^d \setminus \{0\}$ we have
$$ \partial_i^2 g(z) = -\alpha |z|^{-\alpha - 2} + \alpha (\alpha + 2) z_i^2 |z|^{-\alpha - 4} , \qquad \sum_{i=1}^{d} \partial_i^2 g(z) = \alpha (\alpha + 2 - d) |z|^{-\alpha - 2} . $$ {#eq:drift-power-laplacian}
For $0 < \alpha < d - 2$ the sum is negative, and there is room for the error of the approximation.

::: proposition prop:drift-zd (The simple random walk on the lattice) {lean="none: the proof needs a Taylor estimate of a power of the norm along the simple walk on the lattice, a long estimate that is not in Lean yet"}
Let $d \ge 3$ and $0 < \alpha < d - 2$, for example $\alpha = (d - 2)/2$. Let $f(x) = |x|^{-\alpha}$ for $x \in \mathbb{Z}^d$ with $x \ne 0$, and $f(0) = 1$. There is a number $R$ such that $f$ is superharmonic on $\{x : |x| \ge R\}$ for the simple random walk. In particular, the walk is transient.
:::

::: proof
Let $|x| \ge 2$ and fix $i$. The points $x + te_i$ with $|t| \le 1$ satisfy $|x + te_i| \ge |x| - 1 \ge |x|/2$. Let $\phi(t) = g(x + te_i) + g(x - te_i)$. Then $\phi'(0) = 0$, so Taylor's formula gives a $\theta \in (0, 1)$ with
$$ f(x + e_i) + f(x - e_i) - 2 f(x) = \phi(1) - \phi(0) = \tfrac12 \phi''(\theta) = \tfrac12 \big( \partial_i^2 g(x + \theta e_i) + \partial_i^2 g(x - \theta e_i) \big) . $$
The third derivatives of $g$ are continuous off $0$ and homogeneous of degree $-\alpha - 3$. So they are at most $C |z|^{-\alpha - 3}$ in absolute value, where $C$ is their largest absolute value on the unit sphere. By the mean value theorem the right side differs from $\partial_i^2 g(x)$ by at most $C (|x|/2)^{-\alpha - 3}$. We sum over $i$ and use @eq:drift-power-laplacian:
$$ Pf(x) - f(x) = \frac{1}{2d} \Big( \alpha (\alpha + 2 - d) |x|^{-\alpha - 2} + \varepsilon(x) \Big) , \qquad |\varepsilon(x)| \le d \, C \, 2^{\alpha + 3} |x|^{-\alpha - 3} . $$
The first term is negative, and the ratio $|\varepsilon(x)| / |x|^{-\alpha - 2}$ tends to $0$ as $|x| \to \infty$. So $Pf(x) < f(x)$ when $|x| \ge R$ for a large $R \ge 2$.

Let $F = \{x \in \mathbb{Z}^d : |x| < R\}$. This set is finite and holds $0$. We have $0 < f \le 1$, and $\min_F f \ge R^{-\alpha} > 0$. Since $f(x) \to 0$ as $|x| \to \infty$, some $x_0 \notin F$ has $f(x_0) < \min_F f$. By @prop:drift-transience-criterion the walk is transient.
:::

The value $f(0) = 1$ is a choice. It changes the drift only at $0$ and at its $2d$ neighbours, and these points lie in $F$. For $d = 3$ and $\alpha = \frac12$ the Go function `Drift` of Section 3.5 finds $Pf < f$ at each point with $|x_i| \le 40$, except at $0$ and at the six points $\pm 2 e_i$. At $0$ we have $Pf = f$, and at $\pm 2 e_i$ the difference $Pf - f$ is about $0.0016$ (@fig:drift-test-function).

::: figure fig:drift-test-function {fig=p4-drift-test-function width=1.0 panels=2}
Test functions for the walk on $\mathbb{Z}^3$. (a) The function $|x|^{-1/2}$ with $f(0) = 1$, over the points $(x_1, x_2, 0)$. It is superharmonic except at the points $\pm 2 e_i$, and the dots mark $0$ and three of them. (b) For $|x|^{-1}$ the sign of $Pf - f$ changes from region to region: a filled dot where it is positive, a ring where it is negative, and a ring at the centre, where it is $0$.
:::

::: pitfall pit:drift-critical-power (The harmonic power)
The function $|z|^{2 - d}$ is harmonic on $\mathbb{R}^d \setminus \{0\}$, and it looks like the natural choice. But for $\alpha = d - 2$ the main term in the proof is $0$, and the sign of $Pf - f$ is the sign of the error. For $d = 3$ this difference is about $0.00058$ at $(4, 0, 0)$ and $-0.00074$ at $(2, 2, 2)$. On the axis it is positive at every $n \ge 2$, since
$$ \frac{1}{n + 1} + \frac{1}{n - 1} + \frac{4}{\sqrt{n^2 + 1}} \ge \frac2n \Big( 1 + \frac{1}{n^2} + \frac{1}{n^4} \Big) + \frac4n \Big( 1 - \frac{1}{2 n^2} \Big) > \frac6n . $$
So $|x|^{-1}$ is not superharmonic off any finite set (@fig:drift-test-function (b)), and the proof needs $\alpha < d - 2$.
:::

::: check chk:drift-transience
1. The walk on $\mathbb{N}$ with $p = 0.6$ is transient. Give a set $F$ and a function $f$ for @prop:drift-transience-criterion.
2. Where does the proof of @prop:drift-zd fail for $d = 2$?
3. Why must the condition $f(x_0) < \min_F f$ be in @prop:drift-transience-criterion?
:::
