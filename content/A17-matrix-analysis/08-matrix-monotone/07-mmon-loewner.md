---
title: Loewner's theorem
---

We now have the compact convex set $\mathcal{K}$ and we know that its extreme points lie among the functions $g_\lambda$. A theorem of Krein and Milman says that a compact convex set is the closed convex hull of its extreme points. We prove the case that we need, for compact convex sets in the space $\ell^2$, and put $\mathcal{K}$ into $\ell^2$. Then every $f \in \mathcal{K}$ is a limit of finite averages of functions $g_\lambda$. A selection theorem for integrators turns these averages into the integral @eq:mmon-preview. The route follows Hansen [@hansen2013, Section 4].

## Extreme points in $\ell^2$

We use the real space $\ell^2$ of @def:ms-sequence-spaces. For $x, y \in \ell^2$ the series $\langle x, y \rangle = \sum_{k = 1}^\infty x_ky_k$ converges absolutely by @thm:ms-cauchy-schwarz-sequences, and $\lvert \langle x, y \rangle \rvert \le \lVert x \rVert_2\lVert y \rVert_2$. The product $\langle x, y \rangle$ is linear in each variable and symmetric, and $\langle x, x \rangle = \lVert x \rVert_2^2$. We write $\lVert x \rVert$ for $\lVert x \rVert_2$. For each $u \in \ell^2$ the map $y \mapsto \langle u, y \rangle$ is continuous, since $\lvert \langle u, y \rangle - \langle u, y' \rangle \rvert \le \lVert u \rVert\lVert y - y' \rVert$. The norm is continuous, since $\bigl\lvert \lVert y \rVert - \lVert y' \rVert \bigr\rvert \le \lVert y - y' \rVert$.

Two facts about a sequentially compact set $F$ (@def:cpt-sequentially-compact) are used below. First, a continuous real function $\ell$ on $F \ne \emptyset$ has a largest value. Indeed, let $M$ be the supremum of $\ell$ on $F$, with $M = \infty$ allowed, and take $y_j \in F$ with $\ell(y_j) \to M$. A subsequence converges to some $y \in F$, and $\ell(y) = M$ by continuity. So $M$ is finite and attained. In the same way $\ell$ has a smallest value. Second, a sequentially compact set is closed (@prop:cpt-sequential-closed-bounded), and a closed subset of a sequentially compact set is sequentially compact.

