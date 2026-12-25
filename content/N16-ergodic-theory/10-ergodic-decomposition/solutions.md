---
title: Solutions
---

## Check yourself

::: answer chk:edc-opening
1. For irrational $x$ the limit is the mean over the circle, $0$. For $x = 0$ the map does not move the point, so each average is $\cos 2\pi y$.
2. It is $g$, since $g$ is invariant.
3. No. The orbit stays on the circle of its first point.
:::

::: answer chk:edc-factors
1. The factor with one point, and the system itself, up to isomorphism.
2. No. Each set $T^{-1}A$ contains with $x$ also $x + \frac12$. The set $[0, \frac12)$ does not agree with such a set up to a null set.
3. Both sides are $\frac12$. The mean of $\cos^2 2\pi y$ over the circle is $\frac12$, and $f(F(x, y)) = \cos^2 2\pi(y + x)$ has the same mean in $y$.
:::

::: answer chk:edc-disintegration
1. $\mu_x = \mu$ for all $x$ in the first case, and $\mu_x = \delta_x$ in the second.
2. The equations @eq:edc-functional hold outside a null set for each choice of $f, g, p, q$. For uncountably many choices the union of the null sets need not be a null set.
3. The line over $x > 0$ gets the density $\int_0^1 4xt \, dt = 2x$. So $\mu_x$ has the density $\frac{4xt}{2x} = 2t$ on it. This does not depend on $x$, so $x$ and $y$ are independent.
:::

::: answer chk:edc-ergodic
1. The multiples of $\frac25$ modulo $1$ are $0, \frac15, \dots, \frac45$. So $\mu_x$ is the uniform measure on the five points $x + \frac k5$.
2. $\mu_x = \delta_x$, since all sets are invariant.
3. In the first part the limit is $\frac56 \cdot 0.9 + \frac16 \cdot 0.5 = \frac56$. In the second part it is $0$.
:::

::: answer chk:edc-unique
1. $P = \frac12 (\delta_{\nu_{0.3}} + \delta_{\nu_{0.6}})$. The entropy is the mean of $0.8813$ and $0.9710$, that is $0.9261$ bits.
2. $\{\rho, \rho'\} = \{\nu, \nu'\}$ by part 3 of @prop:edc-unique.
3. No. For a Bernoulli measure the probability of two heads is the square of the probability of one, and $0.225 \ne 0.45^2$.
:::

::: answer chk:edc-relative
1. Each of the two blocks has four points, so there are eight. A point has the weight $\frac12 \cdot \frac12 \cdot \frac12 = \frac18$.
2. The integral is $\int \lvert \mathbb{E}[f \mid \mathcal{Y}] \rvert^2 \, d\mu$. So it is $0$ exactly if $\mathbb{E}[f \mid \mathcal{Y}] = 0$ almost everywhere.
3. The second coordinate of $F^n(x, y)$ is $y + nx + \frac{n(n-1)}2 \alpha$. So $g \cdot U^n f$ is a function of $x$ of absolute value $1$, and the left side is $1$. On the right side the integrand is $e^{-2\pi i(y - y')} e^{2\pi i(y - y')} = 1$.
:::

::: answer chk:edc-joinings
1. Yes. The rotation has discrete spectrum, and the doubling map is mixing and so weakly mixing.
2. For the lengths $2$ and $3$ the product map has one cycle of length $6$. Its only invariant probability measure is the product, so the cycles are disjoint. For the lengths $2$ and $4$ the product map has two cycles of length $4$. The uniform measure on one of them is a joining too, so they are not disjoint.
3. The function $Pf$ can be an eigenfunction that is not constant. For the joining on the diagonal $Pf = f$.
:::

