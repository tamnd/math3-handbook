---
title: Small sets, aperiodicity and the countable case
---

Harris's theorem asks for a minorization on the whole level set $\{V \le R\}$ with $R > 2K/(1 - \gamma)$. A drift toward a small set is not enough, even on two points. Hairer and Mattingly give this example [@hairermattingly2011, Remark 3.3].

## A periodic chain

Let $E = \{0, 1\}$, $P(0, 1) = P(1, 0) = 1$ and $V(x) = 1 + x$. Then $PV(0) = 2$ and $PV(1) = 1$, so @eq:drmc-drift holds with $\gamma = 1/2$ and $K = 3/2$. Also $PV \le \frac12 V + \frac32 \mathbf{1}_{\{0\}}$, a drift toward the set $\{0\}$, which is $(1, 1, \delta_1)$-small. The chain is irreducible, and its invariant law gives mass $1/2$ to each point. But $P^n(0, \cdot)$ is $\delta_0$ for even $n$ and $\delta_1$ for odd $n$, so $d_{TV}(P^n(0, \cdot), \pi) = 1/2$ for all $n$. Here $2K/(1 - \gamma) = 6$, and for $R > 6$ the level set $\{V \le R\}$ is all of $E$, which is not small (@exr:drmc-periodic). The chain is periodic, and periodicity is what a minorization of the level set excludes.

On a countable set, aperiodicity gives such a minorization, with some iterate $P^m$ in place of $P$. This proves P4's theorem on geometric drift (@prop:drift-geometric), which P4 states without proof.

## The countable theorem