For $a, b \in \ell^2$ and $0 \le s \le 1$ we need the identity
$$ \lVert sa + (1 - s)b \rVert^2 = s\lVert a \rVert^2 + (1 - s)\lVert b \rVert^2 - s(1 - s)\lVert a - b \rVert^2 . $$ {#eq:mmon-parallelogram}
Both sides equal $s^2\lVert a \rVert^2 + 2s(1 - s)\langle a, b \rangle + (1 - s)^2\lVert b \rVert^2$, as we see when we expand them with the rules of $\langle \cdot, \cdot \rangle$.

::: lemma lem:mmon-extreme-hull (Krein and Milman in $\ell^2$) {lean="none: Mathlib has the Krein-Milman theorem as closure_convexHull_extremePoints, for compact convex sets in locally convex spaces"}
Let $C$ be a nonempty, sequentially compact and convex subset of $\ell^2$, and let $E$ be the set of its extreme points. Then each point of $C$ is the limit of a sequence of convex combinations of finitely many points of $E$.
:::

::: proof
Let $D$ be the set of the limits of convergent sequences of convex combinations of points of $E$. We must show that $C \subseteq D$.

Step 1: properties of $D$. Each convex combination of points of $E$ lies in $C$, since $C$ is convex. The set $C$ is closed, so $D \subseteq C$. The set $D$ is closed. Indeed, let $x_j \in D$ and $x_j \to x$. Choose a convex combination $y_j$ of points of $E$ with $\lVert y_j - x_j \rVert < 1/j$. Then $y_j \to x$, so $x \in D$. The set $D$ is convex: if $y_j \to x$ and $y_j' \to x'$, then $(1 - s)y_j + sy_j' \to (1 - s)x + sx'$, and the left side is again a convex combination of points of $E$. As a closed subset of $C$, the set $D$ is sequentially compact.

Step 2: a linear function that separates. Let $x_0 \in C$ and suppose $x_0 \notin D$. We find $u \in \ell^2$ with
$$ \langle u, y \rangle < \langle u, x_0 \rangle \qquad \text{for all } y \in D . $$ {#eq:mmon-separate}
If $D$ is empty, then $u = 0$ will do. Let $D$ be nonempty. The continuous function $y \mapsto \lVert x_0 - y \rVert$ has a smallest value on $D$, at a point $p$. Put $u = x_0 - p$. Then $u \ne 0$, since $x_0 \notin D$. Let $y \in D$ and $0 < s \le 1$. The point $p + s(y - p)$ lies in $D$, since $D$ is convex. So
$$ \lVert u \rVert^2 \le \lVert x_0 - p - s(y - p) \rVert^2 = \lVert u \rVert^2 - 2s\langle u, y - p \rangle + s^2\lVert y - p \rVert^2 . $$
We divide by $2s$ and let $s \to 0$. This gives $\langle u, y - p \rangle \le 0$, so $\langle u, y \rangle \le \langle u, p \rangle$. Also $\langle u, x_0 \rangle = \langle u, p \rangle + \lVert u \rVert^2 > \langle u, p \rangle$. This proves @eq:mmon-separate.

Step 3: a face of $C$. Put $\ell(y) = \langle u, y \rangle$, let $M$ be the largest value of $\ell$ on $C$, and let $F = \{x \in C : \ell(x) = M\}$. The set $F$ is nonempty and convex. It is closed in $C$, since $\ell$ is continuous, so it is sequentially compact. Also $M \ge \ell(x_0)$, so by @eq:mmon-separate, $\ell(y) < M$ for every $y \in D$. So $F$ and $D$ have no common point.

Step 4: an extreme point in the face. Let $z$ be a point of $F$ with the largest norm. We show that $z \in E$. Let $z = sa + (1 - s)b$ with $a, b \in C$ and $0 < s < 1$. First, $\ell(a) \le M$, $\ell(b) \le M$ and $s\ell(a) + (1 - s)\ell(b) = \ell(z) = M$. So $\ell(a) = \ell(b) = M$, and $a, b \in F$. Then $\lVert a \rVert \le \lVert z \rVert$ and $\lVert b \rVert \le \lVert z \rVert$, and @eq:mmon-parallelogram gives
$$ \lVert z \rVert^2 \le \lVert z \rVert^2 - s(1 - s)\lVert a - b \rVert^2 . $$
So $a = b$, and then $a = b = z$. Thus $z$ is an extreme point of $C$. But then $z \in E \subseteq D$ and $z \in F$, which contradicts Step 3. So $x_0 \in D$.
:::

The proof needs a point of largest norm in a compact set, and that point is extreme. This is the only place where the geometry of $\ell^2$ enters, through @eq:mmon-parallelogram.

## The set $\mathcal{K}$ in $\ell^2$

Let $q_1, q_2, q_3, \dots$ be a list of all positive rational numbers, as in the proof of @thm:mmon-compact. Put $w_k = 2^{-k}/\max(1, q_k)$, and for $f \in \mathcal{K}$ let
$$ \Phi(f) = \bigl(w_1f(q_1), w_2f(q_2), w_3f(q_3), \dots\bigr) . $$ {#eq:mmon-embedding}
By @eq:mmon-band, $0 < w_kf(q_k) \le 2^{-k}$. The series $\sum_k 4^{-k}$ converges, so $\Phi(f) \in \ell^2$.

::: proposition prop:mmon-embedding (The set $\mathcal{K}$ as a set in $\ell^2$) {lean="none: Mathlib has no operator monotone functions as a class"}
1. The map $\Phi$ is injective on $\mathcal{K}$, and $\Phi\bigl((1 - s)f + sg\bigr) = (1 - s)\Phi(f) + s\Phi(g)$ for $f, g \in \mathcal{K}$ and $0 \le s \le 1$.
2. Let $f_j, f \in \mathcal{K}$. Then $\Phi(f_j) \to \Phi(f)$ in $\ell^2$ if and only if $f_j(t) \to f(t)$ for each $t > 0$.
3. The set $C = \Phi(\mathcal{K})$ is nonempty, convex and sequentially compact.
4. If $\Phi(f)$ is an extreme point of $C$, then $f$ is an extreme point of $\mathcal{K}$.
:::

::: proof
Part 1. The formula holds entry by entry. Let $\Phi(f) = \Phi(g)$. Then $f(q) = g(q)$ for each positive rational $q$. Both functions are continuous by @prop:mmon-normalized-bounds. Each $t > 0$ is a limit of rational numbers $q > 0$, so $f(t) = g(t)$.

Part 2. Let $f_j(t) \to f(t)$ for each $t$, and let $\varepsilon > 0$. The $k$-th entry of $\Phi(f_j) - \Phi(f)$ has the absolute value at most $2 \cdot 2^{-k}$, so its square is at most $4 \cdot 4^{-k}$. Choose $K$ with $\sum_{k > K} 4 \cdot 4^{-k} < \varepsilon/2$. The first $K$ entries tend to $0$ as $j \to \infty$, so the sum of their squares is less than $\varepsilon/2$ for large $j$. Then $\lVert \Phi(f_j) - \Phi(f) \rVert^2 < \varepsilon$ for large $j$.

Conversely, let $\Phi(f_j) \to \Phi(f)$. Each entry of a vector $x \in \ell^2$ satisfies $\lvert x_k \rvert \le \lVert x \rVert$, and $w_k > 0$. So $f_j(q_k) \to f(q_k)$ for each $k$. By part 1 of @thm:mmon-compact, $f_j(t)$ converges for each $t > 0$ to the value $h(t)$ of some $h \in \mathcal{K}$. Then $h(q) = f(q)$ for each positive rational $q$, and $h = f$ as in part 1.

Part 3. The set $C$ is nonempty, since $1 \in \mathcal{K}$, and convex by part 1, since $\mathcal{K}$ is convex. Let $(\Phi(f_j))$ be a sequence in $C$. By part 2 of @thm:mmon-compact, a subsequence $(f_{j_i})$ converges at each point to some $f \in \mathcal{K}$. By part 2, $\Phi(f_{j_i}) \to \Phi(f) \in C$.

Part 4. Let $f = (1 - s)g + sh$ with $g, h \in \mathcal{K}$ and $0 < s < 1$. By part 1, $\Phi(f) = (1 - s)\Phi(g) + s\Phi(h)$. Since $\Phi(f)$ is extreme, $\Phi(g) = \Phi(h) = \Phi(f)$, and so $g = h = f$ by part 1.
:::

::: corollary cor:mmon-approx (Finite averages of the functions $g_\lambda$) {lean="none: Mathlib has no operator monotone functions as a class"}
Let $f \in \mathcal{K}$. There are functions
$$ f_m = \sum_{i = 1}^{N_m} w_{m, i}\,g_{\lambda_{m, i}} \qquad (m = 1, 2, 3, \dots) , $$
with $\lambda_{m, i} \in [0, 1]$, $w_{m, i} \ge 0$ and $\sum_i w_{m, i} = 1$, such that $f_m(t) \to f(t)$ for each $t > 0$.
:::

::: proof
Apply @lem:mmon-extreme-hull to $C = \Phi(\mathcal{K})$, which is possible by part 3 of @prop:mmon-embedding. It gives convex combinations $y_m = \sum_i w_{m, i}x_{m, i}$ of extreme points $x_{m, i}$ of $C$ with $y_m \to \Phi(f)$. Write $x_{m, i} = \Phi(f_{m, i})$. By part 4 of @prop:mmon-embedding, each $f_{m, i}$ is an extreme point of $\mathcal{K}$, so $f_{m, i} = g_{\lambda_{m, i}}$ for some $\lambda_{m, i} \in [0, 1]$ by part 3 of @thm:mmon-extreme. By part 1 of @prop:mmon-embedding, $y_m = \Phi(f_m)$. By part 2, $f_m(t) \to f(t)$ for each $t$.
:::

## A selection theorem for integrators

The averages $f_m$ are integrals against step integrators. For $c \in [0, 1]$ let $u_c$ be the function on $[0, 1]$ with
$$ u_c(\lambda) = \begin{cases} 1 & \text{if } \lambda \ge c \text{ and } \lambda > 0 , \\ 0 & \text{otherwise.} \end{cases} $$ {#eq:mmon-step}
It is nondecreasing, with $u_c(0) = 0$ and $u_c(1) = 1$. Its only jump is at $c$. By @prop:bv-step-integrator, with the convention $u_c(0^-) = u_c(0)$ and $u_c(1^+) = u_c(1)$,
$$ \int_0^1 h \, du_c = h(c) $$
for each continuous $h$ on $[0, 1]$. For $c = 0$ the jump is $u_0(0^+) - u_0(0) = 1$, and this is why we put $u_0(0) = 0$.

In the language of N3, a nondecreasing function is called increasing. A linear functional $\Lambda$ on $C[a, b]$ is positive when $\Lambda(h) \ge 0$ for each $h \ge 0$.

::: lemma lem:mmon-selection (Selection of integrators) {lean="none: Mathlib has no Riemann-Stieltjes integrators"}
Let $a < b$, and let $\alpha_m$ be nondecreasing functions on $[a, b]$ with $\alpha_m(a) = 0$ and $\alpha_m(b) = 1$, for $m = 1, 2, 3, \dots$. Then there are a subsequence $(\alpha_{m_i})$ and a nondecreasing function $\alpha$ on $[a, b]$ with $\alpha(a) = 0$ and $\alpha(b) = 1$, such that
$$ \int_a^b h \, d\alpha_{m_i} \to \int_a^b h \, d\alpha \qquad (i \to \infty) $$
for each continuous function $h$ on $[a, b]$.
:::

::: proof
Put $\Lambda_m(h) = \int_a^b h \, d\alpha_m$ for $h \in C[a, b]$. The integral exists by @thm:bv-rs-exists. Since $\alpha_m$ is nondecreasing, $V_a^b(\alpha_m) = \alpha_m(b) - \alpha_m(a) = 1$. So part 1 of @prop:bv-rs-bound gives
$$ \lvert \Lambda_m(h) \rvert \le \lVert h \rVert_\infty . $$ {#eq:mmon-functional-bound}
The polynomials with rational coefficients form a countable set. We list them as $p_1, p_2, p_3, \dots$. By @eq:mmon-functional-bound, each sequence $(\Lambda_m(p_j))_m$ is bounded. The diagonal argument of the proof of @thm:mmon-compact, with @thm:bolzano-weierstrass, gives a subsequence $(\alpha_{m_i})$ such that $(\Lambda_{m_i}(p_j))_i$ converges for every $j$.

Let $h \in C[a, b]$ and $\varepsilon > 0$. By @thm:weierstrass-approximation there is a polynomial $p$ with $\lVert h - p \rVert_\infty < \varepsilon/6$ on $[a, b]$. Let $p$ have the degree $d$, and put $R = \max(1, \lvert a \rvert, \lvert b \rvert)$. If we change each coefficient of $p$ by less than $\eta$, the values on $[a, b]$ change by less than $(d + 1)R^d\eta$. So there is a polynomial $p_j$ with rational coefficients and $\lVert h - p_j \rVert_\infty < \varepsilon/3$. By @eq:mmon-functional-bound, $\lvert \Lambda_m(h) - \Lambda_m(p_j) \rvert < \varepsilon/3$ for every $m$. For large $i$ and $l$ we have $\lvert \Lambda_{m_i}(p_j) - \Lambda_{m_l}(p_j) \rvert < \varepsilon/3$, and then $\lvert \Lambda_{m_i}(h) - \Lambda_{m_l}(h) \rvert < \varepsilon$. By @thm:cauchy-criterion the limit
$$ \Lambda(h) = \lim_{i \to \infty}\Lambda_{m_i}(h) $$
exists. Each $\Lambda_m$ is linear, so $\Lambda$ is linear. If $h \ge 0$, then $\Lambda_m(h) \ge 0$ by part 2 of @prop:bv-rs-bound, and so $\Lambda(h) \ge 0$. Every Riemann-Stieltjes sum of the constant $1$ telescopes to $\alpha_m(b) - \alpha_m(a) = 1$, so $\Lambda_m(1) = 1$ and $\Lambda(1) = 1$.

So $\Lambda$ is a positive linear functional on $C[a, b]$. By @prop:bv-riesz-positive there is a nondecreasing function $\alpha$ on $[a, b]$ with $\alpha(a) = 0$, $\alpha(b) = \Lambda(1) = 1$ and $\Lambda(h) = \int_a^b h \, d\alpha$ for each $h \in C[a, b]$.
:::

## The theorem

::: theorem thm:mmon-loewner (Loewner's theorem) {lean="none: Mathlib has the integral representations of the powers, but not Loewner's theorem"}
Let $f : (0, \infty) \to [0, \infty)$. Then $f$ is operator monotone on $(0, \infty)$ if and only if there is a nondecreasing function $\alpha$ on $[0, 1]$ with $\alpha(0) = 0$ and $\alpha(1) = 1$ such that
$$ f(t) = f(1)\int_0^1 \frac{t}{\lambda + (1 - \lambda)t} \, d\alpha(\lambda) \qquad \text{for all } t > 0 . $$ {#eq:mmon-loewner}
:::

::: proof
For each $t > 0$ the function $\lambda \mapsto g_\lambda(t) = t/(\lambda + (1 - \lambda)t)$ is continuous on $[0, 1]$, since its denominator is at least $\min(1, t) > 0$. So the integral in @eq:mmon-loewner exists by @thm:bv-rs-exists.

Let $f$ be operator monotone. If $f(t_0) = 0$ for some $t_0$, then $f = 0$ by @lem:mmon-zero, and @eq:mmon-loewner holds with every $\alpha$, for example $\alpha(\lambda) = \lambda$. Otherwise $f > 0$, and $f/f(1) \in \mathcal{K}$. So it is enough to treat $f \in \mathcal{K}$. Take the functions $f_m$ of @cor:mmon-approx, and put
$$ \alpha_m = \sum_{i = 1}^{N_m} w_{m, i}\,u_{\lambda_{m, i}} , $$
with the step functions @eq:mmon-step. Then $\alpha_m$ is nondecreasing, $\alpha_m(0) = 0$ and $\alpha_m(1) = \sum_i w_{m, i} = 1$. Each Riemann-Stieltjes sum for $\alpha_m$ is the same combination of the sums for the functions $u_{\lambda_{m, i}}$. So, for each continuous $h$ on $[0, 1]$,
$$ \int_0^1 h \, d\alpha_m = \sum_{i = 1}^{N_m} w_{m, i}\int_0^1 h \, du_{\lambda_{m, i}} = \sum_{i = 1}^{N_m} w_{m, i}\,h(\lambda_{m, i}) . $$
With $h(\lambda) = g_\lambda(t)$ this says that $f_m(t) = \int_0^1 g_\lambda(t) \, d\alpha_m(\lambda)$. By @lem:mmon-selection there are a subsequence $(\alpha_{m_i})$ and a nondecreasing $\alpha$ with $\alpha(0) = 0$ and $\alpha(1) = 1$, such that for each $t > 0$
$$ f_{m_i}(t) = \int_0^1 g_\lambda(t) \, d\alpha_{m_i}(\lambda) \to \int_0^1 g_\lambda(t) \, d\alpha(\lambda) . $$
Also $f_{m_i}(t) \to f(t)$. So $f(t) = \int_0^1 g_\lambda(t) \, d\alpha(\lambda)$, which is @eq:mmon-loewner with $f(1) = 1$.

Conversely, let $f$ have the form @eq:mmon-loewner with $f(1) \ge 0$. For $j \ge 1$ let $P_j$ be the partition of $[0, 1]$ into $j$ intervals of length $1/j$, with the points $x_i = i/j$, and take the left end points as tags. The sum
$$ S_j(t) = \sum_{i = 1}^{j} g_{x_{i - 1}}(t)\bigl(\alpha(x_i) - \alpha(x_{i - 1})\bigr) $$
is a combination of the functions $g_{x_{i - 1}}$ with coefficients at least $0$. Each $g_\lambda$ is operator monotone on $(0, \infty)$ by @ex:mmon-members. So $f(1)S_j$ is operator monotone by part 1 of @lem:mmon-rules. The mesh of $P_j$ is $1/j$, so $S_j(t) \to \int_0^1 g_\lambda(t) \, d\alpha(\lambda)$ for each $t$, by @def:bv-rs-integral. By part 2 of @lem:mmon-rules, $f$ is operator monotone. Also $f \ge 0$, since each $S_j(t) \ge 0$.
:::

This form of the theorem, with a probability measure on $[0, 1]$, is Hansen's Theorem 4.9 [@hansen2013, Theorem 4.9]. We call the statement **Loewner's theorem**. It says that the class of the positive operator monotone functions on $(0, \infty)$ is, up to the factor $f(1)$, the set of all averages of the functions $g_\lambda$.

The integrator $\alpha$ is unique in the following sense: two integrators that give the same function $f \in \mathcal{K}$ give the same integral $\int_0^1 h \, d\alpha$ for each continuous $h$. @exr:mmon-unique proves this with power series, and Hansen proves it in another way [@hansen2013, Theorem 4.10]. The same exercise shows that each $g_\lambda$ is an extreme point of $\mathcal{K}$.

The ends of $[0, 1]$ have a meaning. The integrator $u_0$ gives the constant $g_0 = 1$, and $u_1$ gives $g_1(t) = t$. So a jump of $\alpha$ at $0$ gives a constant term in $f$, and a jump at $1$ gives a term $bt$ with $b > 0$. For $0 < \lambda < 1$ put $s = \lambda/(1 - \lambda)$. Then $s$ runs over $(0, \infty)$, and
$$ g_\lambda(t) = \frac{(1 + s)t}{t + s} = (1 + s)\Bigl(1 - \frac{s}{t + s}\Bigr) . $$
In this variable, @eq:mmon-loewner writes $f$ as a constant, plus a multiple of $t$, plus an average of the functions $(1 + s)t/(t + s)$. Hansen states the theorem in this form with a measure on the closed half line $[0, \infty]$ [@hansen2013, Corollary 5.1]. He also derives a form for all real operator monotone functions on $(0, \infty)$, such as $\log t$ [@hansen2013, Theorem 5.2]. We treat $\log t$ on bounded intervals in @sec:mmon-interval.

::: example ex:mmon-root-measure (The integrator of the square root)
We show that the square root has the integrator
$$ \alpha(\lambda) = \frac{2}{\pi}\arcsin\sqrt\lambda \qquad (0 \le \lambda \le 1) . $$
The function $\alpha$ is continuous and increasing, with $\alpha(0) = 0$ and $\alpha(1) = 1$. Its derivative $1/(\pi\sqrt{\lambda(1 - \lambda)})$ is unbounded near both ends, so we change the variable first. The map $\psi(\theta) = \sin^2\theta$ sends $[0, \pi/2]$ onto $[0, 1]$, and it is continuous and strictly increasing. Also $\alpha(\psi(\theta)) = 2\theta/\pi$. By @prop:bv-change-variables and @prop:bv-smooth-integrator,
$$ \int_0^1 g_\lambda(t) \, d\alpha(\lambda) = \int_0^{\pi/2} g_{\sin^2\theta}(t) \, \frac{2}{\pi} \, d\theta = \frac{2t}{\pi}\int_0^{\pi/2} \frac{d\theta}{\sin^2\theta + t\cos^2\theta} . $$
For $0 \le \theta < \pi/2$ put $G(\theta) = t^{-1/2}\arctan\bigl(t^{-1/2}\tan\theta\bigr)$. Then
$$ G'(\theta) = \frac{t^{-1}\sec^2\theta}{1 + t^{-1}\tan^2\theta} = \frac{1}{t\cos^2\theta + \sin^2\theta} . $$
So the integral over $[0, \beta]$ equals $G(\beta)$, and it tends to $t^{-1/2}\pi/2$ as $\beta \to \pi/2$. The integrand is continuous on $[0, \pi/2]$, so this limit is the integral over $[0, \pi/2]$. Thus
$$ \int_0^1 g_\lambda(t) \, d\alpha(\lambda) = \frac{2t}{\pi}\cdot\frac{\pi}{2\sqrt t} = \sqrt t . $$
The right panel of @fig:mmon-extreme shows this $\alpha$. It has no jumps at the ends, so the representation of $\sqrt t$ has no term $a$ and no term $bt$.
:::

::: check chk:mmon-loewner
1. Find an integrator $\alpha$ for $f(t) = \tfrac12(1 + t)$, and one for $g_{1/2}(t) = 2t/(1 + t)$.
2. Show that $\sqrt t$ is not a finite convex combination of functions $g_\lambda$. Hint: such a combination is a quotient of two polynomials.
3. Let $\alpha$ have a continuous derivative on $[0, 1]$. Write @eq:mmon-loewner as an ordinary integral.
:::
