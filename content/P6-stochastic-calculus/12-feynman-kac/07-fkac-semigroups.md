---
title: "Feller semigroups and the forward equation"
---

A good space for the operators $P_t$ is $C_0 = C_0(\mathbb{R}^d)$, the continuous functions that tend to $0$ at infinity, with the norm $\lVert f \rVert = \sup \lvert f \rvert$. It is a Banach space of uniformly continuous functions.

::: definition def:fkac-feller-semigroup (Feller semigroup)
A **Feller semigroup** is a family $(P_t)_{t \ge 0}$ of linear operators from $C_0$ to $C_0$ such that:

1. $P_0 f = f$ and $P_{t + s} f = P_t P_s f$ for all $s, t \ge 0$;
2. if $0 \le f \le 1$, then $0 \le P_t f \le 1$;
3. $\lVert P_t f - f \rVert \to 0$ as $t \downarrow 0$, for each $f \in C_0$.

Its generator is $A f = \lim_{t \downarrow 0} (P_t f - f)/t$, a limit in $C_0$, on the domain $D(A)$ of the $f$ for which the limit exists.
:::

Part 2, applied to the positive and negative parts of $f$, gives $\lVert P_t f \rVert \le \lVert f \rVert$.

::: proposition prop:fkac-feller (Diffusions give Feller semigroups)
Let $X$ be an Itô diffusion. Then $P_t f(x) = \mathbb{E}_x f(X_t)$ is a Feller semigroup.
:::