In this section $S$ is countable, with all subsets measurable, and $P$ is a transition matrix on $S$. A law on $S$ is a function $\mu \ge 0$ with $\sum_y \mu(y) = 1$, and by the formula of @sec:drmc-drift for densities with respect to the counting measure,
$$ \rho_\beta(\mu_1, \mu_2) = \sum_{y \in S} (1 + \beta V(y)) \, |\mu_1(y) - \mu_2(y)| . $$ {#eq:drmc-rho-countable}

::: proposition prop:drmc-countable-geometric (Geometric drift on a countable set) {lean="none: not in Mathlib; Mathlib has no recurrence theory for chains on countable sets"}
Let $P$ be irreducible and aperiodic on $S$. Let $F \subseteq S$ be finite and nonempty, $V : S \to [1, \infty)$, $0 < \lambda < 1$ and $0 \le b < \infty$ with
$$ PV \le \lambda V + b \mathbf{1}_F \quad \text{on } S . $$
Then $b > 0$, $P$ is positive recurrent, and its stationary law $\pi$ has $\pi(V) \le b/(1 - \lambda)$. Let $R = 2b/(1 - \lambda) + 1$. There are an integer $m \ge 1$, a state $y_0$ and a number $\theta > 0$ with $P^m(x, y_0) \ge \theta/2$ for every $x$ with $V(x) \le R$. Let $\beta$ and $\bar\alpha_m$ be the constants of @cor:drmc-m-step for $\gamma = \lambda$, $K = b$, this $R$, $\varepsilon = \theta/2$ and $\nu = \delta_{y_0}$. Then for all $x \in S$ and $n \ge 0$,
$$ \sum_{y \in S} |P^n(x, y) - \pi(y)| \, V(y) \le C \, V(x) \, r^n , \qquad r = \bar\alpha_m^{1/m} , \quad C = \frac{(1 + \beta b)^{m-1}}{\beta \, \bar\alpha_m} \Bigl( 2 + \beta + \frac{\beta b}{1 - \lambda} \Bigr) . $$
:::

::: proof
*Plan.* (i) Aperiodicity and irreducibility give $N$ and $y_0$ with $P^n(z, y_0) > 0$ for all $z \in F$ and $n \ge N$. (ii) The drift off $F$ makes the hitting time $\tau_F$ small from the level set: $\mathbb{P}_x(\tau_F \ge k) \le R \lambda^k \le 1/2$. (iii) Together they give $P^{N+k}(x, y_0) \ge \theta/2$ on the level set. (iv) @cor:drmc-m-step gives the rate, and $V \ge 1$ turns the weight $1 + \beta V$ into $V$.

*The constant $b$.* If $b = 0$, then $P^n V \le \lambda^n V \to 0$, which contradicts $P^n V \ge 1$. So $b > 0$.

*Step 1.* Fix $y_0 \in S$, and let $A = \{n \ge 1 : P^n(y_0, y_0) > 0\}$. Since $P^{n + n'}(y_0, y_0) \ge P^n(y_0, y_0) P^{n'}(y_0, y_0)$, $A$ is closed under addition, and its greatest common divisor is the period of $y_0$, which is $1$. By @lem:markov-aperiodic-power there is $N_0$ with $n \in A$ for all $n \ge N_0$. By irreducibility, each $z \in F$ has a $k_z \ge 0$ with $P^{k_z}(z, y_0) > 0$. Let $N = N_0 + \max_{z \in F} k_z$, a finite number since $F$ is finite. For $z \in F$ and $n \ge N$,
$$ P^n(z, y_0) \ge P^{k_z}(z, y_0) \, P^{n - k_z}(y_0, y_0) > 0 , $$
since $n - k_z \ge N_0$.

*Step 2.* Let $\tau_F = \inf\{n \ge 0 : X_n \in F\}$. Off $F$ the drift reads $PV \le \lambda V$, so @eq:drift-exponential-moment gives $\mathbb{P}_x(\tau_F \ge k) \le V(x) \lambda^k$. Let $k$ be the least integer with $R \lambda^k \le 1/2$. For $V(x) \le R$, $\mathbb{P}_x(\tau_F \le k) \ge 1/2$.

*Step 3.* Let $m = N + k$ and $\theta = \min\{P^n(z, y_0) : z \in F, \ N \le n \le N + k\}$, a minimum of finitely many positive numbers. Let $V(x) \le R$. The events $\{\tau_F = j, X_j = z\}$ for $0 \le j \le k$ and $z \in F$ are disjoint and depend on $X_0, \ldots, X_j$ only. By the Markov property at the time $j$,
$$ P^m(x, y_0) \ge \sum_{j=0}^{k} \sum_{z \in F} \mathbb{P}_x(\tau_F = j, X_j = z) \, P^{m-j}(z, y_0) \ge \theta \, \mathbb{P}_x(\tau_F \le k) \ge \frac{\theta}{2} , $$
since $N \le m - j \le N + k$. So $\{V \le R\}$ is $(m, \theta/2, \delta_{y_0})$-small.

*Step 4.* The drift gives @eq:drmc-drift with $\gamma = \lambda$ and $K = b > 0$, and $R > 2b/(1 - \lambda)$. By @cor:drmc-m-step, $P$ has exactly one invariant probability $\pi$, with $\pi(V) \le b/(1 - \lambda)$. By @thm:cmc-positive-recurrence, $P$ is positive recurrent and $\pi$ is its stationary law. By @eq:drmc-rho-countable, $V \le (1 + \beta V)/\beta$ and @cor:drmc-m-step,
$$ \sum_y |P^n(x, y) - \pi(y)| \, V(y) \le \frac1\beta \rho_\beta(\delta_x P^n, \pi) \le \frac{(1 + \beta b)^{m-1}}{\beta} \, \bar\alpha_m^{\lfloor n/m \rfloor} \rho_\beta(\delta_x, \pi) . $$
Now $\bar\alpha_m^{\lfloor n/m \rfloor} \le \bar\alpha_m^{n/m - 1}$, and by @eq:drmc-rho-point and $V(x) \ge 1$,
$$ \rho_\beta(\delta_x, \pi) \le 2 + \beta V(x) + \frac{\beta b}{1 - \lambda} \le \Bigl( 2 + \beta + \frac{\beta b}{1 - \lambda} \Bigr) V(x) . $$
:::

@fig:drmc-countable shows Step 3 for the walk below. From a state of the level set, the path reaches $F$ by the time $k$ with the probability at least $1/2$. From $F$ it is at $y_0$ at the time $m$ with the probability at least $\theta$.

## A reflected walk

Let $S = \{0, 1, 2, \ldots\}$, $0 < p < 1/2$ and $q = 1 - p$. The walk moves from $x$ to $x + 1$ with the probability $p$, and to $\max(x - 1, 0)$ with the probability $q$. It is irreducible, and aperiodic since $P(0, 0) = q > 0$. Let $z = \sqrt{q/p} > 1$ and $V(x) = z^x$. For $x \ge 1$,
$$ PV(x) = p z^{x+1} + q z^{x-1} = (pz + q/z) \, V(x) = 2\sqrt{pq} \, V(x) , $$
and $PV(0) = q + pz$. So the drift holds with $F = \{0\}$, $\lambda = 2\sqrt{pq}$ and $b = q + pz - \lambda$. In Step 1 take $y_0 = 0$: then $P^n(0, 0) \ge q^n > 0$ for all $n \ge 0$, so $N = 0$.

For $p = 0.3$ the program gives $z = 1.5275$, $\lambda = 0.9165$, $b = 0.2417$ and $R = 6.7913$. The level set is $\{0, 1, 2, 3, 4\}$, and $k = m = 30$. The least of $P^n(0, 0)$ for $0 \le n \le 30$ is $\theta = 0.5723$, so $\varepsilon = 0.2862$. For $P^{30}$, $\gamma^{30} = 0.0731$ and $K_{30} = 2.6838$, and the best $\varepsilon_0$ gives $\bar\alpha_{30} = 0.9669$ and $r = \bar\alpha_{30}^{1/30} = 0.99888$. The exact distance from $0$, computed from the matrix powers, is $d_{TV}(P^n(0, \cdot), \pi) = 1.71 \cdot 10^{-2}$ for $n = 10$, $5.21 \cdot 10^{-7}$ for $n = 100$ and $3.29 \cdot 10^{-11}$ for $n = 200$. So it decays at about the rate $(d_{200}/d_{100})^{1/100} = 0.908$ per step. The proof gives a geometric rate, but a poor one, since the minorization of $P^{30}$ by one point is weak.

::: figure fig:drmc-countable {fig=c13-drmc-countable width=0.85}
Step 3 of the proof for the reflected walk with $p = 0.3$. A path starts in the level set $\{V \le R\} = \{0, \ldots, 4\}$ (shaded), hits $F = \{0\}$ at a time $j \le k = 30$, and is at $y_0 = 0$ at the time $m = 30$.
:::

## The general theorem

On a general space the drift is often toward a small set $C$. Then Step 3 needs a path from a level set of $V$ to $C$ and on to a common law. This needs more recurrence theory than this book builds, so we state the result in the form of Roberts and Rosenthal.

::: theorem thm:drmc-meyn-tweedie (Geometric ergodicity from a drift to a small set) {lean="none: stated without proof; Mathlib has no recurrence theory for kernels"}
Let $P$ be $\varphi$-irreducible (@def:gssc-phi-irreducible) and aperiodic (@def:gssc-aperiodic), with an invariant probability $\pi$. Let $C \in \mathcal{E}$ be $(m, \varepsilon, \nu)$-small. Let $V : E \to [1, \infty]$ be measurable and finite at one point at least, and let $0 < \lambda < 1$ and $b < \infty$ with $PV \le \lambda V + b \mathbf{1}_C$. Then $P$ is geometrically ergodic. Moreover there are $r < 1$ and a constant $c$ with
$$ \sup_{|\varphi| \le V} |P^n \varphi(x) - \pi(\varphi)| \le c \, V(x) \, r^n \qquad \text{for all } x \text{ and } n . $$
:::

The first part is Theorem 9 of [@robertsrosenthal2004]. The bound is their Fact 10, which they obtain from Theorems 15.0.1, 16.0.1 and 14.3.7 of Meyn and Tweedie and from one more paper. They also note that $\pi(V) < \infty$. In the notation of this chapter the bound reads $\|P^n\varphi - \pi(\varphi)\|_{V} \le c \, r^n$ for $\|\varphi\|_V \le 1$, with the weight $V$ in place of $1 + \beta V$.

::: check chk:drmc-countable

1. For the reflected walk with $p = 0.3$, check $\lambda = 0.9165$ and that $V(4) \le R < V(5)$.
2. In Step 1, why is $F$ required to be finite?
3. Show that the reflected walk with $p = 1/2$ satisfies no geometric drift condition with $V \ge 1$ and a finite set $F$. (Hint: is it positive recurrent?)
:::
