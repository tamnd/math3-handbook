---
title: Tangent measures
---

A tangent plane is a limit of magnified pictures of a set. We now take this limit for a measure. For a Radon measure $\mu$ on $\mathbb{R}^n$, a point $x$ and $r > 0$ let
$$ \mu_{x,r}(A) = \mu(x + rA) , \qquad \int \varphi \, d\mu_{x,r} = \int \varphi \Big( \frac{y - x}{r} \Big) d\mu(y) . $$ {#eq:mdns-blow-up}
This is the image of $\mu$ under the map $\eta_{x,r}(y) = \frac{y - x}{r}$. It is a Radon measure, and a *blow-up* of $\mu$ at $x$. We need three rules:
$$ \mu_{x,r}(\overline{B}(y, \varrho)) = \mu(\overline{B}(x + ry, r\varrho)) , \qquad (\mu_{x,r})_{y,\varrho} = \mu_{x + ry, \, r\varrho} , \qquad \operatorname{supp} \mu_{x,r} = \eta_{x,r}(\operatorname{supp} \mu) . $$ {#eq:mdns-blow-up-rules}

::: definition def:mdns-tangent-measure (Tangent measure)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$ and $x \in \mathbb{R}^n$. A Radon measure $\nu \ne 0$ on $\mathbb{R}^n$ is a **tangent measure** of $\mu$ at $x$ if there are numbers $r_j > 0$ with $r_j \to 0$ and $c_j > 0$ such that $c_j \, \mu_{x,r_j} \to \nu$ weak-star. The set of all these measures is $\operatorname{Tan}(\mu, x)$.
:::

The factors $c_j$ are free. The zero measure does not count, since small factors would give it at every point. If $\nu \in \operatorname{Tan}(\mu, x)$ and $c > 0$, $\varrho > 0$, then $c \, \nu \in \operatorname{Tan}(\mu, x)$ and $\nu_{0,\varrho} \in \operatorname{Tan}(\mu, x)$: use the factors $c \, c_j$, or the radii $\varrho \, r_j$. At a point outside the support of $\mu$ the set $\operatorname{Tan}(\mu, x)$ is empty.

## Existence

::: proposition prop:mdns-tangent-exists (Tangent measures exist)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$, let $s \ge 0$, and let $x$ be a point with $0 < \Theta_*^s(\mu, x)$ and $\Theta^{*s}(\mu, x) < \infty$.

1. Every sequence $r_j \to 0$ has a subsequence for which $r_j^{-s} \mu_{x,r_j}$ converges weak-star to a tangent measure $\nu$. For all $\varrho > 0$
$$ \omega_s \, \Theta_*^s(\mu, x) \, \varrho^s \le \nu(\overline{B}(0, \varrho)) \le \omega_s \, \Theta^{*s}(\mu, x) \, \varrho^s . $$ {#eq:mdns-tangent-mass}
2. Every element of $\operatorname{Tan}(\mu, x)$ is $c \, \nu$ with $c > 0$ and a limit $\nu$ as in part 1.
:::

::: proof
*Part 1.* Put $\mu_j = r_j^{-s} \mu_{x,r_j}$. Then $\mu_j(\overline{B}(0, \varrho)) = r_j^{-s} \mu(\overline{B}(x, \varrho r_j))$. The upper limit of these numbers for $j \to \infty$ is at most $\omega_s \Theta^{*s}(\mu, x) \varrho^s$, and the lower limit is at least $\omega_s \Theta_*^s(\mu, x) \varrho^s$. So the mass of each ball is bounded, and a subsequence has a weak-star limit $\nu$ by @thm:hcov-weak-compactness. By @prop:hcov-weak-limits compact sets do not lose mass in the limit, which is the lower bound in @eq:mdns-tangent-mass. For $\varrho' > \varrho$ the same proposition gives $\nu(B(0, \varrho')) \le \omega_s \Theta^{*s}(\mu, x) \varrho'^s$. Let $\varrho' \to \varrho$. The positive lower density shows that $\nu \ne 0$.

*Part 2.* Let $c_j \mu_{x,r_j} \to \tau \ne 0$. Take a subsequence as in part 1, and a function $\varphi \in C_c(\mathbb{R}^n)$ with $\varphi \ge 0$ and $\varphi = 1$ on $\overline{B}(0, 1)$. Then $\int \varphi \, d\mu_j \to \int \varphi \, d\nu > 0$, and $c_j r_j^s \int \varphi \, d\mu_j \to \int \varphi \, d\tau$. So $c_j r_j^s$ converges to a number $c$, and $\tau = c \, \nu$ with $c > 0$, since $\tau \ne 0$.
:::

::: example ex:mdns-corner (Tangent measures of a corner and of the Cantor measure)
*A corner.* Let $E$ be the union of two segments with a common end $0$ and an angle in $(0, \pi)$, and $\mu = \mathcal{H}^1 \llcorner E$. Let $V$ be the union of the rays from $0$ that contain them. For small $r$ the measures $r^{-1} \mu_{0,r}$ and $\mathcal{H}^1 \llcorner V$ agree on each fixed ball. So $\operatorname{Tan}(\mu, 0) = \{ c \, \mathcal{H}^1 \llcorner V : c > 0 \}$. At an inner point of a segment the tangent measures are the multiples of $\mathcal{H}^1$ on the line of this segment. 

*The Cantor measure at $0$.* The measure $2^k \nu_{0,3^{-k}}$ gives mass $1$ to $[0, 1]$, and it is $\nu$ there. On $[0, 3^k]$ it is the natural measure of $3^k C$, with total mass $2^k$. For $k \ge i$ they agree on $[0, 3^i]$, so they converge to a measure $\nu^\infty$ with the support $\bigcup_k 3^k C$. For a sequence $r_j \to 0$ write $r_j = 3^{-k_j} \varrho_j$ with $1 \le \varrho_j < 3$. A subsequence of $\varrho_j$ converges to some $\varrho$, and then $2^{k_j} \nu_{0,r_j} = (2^{k_j} \nu_{0,3^{-k_j}})_{0,\varrho_j}$ converges to $(\nu^\infty)_{0,\varrho}$. Hence $\operatorname{Tan}(\nu, 0) = \{ c \, (\nu^\infty)_{0,\varrho} : c > 0 , \, 1 \le \varrho < 3 \}$. The support of $(\nu^\infty)_{0,\varrho}$ has the gaps $(3^k/\varrho, 2 \cdot 3^k/\varrho)$, and no other gap $(a, b)$ has $b = 2a$. So different $\varrho$ give different supports. @fig:mdns-tangent shows both cases.
:::

::: figure fig:mdns-tangent {fig=n20-mdns-tangent width=0.95}
(a) A curve with a corner, seen through two magnifying glasses. The limits are a line and a pair of rays. (b) The Cantor measure at $0$ for $r = 1$, $\frac12$, $\frac13$. The first and the third picture agree on $[0, 1]$.
:::

For an $m$-rectifiable set $E$ of finite measure, @thm:rcfb-tangent and part 2 give $\operatorname{Tan}(\mathcal{H}^m \llcorner E, x) = \{ c \, \mathcal{H}^m \llcorner T_xE : c > 0 \}$ at almost every $x \in E$. The converse fails if the factors are free, as @pit:rcfb-factor shows.

## Moving the center

At a corner the tangent measure $\mathcal{H}^1 \llcorner V$ has lines as tangent measures at its other points, and they are not tangent measures of $\mu$ at the corner. We shall see that this happens only in a null set of points. We write $\mu(A)$ also for the outer measure of a set $A$ that is not measurable, as in Chapter 1.

::: lemma lem:mdns-approach (Points of a set in every direction)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$ and $A \subset \mathbb{R}^n$ any set.

1. For $\mu$-almost every $a \in A$
$$ \lim_{r \to 0} \frac{\mu(A \cap \overline{B}(a, r))}{\mu(\overline{B}(a, r))} = 1 . $$ {#eq:mdns-outer-density}
2. Let $a \in A$ satisfy @eq:mdns-outer-density, let $c_j \mu_{a,r_j} \to \nu$ weak-star with $c_j > 0$ and $r_j \to 0$, and let $y \in \operatorname{supp} \nu$. Then there are points $a_j \in A$ with $\frac{a_j - a}{r_j} \to y$, and $c_j \mu_{a_j,r_j} \to \nu_{y,1}$ weak-star.
:::

::: proof
*Part 1.* It is enough to prove this for the bounded sets $A \cap B(0, k)$. So let $A$ be bounded. There is a Borel set $G \supset A$ with $\mu(G) = \mu(A) < \infty$, an intersection of open sets. For every Borel set $B$ we have $\mu(A \cap B) = \mu(G \cap B)$. Otherwise the left side is smaller, and $\mu(A) \le \mu(A \cap B) + \mu(A \setminus B) < \mu(G \cap B) + \mu(G \setminus B) = \mu(G)$. So we can replace $A$ by $G$ in the numerator of @eq:mdns-outer-density. Now @cor:hcov-lebesgue-points for the function $1_G$ gives the limit $1$ at $\mu$-almost every point of $G$.

*Part 2.* Let $\delta \in (0, 1)$, and suppose that for infinitely many $j$ the ball $B_j = B(a + r_j y, \delta r_j)$ contains no point of $A$. With $R = |y| + 1$ the ball $B_j$ lies in $D_j = \overline{B}(a, R r_j)$. So $\mu(A \cap D_j) \le \mu(D_j) - \mu(B_j)$, and
$$ c_j \, \mu(B_j) \le c_j \, \mu(D_j) \Big( 1 - \frac{\mu(A \cap D_j)}{\mu(D_j)} \Big) . $$
The numbers $c_j \mu(D_j) = c_j \mu_{a,r_j}(\overline{B}(0, R))$ are bounded because of the weak-star convergence. So the right side tends to $0$ along these $j$. But @prop:hcov-weak-limits gives $\liminf_j c_j \mu(B_j) \ge \nu(B(y, \delta)) > 0$, because $y \in \operatorname{supp} \nu$. This is a contradiction. Hence the distance of $a + r_j y$ from $A$ divided by $r_j$ tends to $0$, and we can choose the points $a_j$.

Put $y_j = \frac{a_j - a}{r_j}$. By @eq:mdns-blow-up-rules we have $\mu_{a_j,r_j} = (\mu_{a,r_j})_{y_j,1}$. For $\varphi \in C_c(\mathbb{R}^n)$ this gives
$$ \int \varphi \, d(c_j \mu_{a_j,r_j}) = \int \varphi(z - y_j) \, d(c_j \mu_{a,r_j})(z) \to \int \varphi(z - y) \, d\nu(z) = \int \varphi \, d\nu_{y,1} , $$
since $\varphi(\cdot - y_j) \to \varphi(\cdot - y)$ uniformly with supports in one compact set, whose measures are bounded.
:::

## Tangent measures of tangent measures

::: lemma lem:mdns-metric (A metric for weak-star convergence)
There are functions $\varphi_1, \varphi_2, \dots \in C_c(\mathbb{R}^n)$ such that
$$ d(\mu, \nu) = \sum_{k=1}^\infty 2^{-k} \min \Big( 1, \Big| \int \varphi_k \, d\mu - \int \varphi_k \, d\nu \Big| \Big) $$
is a metric on the set of the Radon measures on $\mathbb{R}^n$, and $\nu_j \to \nu$ weak-star if and only if $d(\nu_j, \nu) \to 0$. With this metric the set is separable.
:::

::: proof
Let $N \ge 1$. The space $C(\overline{B}(0, N))$ is separable (@cor:sw-separable), so its functions that vanish on the boundary have a countable dense subset. Extend these by $0$. Add one function $h_N \in C_c(\mathbb{R}^n)$ with $0 \le h_N \le 1$ and $h_N = 1$ on $\overline{B}(0, N)$. Let $\varphi_1, \varphi_2, \dots$ be all these functions for all $N$.

If $\nu_j \to \nu$ weak-star, then $d(\nu_j, \nu) \to 0$ by dominated convergence for the sum. Conversely let $\int \varphi_k \, d\nu_j \to \int \varphi_k \, d\nu$ for each $k$. The functions $h_N$ show that $\nu_j(\overline{B}(0, N))$ is bounded by a number $M_N$ for all $j$, and $\nu$ too. Let $\varphi \in C_c(\mathbb{R}^n)$ vanish outside $B(0, N)$. For $\varepsilon > 0$ choose $\varphi_k$ from the family of $N$ with $|\varphi - \varphi_k| \le \varepsilon$. Then $\limsup_j |\int \varphi \, d\nu_j - \int \varphi \, d\nu| \le 2 \varepsilon M_N$. So $\nu_j \to \nu$. The same estimate for $d(\mu, \nu) = 0$ gives $\int \varphi \, d\mu = \int \varphi \, d\nu$ for all $\varphi$, so $\mu = \nu$ by @thm:rmk-riesz.

The map $\mu \mapsto (\int \varphi_k \, d\mu)_k$ goes isometrically into the space of all real sequences with the metric $\sum_k 2^{-k} \min(1, |a_k - b_k|)$. This space is separable, and so are its subsets.
:::

::: theorem thm:mdns-tangent-tangent (Tangent measures of tangent measures)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$. For $\mu$-almost every $a$ the following holds for every $\nu \in \operatorname{Tan}(\mu, a)$ and every $y \in \operatorname{supp} \nu$:

1. $\nu_{y,\varrho} \in \operatorname{Tan}(\mu, a)$ for every $\varrho > 0$;
2. $\operatorname{Tan}(\nu, y) \subset \operatorname{Tan}(\mu, a)$.
:::

::: proof
*Step 1: $\varrho = 1$.* Suppose that at the point $a$ there are $\nu \in \operatorname{Tan}(\mu, a)$ and $y \in \operatorname{supp} \nu$ with $\nu_{y,1} \notin \operatorname{Tan}(\mu, a)$. Then there is a number $k \ge 1$ such that
$$ d(\nu_{y,1}, \, c \, \mu_{a,r}) \ge \tfrac1k \qquad \text{for all } c > 0 \text{ and } 0 < r < \tfrac1k . $$ {#eq:mdns-bad-point}
If not, then for each $k$ there are $c_k > 0$ and $r_k < \frac1k$ with a distance less than $\frac1k$. So $c_k \mu_{a,r_k} \to \nu_{y,1}$, and $\nu_{y,1} \ne 0$ would be a tangent measure.

Let $A_k$ be the set of the points $a$ that have a pair $(\nu, y)$ with @eq:mdns-bad-point. We show $\mu(A_k) = 0$ for the outer measure. So $A_k$ need not be measurable. By @lem:mdns-metric the space of Radon measures is the union of countably many sets $\mathcal{D}_1, \mathcal{D}_2, \dots$ with diameters less than $\frac{1}{2k}$. Let $A_{k,l}$ be the set of the $a \in A_k$ with a pair such that also $\nu_{y,1} \in \mathcal{D}_l$. It is enough to show $\mu(A_{k,l}) = 0$ for each $l$.

Suppose that $\mu(A_{k,l}) > 0$. By @lem:mdns-approach some $a \in A_{k,l}$ satisfies @eq:mdns-outer-density for the set $A_{k,l}$. Take a pair $(\nu, y)$ for this $a$, and let $c_j \mu_{a,r_j} \to \nu$. The lemma also gives points $a_j \in A_{k,l}$ with $c_j \mu_{a_j,r_j} \to \nu_{y,1}$. The point $a_j$ has its own pair $(\nu', y')$, with $\nu'_{y',1} \in \mathcal{D}_l$. So the distance of $\nu'_{y',1}$ and $\nu_{y,1}$ is less than $\frac{1}{2k}$. With @eq:mdns-bad-point for $a_j$ we get
$$ d(\nu_{y,1}, \, c_j \mu_{a_j,r_j}) \ge \tfrac1k - \tfrac{1}{2k} = \tfrac{1}{2k} \qquad \text{for all large } j . $$
This contradicts the convergence.

*Step 2: every $\varrho$.* By @eq:mdns-blow-up-rules $\nu_{y,\varrho} = (\nu_{y,1})_{0,\varrho}$, and $\operatorname{Tan}(\mu, a)$ is closed under $\nu \mapsto \nu_{0,\varrho}$.

*Step 3: limits.* Let $\nu_i \in \operatorname{Tan}(\mu, a)$ with $\nu_i \to \tau \ne 0$. For each $i$ choose $c_i > 0$ and $r_i < \frac1i$ with $d(\nu_i, c_i \mu_{a,r_i}) < \frac1i$. Then $c_i \mu_{a,r_i} \to \tau$, so $\tau \in \operatorname{Tan}(\mu, a)$. An element of $\operatorname{Tan}(\nu, y)$ is such a limit of measures $c_i \, \nu_{y,\varrho_i}$, which are tangent measures of $\mu$ at $a$ by step 2.
:::

## If the density exists

::: definition def:mdns-uniform (Uniformly distributed measure)
A Radon measure $\nu \ne 0$ on $\mathbb{R}^n$ is a **uniformly distributed measure** if $\nu(\overline{B}(x, r)) = \nu(\overline{B}(y, r))$ for all $x, y \in \operatorname{supp} \nu$ and all $r > 0$. It is *$s$-uniform* with the constant $c > 0$ if $\nu(\overline{B}(x, r)) = c \, r^s$ for all $x \in \operatorname{supp} \nu$ and all $r > 0$.
:::

Lebesgue measure on $\mathbb{R}^n$ is $n$-uniform with $c = \omega_n$, and $\mathcal{H}^m$ on an $m$-dimensional plane is $m$-uniform with $c = \omega_m$. The surface measure of a sphere is uniformly distributed, but not $s$-uniform for $s > 0$, because large balls have a constant mass.

::: proposition prop:mdns-uniform (A density makes the tangent measures uniform)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$ and $s \ge 0$. Let $E$ be the set of the points $x$ at which the density $\Theta^s(\mu, x)$ exists with $0 < \Theta^s(\mu, x) < \infty$. Then for $\mu$-almost every $a \in E$ every tangent measure of $\mu$ at $a$ is $s$-uniform. The limits of $r_j^{-s} \mu_{a,r_j}$ have the constant $c = \omega_s \Theta^s(\mu, a)$.
:::

::: proof
For a rational number $q > 0$ and whole numbers $k, l \ge 1$ let $E_{q,k,l}$ be the set of the points $x \in E$ with
$$ \big| \mu(\overline{B}(x, r)) - q \, \omega_s r^s \big| \le \tfrac1l \, \omega_s r^s \qquad \text{for all } 0 < r < \tfrac1k . $$ {#eq:mdns-cuts}
For each $x \in E$ and each $l$ there are $q$ and $k$ with $x \in E_{q,k,l}$. By @lem:mdns-approach almost every $a \in E$ satisfies @eq:mdns-outer-density for each of the countably many sets $E_{q,k,l}$ that contain it. Fix such an $a$ and let $\theta = \Theta^s(\mu, a)$.

Let $\nu$ be the weak-star limit of $r_j^{-s} \mu_{a,r_j}$, and let $y \in \operatorname{supp} \nu$, $\varrho > 0$ and $l \ge 1$. Choose $q$ and $k$ with $a \in E_{q,k,l}$. Then $|\theta - q| \le \frac1l$. The lemma gives points $a_j \in E_{q,k,l}$ with $r_j^{-s} \mu_{a_j,r_j} \to \nu_{y,1}$. For large $j$ we have $\varrho r_j < \frac1k$, so @eq:mdns-cuts holds at $a_j$ for the radius $\varrho r_j$, and
$$ \big( \theta - \tfrac2l \big) \omega_s \varrho^s \le r_j^{-s} \mu(\overline{B}(a_j, \varrho r_j)) \le \big( \theta + \tfrac2l \big) \omega_s \varrho^s . $$
The number in the middle is the mass of $\overline{B}(0, \varrho)$ for $r_j^{-s} \mu_{a_j,r_j}$. By @prop:hcov-weak-limits
$$ \nu(B(y, \varrho)) \le \big( \theta + \tfrac2l \big) \omega_s \varrho^s , \qquad \nu(\overline{B}(y, \varrho)) \ge \big( \theta - \tfrac2l \big) \omega_s \varrho^s . $$
Let $l \to \infty$. The first bound holds for each $\varrho' > \varrho$ too, and $\varrho' \to \varrho$ gives $\nu(\overline{B}(y, \varrho)) \le \theta \omega_s \varrho^s$. So $\nu$ is $s$-uniform with the constant $\omega_s \theta$. All other tangent measures at $a$ are multiples of such limits by @prop:mdns-tangent-exists.
:::

::: check chk:mdns-tangent-measures
1. Find $\operatorname{Tan}(\mu, x)$ if $\mu$ is a point mass at $x$.
2. Which part of @prop:mdns-tangent-exists fails if the lower density is $0$?
3. Why does the proof of @thm:mdns-tangent-tangent divide the space of measures into small sets?
:::
