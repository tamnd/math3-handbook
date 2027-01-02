---
title: Bounded controls
---

Take $x' = x + u$ with $|u| \le 1$. If $x(t) \ge 1$, then $x' \ge 1 - 1 = 0$, so $x$ never falls below $1$ again. The pair is controllable, but the states $x$ with $|x| \ge 1$ cannot be brought to $0$. Chapter 1 treated this scalar case. This section finds, for each pair, when bounded controls bring each state to rest.

## The sets of starts

In this section $U = [-1, 1]^m$, so an admissible control on $[0, T]$ is a measurable $u$ with $|u_i(t)| \le 1$ for almost every $t$ and each $i$. For $T > 0$ let $\mathcal{N}_T$ be the set of the states $x^0$ that an admissible control steers to $0$ in the time $T$, and let $\mathcal{N} = \bigcup_{T > 0} \mathcal{N}_T$. The system has **null controllability** with these controls if $\mathcal{N} = \mathbb{R}^n$. By @eq:ctrb-solution, $x(T) = 0$ means $x^0 = -\int_0^T e^{-As} B u(s) \, ds$. Since $u \mapsto -u$ maps the admissible controls onto themselves,
$$ \mathcal{N}_T = \Big\{ \int_0^T e^{-As} B u(s) \, ds : u \text{ admissible on } [0, T] \Big\} . $$ {#eq:ctrb-null-set}

::: lemma lem:ctrb-null-sets (Properties of the sets of starts) {lean="none: no Lean tie is planned"}
1. Each $\mathcal{N}_T$ is convex and symmetric about $0$, and $\mathcal{N}_T \subseteq \mathcal{N}_{T'}$ for $T \le T'$. So $\mathcal{N}$ is convex.
2. If $(A, B)$ is controllable, each $\mathcal{N}_T$ contains a ball about $0$, and $\mathcal{N}$ is open.
:::

::: proof
Part 1. Convex combinations and negatives of admissible controls are admissible, and @eq:ctrb-null-set is linear in $u$. A control that steers $x^0$ to $0$ at the time $T$, followed by $u = 0$, keeps the state at $0$ up to $T'$. A union of an increasing family of [[convex-set|convex sets]] is convex.

Part 2. The pair $(-A, B)$ is controllable, since the columns of $\mathcal{C}(-A, B)$ are those of $\mathcal{C}(A, B)$ up to sign. So $G_T = \int_0^T e^{-As} B B^{\mathsf T} e^{-A^{\mathsf T} s} \, ds$ is invertible by @thm:ctrb-kalman. For $x \in \mathbb{R}^n$ the control $u(s) = B^{\mathsf T} e^{-A^{\mathsf T} s} G_T^{-1} x$ gives $\int_0^T e^{-As} B u \, ds = x$, and $|u_i(s)| \le |u(s)| \le \lVert B \rVert e^{\lVert A \rVert T} \lVert G_T^{-1} \rVert \, |x|$. This is at most $1$ when $|x| \le \rho_T$ for some $\rho_T > 0$, and then $x \in \mathcal{N}_T$.

Let $x^0 \in \mathcal{N}_T$, steered by $u$, and let $y$ be another start. With the same $u$, the difference of the two solutions solves $z' = Az$, so the solution from $y$ ends at $e^{AT}(y - x^0)$. If $|e^{AT}(y - x^0)| \le \rho_1$, a second control brings this point to $0$ in the time $1$. So $y \in \mathcal{N}_{T + 1}$ for all $y$ near $x^0$, and $\mathcal{N}$ is open.
:::

## Functions that are integrable on a half line

::: lemma lem:ctrb-integrable (Exponential sums that are integrable) {lean="none: no Lean tie is planned"}
Let $f(s) = \sum_{j=1}^J p_j(s) e^{\mu_j s}$ on $[0, \infty)$, with distinct $\mu_j \in \mathbb{C}$, $\operatorname{Re} \mu_j \ge 0$, and complex polynomials $p_j$. If $\int_0^\infty |f(s)| \, ds < \infty$, then all $p_j$ are $0$, so $f = 0$.
:::

::: proof
Suppose that some $p_j \ne 0$, and drop the terms with $p_j = 0$. Let $\sigma \ge 0$ be the largest $\operatorname{Re} \mu_j$, and $d$ the largest degree of $p_j$ among the $j$ with $\operatorname{Re} \mu_j = \sigma$. Let $I$ be the set of $j$ with $\operatorname{Re} \mu_j = \sigma$ and $\deg p_j = d$, write $\mu_j = \sigma + i \omega_j$, and let $c_j \ne 0$ be the leading coefficient of $p_j$. Then
$$ f(s) = s^d e^{\sigma s} \big( q(s) + r(s) \big) , \qquad q(s) = \sum_{j \in I} c_j e^{i \omega_j s} , $$
where $r(s) \to 0$ as $s \to \infty$, since each other term divided by $s^d e^{\sigma s}$ has a lower power of $s$ or a factor $e^{(\operatorname{Re} \mu_j - \sigma) s}$ with a negative exponent. For $s \ge 1$ we have $s^d e^{\sigma s} \ge 1$, so $|f| \ge |q| - |r|$.

The $\omega_j$ with $j \in I$ are distinct. Put $C = \sum_{j \in I} |c_j|^2 > 0$ and $Q = \sum_{j \in I} |c_j| \ge |q|$. Expand $|q|^2$ and integrate the terms with $j \ne k$:
$$ \int_a^{a + L} |q|^2 \, ds = LC + \sum_{j \ne k} c_j \bar c_k \frac{e^{i (\omega_j - \omega_k)(a + L)} - e^{i (\omega_j - \omega_k) a}}{i (\omega_j - \omega_k)} \ge LC - K , $$
with $K = \sum_{j \ne k} 2 |c_j| |c_k| / |\omega_j - \omega_k|$, for all $a$ and $L$. Fix $L$ with $LC \ge 2K$. Then $\int_a^{a+L} |q| \ge Q^{-1} \int_a^{a+L} |q|^2 \ge LC/(2Q)$. Choose $a_0 \ge 1$ with $|r| \le C/(4Q)$ on $[a_0, \infty)$. For each $a \ge a_0$,
$$ \int_a^{a + L} |f| \, ds \ge \frac{LC}{2Q} - \frac{LC}{4Q} = \frac{LC}{4Q} . $$
The intervals $[a_0 + kL, a_0 + (k+1)L]$ with $k = 0, 1, 2, \dots$ then give $\int_0^\infty |f| = \infty$, a contradiction.
:::

By @thm:jor-existence, $e^{-As} = P e^{-Js} P^{-1}$ with a Jordan matrix $J$, and each entry of $e^{-Js}$ is $0$ or $(-s)^k e^{-\lambda s} / k!$ for an eigenvalue $\lambda$ of $A$ and some $k \ge 0$. So each entry of $w^{\mathsf T} e^{-As} B$ has the form of the lemma with $\mu = -\lambda$. Jordan blocks of any size and pairs of complex eigenvalues are allowed.

## The theorem

Plan of the proof. The set $\mathcal{N}$ is convex and open. If it misses a point, a hyperplane separates the point from $\mathcal{N}$, and the bang-bang control in the direction of the normal $w$ shows that $w^{\mathsf T} e^{-As} B$ is integrable on $[0, \infty)$. With no eigenvalue in the right half plane, @lem:ctrb-integrable makes this function $0$, which contradicts controllability. For the converse, a left eigenvector of an unstable eigenvalue gives a coordinate that grows.

::: theorem thm:ctrb-bounded (Null controllability with bounded controls) {lean="none: no Lean tie is planned"}
Let $U = [-1, 1]^m$. Each state can be steered to $0$ in finite time if and only if $(A, B)$ is controllable and each eigenvalue $\lambda$ of $A$ has $\operatorname{Re} \lambda \le 0$.
:::

::: proof
Sufficiency. By @lem:ctrb-null-sets, $\mathcal{N}$ is convex, open and nonempty. Suppose that $\hat x \notin \mathcal{N}$. By @prop:cvxs-disjoint-separation, applied to $\mathcal{N}$ and $\{\hat x\}$, there is $w \ne 0$ with $w^{\mathsf T} x \le w^{\mathsf T} \hat x =: \beta$ for all $x \in \mathcal{N}$. Put $h(s) = w^{\mathsf T} e^{-As} B$, a row with the entries $h_i$, and let $u_i(s)$ be the sign of $h_i(s)$, a measurable function. By @eq:ctrb-null-set, for each $T > 0$,
$$ \int_0^T \sum_i |h_i(s)| \, ds = w^{\mathsf T} \int_0^T e^{-As} B u(s) \, ds \le \beta . $$
So each $h_i$ is integrable on $[0, \infty)$. The exponents $\mu = -\lambda$ have $\operatorname{Re} \mu \ge 0$, so $h = 0$ by @lem:ctrb-integrable. The derivatives at $s = 0$ give $w^{\mathsf T} A^k B = 0$ for all $k$, so $w$ is orthogonal to $\operatorname{im} \mathcal{C}(A, B) = \mathbb{R}^n$, and $w = 0$. This contradiction shows $\mathcal{N} = \mathbb{R}^n$.

Necessity of controllability. Admissible controls with values in $U$ are admissible for $U = \mathbb{R}^m$. After @prop:ctrb-discrete we saw that with $U = \mathbb{R}^m$ each state can be steered to $0$ only if $(A, B)$ is controllable.

Necessity of the eigenvalue condition. Let $\lambda = \alpha + i \omega$ be an eigenvalue with $\alpha > 0$, and let $q \ne 0$ be a complex row vector with $qA = \lambda q$. For a solution $x$ put $z(t) = q x(t)$. Then $z' = \lambda z + q B u$, so
$$ z(t) = e^{\lambda t} \Big( z(0) + \int_0^t e^{-\lambda s} q B u(s) \, ds \Big) , \qquad \Big| \int_0^t e^{-\lambda s} q B u(s) \, ds \Big| \le \gamma \int_0^\infty e^{-\alpha s} \, ds = \frac{\gamma}{\alpha} , $$
with $\gamma = \sum_i |q b_i|$, where $b_i$ are the columns of $B$. Hence $|z(t)| \ge e^{\alpha t} (|z(0)| - \gamma / \alpha)$. Since $q \ne 0$, some real $x^0$ has $q x^0 \ne 0$, and a multiple of it has $|q x^0| > \gamma / \alpha$. From this start $z(t) \ne 0$ for all $t \ge 0$, so $x(t) \ne 0$.
:::

The time depends on the start, and no single time serves all starts: each $\mathcal{N}_T$ is bounded, since its points $x$ have $|x| \le \sqrt m \int_0^T \lVert e^{-As} B \rVert \, ds$. The theorem is about steering to $0$, not about reaching each state. For $x' = -x + u$ with $|u| \le 1$ each state goes to $0$, but from $0$ the solution satisfies $|x(t)| \le \int_0^t e^{-(t-s)} \, ds < 1$. So no state with $|x| \ge 1$ is reached from $0$.

::: example ex:ctrb-oscillator (The oscillator with a bounded force)
Take $x_1' = x_2$, $x_2' = -x_1 + u$ with $|u| \le 1$. The eigenvalues are $\pm i$ and the pair is controllable, so $\mathcal{N} = \mathbb{R}^2$. Here $e^{-As} b = (-\sin s, \cos s)^{\mathsf T}$, and for a unit vector $w$ there is a $\varphi$ with $w^{\mathsf T} e^{-As} b = \cos(s + \varphi)$. As in the proof, the largest value of $w^{\mathsf T} x$ on $\mathcal{N}_T$ is
$$ h_T(w) = \int_0^T |\cos(s + \varphi)| \, ds , $$
reached by the control $u = \operatorname{sign} \cos(s + \varphi)$. Over a length $\pi$ the integral of $|\cos|$ is $2$ for each $\varphi$, so $h_{k\pi}(w) = 2k$ for all unit $w$. By @thm:cvxs-separation, the closure of the convex set $\mathcal{N}_{k\pi}$ is the set of $x$ with $w^{\mathsf T} x \le h_{k\pi}(w)$ for all unit $w$, the disc of radius $2k$. For $T = \pi/2$ the value depends on $\varphi$: it is $1$ for $\varphi = 0$ and $2 - \sqrt 2 \approx 0.586$ for $\varphi = \pi/4$. So $\mathcal{N}_{\pi/2}$ is not round. @fig:ctrb-bounded shows the growing sets.
:::

::: figure fig:ctrb-bounded {fig=c24-ctrb-bounded width=0.55}
The oscillator $x'' + x = u$ with $|u| \le 1$: the boundaries of the sets $\mathcal{N}_T$ of starts that reach rest at the time $T$, for $T = \pi/2$, $\pi$, $3\pi/2$ and $2\pi$. The closures of the sets for $\pi$ and $2\pi$ are the discs of radius $2$ and $4$.
:::

::: check chk:ctrb-bounded
1. For $x' = x + u$ with $|u| \le 1$, compute $\mathcal{N}_T$ and $\mathcal{N}$ from @eq:ctrb-null-set.
2. Does each state of the double integrator go to $0$ with $|u| \le 1$? Use @thm:ctrb-bounded.
3. For $x' = \operatorname{diag}(1, -1) x + (1, 1)^{\mathsf T} u$ with $|u| \le 1$, describe $\mathcal{N}$.
:::
