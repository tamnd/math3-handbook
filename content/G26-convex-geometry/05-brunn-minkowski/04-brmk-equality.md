---
title: When equality holds
---

## Homothetic bodies

Two sets $A$ and $A'$ are *homothetic* if $A' = \lambda A + x$ or $A = \lambda A' + x$ for a number $\lambda \ge 0$ and a vector $x$. For homothetic convex bodies the inequality is an equality. Let $L = \lambda K + x$ with $\lambda > 0$. Then $(1 - t) K + t \lambda K = ((1 - t) + t \lambda) K$ by @exr:cbod-dilates. A translation keeps the volume (@prop:omeas-dilation), so
$$ \operatorname{vol}((1 - t) K + t L)^{1/n} = ((1 - t) + t \lambda) \operatorname{vol}(K)^{1/n} = (1 - t) \operatorname{vol}(K)^{1/n} + t \operatorname{vol}(L)^{1/n} . $$
In this section we prove the converse for bodies with interior points. The proof does not use the cut of @thm:brmk-compact. It matches the sections of $K$ and $L$ that cut off the same part of the volume, and it applies the inequality in $\mathbb{R}^{n-1}$ to the matched sections (@fig:brmk-match). So it also gives a second proof of the inequality for convex bodies, by induction on the dimension: the step needs the inequality only for the sections, which are convex bodies in $\mathbb{R}^{n-1}$.

::: figure fig:brmk-match {fig=g26-brmk-match width=0.95}
(a) A triangle $K$ with the chords at the heights $k(\tau)$ below which it holds the part $\tau = \frac14, \frac12, \frac34$ of its area. (b) The same for a pentagon $L$. (c) The body $M = \frac12 K + \frac12 L$. At the height $m(\tau) = \frac12 k(\tau) + \frac12 l(\tau)$ it contains half of the sum of the two matched chords. The dashed piece is the rest of the chord of $M$ at that height.
:::

::: lemma lem:brmk-match (Cutting off a part of the volume) {lean="none: Mathlib has no sections of a convex body"}
Let $K \subseteq \mathbb{R}^n$, $n \ge 2$, be a convex body with interior points and $\operatorname{vol}(K) = 1$. Let $u$ be a unit vector, and let $v$ and $[a, b]$ be as in @thm:brmk-sections. Put $F(\beta) = \int_a^\beta v(s) \, ds$ for $\beta \in [a, b]$, the volume of the part of $K$ with $\langle x, u \rangle \le \beta$.

1. $F$ is strictly increasing from $F(a) = 0$ to $F(b) = 1$, and $F' = v$ on $[a, b]$.
2. The inverse $k : [0, 1] \to [a, b]$ of $F$ is continuous and strictly increasing, with $k(1) = h_K(u)$. On $(0, 1)$ it is differentiable, and $k'(\tau) = 1 / v(k(\tau))$ is continuous.
3. $\int_0^1 k(\tau) \, d\tau = \langle c(K), u \rangle$.
:::

::: proof
By @thm:brmk-sections, $v$ is continuous on $[a, b]$ and positive on $(a, b)$. On $[a, b]$ the Lebesgue integral of $v$ is its Riemann integral (@thm:lint-riemann). So @cor:ftc-continuous gives $F' = v$, and $F(b) = \operatorname{vol}(K) = 1$ by @eq:brmk-cavalieri. For $\beta < \beta'$ we have $F(\beta') - F(\beta) = \int_\beta^{\beta'} v > 0$.

By @thm:continuous-inverse the inverse $k$ is continuous and strictly increasing. Each $\tau \in (0, 1)$ is $F(\beta)$ for some $\beta \in (a, b)$, where $F'(\beta) = v(\beta) > 0$. So @thm:inverse-derivative gives $k'(\tau) = 1/v(k(\tau))$, a continuous function of $\tau$. Also $k(1) = b$, the greatest value of $\langle x, u \rangle$ on $K$, and this is $h_K(u)$ (@def:cbod-support-function).

For part 3 we use @thm:substitution with the substitution $\tau = F(s)$. Since $k(F(s)) = s$ and $F' = v$,
$$ \int_0^1 k(\tau) \, d\tau = \int_a^b k(F(s)) \, F'(s) \, ds = \int_a^b s \, v(s) \, ds = \langle c(K), u \rangle $$
by @eq:brmk-centroid-height, since $\operatorname{vol}(K) = 1$.
:::

## The equality case

::: theorem thm:brmk-equality (Equality in the Brunn-Minkowski inequality) {lean="none: Mathlib has no Brunn-Minkowski inequality"}
Let $K$ and $L$ be convex bodies in $\mathbb{R}^n$ with interior points, and let $0 < t < 1$. Then
$$ \operatorname{vol}((1 - t) K + t L)^{1/n} = (1 - t) \operatorname{vol}(K)^{1/n} + t \operatorname{vol}(L)^{1/n} $$
holds if and only if $L = \lambda K + x$ for a number $\lambda > 0$ and a vector $x$.
:::

The plan of the proof has four steps.

1. Scale $K$ and $L$ to the volume $1$, and move their centroids to $0$.
2. In a direction $u$, match the sections of $K$ and $L$ that cut off the same volume, as in @lem:brmk-match.
3. The inequality in $\mathbb{R}^{n-1}$ and @lem:brmk-means give $\operatorname{vol}(M) \ge 1$ for $M = (1 - t) K + t L$. Equality forces matched sections to have equal volumes.
4. Then the two matching maps are equal, so $h_K(u) = h_L(u)$ for every $u$, and $K = L$.

::: proof
We proved the "if" part above. For $n = 1$ all compact intervals are homothetic. Let $n \ge 2$, and let equality hold.

