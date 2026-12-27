---
title: Reinhardt domains
---

The set in @fig:hart-figure depends only on $\lvert z \rvert$ and $\lvert w \rvert$. For such sets we can say exactly how far the functions extend. The tool is the Laurent series.

::: definition def:hart-reinhardt (Reinhardt domain) {lean="none: not in Mathlib"}
A **Reinhardt domain** is a domain $\Omega \subseteq \mathbb{C}^n$ such that $z \in \Omega$ implies $(e^{i\theta_1} z_1, \ldots, e^{i\theta_n} z_n) \in \Omega$ for all real $\theta_1, \ldots, \theta_n$. It is *complete* if $z \in \Omega$ and $\lvert w_j \rvert \le \lvert z_j \rvert$ for all $j$ imply $w \in \Omega$.
:::

Polydiscs and balls with center 0 are complete Reinhardt domains. The Hartogs figure is a Reinhardt domain that is not complete. For $n = 1$ the Reinhardt domains are the discs with center 0, the plane, and the annuli with center 0. Here the inner radius 0 and the outer radius $\infty$ are allowed.

Write $\lvert \Omega \rvert$ for the set of all $(\lvert z_1 \rvert, \ldots, \lvert z_n \rvert)$ with $z \in \Omega$. For $\rho$ with all $\rho_j > 0$ let $T_\rho = \mathbb{T}(0, \rho)$. This torus lies in $\Omega$ exactly if $\rho \in \lvert \Omega \rvert$.

::: lemma lem:hart-tori (Tori in a Reinhardt domain) {lean="none: not in Mathlib"}
Let $\Omega$ be a Reinhardt domain. The set $\lvert \Omega \rvert^* = \{ \rho \in \lvert \Omega \rvert : \rho_j > 0 \text{ for all } j \}$ is open in $\mathbb{R}^n$, connected and not empty. For each $z \in \Omega$ there is $\rho \in \lvert \Omega \rvert^*$ with $\rho_j > \lvert z_j \rvert$ for all $j$.
:::

::: proof
Let $\rho = (\lvert z_1 \rvert, \ldots, \lvert z_n \rvert)$ with $z \in \Omega$. Then $\rho \in \Omega$ too, and $\Omega$ contains all points near $\rho$. So $\lvert \Omega \rvert$ contains all $\sigma \in [0, \infty)^n$ near $\rho$. This shows that $\lvert \Omega \rvert^*$ is open. It also gives the last claim, with $\sigma = \rho + \varepsilon (1, \ldots, 1)$ for a small $\varepsilon > 0$.

Let $\rho, \sigma \in \lvert \Omega \rvert^*$. The set $\lvert \Omega \rvert$ is the image of a domain, so there is a path $\gamma \colon [0, 1] \to \lvert \Omega \rvert$ from $\rho$ to $\sigma$. The image of $\gamma$ is compact and $\lvert \Omega \rvert$ is open in $[0, \infty)^n$. So there is $\varepsilon > 0$ such that $\gamma(t) + s (1, \ldots, 1) \in \lvert \Omega \rvert$ for all $t$ and $0 \le s \le \varepsilon$. Go from $\rho$ to $\rho + \varepsilon(1, \ldots, 1)$, then along $\gamma + \varepsilon (1, \ldots, 1)$, and then to $\sigma$. This path stays in $\lvert \Omega \rvert^*$.
:::

## Laurent series

For $\nu \in \mathbb{Z}^n$ let $z^\nu = z_1^{\nu_1} \cdots z_n^{\nu_n}$, where a factor with $\nu_j = 0$ is 1 also for $z_j = 0$.

::: theorem thm:hart-laurent (Laurent series on a Reinhardt domain) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be a Reinhardt domain and $f \in \mathcal{O}(\Omega)$.

