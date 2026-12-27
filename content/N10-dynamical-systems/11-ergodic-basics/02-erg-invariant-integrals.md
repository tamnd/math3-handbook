---
title: Invariant integrals
---

In @fig:erg-two-integrals the orbit of $0.45$ gives $A_n \varphi(0.45) \to \varphi(0)$ for every $\varphi$, and the orbit of $0.55$ gives $\varphi(1)$. Each limit is a rule that turns a function into a number. It is linear, it is $\ge 0$ on functions $\ge 0$, it gives $1$ at the constant $1$, and by @eq:erg-shift it does not change when $\varphi$ is replaced by $\varphi \circ f$. These four properties are the ones that matter.

::: definition def:erg-invariant-integral (Invariant integral)
An **invariant integral** of $f$ is a linear map $J \colon C(X) \to \mathbb{R}$ such that

1. $J(\varphi) \ge 0$ whenever $\varphi \ge 0$, and $J(1) = 1$;
2. $J(\varphi \circ f) = J(\varphi)$ for every $\varphi \in C(X)$.
:::

Since $\|\varphi\| \pm \varphi \ge 0$, the first condition gives $|J(\varphi)| \le \|\varphi\|$, so $J$ is continuous. The Riemann integral is the model: on the circle, $J(\varphi) = \int_0^1 \varphi(x) \, dx$ is invariant under every rotation, since a shift of a periodic function does not change its integral. The Link section explains the name. Here we stay with functionals on $C(X)$.

::: proposition prop:erg-periodic-integral (The integral of a periodic orbit)
Let $x$ be a periodic point of period $p$. Then
$$ J_x(\varphi) = \frac1p \sum_{k=0}^{p-1} \varphi\bigl(f^k(x)\bigr) $$
is an invariant integral of $f$, and $A_n \varphi(x) \to J_x(\varphi)$ for every $\varphi \in C(X)$. Every convex combination $\sum_j t_j J_j$ of invariant integrals, with $t_j \ge 0$ and $\sum_j t_j = 1$, is again one.
:::

::: proof
$J_x$ is linear, positive and $J_x(1) = 1$. Replacing $\varphi$ by $\varphi \circ f$ moves each point of the cycle to the next one, and $f^p(x) = x$, so the sum is the same. For $n = qp + r$ with $0 \le r < p$, the sum $n A_n \varphi(x)$ is $q p J_x(\varphi)$ plus $r$ terms, each at most $\|\varphi\|$. So $|A_n \varphi(x) - J_x(\varphi)| \le 2p \|\varphi\| / n$. The last claim holds since each condition of @def:erg-invariant-integral survives convex combinations.
:::

So the map $S$ of @fig:erg-two-integrals has the invariant integrals $(1 - t) \varphi(0) + t \varphi(1)$ for $t \in [0, 1]$, and $\varphi(\frac12)$ besides. The doubling map has one for each cycle, and also the integral $\int_0^1 \varphi \, dx$. On each half of $[0, 1]$ the substitution $u = 2x$ or $u = 2x - 1$ gives
$$ \int_0^1 \varphi(D x) \, dx = \frac12 \int_0^1 \varphi(u) \, du + \frac12 \int_0^1 \varphi(u) \, du = \int_0^1 \varphi(u) \, du . $$
The same split works for the tent map $T(y) = 1 - |2y - 1|$, whose two branches have slopes $\pm 2$.

The histogram of @fig:erg-histogram suggests one more.

::: proposition prop:erg-logistic-density (The invariant density of the logistic map)
The improper integral
$$ J(\varphi) = \int_0^1 \frac{\varphi(x)}{\pi \sqrt{x(1 - x)}} \, dx $$
is an invariant integral of $L(x) = 4x(1 - x)$. It gives $J(x) = \frac12$ and $J(\cos 2\pi x) = -J_0(\pi) = 0.30424$.
:::