::: answer chk:edc-module
1. The first is the inequality of Cauchy and Schwarz in $L^2(\mu)$. The second is the integral operator $\int H(x, x') f(x') \, d\mu(x')$.
2. Here $\mu_x = \delta_x$, so $(H * f)(x) = H(x, x) f(x)$.
3. Both second coordinates grow by the same $x$, so $y - y'$ does not change. For $g = e^{2\pi i y}$ we get $\int_0^1 e^{2\pi i (y - t)} e^{2\pi i t} \, dt = e^{2\pi i y}$.
:::

::: answer chk:edc-computing
1. The parts $0, 0, -1$, and the sizes $2$.
2. $\sqrt{0.1 \cdot 0.9 / 10^4} = 0.003$.
3. We do not know which points lie in the same part, so we do not know the strips. Long orbits of the points would show it.
:::

## Solutions

::: solution exr:edc-permutation
An invariant measure has equal weights on each cycle. So it is $a \rho + (1 - a) \rho'$ with $0 \le a \le 1$, where $\rho$ is uniform on $\{1, 2\}$ and $\rho'$ is uniform on $\{3, 4, 5\}$. The uniform measure is $\frac25 \rho + \frac35 \rho'$. Its ergodic parts are $\rho$ and $\rho'$.
:::

::: solution exr:edc-first-coordinate
$\mathbb{E}[f \mid \mathcal{Y}](x, y) = \int_0^1 (x + t)^2 \, dt = x^2 + x + \frac13$. This function is $\mathcal{Y}$-measurable, and by Fubini's theorem it has the same integral as $f$ over each set $C \times [0, 1]$.
:::

::: solution exr:edc-partition
For $x \in A_i$ let $\mu_x(B) = \frac{\mu(B \cap A_i)}{\mu(A_i)}$. For bounded measurable $f$ the function $x \mapsto \int f \, d\mu_x$ is constant on each $A_i$, so it is $\mathcal{Y}$-measurable. Its integral over $A_i$ is $\mu(A_i) \cdot \frac{1}{\mu(A_i)} \int_{A_i} f \, d\mu = \int_{A_i} f \, d\mu$. Each set of $\mathcal{Y}$ is a union of sets $A_i$, so the function is $\mathbb{E}[f \mid \mathcal{Y}]$.
:::

::: solution exr:edc-rational-rotation
Since $p$ and $q$ have no common factor, the multiples of $\frac pq$ modulo $1$ are all $\frac kq$ with $0 \le k < q$. So the orbit of $x$ consists of the $q$ points $x + \frac kq$, and $T$ is a cycle on them. A set is invariant exactly if with $x$ it contains all these points. So $\mathbb{E}[f \mid \mathcal{I}](x)$ is the mean of $f$ over them: this mean is an invariant function, and it has the same integral as $f$ over each invariant set, since the rotations by $\frac kq$ keep $m$. So $\mu_x$ is the uniform measure on the $q$ points. It depends on $q$ and not on $p$.
:::

::: solution exr:edc-point-mass
Let $\mathcal{Y} = \mathcal{B}$ modulo null sets. For $f$ in the countable dense set $D$ of the proof of @thm:edc-disintegration, $\int f \, d\mu_x = \mathbb{E}[f \mid \mathcal{Y}](x) = f(x)$ for almost every $x$. One null set is enough for all $f \in D$, so $\mu_x = \delta_x$ for almost every $x$.

Conversely let almost every $\mu_x$ be a point mass, and let $A \in \mathcal{B}$. Then $\mu_x(A)$ is $0$ or $1$ for almost every $x$. Let $C = \{ x : \mu_x(A) = 1 \}$. This set belongs to $\mathcal{Y}$, and $\mathbb{E}[1_A \mid \mathcal{Y}] = 1_C$. Integrate over $C$ and over its complement: $\mu(A \cap C) = \mu(C)$ and $\mu(A \setminus C) = 0$. So $A = C$ up to a null set.
:::

::: solution exr:edc-double-skew
On the circle of $x$ the map is the rotation by $2x$, which is irrational exactly if $x$ is irrational. So for irrational $x$ the averages of each continuous $f$ tend to its mean over the circle, as in @sec:edc-opening. This gives $\mathbb{E}[f \mid \mathcal{I}](x, y) = \int_0^1 f(x, t) \, dt$ almost everywhere, and $\mu_x$ is Lebesgue measure on the circle of $x$. This is an ergodic measure, since the irrational rotation is ergodic. On the circle $x = \frac12$ the rotation by $1$ is the identity, and the parts there would be points. But this circle has the measure $0$, and conditional measures are determined only up to a null set.
:::

::: solution exr:edc-commute
Let $A \in \mathcal{Y}$. For $f = 1_A$ the hypothesis gives $1_{T^{-1}A} = \mathbb{E}[1_A \mid \mathcal{Y}] \circ T = \mathbb{E}[1_{T^{-1}A} \mid \mathcal{Y}]$. So $T^{-1}A$ agrees with a set of $\mathcal{Y}$ up to a null set.

Now let $A' = TA$, a measurable set up to a null set, with $T^{-1}A' = A$. For $f = 1_{A'}$ we get $\mathbb{E}[1_{A'} \mid \mathcal{Y}] \circ T = \mathbb{E}[1_A \mid \mathcal{Y}] = 1_A = 1_{A'} \circ T$. Since $T$ is invertible and keeps $\mu$, this gives $\mathbb{E}[1_{A'} \mid \mathcal{Y}] = 1_{A'}$ almost everywhere. So $A'$ agrees with a set $A'' \in \mathcal{Y}$, and $A = T^{-1}A'$ agrees with $T^{-1}A''$. Both inclusions hold, so $T^{-1}\mathcal{Y} = \mathcal{Y}$ modulo null sets.
:::

::: solution exr:edc-mixture
There is a set $A$ with $\nu(A) \ne \nu'(A)$. Let $G$ be the set of the $x$ for which $A_N 1_A(x)$ converges to $\nu(A)$. It is invariant: the averages at $x$ and at $Tx$ differ by at most $\frac2N$. By @thm:bkh-birkhoff $\nu(G) = 1$. For $\nu'$-almost every $x$ the averages converge to $\nu'(A)$, so $\nu'(G) = 0$. So $G$ has the measure $a$ for $a \nu + (1 - a) \nu'$, and $0 < a < 1$.
:::

::: solution exr:edc-common-factor
Let $\pi : X \to Z$ and $\pi' : X' \to Z$ be the factor maps, and let $\lambda$ be the relatively independent joining over $Z$. It is a joining: for $A \in \mathcal{B}$ we have $\lambda(A \times X') = \int \mu_z(A) \, d\zeta(z) = \mu(A)$, and the same holds for $X'$. By part 4 of @thm:edc-disintegration $T \times T'$ carries $\mu_z \times \mu'_z$ to $\mu_{Rz} \times \mu'_{Rz}$ for almost every $z$, and $R$ keeps $\zeta$. So $T \times T'$ keeps $\lambda$.

Let $C$ be a measurable set of $Z$. For almost every $z$ the measures $\mu_z$ and $\mu'_z$ live on the fibers of $z$. So
$$ \lambda(\pi^{-1}C \times \pi'^{-1}C) = \int 1_C(z) \, 1_C(z) \, d\zeta(z) = \zeta(C) . $$
The systems are disjoint, so $\lambda$ is the product, and the same number is $\mu(\pi^{-1}C) \, \mu'(\pi'^{-1}C) = \zeta(C)^2$. So $\zeta(C)$ is $0$ or $1$.
:::

::: solution exr:edc-everywhere
*The measures.* For fixed $x$ the map $f \mapsto f^*(x)$ on $C(K)$ is linear and positive, with $1^* = 1$. By @thm:rmk-riesz there is a probability measure $\mu_x$ with $f^*(x) = \int f \, d\mu_x$. By hypothesis this is continuous in $x$. The averages of $f \circ T$ and $f$ at $x$ differ by at most $\frac2N \max \lvert f \rvert$, so $(f \circ T)^* = f^*$ and $\mu_x$ is invariant. In the same way $f^*(Tx) = f^*(x)$.

*They are ergodic.* Let $F$ be the closure of the orbit of $x$. Since $f^*$ is continuous and constant on the orbit, $f^* = f^*(x)$ on $F$. Moreover $\mu_x(F) = 1$: the function $f(z) = \min(1, d(z, F))$ is $0$ on the orbit, so $\int f \, d\mu_x = f^*(x) = 0$. So for $\mu_x$-almost every $z$ the averages $A_N f(z)$ converge to $f^*(z) = f^*(x) = \int f \, d\mu_x$, for each $f \in C(K)$. The last step in the proof of @thm:edc-ergodic-decomposition shows that $\mu_x$ is ergodic.

*There are no others.* Let $\nu$ be ergodic. By @thm:bkh-birkhoff some $z$ has $A_N f(z) \to \int f \, d\nu$ for all $f$ in a countable dense set. For these $f$ we get $\int f \, d\mu_z = \int f \, d\nu$, so $\nu = \mu_z$.

*The opening.* For $f(x, y) = \cos 2\pi y$ the averages converge at each point, since each orbit is dense or finite on its circle. But $f^*(x, y) = 0$ for irrational $x$ and $f^*(0, y) = \cos 2\pi y$. So $f^*$ is not continuous, and the hypothesis fails.
:::

::: solution exr:edc-self
The law $\lambda$ of $(x, x)$ is a joining of the system with itself, and $\lambda(A \times B) = \mu(A \cap B)$. If the system is disjoint from itself, then $\lambda = \mu \times \mu$, and $B = A$ gives $\mu(A) = \mu(A)^2$. So $\mu(A)$ is $0$ or $1$.

Conversely let all measures be $0$ or $1$, and let $\lambda$ be a joining. If $\mu(A) = 0$ or $\mu(B) = 0$, then $\lambda(A \times B) = 0 = \mu(A) \mu(B)$. If both are $1$, then the complement of $A \times B$ is contained in $(A^c \times X) \cup (X \times B^c)$, which has the measure $0$. So $\lambda(A \times B) = 1$. Hence $\lambda = \mu \times \mu$.
:::

::: solution exr:edc-extremes
By @eq:edc-relative-integral $\lambda(A \times B) = \int \mathbb{E}[1_A \mid \mathcal{Y}] \, \mathbb{E}[1_B \mid \mathcal{Y}] \, d\mu$. For $\mathcal{Y} = \{\emptyset, X\}$ this is $\mu(A) \mu(B)$, so $\lambda = \mu \times \mu$. For $\mathcal{Y} = \mathcal{B}$ it is $\mu(A \cap B)$, so $\lambda$ is the law of $(x, x)$. It lives on the diagonal, which is $X \times_Y X$ for the identity as factor map. By @exr:edc-self the two are equal exactly if each measurable set has the measure $0$ or $1$. On a standard space $\mu$ is then a point mass by @exr:edc-point-mass, since $\mathcal{B} = \{\emptyset, X\}$ modulo null sets and $\mu_x = \mu$.
:::

::: solution exr:edc-exchangeable
By @prop:mconv-de-finetti there is a law $\rho$ on $[0, 1]$ such that for each word $w = w_0 \dots w_{n-1}$ with $k$ ones
$$ \mu(x_0 \dots x_{n-1} = w) = \int \theta^k (1 - \theta)^{n - k} \, d\rho(\theta) = \int \nu_\theta(x_0 \dots x_{n-1} = w) \, d\rho(\theta) . $$
Cylinders form a π-system that generates the σ-algebra, so $\mu(A) = \int \nu_\theta(A) \, d\rho(\theta)$ for all measurable $A$. The shift keeps each $\nu_\theta$, so it keeps $\mu$. Each $\nu_\theta$ is ergodic by @prop:mps-bernoulli-ergodic, also for $\theta = 0$ and $\theta = 1$, where it is a point mass at a fixed point. The image $P$ of $\rho$ under $\theta \mapsto \nu_\theta$ is a measure on the ergodic measures with the mean $\mu$. By @prop:edc-unique it is the ergodic decomposition. So the ergodic parts are the $\nu_\theta$, and $\theta$ is the limit of the share of ones in the sequence.

If the shift is ergodic for $\mu$, then $P$ is the point mass at $\mu$ by the uniqueness, so $\mu = \nu_\theta$ for some $\theta$. Not every ergodic measure is of this kind. The uniform measure on the two sequences $0101\dots$ and $1010\dots$ is ergodic. The word $01$ has the probability $\frac12$ at the places $0, 1$. An exchange of the places $1$ and $2$ would give $x_0 x_2 = 01$ the same probability, but it is $0$.
:::

::: solution exr:edc-adjoint
Let $H^*(x, x') = \overline{H(x', x)}$. The adjoint is $g \mapsto H^* * g$. Let $f, g \in L^2(\mu)$. The function $\lvert f(x') \, g(x) \rvert$ is integrable for $\lambda$, by the inequality of Cauchy and Schwarz and since both projections of $\lambda$ are $\mu$. Part 2 of @prop:edc-relative holds for integrable functions too, by truncation. So
$$ \langle H * f, g \rangle = \int \int H(x, x') \, f(x') \, \overline{g(x)} \, d\mu_x(x') \, d\mu(x) = \int H(x, x') \, f(x') \, \overline{g(x)} \, d\lambda(x, x') . $$
By @eq:edc-relative-integral $\lambda$ does not change when we exchange $x$ and $x'$. So this is
$$ \int H(x', x) \, f(x) \, \overline{g(x')} \, d\lambda(x, x') = \int f(x) \, \overline{\int \overline{H(x', x)} \, g(x') \, d\mu_x(x')} \, d\mu(x) = \langle f, H^* * g \rangle . $$
:::