1. For $\nu \in \mathbb{Z}^n$ the number
$$ c_\nu = \frac{1}{(2\pi i)^n} \int_{T_\rho} \frac{f(\zeta)}{\zeta_1^{\nu_1 + 1} \cdots \zeta_n^{\nu_n + 1}} \, d\zeta_1 \cdots d\zeta_n $$ {#eq:hart-laurent}
is the same for all $\rho \in \lvert \Omega \rvert^*$.
2. If $\Omega$ contains a point with $z_j = 0$, then $c_\nu = 0$ for all $\nu$ with $\nu_j < 0$.
3. We have $f(z) = \sum_\nu c_\nu z^\nu$ for all $z \in \Omega$, where the sum is over the $\nu$ with $c_\nu \ne 0$. The series converges normally on each compact subset of $\Omega$.
4. If $\sum_\nu b_\nu z^\nu$ converges to $f$ normally on $T_\rho$ for one $\rho \in \lvert \Omega \rvert^*$, then $b_\nu = c_\nu$ for all $\nu$.
:::

::: proof
*Part 1.* Let $\rho \in \lvert \Omega \rvert^*$, and choose a closed box $Q \subset \lvert \Omega \rvert^*$ with $\rho$ inside. Change one radius $\rho_j$ within $Q$ and keep the other radii. The integral over the torus is an iterated integral in any order (@thm:fub-fubini), so we can integrate over $\zeta_j$ first. For fixed $\zeta_k$ with $k \ne j$ the integrand is a holomorphic function of $\zeta_j$ on an annulus. By @thm:laur-laurent its integral over $\lvert \zeta_j \rvert = \rho_j$ does not change. So $c_\nu$ is constant on $Q$, one radius after the other. A function that is locally constant on a connected set is constant, and $\lvert \Omega \rvert^*$ is connected by @lem:hart-tori.

*Part 2.* Let $a \in \Omega$ with $a_j = 0$ and $\nu_j < 0$. By the proof of @lem:hart-tori there are $\varepsilon > 0$ and numbers $\rho_k > 0$ for $k \ne j$ such that $\lvert \Omega \rvert$ contains all points with these $\rho_k$ and $0 \le \rho_j \le \varepsilon$. These tori lie in a compact subset of $\Omega$. Let $M$ be the maximum of $\lvert f \rvert$ on it. Then @eq:hart-laurent gives
$$ \lvert c_\nu \rvert \le M \rho_1^{-\nu_1} \cdots \rho_n^{-\nu_n} . $$ {#eq:hart-laurent-estimate}
Here $\rho_j^{-\nu_j} \to 0$ for $\rho_j \to 0$, and $c_\nu$ does not depend on $\rho_j$. So $c_\nu = 0$.

*Part 3, convergence.* Let $a \in \Omega$. We find a neighborhood of $a$ on which the convergence is normal. Each compact set is covered by finitely many of them. Choose $\delta > 0$ such that $2\delta < \lvert a_j \rvert$ for all $j$ with $a_j \ne 0$, and such that
$$ A = \{ z : \bigl\lvert \lvert z_j \rvert - \lvert a_j \rvert \bigr\rvert \le 2\delta \text{ for all } j \} $$
is a subset of $\Omega$. The set $A$ is a product of closed annuli and discs. It is compact, so $\lvert f \rvert \le M$ on $A$ for some $M$. Let $\nu$ be an index with $c_\nu \ne 0$. By part 2, $\nu_j \ge 0$ if $a_j = 0$. Put $\rho_j = \lvert a_j \rvert + 2\delta$ if $\nu_j \ge 0$, and $\rho_j = \lvert a_j \rvert - 2\delta$ if $\nu_j < 0$. Then $T_\rho \subseteq A$. Now let $z$ satisfy $\bigl\lvert \lvert z_j \rvert - \lvert a_j \rvert \bigr\rvert < \delta$ for all $j$. By @eq:hart-laurent-estimate
$$ \lvert c_\nu z^\nu \rvert \le M \prod_{j=1}^n \Bigl( \frac{\lvert z_j \rvert}{\rho_j} \Bigr)^{\nu_j} \le M \prod_{j=1}^n q_j^{\lvert \nu_j \rvert} . $$ {#eq:hart-normal}
Here $q_j < 1$ is the larger one of $\frac{\lvert a_j \rvert + \delta}{\lvert a_j \rvert + 2\delta}$ and, for $a_j \ne 0$, $\frac{\lvert a_j \rvert - 2\delta}{\lvert a_j \rvert - \delta}$. The sum of $\prod q_j^{\lvert \nu_j \rvert}$ over $\mathbb{Z}^n$ is a product of convergent series.

*Part 4.* Insert the series $\sum b_\nu \zeta^\nu$ for $f$ into @eq:hart-laurent and integrate term by term. The integral of $\zeta_j^{k - 1}$ over a circle with center 0 is $2\pi i$ for $k = 0$ and 0 for other integers $k$. So $c_\nu = b_\nu$.

*Part 3, the sum is $f$.* Let $s$ be the sum of the series. Each term with $c_\nu \ne 0$ is holomorphic on $\Omega$ by part 2, so $s \in \mathcal{O}(\Omega)$ by @thm:hsev-weierstrass. By part 4 all coefficients @eq:hart-laurent of $g = f - s$ are 0. We claim that $g = 0$ on a product $A' = A_1 \times \cdots \times A_n \subseteq \Omega$ of open annuli with center 0. Then $g = 0$ on $\Omega$ by @thm:hsev-identity.

The claim is proved by induction on $n$. For $n = 1$ it is @thm:laur-laurent. For $n \ge 2$ fix $z' \in A_1 \times \cdots \times A_{n-1}$ and expand in $w = z_n$:
$$ g(z', w) = \sum_{k \in \mathbb{Z}} g_k(z') w^k , \qquad g_k(z') = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = \rho_n} \frac{g(z', \zeta)}{\zeta^{k + 1}} \, d\zeta . $$
As in the proof of @thm:hart-figure each $g_k$ is holomorphic. Its Laurent coefficients are the coefficients @eq:hart-laurent of $g$ with $\nu_n = k$, so they are 0. By induction $g_k = 0$ for all $k$, and $g = 0$ on $A'$.
:::

Part 2 already extends functions. If $\Omega$ meets each plane $z_j = 0$, then the Laurent series is a power series. A power series that converges at a point with all coordinates different from 0 converges on a polydisc, by @lem:hart-abel below.

## Where a power series converges

For several variables the order of the terms is not fixed, so *convergence* of $\sum_\nu c_\nu z^\nu$ at $z$ means $\sum_\nu \lvert c_\nu z^\nu \rvert < \infty$. The *domain of convergence* of a power series is the interior of the set of all points where it converges. It may be empty.

::: lemma lem:hart-abel (Abel's lemma) {lean="none: Mathlib has only the case of one variable"}
Let $\rho_j > 0$ and $\lvert c_\nu \rvert \rho^\nu \le M$ for all $\nu$. Then $\sum_\nu c_\nu z^\nu$ converges normally on each compact subset of $P(0, \rho)$.
:::

::: proof
A compact subset lies in $\overline{P}(0, q\rho)$ for some $q < 1$. There $\lvert c_\nu z^\nu \rvert \le M q^{\lvert \nu \rvert}$, and $\sum_\nu q^{\lvert \nu \rvert} = (1 - q)^{-n}$ by @eq:hsev-geometric.
:::

A Reinhardt domain has a second picture. Let
$$ \log \lvert \Omega \rvert = \{ (\log \rho_1, \ldots, \log \rho_n) : \rho \in \lvert \Omega \rvert^* \} \subseteq \mathbb{R}^n . $$ {#eq:hart-log}

::: definition def:hart-log-convex (Logarithmic convexity) {lean="none: not in Mathlib"}
A Reinhardt domain $\Omega$ is a **logarithmically convex Reinhardt domain** if the set $\log \lvert \Omega \rvert$ is convex.
:::

Points with $z_j = 0$ are not in this picture, since $\log 0 = -\infty$. For a complete domain nothing is lost: by @lem:hart-tori it is the union of the polydiscs $P(0, \rho)$ with $\rho \in \lvert \Omega \rvert^*$.

::: proposition prop:hart-log-convex (Domains of convergence) {lean="none: not in Mathlib"}
Let $G$ be the domain of convergence of a power series $\sum_\nu c_\nu z^\nu$, and let $G$ be not empty. Then $G$ is a complete, logarithmically convex Reinhardt domain. The series converges normally on each compact subset of $G$, so its sum is holomorphic on $G$.
:::

::: proof
Let $a \in G$. Since $G$ is open, it contains a point $b$ with $\lvert b_j \rvert > \lvert a_j \rvert$ for all $j$. The terms of a convergent series are bounded, so by @lem:hart-abel the series converges on $P(0, \rho)$ with $\rho_j = \lvert b_j \rvert$. This polydisc is open, so it lies in $G$. It contains $a$. So $G$ is a union of polydiscs with center 0. This makes $G$ connected, a Reinhardt domain, and complete. A compact subset of $G$ is covered by finitely many polydiscs $P(0, q \rho)$ with $q < 1$ and $P(0, \rho)$ of this kind, and the convergence is normal on each of them.

Let $\rho, \sigma \in \lvert G \rvert^*$ and $0 < t < 1$. By @lem:hart-tori there are larger $\tilde\rho, \tilde\sigma \in \lvert G \rvert^*$ in the sense that $\tilde\rho_j > \rho_j$ and $\tilde\sigma_j > \sigma_j$ for all $j$. Let $M$ be a bound for all $\lvert c_\nu \rvert \tilde\rho^\nu$ and $\lvert c_\nu \rvert \tilde\sigma^\nu$. Put $\tau_j = \tilde\rho_j^{1-t} \tilde\sigma_j^t$. Then
$$ \lvert c_\nu \rvert \tau^\nu = \bigl( \lvert c_\nu \rvert \tilde\rho^\nu \bigr)^{1-t} \bigl( \lvert c_\nu \rvert \tilde\sigma^\nu \bigr)^t \le M . $$ {#eq:hart-hoelder}
By @lem:hart-abel $P(0, \tau) \subseteq G$. The point with the coordinates $\rho_j^{1-t} \sigma_j^t < \tau_j$ lies in $P(0, \tau)$. Its logarithms are $(1 - t) \log \rho_j + t \log \sigma_j$, so $\log \lvert G \rvert$ is convex.
:::

## The hull

::: theorem thm:hart-reinhardt (Extension from a Reinhardt domain) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be a Reinhardt domain that contains, for each $j$, a point with $z_j = 0$. Let $\hat L \subseteq \mathbb{R}^n$ be the set of all points $s - h$, where $s$ is in the convex hull of $\log \lvert \Omega \rvert$ and $h \in [0, \infty)^n$, and put
$$ \hat\Omega = \{ z \in \mathbb{C}^n : \text{there is } s \in \hat L \text{ with } \lvert z_j \rvert < e^{s_j} \text{ for all } j \} . $$ {#eq:hart-hull}

1. $\hat\Omega$ is a complete, logarithmically convex Reinhardt domain that contains $\Omega$, and it lies in each other domain of this kind that contains $\Omega$.
2. Each $f \in \mathcal{O}(\Omega)$ has exactly one extension $F \in \mathcal{O}(\hat\Omega)$. It is the sum of the Laurent series of $f$, which has only terms with $\nu_j \ge 0$ for all $j$.
:::

::: proof
*Part 1.* The convex hull of the open set $\log \lvert \Omega \rvert$ is open, so $\hat L$ is open. It is also convex, and it contains each point that lies below one of its points in all coordinates. The set $\hat\Omega$ is a union of polydiscs with center 0, so it is a complete Reinhardt domain. A point $s \in \hat L$ has a larger point $s + \varepsilon (1, \ldots, 1)$ in $\hat L$. So $\log \lvert \hat\Omega \rvert = \hat L$, and $\hat\Omega$ is logarithmically convex. By @lem:hart-tori each $z \in \Omega$ has a $\rho \in \lvert \Omega \rvert^*$ with $\rho_j > \lvert z_j \rvert$ for all $j$, so $z \in \hat\Omega$.

Let $G \supseteq \Omega$ be complete and logarithmically convex. Then $\log \lvert G \rvert$ is convex and contains $\log \lvert \Omega \rvert$. It contains with a point all points below it, because $G$ is complete. So $\hat L \subseteq \log \lvert G \rvert$. If $\lvert z_j \rvert < e^{s_j}$ for all $j$ with $s \in \hat L$, then $z \in G$, again since $G$ is complete.

*Part 2.* By part 2 of @thm:hart-laurent the Laurent series of $f$ is a power series, and by part 3 it converges on $\Omega$. So its domain of convergence $G$ contains $\Omega$. By @prop:hart-log-convex and part 1 it contains $\hat\Omega$, and the sum $F$ is holomorphic there. By part 3 of @thm:hart-laurent $F = f$ on $\Omega$. The extension is unique by @thm:hsev-identity.
:::

For the Hartogs figure $\log \lvert H \rvert$ is an L-shaped set in the quarter plane $s, t < 0$, and $\hat H = \Delta^2$. Section 3.7 shows that one cannot go further than $\hat\Omega$.

::: example ex:hart-bidiscs (Two bidiscs)
Let $\Omega = \{ \lvert z \rvert < 1, \lvert w \rvert < 2 \} \cup \{ \lvert z \rvert < 2, \lvert w \rvert < 1 \}$. With $s = \log \lvert z \rvert$ and $t = \log \lvert w \rvert$ the set $\log \lvert \Omega \rvert$ is the union of the two quarter planes with the corners $(0, \log 2)$ and $(\log 2, 0)$. The line through the two corners is $s + t = \log 2$. So the convex hull is given by $s < \log 2$, $t < \log 2$ and $s + t < \log 2$, and
$$ \hat\Omega = \{ \lvert z \rvert < 2 , \ \lvert w \rvert < 2 , \ \lvert zw \rvert < 2 \} . $$
@fig:hart-log shows both pictures. The volume of $\Omega$ is $4\pi^2 + 4\pi^2 - \pi^2 = 7\pi^2 \approx 69.09$. For $\hat\Omega$ the limit for $\lvert w \rvert$ is 2 if $\lvert z \rvert \le 1$, and $\frac{2}{\lvert z \rvert}$ after that. By @eq:hsev-volume
$$ \lambda(\hat\Omega) = 4\pi^2 \Bigl( \int_0^1 \rho \cdot \frac{2^2}{2} \, d\rho + \int_1^2 \rho \cdot \frac{4}{2 \rho^2} \, d\rho \Bigr) = 4\pi^2 (1 + 2 \log 2) \approx 94.21 . $$
So each holomorphic function on $\Omega$ extends to a set whose volume is 36 percent larger.
:::

::: figure fig:hart-log {fig=n15-hart-log width=0.95 panels=2}
The two bidiscs of @ex:hart-bidiscs and the hull. Left: in the plane of $\lvert z \rvert$ and $\lvert w \rvert$ the new part lies below the curve $\lvert zw \rvert = 2$. Right: in the plane of the logarithms this curve is a line, and the hull is convex.
:::

::: check chk:hart-reinhardt
1. Is $\{ (z, w) : \lvert z - 1 \rvert < 2 , \lvert w \rvert < 1 \}$ a Reinhardt domain?
2. The function $\frac1z + zw$ is given on $\{ 0 < \lvert z \rvert < 1 , \lvert w \rvert < 1 \}$. What are its Laurent coefficients? Which hypothesis of @thm:hart-reinhardt fails?
3. Let $c_\nu = 1$ for all $\nu = (k, k)$ and $c_\nu = 0$ for the other $\nu \in \mathbb{Z}^2$ with $\nu \ge 0$. What is the domain of convergence, and what is $\log \lvert G \rvert$?
:::