*Step 1.* Put $\alpha = \operatorname{vol}(K)^{1/n}$, $\beta = \operatorname{vol}(L)^{1/n}$, $K' = K/\alpha$, $L' = L/\beta$, $\sigma = (1 - t)\alpha + t\beta$ and $t' = t\beta/\sigma \in (0, 1)$. Then $(1 - t) K + t L = \sigma ((1 - t') K' + t' L')$, so $\operatorname{vol}((1 - t') K' + t' L') = \sigma^{-n} \sigma^n = 1$. If we show that $L'$ is a translate $K' + y$, then $L = \beta L' = (\beta/\alpha) K + \beta y$. So we may assume $\operatorname{vol}(K) = \operatorname{vol}(L) = \operatorname{vol}(M) = 1$. A translation of $K$ or of $L$ moves $M$ by a translation. So we may also assume $c(K) = c(L) = 0$.

*Step 2.* Fix a unit vector $u$. Let $v_K$, $v_L$ and $v_M$ be the section functions of $K$, $L$ and $M$, and let $k$ and $l$ be the maps of @lem:brmk-match for $K$ and $L$. Put $m = (1 - t) k + t l$. If $y \in K(k(\tau))$ and $y' \in L(l(\tau))$, then $(1 - t)(y, k(\tau)) + t(y', l(\tau))$ lies in $M$, so
$$ (1 - t) K(k(\tau)) + t L(l(\tau)) \subseteq M(m(\tau)) . $$
For $0 < \tau < 1$ put $p = n - 1$, $x(\tau) = v_K(k(\tau))^{1/p} > 0$ and $y(\tau) = v_L(l(\tau))^{1/p} > 0$. Form 2 of @cor:brmk-measurable in $\mathbb{R}^{n-1}$ gives $v_M(m(\tau)) \ge ((1 - t) x + t y)^p$. By @lem:brmk-match, $m' = (1 - t)/x^p + t/y^p$ on $(0, 1)$.

*Step 3.* By @lem:brmk-means, $(1 - t) x + t y \ge x^{1 - t} y^t$ and $(1 - t) x^{-p} + t y^{-p} \ge x^{-p(1 - t)} y^{-pt}$. Multiply the $p$-th power of the first inequality by the second:
$$ \Phi = \big( (1 - t) x + t y \big)^p \big( (1 - t) x^{-p} + t y^{-p} \big) \ge 1 , $$ {#eq:brmk-phi}
and $\Phi = 1$ only if $x = y$. The function $\Phi$ is continuous on $(0, 1)$. Let $0 < \delta < \frac12$. The function $m$ has a continuous derivative on $[\delta, 1 - \delta]$. The function $v_M$ is continuous on the interval $[a_M, b_M]$ of $M$, which contains each $m(\tau)$ with $0 < \tau < 1$. By @eq:brmk-cavalieri, @thm:lint-riemann and @thm:substitution,
$$ 1 = \operatorname{vol}(M) \ge \int_{m(\delta)}^{m(1 - \delta)} v_M(s) \, ds = \int_\delta^{1 - \delta} v_M(m(\tau)) \, m'(\tau) \, d\tau \ge \int_\delta^{1 - \delta} \Phi(\tau) \, d\tau . $$
So $\int_{\delta_0}^{1 - \delta_0} (\Phi - 1) \le 2\delta$ for $0 < \delta < \delta_0$. The integrand is continuous and $\ge 0$, so $\Phi = 1$ on $[\delta_0, 1 - \delta_0]$. This holds for each $\delta_0$, so $x = y$ on $(0, 1)$.

*Step 4.* Now $k' = 1/x^p = 1/y^p = l'$ on $(0, 1)$. So $k - l$ is constant on $(0, 1)$ by @cor:mvt-same-derivative, and on $[0, 1]$ since $k$ and $l$ are continuous. Part 3 of @lem:brmk-match gives $\int_0^1 (k - l) = \langle c(K) - c(L), u \rangle = 0$. So $k = l$, and $h_K(u) = k(1) = l(1) = h_L(u)$. This holds for every unit vector $u$, and support functions are positively homogeneous. So $h_K = h_L$, and $K = L$ by @thm:cbod-support.
:::

Without the scaling, step 1 says that $L$ is a translate of $(\operatorname{vol}(L)/\operatorname{vol}(K))^{1/n} K$. The proof also gives the inequality itself for convex bodies with interior points, since step 3 shows $\operatorname{vol}(M) \ge 1$ without the assumption of equality. This is a proof by induction on the dimension: step 2 needs the inequality only for the sections, which are convex bodies in $\mathbb{R}^{n-1}$. The proof of @thm:brmk-compact passes to a limit, and a limit can turn strict inequalities into an equality. So that proof does not show when equality holds.

If neither body has interior points, equality can hold without homothety. A triangle and a segment in the plane $x_3 = 0$ of $\mathbb{R}^3$ give $0 = 0 + 0$. The full statement for convex bodies is Theorem 3.4.2 of the course notes of Hug and Weil [@hugweil2011, Theorem 3.4.2]. It says that equality holds if and only if $K$ and $L$ are homothetic or lie in parallel hyperplanes. Here a point is homothetic to each body, with $\lambda = 0$. Our proof follows the proof there.

::: check chk:brmk-equality

1. Compute both sides of form 2 for $K = [0, 1]^2$, $L = [0, 2]^2$ and $t = \frac12$.
2. Find $k(\tau)$ for $K = [0, 1]^n$ and $u = e_n$, and check part 3 of @lem:brmk-match.
3. Where does the proof use that $K$ and $L$ have interior points?
:::