::: solution exr:edc-entropy
Let $\xi$ be a finite partition with $k$ cells. As in @sec:kse-entropy, $\xi_m^n$ is the join of the $T^{-j}\xi$ with $m \le j \le n$. The entropy $H(\xi_0^{n-1} \mid \mathcal{I})$ is the integral of the sum of $-t \log t$ over the values $t = \mathbb{E}[1_A \mid \mathcal{I}](x) = \mu_x(A)$ with $A \in \xi_0^{n-1}$. So $H(\xi_0^{n-1} \mid \mathcal{I}) = \int H_{\mu_x}(\xi_0^{n-1}) \, d\mu(x)$.

*The two bounds.* By part 4 of @thm:kse-entropy-rules $H(\xi_0^{n-1} \mid \mathcal{I}) \le H(\xi_0^{n-1})$. For the other bound let $\mathcal{J}$ be the σ-algebra that the functions $\mathbb{E}[1_A \mid \mathcal{I}]$ with $A \in \xi_0^{n-1}$ generate. The tower rule gives $\mathbb{E}[1_A \mid \mathcal{J}] = \mathbb{E}[1_A \mid \mathcal{I}]$, so $H(\xi_0^{n-1} \mid \mathcal{I}) = H(\xi_0^{n-1} \mid \mathcal{J})$. By @thm:bkh-birkhoff these functions are almost everywhere the limits of $\frac1N \sum_{j=n}^{n+N-1} 1_A(T^j x)$ for $N \to \infty$. The sets $T^{-j}A$ with $j \ge n$ belong to $\xi_n^\infty$, so $\mathcal{J} \subseteq \xi_n^\infty$ modulo null sets. Now use part 4 of the rules, the chain rule @eq:kse-chain $n$ times, part 6 of the rules, and part 2 of @prop:kse-rate:
$$ H(\xi_0^{n-1} \mid \mathcal{J}) \ge H(\xi_0^{n-1} \mid \xi_n^\infty) = \sum_{j = 0}^{n-1} H(T^{-j}\xi \mid \xi_{j+1}^\infty) = n \, H(\xi \mid \xi_1^\infty) = n \, h_\mu(T, \xi) . $$

