---
title: Drift and weighted norms
---

In this chapter $(E, \mathcal{E})$ is a measurable space and $P$ is a Markov kernel on it, as in @sec:gssc-kernels. For a measure $\mu$ and a measurable $\varphi$, $\mu P$ is the measure $\int \mu(dx) P(x, \cdot)$, and $P\varphi(x) = \int \varphi(y) P(x, dy)$ wherever the integral exists. We write $\mu(\varphi) = \int \varphi \, d\mu$.

## The drift condition

::: definition def:drmc-geometric-drift (Geometric drift condition) {lean="none: not in Mathlib; the planned Math3/C13/Ch08Drift.lean states it for a kernel as Math3.C13.Ch08.GeometricDrift"}
Let $V : E \to [0, \infty)$ be measurable, and let $0 < \gamma < 1$ and $K \ge 0$. The kernel $P$ satisfies the **geometric drift condition** with $V$, $\gamma$ and $K$ if
$$ PV(x) \le \gamma V(x) + K \qquad \text{for all } x \in E . $$ {#eq:drmc-drift}
:::

The function $V$ is a *drift function* or *Lyapunov function*. Where $V \ge 2K/(1 - \gamma)$, @eq:drmc-drift gives $PV \le \frac{1 + \gamma}{2} V$, so $V(X_n)$ decreases by a fixed factor on average. This is the [[geometric-drift-condition|geometric drift condition]] of Hairer and Mattingly [@hairermattingly2011, Assumption 1]. P4 writes a drift toward a finite set $F$ as $PV \le \lambda V + b \mathbf{1}_F$ with $V \ge 1$ (@prop:drift-geometric). Since $\mathbf{1}_F \le 1$, this gives @eq:drmc-drift with $\gamma = \lambda$ and $K = b$.

For the AR(1) chain $X_{n+1} = \rho X_n + s Z_{n+1}$ of Chapter 6, with $0 < |\rho| < 1$, $s = \sqrt{1 - \rho^2}$ and i.i.d. standard normal $Z_n$, take $V(x) = 1 + x^2$. Then
$$ PV(x) = 1 + \rho^2 x^2 + s^2 = \rho^2 V(x) + 2 (1 - \rho^2) , $$
so @eq:drmc-drift holds with $\gamma = \rho^2$ and $K = 2(1 - \rho^2)$, with equality. The level $2K/(1 - \gamma) = 4$ does not depend on $\rho$. The program checks $PV(2) = 2.75$ for $\rho = 0.5$ and $PV(2) = 4.43$ for $\rho = 0.9$ by quadrature.

::: proposition prop:drmc-sqrt-drift (Powers of a drift function) {lean="none: not in Mathlib; the planned Math3/C13/Ch08Drift.lean proves it for a kernel as Math3.C13.Ch08.GeometricDrift.rpow"}
Let $P$ satisfy the geometric drift condition with $V$, $\gamma$ and $K$, and let $0 < \theta \le 1$. Then
$$ P V^\theta \le \gamma^\theta V^\theta + K^\theta . $$
In particular $V^{1/2}$ satisfies the condition with $\gamma^{1/2}$ and $K^{1/2}$, and $V^{1/4}$ with $\gamma^{1/4}$ and $K^{1/4}$.
:::

::: proof
Fix $x$. The function $t \mapsto t^\theta$ is concave on $[0, \infty)$, and $P(x, \cdot)$ is a probability measure with $PV(x) < \infty$. Jensen's inequality (@thm:cexp-conditional-jensen with the trivial $\sigma$-field) gives $PV^\theta(x) \le (PV(x))^\theta \le (\gamma V(x) + K)^\theta$. For $a, b \ge 0$ and $a + b > 0$,
$$ \frac{a^\theta + b^\theta}{(a + b)^\theta} = \Bigl( \frac{a}{a + b} \Bigr)^\theta + \Bigl( \frac{b}{a + b} \Bigr)^\theta \ge \frac{a}{a + b} + \frac{b}{a + b} = 1 , $$
since $u^\theta \ge u$ for $0 \le u \le 1$. So $(a + b)^\theta \le a^\theta + b^\theta$, and with $a = \gamma V(x)$ and $b = K$ the claim follows.
:::

## Weighted norms and distances

Fix a drift function $V \ge 0$ and a number $\beta \ge 0$. Let $\mathcal{P}_V$ be the set of probability measures $\mu$ on $E$ with $\mu(V) < \infty$.

::: definition def:drmc-weighted-norm (Weighted supremum norm) {lean="none: Mathlib has no weighted supremum norm of this form"}
For a measurable $\varphi : E \to \mathbb{R}$, the **weighted supremum norm** is
$$ \|\varphi\|_\beta = \sup_{x \in E} \frac{|\varphi(x)|}{1 + \beta V(x)} . $$
:::

::: definition def:drmc-weighted-distance (Weighted total variation distance) {lean="none: Mathlib has the total variation distance MeasureTheory.tvDist, but no weighted form"}
For $\mu_1, \mu_2 \in \mathcal{P}_V$, the **weighted total variation distance** is
$$ \rho_\beta(\mu_1, \mu_2) = \sup \bigl\{ |\mu_1(\varphi) - \mu_2(\varphi)| : \varphi \text{ measurable}, \ \|\varphi\|_\beta \le 1 \bigr\} . $$
:::

For $\|\varphi\|_\beta \le 1$ we have $|\varphi| \le 1 + \beta V$, so $\mu_i(\varphi)$ exists and $\rho_\beta(\mu_1, \mu_2) \le 2 + \beta \mu_1(V) + \beta \mu_2(V)$. For $\mu_1 = \delta_x$ this reads
$$ \rho_\beta(\delta_x, \mu) \le 2 + \beta V(x) + \beta \mu(V) . $$ {#eq:drmc-rho-point}
If $\mu_1$ and $\mu_2$ have densities $h_1$ and $h_2$ with respect to a $\sigma$-finite measure $\lambda$, then
$$ \rho_\beta(\mu_1, \mu_2) = \int (1 + \beta V) \, |h_1 - h_2| \, d\lambda . $$
Indeed $|\mu_1(\varphi) - \mu_2(\varphi)| \le \int |\varphi| \, |h_1 - h_2| \, d\lambda$ for every admissible $\varphi$, with equality for $\varphi = (1 + \beta V)(\mathbf{1}_{\{h_1 > h_2\}} - \mathbf{1}_{\{h_1 \le h_2\}})$. This is the form of the [[weighted-total-variation-distance|weighted total variation distance]] in [@hairermattingly2011, Section 1], and $\rho_\beta$ is the distance dual to the [[weighted-supremum-norm|weighted supremum norm]].

For $\beta = 0$, $\rho_0 = 2 d_{TV}$, where $d_{TV}(\mu_1, \mu_2) = \sup_{B \in \mathcal{E}} |\mu_1(B) - \mu_2(B)|$ as in Chapter 6. For $\varphi = \mathbf{1}_B - \mathbf{1}_{B^c}$ the difference $\mu_1(\varphi) - \mu_2(\varphi)$ is $2(\mu_1(B) - \mu_2(B))$, so $\rho_0 \ge 2 d_{TV}$. Conversely, let $|\varphi| \le 1$ and $\psi = (1 + \varphi)/2$, so that $0 \le \psi \le 1$ and $\mu_1(\varphi) - \mu_2(\varphi) = 2(\mu_1(\psi) - \mu_2(\psi))$. By Tonelli's theorem, $\mu_i(\psi) = \int_0^1 \mu_i(\{\psi > t\}) \, dt$, so every measurable $\psi$ with $0 \le \psi \le 1$ satisfies
$$ |\mu_1(\psi) - \mu_2(\psi)| \le \int_0^1 |\mu_1(\{\psi > t\}) - \mu_2(\{\psi > t\})| \, dt \le d_{TV}(\mu_1, \mu_2) . $$ {#eq:drmc-tv-functions}
Hence $\rho_0 \le 2 d_{TV}$. Hairer and Mattingly call the minorization constant $\alpha$ and write $\rho_0$ for $2 d_{TV}$ [@hairermattingly2011, Section 1]. This chapter writes $\varepsilon$ for the minorization constant, as in @def:gssc-minorization, since $\alpha$ is the acceptance probability of Chapter 7. Each statement below names its distance, $d_{TV}$ or $\rho_\beta$.

## A metric and its Lipschitz functions

The distance $\rho_\beta$ has a second description, which makes Harris's theorem a statement about Lipschitz functions. Let
$$ d_\beta(x, y) = \bigl( 2 + \beta V(x) + \beta V(y) \bigr) \mathbf{1}_{\{x \ne y\}} , \qquad [\varphi]_\beta = \sup_{x \ne y} \frac{|\varphi(x) - \varphi(y)|}{d_\beta(x, y)} . $$

::: lemma lem:drmc-lipschitz-norm (The Lipschitz seminorm and its dual distance) {lean="none: Mathlib has Lipschitz maps but not this metric or the duality"}
Let $\beta \ge 0$.

1. $d_\beta$ is a metric on $E$.
2. For every measurable $\varphi$, $[\varphi]_\beta = \min_{c \in \mathbb{R}} \|\varphi + c\|_\beta$. If $[\varphi]_\beta = L < \infty$, the minimum is attained at $c = -c_*$ with $c_* = \inf_{y \in E} \bigl( \varphi(y) + L(1 + \beta V(y)) \bigr)$.
3. For $\mu_1, \mu_2 \in \mathcal{P}_V$, $\rho_\beta(\mu_1, \mu_2) = \sup \{ |\mu_1(\varphi) - \mu_2(\varphi)| : \varphi \text{ measurable}, \ [\varphi]_\beta \le 1 \}$.
:::

::: proof
*Part 1.* Symmetry is clear, and $d_\beta(x, y) \ge 2$ for $x \ne y$. For the triangle inequality let $x$, $y$, $z$ be given. If $x = z$ there is nothing to prove, and if $y = x$ or $y = z$ both sides agree. If the three points are distinct, then $d_\beta(x, z) = 2 + \beta V(x) + \beta V(z) \le d_\beta(x, y) + d_\beta(y, z)$, since the right side is this plus $2 + 2\beta V(y)$.

*Part 2.* For every $c$ and $x \ne y$,
$$ |\varphi(x) - \varphi(y)| \le |\varphi(x) + c| + |\varphi(y) + c| \le \|\varphi + c\|_\beta \, \bigl( 2 + \beta V(x) + \beta V(y) \bigr) , $$
so $[\varphi]_\beta \le \|\varphi + c\|_\beta$. If $[\varphi]_\beta = \infty$ both sides are infinite. Let $L = [\varphi]_\beta < \infty$. For all $x$ and $y$, including $x = y$,
$$ \varphi(x) - L(1 + \beta V(x)) \le \varphi(y) + L(1 + \beta V(y)) . $$
Take the infimum over $y$: $\varphi(x) - L(1 + \beta V(x)) \le c_* \le \varphi(x) + L(1 + \beta V(x))$, and $c_*$ is finite. So $|\varphi(x) - c_*| \le L(1 + \beta V(x))$ for all $x$, that is, $\|\varphi - c_*\|_\beta \le L$.

*Part 3.* If $\|\varphi\|_\beta \le 1$, then $[\varphi]_\beta \le 1$ by Part 2 with $c = 0$, so the supremum in Part 3 is at least $\rho_\beta(\mu_1, \mu_2)$. If $[\varphi]_\beta \le 1$, Part 2 gives $c$ with $\|\varphi + c\|_\beta \le 1$. Then $\varphi + c$ is integrable for $\mu_1$ and $\mu_2$, and since both are probability measures, $\mu_1(\varphi) - \mu_2(\varphi) = \mu_1(\varphi + c) - \mu_2(\varphi + c)$. This is at most $\rho_\beta(\mu_1, \mu_2)$ in absolute value.
:::

This is Lemma 2.1 of Hairer and Mattingly [@hairermattingly2011]. The best constant is not $-\mu(\varphi)$ for a given law $\mu$, and Section 8.3 pays for this with a constant factor.

## Rates of convergence

::: definition def:drmc-geometric-ergodicity (Geometric ergodicity) {lean="none: Mathlib has no rates of convergence for kernels"}
Let $\pi$ be an invariant probability of $P$ (@def:gssc-invariant-measure). The kernel $P$ is **geometrically ergodic** if there are $r \in (0, 1)$ and a function $M : E \to [0, \infty)$ with
$$ d_{TV}\bigl( P^n(x, \cdot), \pi \bigr) \le M(x) \, r^n \qquad \text{for all } n \ge 0 \text{ and } \pi\text{-almost every } x . $$
:::

::: definition def:drmc-uniform-ergodicity (Uniform ergodicity) {lean="none: Mathlib has no rates of convergence for kernels"}
The kernel $P$ with the invariant probability $\pi$ is **uniformly ergodic** if there are constants $M < \infty$ and $r \in (0, 1)$ with $d_{TV}(P^n(x, \cdot), \pi) \le M r^n$ for all $n \ge 0$ and all $x \in E$.
:::

These are the definitions of [[geometric-ergodicity|geometric ergodicity]] and [[uniform-ergodicity|uniform ergodicity]] in [@robertsrosenthal2004, Section 3.3]. A chain that satisfies Doeblin's condition is uniformly ergodic by @thm:gssc-doeblin. Roberts and Rosenthal prove the converse form: uniform ergodicity holds if and only if $\sup_x d_{TV}(P^n(x, \cdot), \pi) < 1/2$ for some $n$ [@robertsrosenthal2004, Proposition 7]. The AR(1) chain is not uniformly ergodic: from $x$ far out, $P^n(x, \cdot) = \mathcal{N}(\rho^n x, 1 - \rho^{2n})$ by @prop:gssc-ar1-invariant, and its distance to $\mathcal{N}(0, 1)$ tends to $1$ as $|x| \to \infty$ for each fixed $n$. Section 8.3 shows that it is geometrically ergodic with $M(x)$ of the order $1 + x^2$.

::: check chk:drmc-drift

1. For the AR(1) chain and $V(x) = 1 + x^2$, check that $\pi(V) = 2 = K/(1 - \gamma)$ for $\pi = \mathcal{N}(0, 1)$.
2. Let $E = \{1, 2\}$, $V(1) = 0$, $V(2) = 3$ and $\beta = 1$. Compute $d_\beta(1, 2)$ and $[\varphi]_\beta$ for $\varphi(1) = 0$, $\varphi(2) = 1$.
3. Why must $\mu_1$ and $\mu_2$ be probability measures in Part 3 of @lem:drmc-lipschitz-norm?
:::
