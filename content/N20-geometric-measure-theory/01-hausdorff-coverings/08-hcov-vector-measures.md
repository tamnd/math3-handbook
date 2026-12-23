---
title: Vector measures and their limits
---

A force has a size and a direction, and so has the derivative of a function. This section adds a direction to a Radon measure. The aim is compactness: from a bounded sequence of such measures we can choose a convergent part. Chapters 6, 8 and 10 begin with this step.

## Measures with a direction

::: definition def:hcov-vector-measure (Vector Radon measure)
Let $\Omega \subset \mathbb{R}^n$ be open. A **vector Radon measure** on $\Omega$ with values in $\mathbb{R}^N$ is a map $\nu$ that gives each Borel set $B$ with compact closure in $\Omega$ a vector $\nu(B) \in \mathbb{R}^N$. If $B$ is the union of disjoint Borel sets $B_1, B_2, \dots$, then $\nu(B) = \sum_j \nu(B_j)$. Its *total variation* is the function
$$ |\nu|(B) = \sup \sum_j |\nu(B_j)| $$ {#eq:hcov-variation}
of the Borel sets $B \subset \Omega$. The supremum is over all countable families of disjoint Borel sets $B_j \subset B$ with compact closure in $\Omega$.
:::

For example, $\nu(B) = \int_B g \, dx$ is a vector Radon measure if $\int_K |g| \, dx < \infty$ for every compact $K \subset \Omega$. We allow $|\nu|(\Omega) = \infty$. This is why $\nu(B)$ is defined for small sets only: for $g(x) = \operatorname{sign} x$ on the line there is no value $\nu(\mathbb{R})$.

::: proposition prop:hcov-polar (Polar form)
Let $\nu$ be a vector Radon measure on $\Omega$. Then $|\nu|$ is a Radon measure, and there is a Borel function $\sigma \colon \Omega \to \mathbb{R}^N$ with $|\sigma| = 1$ and
$$ \nu(B) = \int_B \sigma \, d|\nu| $$ {#eq:hcov-polar}
for every Borel set $B$ with compact closure in $\Omega$. Two such functions are equal $|\nu|$-almost everywhere.
:::

::: proof
First let $\Omega' \subset \Omega$ be open with compact closure in $\Omega$. The components $\nu^1, \dots, \nu^N$ are finite signed measures on $\Omega'$. Let $\lambda$ be the sum of their variations (@thm:radn-jordan). It is a finite measure, and by @thm:radn-radon-nikodym there is a Borel function $g$ with $\nu(B) = \int_B g \, d\lambda$ and $\int_{\Omega'} |g| \, d\lambda < \infty$. We claim that $|\nu|(B) = \int_B |g| \, d\lambda$ for every Borel set $B \subset \Omega'$. The inequality $\le$ is clear from $|\nu(B_j)| \le \int_{B_j} |g| \, d\lambda$. For the other one let $\varepsilon > 0$, and divide $\mathbb{R}^N$ into countably many Borel sets $Q_j$ with diameters at most $\varepsilon$. On $B_j = B \cap g^{-1}(Q_j)$ the function $g$ differs from a constant $q_j \in Q_j$ by at most $\varepsilon$. So
$$ |\nu(B_j)| \ge |q_j| \, \lambda(B_j) - \varepsilon \lambda(B_j) \ge \int_{B_j} |g| \, d\lambda - 2 \varepsilon \lambda(B_j) . $$
Add over $j$ and let $\varepsilon \to 0$. So $|\nu|$ is a finite measure on $\Omega'$, and $\sigma = g / |g|$ has the property @eq:hcov-polar. On the null set $\{ g = 0 \}$ of $|\nu|$ let $\sigma$ be a fixed unit vector.

Now let $\Omega_1 \subset \Omega_2 \subset \dots$ be open sets of this kind with the union $\Omega$, and let $R_m = \Omega_m \setminus \Omega_{m-1}$ with $\Omega_0 = \varnothing$. If we cut a set $B_j$ in @eq:hcov-variation along the $R_m$, the sum does not decrease. So $|\nu|(B) = \sum_m |\nu|(B \cap R_m)$, and $|\nu|$ is a Radon measure. On $R_m$ take the function $\sigma$ of $\Omega_m$. If $\sigma'$ is a second function, then $\int_B (\sigma - \sigma') \, d|\nu| = 0$ for all $B$, so $\sigma = \sigma'$ almost everywhere.
:::

For $\varphi \in C_c(\Omega; \mathbb{R}^N)$, a continuous map with compact support, let $\int \varphi \cdot d\nu = \int \varphi \cdot \sigma \, d|\nu|$. This is a linear function of $\varphi$, and it is at most $\sup |\varphi| \cdot |\nu|(\operatorname{supp} \varphi)$.

## Every bounded functional is a measure

::: theorem thm:hcov-vector-riesz (Representation by a vector measure)
Let $L \colon C_c(\Omega; \mathbb{R}^N) \to \mathbb{R}$ be linear. Suppose that for each compact $K \subset \Omega$ there is a number $C_K$ with $|L(\varphi)| \le C_K \sup |\varphi|$ for all $\varphi$ with support in $K$. Then there is exactly one vector Radon measure $\nu$ with $L(\varphi) = \int \varphi \cdot d\nu$ for all $\varphi$. For every open set $V \subset \Omega$
$$ |\nu|(V) = \sup \big\{ L(\varphi) : \varphi \in C_c(V; \mathbb{R}^N) , \ |\varphi| \le 1 \big\} . $$ {#eq:hcov-variation-sup}
:::

::: proof
*Step 1: a measure for the size.* For $f \in C_c(\Omega)$ with $f \ge 0$ let
$$ \lambda(f) = \sup \{ L(\varphi) : \varphi \in C_c(\Omega; \mathbb{R}^N) , \ |\varphi| \le f \} . $$
This is finite, since all these $\varphi$ have their support in $\operatorname{supp} f$. We have $\lambda(cf) = c \lambda(f)$ for $c \ge 0$. We claim $\lambda(f_1 + f_2) = \lambda(f_1) + \lambda(f_2)$. The inequality $\ge$ holds because $|\varphi_i| \le f_i$ gives $|\varphi_1 + \varphi_2| \le f_1 + f_2$. Conversely let $|\varphi| \le f_1 + f_2$. Put $\varphi_i = f_i \varphi / (f_1 + f_2)$ where the denominator is not $0$, and $\varphi_i = 0$ elsewhere. These maps are continuous because $|\varphi_i| \le |\varphi|$, and $|\varphi_i| \le f_i$. So $L(\varphi) = L(\varphi_1) + L(\varphi_2) \le \lambda(f_1) + \lambda(f_2)$.

*Step 2: the representation.* For a unit vector $e_\alpha$ of $\mathbb{R}^N$ let $\Lambda_\alpha(f) = \lambda(f) + L(f e_\alpha)$. This is at least $0$, since $|-f e_\alpha| \le f$. Both $\lambda$ and $\Lambda_\alpha$ are additive on nonnegative functions. So they extend to positive linear functionals on $C_c(\Omega)$ by $f = f^+ - f^-$. By @thm:rmk-riesz there are Radon measures $\mu$ and $\mu_\alpha$ with $\lambda(f) = \int f \, d\mu$ and $\Lambda_\alpha(f) = \int f \, d\mu_\alpha$. Let $\nu$ have the components $\nu^\alpha = \mu_\alpha - \mu$. For $\varphi = \sum_\alpha \varphi^\alpha e_\alpha$ we get $L(\varphi) = \sum_\alpha \int \varphi^\alpha \, d\nu^\alpha = \int \varphi \cdot d\nu$.

*Step 3: the formula.* The inequality $\ge$ in @eq:hcov-variation-sup follows from $\varphi \cdot \sigma \le 1$. For the other one let $K \subset V$ be compact, let $V' \supset K$ be open with compact closure in $V$, and let $\varepsilon > 0$. By @thm:rmk-cc-dense there is a $\psi \in C_c(V'; \mathbb{R}^N)$ with $\int_{V'} |\psi - 1_K \sigma| \, d|\nu| < \varepsilon$. Let $\varphi = \psi / \max(1, |\psi|)$. This is the nearest point of the closed unit ball to $\psi$. The map to the nearest point does not increase distances, and $1_K \sigma$ has its values in the ball. So also $\int_{V'} |\varphi - 1_K \sigma| \, d|\nu| < \varepsilon$, and
$$ L(\varphi) = \int_{V'} \varphi \cdot \sigma \, d|\nu| \ge \int_K \sigma \cdot \sigma \, d|\nu| - \varepsilon = |\nu|(K) - \varepsilon . $$
Let $\varepsilon \to 0$ and take the supremum over $K$. The measure $|\nu|$ is regular, so this gives $|\nu|(V)$.

*Step 4: uniqueness.* If $\nu$ and $\nu'$ both represent $L$, then $\nu - \nu'$ represents $0$. By step 3 its total variation is $0$.
:::

## Weak-star limits

::: definition def:hcov-weak-star (Weak-star convergence)
Let $\nu_j$ and $\nu$ be vector Radon measures on $\Omega$ with values in $\mathbb{R}^N$. The **weak-star convergence of measures** $\nu_j \to \nu$ means that
$$ \lim_{j \to \infty} \int \varphi \cdot d\nu_j = \int \varphi \cdot d\nu \qquad \text{for all } \varphi \in C_c(\Omega; \mathbb{R}^N) . $$ {#eq:hcov-weak-star}
For Radon measures with values in $[0, \infty]$ the condition is the same with $\varphi \in C_c(\Omega)$.
:::

The limit is unique by @thm:hcov-vector-riesz. The weak convergence of N6 in @def:rmk-weak-convergence is stronger, because it tests with all bounded continuous functions. For example, the point masses $\delta_j$ on the line converge to $0$ in the sense of @eq:hcov-weak-star, but not in the sense of N6. Mass can leave to infinity or to the boundary of $\Omega$.

::: theorem thm:hcov-weak-compactness (Compactness)
Let $\nu_j$ be vector Radon measures on $\Omega$ with $\sup_j |\nu_j|(K) < \infty$ for every compact $K \subset \Omega$. Then a subsequence converges weak-star to a vector Radon measure on $\Omega$.
:::

::: proof
Let $K_1 \subset K_2 \subset \dots$ be compact sets such that every compact subset of $\Omega$ lies in some $K_m$. Let $X_m$ be the space of the $\varphi \in C_c(\Omega; \mathbb{R}^N)$ with support in $K_m$, with the norm $\sup |\varphi|$. It is complete. By @cor:sw-separable the space $C(K_m)$ is separable, so $C(K_m; \mathbb{R}^N)$ and its subset $X_m$ are separable. The functionals $\varphi \mapsto \int \varphi \cdot d\nu_j$ on $X_m$ have norms of at most $\sup_j |\nu_j|(K_m)$. By @prop:wtop-sequential a subsequence of them converges at every $\varphi \in X_m$.

Choose such a subsequence for $m = 1$, from it one for $m = 2$, and so on, and take the diagonal sequence. Along it $\int \varphi \cdot d\nu_j$ converges for every $\varphi \in C_c(\Omega; \mathbb{R}^N)$, and the limit $L(\varphi)$ is linear with $|L(\varphi)| \le \sup_j |\nu_j|(K_m) \cdot \sup |\varphi|$ for $\varphi \in X_m$. By @thm:hcov-vector-riesz it is a vector Radon measure.
:::

::: proposition prop:hcov-weak-limits (What survives in the limit)
Let $\nu_j \to \nu$ be weak-star convergent on $\Omega$.

1. The total variation is *lower semicontinuous*: $|\nu|(V) \le \liminf_j |\nu_j|(V)$ for every open $V \subset \Omega$.
2. Let $\mu_j \to \mu$ for Radon measures with values in $[0, \infty]$. Then $\limsup_j \mu_j(K) \le \mu(K)$ for compact $K \subset \Omega$. If $B$ is a Borel set with compact closure in $\Omega$ and $\mu(\partial B) = 0$, then $\mu_j(B) \to \mu(B)$.
3. Suppose that also $|\nu_j| \to \lambda$. Then $|\nu| \le \lambda$. If $B$ is a Borel set with compact closure in $\Omega$ and $\lambda(\partial B) = 0$, then $\nu_j(B) \to \nu(B)$.
:::

::: proof
*Part 1.* Let $\varphi \in C_c(V; \mathbb{R}^N)$ with $|\varphi| \le 1$. Then $\int \varphi \cdot d\nu = \lim_j \int \varphi \cdot d\nu_j \le \liminf_j |\nu_j|(V)$. Take the supremum over $\varphi$ and use @eq:hcov-variation-sup.

*Part 2.* Let $U \supset K$ be open in $\Omega$. By @thm:rmk-urysohn-lch there is an $f \in C_c(U)$ with $0 \le f \le 1$ and $f = 1$ on $K$. So $\limsup_j \mu_j(K) \le \lim_j \int f \, d\mu_j = \int f \, d\mu \le \mu(U)$. Take the infimum over $U$. For $B$ use this for the closure of $B$, and part 1 for its interior. Both have the measure $\mu(B)$.

*Part 3.* Let $V$ be open with compact closure in $\Omega$. By parts 1 and 2, $|\nu|(V) \le \liminf_j |\nu_j|(V) \le \lambda(\overline{V})$. An open set $W$ is a union of increasing open sets $V_i$ with compact closures in $W$, so $|\nu|(W) \le \lambda(W)$. By regularity $|\nu| \le \lambda$ on all Borel sets.

Now let $\varepsilon > 0$. The set $\partial B$ is compact with $\lambda(\partial B) = 0$, so it has an open neighborhood $W$ with compact closure in $\Omega$ and $\lambda(\overline{W}) < \varepsilon$. Let $\chi \in C_c(W)$ with $0 \le \chi \le 1$ and $\chi = 1$ on $\partial B$. The function $f = (1 - \chi) 1_B$ is continuous with compact support, since $1 - \chi$ tends to $0$ at $\partial B$. So $\int f \, d\nu_j \to \int f \, d\nu$, and
$$ |\nu_j(B) - \nu(B)| \le \Big| \int f \, d\nu_j - \int f \, d\nu \Big| + |\nu_j|(W) + |\nu|(W) . $$
By part 2 the upper limit of the right side is at most $\lambda(\overline{W}) + \lambda(W) < 2\varepsilon$.
:::

::: example ex:hcov-oscillation (Mass that cancels)
On the line let $\nu_j = \sin(jx) \, dx$, as in @fig:hcov-oscillation. A shift by $\frac\pi j$ changes the sign of $\sin(jx)$. So for $\varphi \in C_c(\mathbb{R})$
$$ 2 \int \varphi(x) \sin(jx) \, dx = \int \Big( \varphi(x) - \varphi \big( x + \tfrac\pi j \big) \Big) \sin(jx) \, dx \to 0 , $$
because $\varphi$ is uniformly continuous. Hence $\nu_j \to 0$. But $|\nu_j| = |\sin(jx)| \, dx$ converges to $\lambda = \frac2\pi \, dx$, since $\frac2\pi$ is the mean of $|\sin|$ over each period. So $|\nu| = 0$ is strictly less than $\lambda$, and part 1 has no equality.
:::

::: figure fig:hcov-oscillation {fig=n20-hcov-oscillation width=0.95}
(a) The densities $\sin(jx)$ of the measures $\nu_j$ for $j = 2$ and $j = 8$ on $[0, \pi]$. (b) The functions $\nu_j([0, x])$ tend to $0$, and the functions $|\nu_j|([0, x])$ tend to $\frac{2x}{\pi}$, the dashed line.
:::

::: check chk:hcov-vector-measures
1. Find $|\nu|$ and $\sigma$ for $\nu = 3 \delta_0 - 2 \delta_1$ on the line, and for $\nu = (x, 0) \, dx$ on $\mathbb{R}^2$ with $x$ the first coordinate.
2. Let $\mu_j = \delta_{1/j}$ on the line. Find the limit $\mu$. Which of the sets $[0, 1]$, $(0, 1]$ and $[-1, 1]$ have $\mu_j(B) \to \mu(B)$?
3. Does $\nu_j \to \nu$ hold for $\nu_j = \delta_{1/j} - \delta_0$? Compare $|\nu|$ with the limit of $|\nu_j|$.
:::