*One partition.* Divide by $n$ and let $n \to \infty$. The right bound tends to $h_\mu(T, \xi)$, so $\frac1n \int H_{\mu_x}(\xi_0^{n-1}) \, d\mu(x)$ does too. For almost every $x$ the measure $\mu_x$ is invariant, so the integrand $\frac1n H_{\mu_x}(\xi_0^{n-1})$ converges to $h_{\mu_x}(T, \xi)$. It lies between $0$ and $\log k$. By dominated convergence $h_\mu(T, \xi) = \int h_{\mu_x}(T, \xi) \, d\mu(x)$.

*The supremum.* The σ-algebra $\mathcal{B}$ is generated by countably many sets $B_1, B_2, \dots$, since $X$ is a subset of a compact metric space. Let $\xi_i$ be the join of the partitions $\{B_l, B_l^c\}$ with $l \le i$. Each refines the one before, and together they generate $\mathcal{B}$. By part 3 of @thm:kse-kolmogorov-sinai the entropies for $\xi_i$ increase to $h_\mu(T)$ for $\mu$ and to $h_{\mu_x}(T)$ for almost every $\mu_x$. So $h_{\mu_x}(T)$ is measurable in $x$, and monotone convergence gives the formula.
:::

::: solution exr:edc-choquet
Let $T$ be a continuous map of the compact metric space $K$, and let $M = M(K, T)$. It is a subset of the dual space of $C(K)$ with the weak-star topology, which is locally convex. By @prop:uqe-set it is convex and compact. It is metrizable, since $C(K)$ is separable. By @thm:uqe-extreme its extreme points are the ergodic measures. Let $\mu \in M$. Choquet's theorem, which we take from its source, gives a probability measure $P$ on the set of the extreme points with $\varphi(\mu) = \int \varphi \, dP$ for each continuous linear functional $\varphi$.

