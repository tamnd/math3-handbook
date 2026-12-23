---
title: Tangent planes imply rectifiability
---

A rectifiable set has tangent planes. This section proves the converse: a set that looks flat at almost every point, at scales that depend on the point, lies on countably many Lipschitz graphs. We do not ask for any control between different points.

For $T \in \mathbf{G}(n, m)$ let $P_T$ be the orthogonal projection onto $T$. For $a > 0$ let
$$ X(x, T, a) = \{ y \in \mathbb{R}^n : |P_{T^\perp}(y - x)| \le a \, |P_T(y - x)| \} , $$ {#eq:rcfb-cone}
a closed cone around the plane $x + T$ with the opening $a$. If $E$ is the graph of a function $\varphi \colon T \to T^\perp$ with the Lipschitz constant $a$, then $E \subset X(x, T, a)$ for every $x \in E$. Now we go the other way.

::: lemma lem:rcfb-cone (Cones and graphs)
Let $E \subset \mathbb{R}^n$ be any set. Suppose that for each $x \in E$ there are $T_x \in \mathbf{G}(n, m)$, $a_x > 0$ and $r_x > 0$ with
$$ E \cap B(x, r_x) \subset X(x, T_x, a_x) . $$
Then $E$ is contained in the union of countably many graphs of Lipschitz functions $\varphi_i \colon S_i \to S_i^\perp$ with $S_i \in \mathbf{G}(n, m)$.
:::

::: proof
Fix an integer $k \ge 1$ and let $\delta = \frac{1}{2(1 + k)}$. The set of all projections $P_T$ is bounded in the space of matrices. So there are finitely many planes $S_1, \dots, S_N$ such that each $T$ satisfies $\|P_T - P_{S_j}\| \le \delta$ for some $j$. Consider the points $x \in E$ with $a_x \le k$, $r_x \ge \frac1k$ and $\|P_{T_x} - P_{S_j}\| \le \delta$ for one fixed $j$. Cut the set of these points into countably many parts of diameter less than $\frac1k$. For all $k$ and $j$ together this gives countably many parts, and they cover $E$.

Let $x, y$ be two points of one part $A$, and let $w = y - x$. Then $y \in E \cap B(x, r_x)$, so $w$ satisfies the inequality of the cone, and
$$ |w| \le |P_{T_x} w| + |P_{T_x^\perp} w| \le (1 + k) |P_{T_x} w| \le (1 + k) \big( |P_{S_j} w| + \delta |w| \big) = (1 + k) |P_{S_j} w| + \tfrac12 |w| . $$
So $|w| \le 2(1 + k) |P_{S_j} w|$. Hence $P_{S_j}$ is injective on $A$, and its inverse $P_{S_j}(A) \to A$ is Lipschitz. The part of the inverse in $S_j^\perp$ extends to a Lipschitz function $\varphi \colon S_j \to S_j^\perp$ by @thm:lipf-kirszbraun. Its graph contains $A$.
:::

The proof cuts $E$ into parts with one plane, one opening and one radius. The graph of one part need not be close to the other parts, as @fig:rcfb-cone shows.

::: figure fig:rcfb-cone {fig=n20-rcfb-cone width=0.85}
A set $E$ in the plane with the cone $X(x, T, a)$ at one point $x$. Inside the disc $B(x, r_x)$ the set stays in the cone. A Lipschitz graph contains the part of $E$ in the disc, and it misses another part.
:::

::: theorem thm:rcfb-measure (Measures with flat blow-ups)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$. Suppose that for $\mu$-almost every $x$ there are $T_x \in \mathbf{G}(n, m)$ and $\Theta(x) \in (0, \infty)$ with
$$ \lim_{r \to 0} \ r^{-m} \int \varphi \Big( \frac{y - x}{r} \Big) d\mu(y) = \Theta(x) \int_{T_x} \varphi \, d\mathcal{H}^m \qquad \text{for all } \varphi \in C_c(\mathbb{R}^n) . $$ {#eq:rcfb-flat-blow-up}
Then there are an $m$-rectifiable Borel set $E$ and a Borel function $\theta \colon E \to (0, \infty)$ with $\mu = \theta \, \mathcal{H}^m \llcorner E$. Moreover $\theta(x) = \Theta(x) = \Theta^m(\mu, x)$ for $\mathcal{H}^m$-almost every $x \in E$.
:::

::: proof
*Step 1: the density.* At a point $x$ as in the hypothesis, @prop:hcov-weak-limits gives $r^{-m} \mu(\overline{B}(x, r)) \to \Theta(x) \omega_m$, because the sphere is a null set for $\mathcal{H}^m \llcorner T_x$. So $\Theta^m(\mu, x) = \Theta(x)$. Let $E$ be the set of all $x$ at which the density $\Theta^m(\mu, x)$ exists and lies in $(0, \infty)$. This is a Borel set, and $\mu(\mathbb{R}^n \setminus E) = 0$. For $j \in \mathbb{Z}$ let $E_j = \{ x \in E : 2^j \le \Theta^m(\mu, x) < 2^{j+1} \}$. By @thm:hcov-density-comparison every Borel set $A \subset E_j$ satisfies
$$ 2^j \mathcal{H}^m(A) \le \mu(A) \le 2^m 2^{j+1} \mathcal{H}^m(A) . $$ {#eq:rcfb-same-null-sets}
So each $E_j$ has finite measure $\mathcal{H}^m$ on compact sets, and on $E$ the measures $\mu$ and $\mathcal{H}^m$ have the same null sets.

*Step 2: the cones.* Let $E' \subset E$ be the set of the points that satisfy the hypothesis. The set $E \setminus E'$ is a null set for $\mu$ and so for $\mathcal{H}^m$. For $j \ge 1$ let
$$ C_j = \big\{ x \in E' : \mu(\overline{B}(x, r)) \ge \tfrac1j r^m \text{ for all } r \in (0, \tfrac1j] \big\} . $$
Every $x \in E'$ lies in some $C_j$. We claim that each $x \in C_j$ has a radius $r_x$ with $C_j \cap B(x, r_x) \subset X(x, T_x, 1)$.

Suppose not. Then there are $y_i \in C_j$ with $y_i \to x$ that lie outside the cone. Let $\rho_i = |y_i - x|$ and $w_i = (y_i - x)/\rho_i$. The unit vector $w_i$ has $|P_{T_x^\perp} w_i| \ge \frac{1}{\sqrt2}$. So the ball $\overline{B}(w_i, \frac14)$ lies in the compact set
$$ K = \big\{ w : |w| \le \tfrac54, \ |P_{T_x^\perp} w| \ge 0.45 \big\} , $$
because $\frac{1}{\sqrt2} - \frac14 > 0.457$. For large $i$ we get
$$ \rho_i^{-m} \mu(x + \rho_i K) \ge \rho_i^{-m} \mu \big( \overline{B}(y_i, \tfrac{\rho_i}{4}) \big) \ge \frac{1}{4^m j} . $$
But $K$ is compact and does not meet $T_x$. So by @prop:hcov-weak-limits the upper limit of the left side is at most $\Theta(x) \mathcal{H}^m(T_x \cap K) = 0$. This contradiction proves the claim.

By @lem:rcfb-cone each $C_j$ lies on countably many Lipschitz graphs. So $E'$ does, and $E$ is $m$-rectifiable.

*Step 3: the function.* By Step 1 the measure $\mu$ is absolutely continuous with respect to the σ-finite measure $\mathcal{H}^m \llcorner E$. The theorem of Radon and Nikodym (@thm:radn-radon-nikodym) gives a Borel function $\theta \ge 0$ with $\mu = \theta \mathcal{H}^m \llcorner E$. The measures have the same null sets and $\mu$ is finite on compact sets, so $0 < \theta < \infty$ almost everywhere, and we may change $\theta$ on a null set. By @thm:hcov-differentiation, for almost every $x \in E_j$
$$ \theta(x) = \lim_{r \to 0} \frac{\mu(\overline{B}(x, r))}{\mathcal{H}^m(E_j \cap \overline{B}(x, r))} . $$
Divide both parts of the fraction by $\omega_m r^m$. The upper part tends to $\Theta^m(\mu, x)$. The lower part tends to $1$ by @thm:rcfb-tangent, since $E_j$ is rectifiable with finite measure on compact sets.
:::

::: corollary cor:rcfb-tangent-converse (Rectifiable means tangent planes almost everywhere)
Let $E \subset \mathbb{R}^n$ be measurable with $\mathcal{H}^m(E \cap K) < \infty$ for every compact $K$. Then $E$ is $m$-rectifiable if and only if $E$ has an approximate tangent plane at $\mathcal{H}^m$-almost every $x \in E$.
:::

::: proof
One direction is @thm:rcfb-tangent. For the other apply @thm:rcfb-measure to the Radon measure $\mu = \mathcal{H}^m \llcorner E$ with $\Theta = 1$. It gives an $m$-rectifiable set $E_0$ with $\mathcal{H}^m(E \setminus E_0) = \mu(\mathbb{R}^n \setminus E_0) = 0$. So $E$ is rectifiable.
:::

::: pitfall pit:rcfb-factor (The factor $r^{-m}$ is part of the hypothesis)
In @eq:rcfb-flat-blow-up the measure of a ball is compared with $r^m$. A weaker hypothesis would allow any factors $c(r) > 0$ instead of $r^{-m}$, and would ask only for a limit that is a multiple of $\mathcal{H}^m \llcorner T_x$. The theorem is false then, already for $m = n = 1$: there is a singular measure $\mu$ on $[0, 1]$ whose blow-ups with free factors tend to Lebesgue measure at almost every point. Section 5.3 studies limits with free factors.

For $\mu$, choose the binary digits $x_k$ of $x$ independently, with $x_k = 1$ with the probability $\frac12 + \varepsilon_k$, where $\varepsilon_k = \frac{1}{4 \sqrt k}$. Such digits exist on a probability space (@prop:fub-independent-sequences), and $\mu$ is the law of $\sum_k x_k 2^{-k}$. Only countably many numbers have two expansions, and each has the measure $0$ for $\mu$ and for Lebesgue measure. So almost surely the $x_k$ are the digits of the number. Let $s_N = \sum_{k \le N} \varepsilon_k^2$, which tends to $\infty$. The sum $\sum_{k \le N} \varepsilon_k (2x_k - 1)$ has the mean $2 s_N$ for $\mu$ and $0$ for Lebesgue measure. The variances of independent terms add, so its variance is at most $s_N$ for both. Apply Markov's inequality (@prop:lint-markov) to the square of the difference from the mean. The sum is on the wrong side of $s_N$ with probability at most $\frac{1}{s_N}$. For $N_j$ with $s_{N_j} \ge j^2$ these numbers have a finite sum. By @prop:mct-borel-cantelli almost every point is on the wrong side for only finitely many $j$. So $\mu$ and Lebesgue measure live on disjoint sets.

For $\mu$-almost every $x$ and all large $k$, the digits of $x$ with the numbers from $k - 5 \log k$ to $k$ are not all equal, again by @prop:mct-borel-cantelli, since the probabilities have a finite sum. So the dyadic interval of level $k$ around $x$ and its two neighbors differ only in these digits. The quotient of their measures tends to $1$, because $\varepsilon_k \log k \to 0$. The same holds for their parts of level $k + i$, for each fixed $i$. Hence the blow-ups at $x$ become uniform.
:::

::: check chk:rcfb-cones
1. Which set is $X(x, T, a)$ for $m = n$, and what does @lem:rcfb-cone say then?
2. A set $E \subset \mathbb{R}^2$ lies in $X(x, T, 1)$ for each $x \in E$, with one line $T$ for all $x$. On how many graphs does it lie?
3. Where does Step 2 use that $y_i$ is a point of $C_j$, and not only of $E'$?
:::