::: proof
*Step 1: the bound.* By @prop:ssde-feller, $P_t f$ is bounded and continuous for $f \in C_0$, and part 2 of @def:fkac-feller-semigroup is clear. Let $K$ be the constant of @eq:ssde-lipschitz and $g(y) = (1 + \lvert y \rvert^2)^{-1}$. Then $\nabla g = -2 g^2 y$ and $\partial_{ij} g = -2 g^2 \delta_{ij} + 8 g^3 y_i y_j$, so
$$ \mathcal{L} g = -2 g^2 \, b \cdot y - g^2 \operatorname{tr} a + 4 g^3 \, y^T a y . $$
As $\lvert b(y) \rvert \lvert y \rvert \le 2K (1 + \lvert y \rvert^2)$, $\operatorname{tr} a = \lvert \sigma \rvert^2 \le 2K^2 (1 + \lvert y \rvert^2)$ and $y^T a y \le \lvert \sigma \rvert^2 \lvert y \rvert^2$, we get $\lvert \mathcal{L} g \rvert \le C g$ with $C = 4K + 10K^2$, and $\lvert \sigma^T \nabla g \rvert \le 4K$. By Itô's formula (@thm:itof-ito), $g(X_t) - g(x) - \int_0^t \mathcal{L} g(X_s) \, ds$ is the integral of a bounded process against $B$, a martingale with mean $0$ (@thm:itoi-integral). So $\phi(t) = \mathbb{E}_x g(X_t)$ has $\phi(t) \le g(x) + C \int_0^t \phi(s) \, ds$, and Grönwall's lemma (@lem:ssde-gronwall) gives $\phi(t) \le e^{Ct} g(x)$. As $\lvert X_t \rvert < R$ means $g(X_t) > (1 + R^2)^{-1}$, Markov's inequality gives
$$ \mathbb{P}_x(\lvert X_t \rvert < R) \le \frac{(1 + R^2) e^{Ct}}{1 + \lvert x \rvert^2} . $$ {#eq:fkac-tail}

*Step 2: $P_t$ maps $C_0$ to $C_0$.* Let $f \in C_0$, $\varepsilon > 0$, and $\lvert f \rvert \le \varepsilon$ outside the ball of radius $R$. Then $\lvert P_t f(x) \rvert \le \varepsilon + \lVert f \rVert \, \mathbb{P}_x(\lvert X_t \rvert < R)$, which is at most $2 \varepsilon$ for large $\lvert x \rvert$ by @eq:fkac-tail.

*Step 3: the semigroup law.* $P_0 f = f$, and $P_{t + s} = P_t P_s$ follows from @thm:ssde-markov, as Section 5.5 shows.

*Step 4: strong continuity.* Let $f$, $\varepsilon$ and $R$ be as in Step 2, and $t \le 1$. By @eq:fkac-tail there is an $R' \ge R$ with $\mathbb{P}_x(\lvert X_t \rvert < R) \le \varepsilon$ for $\lvert x \rvert \ge R'$, and for these $x$, $\lvert P_t f(x) - f(x) \rvert \le (2 + \lVert f \rVert) \varepsilon$. Let $\lvert f(y) - f(z) \rvert \le \varepsilon$ when $\lvert y - z \rvert < \delta$. For $\lvert x \rvert < R'$, part 3 of @prop:ssde-moments with $p = 2$ gives $\mathbb{E}_x \lvert X_t - x \rvert^2 \le C' (1 + R'^2) \, t$, and Chebyshev's inequality gives
$$ \begin{aligned} &\lvert P_t f(x) - f(x) \rvert \\ &\quad \le \varepsilon + 2 \lVert f \rVert \mathbb{P}_x(\lvert X_t - x \rvert \ge \delta) \\ &\quad \le \varepsilon + 2 \lVert f \rVert \, C' (1 + R'^2) \, t / \delta^2 , \end{aligned} $$
with the constant $C'$ of that proposition for $T = 1$. So $\limsup_{t \downarrow 0} \lVert P_t f - f \rVert \le (2 + \lVert f \rVert) \varepsilon$.
:::

::: proposition prop:fkac-generator-agrees (The generator on smooth functions)
Let $A$ be the generator of the semigroup of an Itô diffusion. Every $f \in C^2_c(\mathbb{R}^d)$ is in $D(A)$, and $A f = \mathcal{L} f$.
:::

::: proof
Here $\mathcal{L} f$ is continuous with compact support, so it is in $C_0$. By @eq:fkac-backward-derivative,
$$ \begin{aligned} &\frac{P_t f(x) - f(x)}{t} - \mathcal{L} f(x) \\ &\qquad = \frac1t \int_0^t \big( P_s \mathcal{L} f(x) - \mathcal{L} f(x) \big) \, ds . \end{aligned} $$
The absolute value is at most $\sup_{s \le t} \lVert P_s \mathcal{L} f - \mathcal{L} f \rVert$, which tends to $0$ by part 3 of @def:fkac-feller-semigroup.
:::

A generator $A$ of a Feller semigroup satisfies the positive maximum principle: if $f \in D(A)$ has its largest value $f(x) \ge 0$ at $x$, then $P_t f(x) \le \lVert f^+ \rVert = f(x)$, so $A f(x) \le 0$.

Which operators are generators? We state the theorem of Hille and Yosida without proof [@ethierkurtz1986, Chapter 1]. A linear operator $A$ on a Banach space $E$ generates a strongly continuous semigroup of operators of norm at most $1$ exactly when:

1. $D(A)$ is dense in $E$;
2. $A$ is closed;
3. for every $\lambda > 0$, $\lambda - A$ maps $D(A)$ one to one onto $E$, and $\lVert (\lambda - A)^{-1} g \rVert \le \lVert g \rVert / \lambda$ for all $g \in E$.

The semigroup is then determined by $A$. On $C_0$, the positive maximum principle can replace the norm bound in condition 3, and the semigroup is then positive [@ethierkurtz1986, Chapter 4]. This theory belongs to the planned volume N22 Evolution Equations. The martingale problem of Sections 6.4 and 6.7 asks for the same generator on the same functions $C^2_c$.

The semigroup moves functions. Its dual moves laws.

::: definition def:fkac-transition-density (Transition density)
An Itô diffusion has a **transition density** $p$ if $p : (0, \infty) \times \mathbb{R}^d \times \mathbb{R}^d \to [0, \infty)$ is Borel and $\mathbb{P}_x(X_t \in E) = \int_E p(t, x, y) \, dy$ for all $t > 0$, all $x$ and all Borel sets $E$.
:::

The adjoint of $\mathcal{L}$ is the operator
$$ \begin{aligned} \mathcal{L}^* q &= -\sum_i \partial_i (b_i q) \\ &\quad + \frac12 \sum_{i, j} \partial_{ij} (a_{ij} q) . \end{aligned} $$ {#eq:fkac-adjoint}
If $b \in C^1$, $a \in C^2$, $q \in C^2$ and $f \in C^2_c$, integration by parts gives $\int \mathcal{L} f \, q \, dy = \int f \, \mathcal{L}^* q \, dy$, with no boundary terms.

::: theorem thm:fkac-forward (The forward equation of Fokker and Planck)
Let $X$ be an Itô diffusion with $b \in C^1$ and $a \in C^2$, and with a transition density $p$. Fix $x$, and assume that $(t, y) \mapsto p(t, x, y)$ is in $C^{1,2}((0, \infty) \times \mathbb{R}^d)$. Then
$$ \partial_t p(t, x, y) = \mathcal{L}^*_y \, p(t, x, y) , \qquad t > 0 , $$ {#eq:fkac-forward}
where $\mathcal{L}^*_y$ acts on the variable $y$.
:::

::: proof
Write $p(t, y)$ for $p(t, x, y)$, and let $f \in C^\infty_c$. For $0 < s < t$, @eq:fkac-backward-derivative and the definition of $p$ give
$$ \begin{aligned} &\int f(y) \big( p(t, y) - p(s, y) \big) \, dy \\ &\qquad = \int_s^t \int \mathcal{L} f(y) \, p(r, y) \, dy \, dr \\ &\qquad = \int_s^t \int f(y) \, \mathcal{L}^* p(r, y) \, dy \, dr , \end{aligned} $$
by the integration by parts. As $\partial_t p$ and $\mathcal{L}^* p$ are bounded on $[s/2, 2t] \times \operatorname{supp} f$, differentiation under the integral (@thm:mct-parameter-derivative) gives $\int f \, h(t, \cdot) \, dy = 0$ with $h = \partial_t p - \mathcal{L}^* p$. If $h(t, y_0) \ne 0$, a bump $f \ge 0$ near $y_0$ with $f(y_0) > 0$ makes this integral nonzero, since $h(t, \cdot)$ is continuous. So $h = 0$.
:::

In P4 Chapter 6 the transition probabilities of a chain with the rates $q$ solve $\frac{d}{dt} u_t(x, y) = \sum_z u_t(x, z) \, q(z, y)$ (@eq:ctq-forward, @prop:ctq-forward). The sum acts on the end point $y$, as $\mathcal{L}^*_y$ does here.

::: example ex:fkac-ou-density (The Ornstein-Uhlenbeck density)
Let $dX = -X \, dt + dB$ with $X_0 = 1$. By @prop:ssde-ou, $X_t$ is normal with the mean $e^{-t}$ and the variance $(1 - e^{-2t})/2$, which are $0.3679$ and $0.4323$ at $t = 1$. Here $\mathcal{L}^* q = (y q)' + \frac12 q''$, and @exr:fkac-ou-fokker-planck checks @eq:fkac-forward. As $t \to \infty$ the density tends to that of $N(0, \frac12)$, a multiple of $e^{-y^2}$, which solves $\mathcal{L}^* q = 0$. With the seed $124$, $10000$ Euler paths with $1000$ steps give the mean $0.3778$, with the standard error $0.0066$, and the variance $0.4308$ (@fig:fkac-forward).
:::

::: figure fig:fkac-forward {fig=p6-fkac-forward width=0.75}
The density of the Ornstein-Uhlenbeck process $dX = -X \, dt + dB$ from $1$ at $t = 0.1$, $0.5$, $1$ and $3$. The peak moves from near $1$ toward $0$ and widens toward the density of $N(0, \frac12)$. The gray histogram shows the $10000$ simulated values of @ex:fkac-ou-density at $t = 1$.
:::

::: check chk:fkac-semigroups
1. Let $X = x + B$ in dimension one and $f(y) = \cos(y^2)$, a bounded continuous function that is not in $C_0$. Show that $\lVert P_t f - f \rVert$ does not tend to $0$ as $t \downarrow 0$.
2. Find $\mathcal{L}^*$ for geometric Brownian motion $dX = \mu X \, dt + \sigma X \, dB$.
:::