For $f \in C(K)$ the functional $\varphi(\nu) = \int f \, d\nu$ is linear and continuous. So $\int f \, d\mu = \int \big( \int f \, d\nu \big) dP(\nu)$. We need this for $f = 1_A$ with a Borel set $A$. For closed $A$ the functions $f_n = \max(0, 1 - n \, d(\cdot, A))$ are continuous and decrease to $1_A$. By dominated convergence, used twice, $\mu(A) = \int \nu(A) \, dP(\nu)$, and $\nu \mapsto \nu(A)$ is measurable. The sets $A$ with these two properties form a Dynkin system, and the closed sets form a π-system. So by @thm:salg-pi-lambda the formula holds for all Borel sets. Hence $\mu$ is the mean of $P$, a measure on the ergodic measures.
:::

::: solution exr:edc-zero-entropy
Let $(X, \mu, T)$ have entropy $0$, let $(Y, \nu, S)$ be the Bernoulli shift, and let $\lambda$ be a joining. Let $\xi$ be a finite partition of $X$ and $\eta$ the partition of $Y$ by the symbol $y_0$. We regard both as partitions of $X \times Y$. All entropies are for $\lambda$ and the map $T \times S$. For partitions of one factor they are the entropies of this factor.

*A lower bound.* The symbols are independent, so $H(\eta_0^{n-1}) = n H(\eta)$. The chain rule gives
$$ H(\eta_0^{n-1} \mid \xi_0^{n-1}) = H(\xi_0^{n-1} \vee \eta_0^{n-1}) - H(\xi_0^{n-1}) \ge n H(\eta) - H(\xi_0^{n-1}) , $$
and $\frac1n H(\xi_0^{n-1}) \to h_\mu(T, \xi) = 0$.

