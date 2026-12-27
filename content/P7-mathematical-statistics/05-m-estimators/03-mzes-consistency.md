---
title: Consistency
---

When does the estimator converge to the target? The criterion converges at each point by the law of large numbers. For its highest point we need more.

## Uniform convergence

::: theorem thm:mzes-argmax (Convergence of the highest point) {lean="none: Mathlib has convergence in measure, but no theorem on estimators"}
Let $M_n$ be random functions on a metric space $(\Theta, d)$, let $M \colon \Theta \to \mathbb{R}$ be a function and $\theta_0 \in \Theta$. Suppose that $\sup_\theta \lvert M_n(\theta) - M(\theta) \rvert \to 0$ in probability, and that $\theta_0$ is a *separated maximum* of $M$: for each $\varepsilon > 0$
$$ \sup \{ M(\theta) : d(\theta, \theta_0) \ge \varepsilon \} < M(\theta_0) . $$ {#eq:mzes-separated}
If $M_n(\hat\theta_n) \ge M_n(\theta_0) - o_P(1)$, then $\hat\theta_n \to \theta_0$ in probability.
:::

::: proof
Let $\Delta_n = \sup_\theta \lvert M_n - M \rvert$, and let $R_n \ge 0$ be the error in the last condition. Then
$$ M(\hat\theta_n) \ge M_n(\hat\theta_n) - \Delta_n \ge M_n(\theta_0) - R_n - \Delta_n \ge M(\theta_0) - R_n - 2 \Delta_n . $$
Let $\varepsilon > 0$, and let $\eta > 0$ be the difference of the two sides of @eq:mzes-separated. If $d(\hat\theta_n, \theta_0) \ge \varepsilon$, then $M(\hat\theta_n) \le M(\theta_0) - \eta$, so $R_n + 2 \Delta_n \ge \eta$. The chance of this goes to $0$.
:::

::: figure fig:mzes-argmax {fig=p7-mzes-argmax width=0.8}
A limit function $M$ (thick) with a separated maximum at $\theta_0 = 0$, and three functions $M_n$ (thin) inside a band around $M$. The marked points are the highest points of the $M_n$. They lie where the upper edge of the band is above the highest point of its lower edge (horizontal line).
:::

A unique maximum is separated if $\Theta$ is compact and $M$ is upper semicontinuous, that is, $\limsup_{\theta' \to \theta} M(\theta') \le M(\theta)$. On the compact set $\{d(\theta, \theta_0) \ge \varepsilon\}$ such a function has a largest value, and it is less than $M(\theta_0)$. On a set that is not compact a unique maximum need not be separated, and the estimator can run away to infinity (@exr:mzes-runaway).

## Wald's theorem

Uniform convergence is more than we need. It is enough that $P_n m_\theta$ is not too large away from the target. Abraham Wald used this for maximum likelihood [@wald1949].

::: theorem thm:mzes-wald (Consistency on a compact set) {lean="none: Mathlib has no theorem on the consistency of estimators"}
Let $\Theta$ be a compact metric space. Suppose:

1. for $P$-almost every $x$ the map $\theta \mapsto m_\theta(x) \in [-\infty, \infty)$ is upper semicontinuous;
2. for each $\theta$ and each small $r > 0$ the function $m_\theta^r = \sup \{ m_{\theta'} : d(\theta', \theta) < r \}$ is measurable, and its positive part has a finite mean under $P$;
3. $P m_\theta > -\infty$ for some $\theta$.

Then the set $\Theta_0$ of the maximum points of $\theta \mapsto P m_\theta$ is compact and not empty. If $P_n m_{\hat\theta_n} \ge P_n m_{\theta_0} - o_P(1)$ for some $\theta_0 \in \Theta_0$, then $d(\hat\theta_n, \Theta_0) \to 0$ in probability.
:::

This is **Wald's consistency theorem**. The value $P m_\theta = -\infty$ is allowed. The supremum in condition 2 is measurable if $\theta \mapsto m_\theta(x)$ is continuous for every $x$, since then a countable dense set of points gives the same supremum.

::: proof
*The limit function.* Let $M(\theta) = P m_\theta$. For $r \to 0$ the functions $m_\theta^r$ decrease to $m_\theta$ almost surely, by condition 1. They have a common integrable upper bound $g$. Monotone convergence for $g - m_\theta^r$ gives $P m_\theta^r \to M(\theta)$, also if the limit is $-\infty$. For $d(\theta', \theta) < r$ we have $M(\theta') \le P m_\theta^r$. So $M$ is upper semicontinuous. On a compact set it has a largest value $M_0$. It is finite by conditions 2 and 3. The set $\Theta_0 = \{M \ge M_0\}$ is closed.

*Away from the target.* Let $\varepsilon > 0$ and $B = \{\theta : d(\theta, \Theta_0) \ge \varepsilon\}$. If $B$ is empty, there is nothing to prove. For each $\theta \in B$ we have $M(\theta) < M_0$, so there is $r > 0$ with $P m_\theta^r < M_0$. Finitely many of these balls cover the compact set $B$. Let $f_1, \ldots, f_J$ be their functions $m_\theta^r$. Then
$$ \sup_{\theta \in B} P_n m_\theta \le \max_{j \le J} P_n f_j . $$
There are $c$ and $\eta > 0$ with $P \max(f_j, -c) < M_0 - 2 \eta$ for all $j$, by monotone convergence again. The functions $\max(f_j, -c)$ are integrable. By the law of large numbers the right side is less than $M_0 - \eta$ with a chance that goes to $1$.

*Conclusion.* The function $m_{\theta_0}$ is integrable, so $P_n m_{\theta_0} \to M_0$. Hence $P_n m_{\hat\theta_n} \ge M_0 - \eta$ with a chance that goes to $1$, and then $\hat\theta_n \notin B$ up to an event whose chance goes to $0$.
:::

For maximum likelihood let $P = P_{\theta_0}$. The mean of $\ln p_\theta$ may not exist. So we take the criterion $m_\theta = \ln (p_\theta / p_{\theta_0})$, which has the same maximum points in $\theta$. Its positive part is at most $p_\theta / p_{\theta_0}$, so it has a finite mean, and
$$ P_{\theta_0} \ln \frac{p_\theta}{p_{\theta_0}} = - D(P_{\theta_0} \Vert P_\theta) \le 0 . $$ {#eq:mzes-likelihood-target}
If this is $0$, then $\rho(P_{\theta_0}, P_\theta) \ge 1$ by @prop:umpt-affinity-bounds, so the two laws are equal. In an identifiable model $\theta_0$ is therefore the only maximum point. So maximum likelihood estimators converge if $\Theta$ is compact and conditions 1 and 2 hold.

::: example ex:mzes-cauchy-consistent (The center of a Cauchy law on the whole line)
Let $p_\theta(x) = \frac{1}{\pi (1 + (x - \theta)^2)}$ and $\theta_0 = 0$. The line is not compact, so we add the points $\pm\infty$, with the distance $\lvert \arctan \theta - \arctan \theta' \rvert$. Then
$$ m_\theta(x) = \ln \frac{1 + x^2}{1 + (x - \theta)^2} , \qquad m_{\pm\infty}(x) = -\infty , $$
is continuous in $\theta$ on $[-\infty, \infty]$. It is at most $\ln(1 + x^2)$, which has the mean $2 \ln 2$. Here $P m_\theta = -\ln(1 + \frac{\theta^2}{4})$. The only maximum is at $0$, so the maximum likelihood estimator is consistent. For another $\theta_0$ shift the data.
:::

## Convex criteria

For a convex loss we need no compact set and no bound. A convex function that is higher on a sphere than in its center stays higher outside. And for convex functions convergence at each point is already uniform on compact sets.

::: lemma lem:mzes-convexity (Convex functions converge uniformly) {lean="none: Mathlib has continuity of convex functions, but not this lemma for random ones"}
Let $\Omega \subseteq \mathbb{R}^k$ be open and convex. Let $M_n$ be random functions on $\Omega$ with real values that are convex, and let $M_n(\theta) \to M(\theta) \in \mathbb{R}$ in probability for each $\theta \in \Omega$. Then $M$ is convex, and $\sup_C \lvert M_n - M \rvert \to 0$ in probability for each compact $C \subset \Omega$.
:::

::: proof
The inequality of convexity for three points holds for $M_n$, and so for the limits.

*Reduction to fixed functions.* It is enough that each subsequence has a further subsequence along which the supremum goes to $0$ almost surely. Let $D$ be the set of the rational points of $\Omega$. It is countable. For one point a further subsequence of $M_n(\theta)$ converges almost surely (@prop:lsp-riesz-subsequence). By a diagonal argument one subsequence serves for all points of $D$. So let $f_n$ be fixed convex functions with $f_n \to M$ on $D$. We show that $f_n \to M$ uniformly on $C$.

*Bounds.* Finitely many cubes $Q_j'$ cover $C$, where $Q_j'$ has a center $c_j \in D$ and the rational half side $r_j$, and the cube $Q_j$ with the same center and the half side $2 r_j$ lies in $\Omega$. A point of $Q_j$ is a convex combination of the corners of $Q_j$. The values of $f_n$ at the corners converge, so $f_n \le b$ on $Q_j$ with a number $b$ for all $n$. With $\theta$ also $2 c_j - \theta$ lies in $Q_j$, and by convexity $f_n(\theta) \ge 2 f_n(c_j) - f_n(2 c_j - \theta) \ge 2 f_n(c_j) - b$. So $\lvert f_n \rvert \le b'$ on all $Q_j$ for all $n$.

*Slopes.* Let $\theta \ne \theta'$ be in $Q_j'$. Extend the segment from $\theta$ to $\theta'$ beyond $\theta'$ by the length $r_j$. The end $\theta''$ lies in $Q_j$. Along the segment the slopes of a convex function grow, so
$$ f_n(\theta') - f_n(\theta) \le \frac{\lvert \theta' - \theta \rvert}{\lvert \theta'' - \theta \rvert} \big( f_n(\theta'') - f_n(\theta) \big) \le \frac{2 b'}{r_j} \, \lvert \theta' - \theta \rvert . $$
The points can change roles. So all $f_n$ have a common Lipschitz constant $L$ on all $Q_j'$. The same proof works for $M$, and we take $L$ large enough for $M$ too.

*Conclusion.* For $\varepsilon > 0$ choose a finite set $E \subset D$ such that each point of each $Q_j'$ has a distance of at most $\varepsilon$ to a point of $E$ in the same cube. Then $\sup_C \lvert f_n - M \rvert \le 2 L \varepsilon + \max_E \lvert f_n - M \rvert$, and the last term goes to $0$.
:::

::: theorem thm:mzes-convex (Consistency for a convex criterion) {lean="none: Mathlib has no theorem on the consistency of estimators"}
Let $M_n$, $M$ and $\Omega$ be as in @lem:mzes-convexity, and let $M$ have exactly one lowest point $\theta_0 \in \Omega$.

1. With a chance that goes to $1$ the function $M_n$ has a lowest point in $\Omega$. There are measurable $\hat\theta_n$ with $M_n(\hat\theta_n) \le \inf M_n + \frac1n$ on these events.
2. If measurable $\hat\theta_n$ satisfy $M_n(\hat\theta_n) \le \inf M_n + o_P(1)$, then $\hat\theta_n \to \theta_0$ in probability.
:::

::: proof
Let $\varepsilon > 0$ be so small that the closed ball $B$ around $\theta_0$ with the radius $\varepsilon$ lies in $\Omega$. The function $M$ is continuous, so $\eta = \min_{\partial B} M - M(\theta_0) > 0$. By @lem:mzes-convexity the event $A_n = \{\sup_B \lvert M_n - M \rvert \le \eta/3\}$ has a chance that goes to $1$. On $A_n$ each $h \in \partial B$ has $M_n(h) - M_n(\theta_0) \ge \eta/3$.

Let $\theta \in \Omega$ lie outside $B$. The segment from $\theta_0$ to $\theta$ meets $\partial B$ in a point $h = (1 - t) \theta_0 + t \theta$ with $0 < t < 1$. Convexity gives $M_n(h) \le (1 - t) M_n(\theta_0) + t M_n(\theta)$, so on $A_n$
$$ M_n(\theta) - M_n(\theta_0) \ge \tfrac1t \big( M_n(h) - M_n(\theta_0) \big) \ge \tfrac\eta3 . $$ {#eq:mzes-cone}

So on $A_n$ the least value over $B$ is the least value over $\Omega$, and the continuous function $M_n$ has a lowest point in $B$. Each point outside $B$ is higher than the infimum by at least $\eta/3$. This proves part 2 and the first half of part 1. For the choice in part 1 number the rational points of $\Omega$. Let $\hat\theta_n$ be the first one with $M_n(\hat\theta_n) \le \max(\inf M_n, -n) + \frac1n$.
:::

::: example ex:mzes-median-consistent (The median needs no moments)
Let $\rho_\theta(x) = \lvert x - \theta \rvert - \lvert x \rvert$. The second term does not change the lowest points, and now $\lvert \rho_\theta \rvert \le \lvert \theta \rvert$. So $P \rho_\theta$ is finite for every law $P$, also for the Cauchy law. The right derivative of $\theta \mapsto P \rho_\theta$ is $2 F(\theta) - 1$, where $F$ is the distribution function of $P$. If the median $\theta_0$ of $P$ is unique, it is the only lowest point. By @thm:mzes-convex the sample median converges to $\theta_0$ in probability.
:::

::: check chk:mzes-consistency
1. Let $M(\theta) = -\theta^2/(1 + \theta^4)$ on $\mathbb{R}$. Is the maximum at $0$ separated?
2. In @ex:mzes-cauchy-consistent, which conditions of @thm:mzes-wald fail if we use $\Theta = \mathbb{R}$ without the two points?
3. Let $P$ give the points $0$ and $1$ the chance $\frac12$ each. What does @thm:mzes-wald say about the sample median, if $\Theta = [-1, 2]$?
:::