::: proof
Let $h(y) = \sin^2(\pi y/2)$, an increasing bijection of $[0, 1]$, with $L \circ h = h \circ T$ by @prop:orb-tent-logistic. For $x = h(y)$ we have $dx = \pi \sin(\pi y/2) \cos(\pi y/2) \, dy = \pi \sqrt{x(1 - x)} \, dy$. So for every $\psi \in C[0, 1]$
$$ \int_0^1 \frac{\psi(x)}{\pi \sqrt{x(1 - x)}} \, dx = \int_0^1 \psi\bigl(h(y)\bigr) \, dy , $$ {#eq:erg-change}
and the improper integral converges. With $\psi = 1$ we get $J(1) = 1$, and $J$ is linear and positive. With $\psi = \varphi \circ L$ we get $J(\varphi \circ L) = \int_0^1 \varphi(h(T y)) \, dy$. This is $\int_0^1 \varphi(h(y)) \, dy = J(\varphi)$, by the invariance of $\int_0^1 dy$ under $T$. The value $J(x) = \frac12$ follows from the symmetry $x \mapsto 1 - x$ of $\rho$. For the cosine, $2 h(y) = 1 - \cos \pi y$, so @eq:erg-change gives $\int_0^1 \cos(\pi - \pi \cos \pi y) \, dy = -\frac1\pi \int_0^\pi \cos(\pi \cos t) \, dt = -J_0(\pi)$.
:::

Every map in this section has an invariant integral. Krylov and Bogolyubov proved that every map does, by taking limits of averages.

::: theorem thm:erg-krylov-bogolyubov (Krylov and Bogolyubov)
Let $x_1, x_2, \ldots$ be points of $X$, and let $n_i \to \infty$. Some subsequence $i_1 < i_2 < \cdots$ has the property that $J(\varphi) = \lim_{j \to \infty} A_{n_{i_j}} \varphi(x_{i_j})$ exists for every $\varphi \in C(X)$. Every such limit is an invariant integral of $f$. In particular, every continuous map of a compact metric space has an invariant integral.
:::

::: proof
By @cor:sw-separable the space $C(X)$ has a dense sequence $\varphi_1, \varphi_2, \ldots$. The numbers $A_{n_i} \varphi_1(x_i)$ lie in $[-\|\varphi_1\|, \|\varphi_1\|]$, so some subsequence of them converges. From it pick a further subsequence on which the averages of $\varphi_2$ converge, and so on. The diagonal sequence, the $j$-th term of the $j$-th subsequence, is eventually a subsequence of each of them. Along it the averages of every $\varphi_m$ converge.

Write $a_j(\varphi)$ for the averages along the diagonal sequence. Let $\varphi \in C(X)$ and $\varepsilon > 0$, and choose $m$ with $\|\varphi - \varphi_m\| < \varepsilon$. Then $|a_j(\varphi) - a_j(\varphi_m)| < \varepsilon$ for all $j$, and $a_j(\varphi_m)$ converges. So the upper and lower limits of $a_j(\varphi)$ differ by at most $2\varepsilon$, for every $\varepsilon$, and $J(\varphi) = \lim a_j(\varphi)$ exists.

Each $a_j$ is linear and positive, and $a_j(1) = 1$, so $J$ has these properties. By @eq:erg-shift, $|a_j(\varphi \circ f) - a_j(\varphi)| \le 2\|\varphi\|/n_{i_j}$, which tends to $0$. So $J(\varphi \circ f) = J(\varphi)$. For the last claim take any $x$ and $x_i = x$, $n_i = i$.
:::

The proof gives no way to compute $J$, and different starts may give different limits, as for $S$. It also shows that a time average, where it exists for every $\varphi$, is an invariant integral. The next section asks when there is only one.

::: check chk:erg-invariant-integrals
1. Find all invariant integrals of the map $x \mapsto x^2$ of $[0, 1]$.
2. Why does the proof of @thm:erg-krylov-bogolyubov need a countable dense set rather than all of $C(X)$ at once?
3. Is $\varphi \mapsto \varphi(\frac12)$ an invariant integral of the tent map? Of $L$?
:::