*An upper bound.* Fix $k \ge 1$ and let $n = kr$. The partition $\eta_0^{n-1}$ is the join of the shifted partitions $\eta_{ik}^{ik + k - 1}$ with $0 \le i < r$. By the chain rule and part 4 of @thm:kse-entropy-rules the entropy of a join is at most the sum of the entropies, and $\xi_0^{n-1}$ refines $T^{-ik}\xi$. So by part 6 of the rules
$$ H(\eta_0^{n-1} \mid \xi_0^{n-1}) \le \sum_{i=0}^{r-1} H(\eta_{ik}^{ik+k-1} \mid T^{-ik}\xi) = r \, H(\eta_0^{k-1} \mid \xi) . $$
Divide by $r$ and let $r \to \infty$. The two bounds give $H(\eta_0^{k-1} \mid \xi) \ge k H(\eta) = H(\eta_0^{k-1})$. So equality holds. By the case of equality in part 4 of the rules, with the trivial σ-algebra, $\eta_0^{k-1}$ and $\xi$ are independent for $\lambda$.

*All sets.* Let $A \in \mathcal{B}$, and let $C$ be a cylinder of $Y$ that depends on the places from $-l$ to $l$. Then $S^{-l}C$ depends on the places from $0$ to $2l$, so it is a union of cells of $\eta_0^{2l}$. Use the independence for the partition $\{T^{-l}A, (T^{-l}A)^c\}$:
$$ \lambda(A \times C) = \lambda(T^{-l}A \times S^{-l}C) = \mu(T^{-l}A) \, \nu(S^{-l}C) = \mu(A) \, \nu(C) . $$
The sets $A \times C$ form a π-system that generates the σ-algebra of $X \times Y$. So $\lambda = \mu \times \nu$.
:::

::: solution exr:edc-cat-grid
The functions `CatGrid`, `Components` and `Order` in `examples/N16/decomposition/` do the count. Some values:

| $N$ | order of the matrix | cycles | points on cycles of full length | share |
| --- | --- | --- | --- | --- |
| $2$ | $3$ | $2$ | $3$ | $0.7500$ |
| $5$ | $10$ | $5$ | $20$ | $0.8000$ |
| $10$ | $30$ | $10$ | $60$ | $0.6000$ |
| $11$ | $5$ | $25$ | $120$ | $0.9917$ |
| $30$ | $60$ | $46$ | $480$ | $0.5333$ |
| $59$ | $29$ | $121$ | $3480$ | $0.9997$ |
| $60$ | $60$ | $138$ | $2400$ | $0.6667$ |

The least share for $2 \le N \le 60$ is $\frac{480}{900}$ at $N = 30$. All points but one lie on cycles of full length for $N = 4$ and for each prime $N \ne 5$ in the range, and for no other $N \ge 2$.

For a prime $N \ne 5$ there is a reason. The polynomial $t^2 - 3t + 1$ has the discriminant $5$, so the matrix has two different eigenvalues $a$ and $a^{-1}$ in a field that contains the integers modulo $N$. If the matrix to the power $k$ fixes a point that is not $0$, then $a^k = 1$ or $a^{-k} = 1$, so both are $1$. The matrix can be diagonalized, so its power $k$ is the identity. So each cycle but the fixed point $0$ has the length of the order.
:::

::: solution exr:edc-lean
```lean
import Mathlib.Dynamics.Ergodic.MeasurePreserving

open MeasureTheory

theorem preimage_ae_eq_of_inter {X : Type*} [MeasurableSpace X]
    {μ : Measure X} [IsFiniteMeasure μ] {T : X → X}
    (hT : MeasurePreserving T μ μ) {B : Set X} (hB : MeasurableSet B)
    (h : μ (B ∩ T ⁻¹' B) = μ B) : T ⁻¹' B =ᵐ[μ] B := by
  have hC : MeasurableSet (B ∩ T ⁻¹' B) := hB.inter (hT.measurable hB)
  have hTB : μ (T ⁻¹' B) = μ B := hT.measure_preimage hB.nullMeasurableSet
  have h1 : (B ∩ T ⁻¹' B : Set X) =ᵐ[μ] B :=
    ae_eq_of_subset_of_measure_ge Set.inter_subset_left h.ge
      hC.nullMeasurableSet (measure_ne_top μ B)
  have h2 : (B ∩ T ⁻¹' B : Set X) =ᵐ[μ] T ⁻¹' B :=
    ae_eq_of_subset_of_measure_ge Set.inter_subset_right (hTB.trans h.symm).le
      hC.nullMeasurableSet (measure_ne_top μ _)
  exact h2.symm.trans h1
```

The set $B \cap T^{-1}B$ is contained in $B$ and in $T^{-1}B$, and all three have the same finite measure. So they agree up to null sets. The code was checked with Lean 4.36.0 and Mathlib.
:::
