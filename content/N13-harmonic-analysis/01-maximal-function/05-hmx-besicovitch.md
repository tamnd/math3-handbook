---
title: Any measure
---

Let $\mu$ be a Radon measure on $\mathbb{R}^n$, and let $f \in L^1_{\mathrm{loc}}(\mu)$. The centred maximal function for $\mu$ is
$$ M_\mu f(x) = \sup_{r} \frac{1}{\mu(B_r(x))} \int_{B_r(x)} |f| \, d\mu , $$ {#eq:hmx-measure-maximal}
where $r$ runs through the radii with $\mu(B_r(x)) > 0$. If $\mu \ne 0$, there are such radii for every $x$. Vitali's lemma replaces a ball $B$ by $3B$, and $\mu(3B)$ can be far larger than $\mu(B)$. We need a covering that uses the balls themselves. The theorem of Besicovitch gives one, if each point to be covered is the center of its own ball.

## An example first

The condition on the centers is necessary. Let $\mu$ be the measure on the plane with the mass $1$ at $0$ and at each of $N$ equally spaced points $x_1, \dots, x_N$ of the unit circle. Let $f = 1_{\{0\}}$, so $\lVert f \rVert_{L^1(\mu)} = 1$.

*Uncentred discs.* The closed disc with the diameter from $0$ to $x_j$ holds no other of the masses. A slightly larger open disc with the same center holds $0$ and $x_j$ and still no other mass. The mean of $f$ over it is $\frac12$. So the uncentred maximal function is at least $\frac12$ at all $N + 1$ points, and a weak bound with the constant $C$ gives $N + 1 \le \frac{C}{\alpha}$ for each $\alpha < \frac12$. Hence $C \ge \frac{N + 1}{2}$, and no constant works for all $N$.

*Centred discs.* A disc with center $x_j$ that holds $0$ has a radius above $1$. So it holds each $x_i$ at an angle of at most $60°$ from $x_j$, and these are $1 + 2\lfloor N/6 \rfloor$ points for $N \ge 2$. With the mass at $0$ we get $M_\mu f(x_j) = \frac{1}{2 + 2\lfloor N/6 \rfloor}$. If $q = \lfloor N/6 \rfloor$, then $N + 1 \le 6q + 6$, so for $\alpha < M_\mu f(x_j)$ we have $\alpha \, \mu\{M_\mu f > \alpha\} \le \frac{N + 1}{2 + 2q} \le 3$. This bound does not depend on $N$. For $N = 12$ the uncentred constant is at least $6.5$, and the centred quotient is $\frac{13}{6}$.

The reason is a fact on angles. Many points can be far from each other compared with their distance from $0$ only if $0$ sees them under large angles, and there is not room for many large angles.

## The covering theorem

::: theorem thm:hmx-besicovitch (Besicovitch covering theorem)
Let $N_n = 50^n$. Let $A \subseteq \mathbb{R}^n$ be bounded, and for each $x \in A$ let $\bar{B}(x)$ be a closed ball with center $x$ and radius $r(x) > 0$. Then there are $N_n$ countable subfamilies $\mathcal{G}_1, \dots, \mathcal{G}_{N_n}$ of these balls such that the balls of each $\mathcal{G}_i$ are disjoint, and
$$ A \subseteq \bigcup_{i=1}^{N_n} \, \bigcup_{\bar{B} \in \mathcal{G}_i} \bar{B} . $$ {#eq:hmx-besicovitch}
:::

This is the **Besicovitch covering theorem**. We choose balls one after the other, each time a nearly largest one whose center is not yet covered. The proof then has two parts. First, the chosen balls cover $A$. Second, a chosen ball meets fewer than $N_n$ of the balls chosen before it. So we can color the balls with $N_n$ colors such that balls of one color are disjoint. For the count, a ball of about the same size as the later ball is treated by volume, and a much larger one by angles.

::: proof
We may assume $A \ne \emptyset$. Let $R = \sup_A r(x)$. If $R = \infty$, some ball $\bar B(x)$ has a radius above the diameter of $A$ and covers $A$. So let $R < \infty$.

*The choice.* Put $A_1 = A$. If $A_k \ne \emptyset$, choose $x_k \in A_k$ with $r(x_k) > \frac34 \sup_{A_k} r$. Write $r_k = r(x_k)$ and $B_k = \bar{B}(x_k)$, and let $A_{k+1} = A_k \setminus B_k$. If $A_{k+1}$ is empty, stop. For $i < k$ the point $x_k$ lies in $A_{i+1} \subseteq A_i$, so
$$ |x_i - x_k| > r_i , \qquad r_k < \tfrac43 r_i \qquad (i < k) . $$ {#eq:hmx-bes-choice}
The balls with centers $x_k$ and radii $\frac13 r_k$ are disjoint, because for $i < k$
$$ |x_i - x_k| > r_i = \tfrac13 r_i + \tfrac23 r_i > \tfrac13 r_i + \tfrac12 r_k . $$ {#eq:hmx-bes-thirds}

*The balls cover $A$.* This is clear if the choice stops. Otherwise the disjoint balls with radii $\frac13 r_k$ lie in one bounded set, so the sum of $r_k^n$ is finite, and $r_k \to 0$. If a point $x \in A$ were in no $B_k$, then $x \in A_k$ for each $k$, and $r(x) < \frac43 r_k \to 0$. This is impossible.

*The count.* Fix $k$, and let $I$ be the set of the $i < k$ for which $B_i$ meets $B_k$. For $i \in I$ we have $|x_i - x_k| \le r_i + r_k$. Scale and shift so that $x_k = 0$ and $r_k = 1$. Then for $i \in I$
$$ \tfrac34 < r_i < |x_i| \le r_i + 1 . $$ {#eq:hmx-bes-scaled}

*Balls with $r_i \le 9$.* The balls with centers $x_i$ and radii $\frac14 < \frac13 r_i$ are disjoint. They lie in the ball with center $0$ and radius $11$, since $|x_i| + \frac14 \le 10 + \frac14$. Comparing volumes, there are at most $44^n$ such $i$.

*Balls with $r_i > 9$.* Take two of them, $i < j$, and put $a = |x_i|$, $b = |x_j|$. Both are above $9$. Let $\theta$ be the angle between $x_i$ and $x_j$ at $0$. We have $|x_i - x_j| > r_i \ge a - 1$ and $b \le r_j + 1 < \frac43 r_i + 1 < \frac43 a + 1$. By the law of cosines
$$ \cos\theta = \frac{a^2 + b^2 - |x_i - x_j|^2}{2ab} < \frac{a^2 + b^2 - (a - 1)^2}{2ab} = \frac{b^2 + 2a - 1}{2ab} < \frac{b}{2a} + \frac1b . $$ {#eq:hmx-bes-angle}
Here $\frac{b}{2a} < \frac23 + \frac{1}{2a}$, so $\cos\theta < \frac23 + \frac{1}{18} + \frac19 = \frac56$. The unit vectors $u_i = x_i / |x_i|$ then satisfy $|u_i - u_j|^2 = 2 - 2\cos\theta > \frac13$, and so $|u_i - u_j| > \frac12$. The balls with centers $u_i$ and radii $\frac14$ are disjoint and lie in the ball with center $0$ and radius $\frac54$. So there are at most $5^n$ such $i$.

*The colors.* The set $I$ has at most $44^n + 5^n \le 50^n - 1$ elements. Go through $k = 1, 2, \dots$, and give $B_k$ a color from $1$ to $N_n$ that no $B_i$ with $i \in I$ has. There is one, since $I$ has fewer than $N_n$ elements. Then two balls of one color never meet. Let $\mathcal{G}_i$ be the family of the balls with the color $i$.
:::

The number $50^n$ is far from the best one. We only need that it depends on $n$ and on nothing else. In particular a point lies in at most $N_n$ of the balls in the families. For closed discs of which none holds the center of another, a point $p$ lies in at most five. The reason is again an angle. The distance of two centers is larger than both radii, and so it is larger than the distances of the two centers from $p$. Hence the angle at $p$ between two centers is the largest in its triangle, and it is above $60°$. @fig:hmx-besicovitch shows five.

::: figure fig:hmx-besicovitch {fig=n13-hmx-besicovitch width=0.95}
Left: five discs with radii from $1$ to $1.3$ around a common point. No disc holds the center of another, and the smallest angle between two centers is $CAPTION Right: discs around the points of a set, chosen as in the proof. CAPTION2
:::

## The weak bound

::: theorem thm:hmx-radon (Maximal theorem for a Radon measure)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$, and let $N_n$ be the number of @thm:hmx-besicovitch.

1. $M_\mu f$ is a Borel function for each $f \in L^1_{\mathrm{loc}}(\mu)$.
2. For $f \in L^1(\mu)$ and $\alpha > 0$, $\mu\{M_\mu f > \alpha\} \le \frac{N_n}{\alpha} \lVert f \rVert_{L^1(\mu)}$.
3. For $1 < p < \infty$ and $f \in L^p(\mu)$, $\lVert M_\mu f \rVert_{L^p(\mu)} \le 2 (N_n p')^{1/p} \lVert f \rVert_{L^p(\mu)}$, and $M_\mu f \le \lVert f \rVert_{L^\infty(\mu)}$ for $p = \infty$.
:::

::: proof
*Part 1.* Let $\nu$ be the measure $\mu$ or the measure with the density $|f|$ for $\mu$. If $x_i \to x$, then each point of the open ball $B_r(x)$ lies in $B_r(x_i)$ for all large $i$. So Fatou's lemma gives $\nu(B_r(x)) \le \liminf_i \nu(B_r(x_i))$. Thus $x \mapsto \nu(B_r(x))$ is lower semicontinuous, and it is a Borel function. The quotient in @eq:hmx-measure-maximal is then a Borel function on the Borel set $\{x : \mu(B_r(x)) > 0\}$. For fixed $x$ both $\mu(B_r(x))$ and the integral are continuous from the left in $r$, so rational radii give the same supremum. A supremum of countably many Borel functions is a Borel function.

*Part 2.* Let $\rho > 0$ and $A = \{M_\mu f > \alpha\} \cap B_\rho(0)$. For $x \in A$ there is $r$ with $\int_{B_r(x)} |f| \, d\mu > \alpha \, \mu(B_r(x)) > 0$. As $s$ grows to $r$, the closed balls of radius $s$ grow to the open ball $B_r(x)$, and the integrals and the measures converge. So some closed ball $\bar{B}(x)$ with center $x$ satisfies
$$ \mu(\bar{B}(x)) < \frac1\alpha \int_{\bar{B}(x)} |f| \, d\mu . $$
Apply @thm:hmx-besicovitch to $A$ and these balls. The balls of one family $\mathcal{G}_i$ are disjoint, so the sum of their integrals is at most $\lVert f \rVert_1$, and
$$ \mu(A) \le \sum_{i=1}^{N_n} \sum_{\bar{B} \in \mathcal{G}_i} \mu(\bar{B}) \le \frac1\alpha \sum_{i=1}^{N_n} \sum_{\bar{B} \in \mathcal{G}_i} \int_{\bar{B}} |f| \, d\mu \le \frac{N_n}{\alpha} \lVert f \rVert_1 . $$
Now let $\rho \to \infty$.

*Part 3.* The case $p = \infty$ is clear, so let $p < \infty$. As in N6 we cut $f$ at the height $\frac\alpha2$. Let $f_1 = f$ where $|f| > \frac\alpha2$, and $f_1 = 0$ elsewhere. Then $f_1 \in L^1(\mu)$, because $|f_1| \le (\frac2\alpha)^{p-1} |f|^p$. Each mean of $|f|$ is at most $\frac\alpha2$ plus the mean of $|f_1|$, so
$$ \mu\{M_\mu f > \alpha\} \le \mu\Big\{ M_\mu f_1 > \frac\alpha2 \Big\} \le \frac{2N_n}{\alpha} \int_{\{|f| > \alpha/2\}} |f| \, d\mu . $$ {#eq:hmx-cut-bound}
Put this into @eq:hmx-layer-cake and use Tonelli's theorem:
$$ \int (M_\mu f)^p \, d\mu \le 2N_n p \int |f| \int_0^{2|f|} \alpha^{p-2} \, d\alpha \, d\mu = 2^p N_n p' \int |f|^p \, d\mu . $$
The $p$-th root is the claim.
:::

## Derivatives of measures

N6 differentiated a measure on the line by Lebesgue measure (@prop:ldiff-measure-derivative). Now both measures may be general.

::: corollary cor:hmx-differentiation (Differentiation of Radon measures)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$.

1. If $f \in L^1_{\mathrm{loc}}(\mu)$, then for $\mu$-almost every $x$
$$ \lim_{r \to 0} \frac{1}{\mu(B_r(x))} \int_{B_r(x)} |f - f(x)| \, d\mu = 0 . $$ {#eq:hmx-measure-lebesgue}
2. Let $\nu$ be a Radon measure with the Lebesgue decomposition $\nu = f\mu + \nu_s$, $\nu_s \perp \mu$. Then for $\mu$-almost every $x$
$$ \lim_{r \to 0} \frac{\nu(B_r(x))}{\mu(B_r(x))} = f(x) . $$ {#eq:hmx-measure-derivative}
:::

::: proof
The points $x$ with $\mu(B_r(x)) = 0$ for some $r > 0$ lie in a ball with rational center and rational radius that has the measure $0$. There are countably many such balls. So for almost every $x$ all quotients are defined.

*Part 1.* The claim for $x \in B_\rho(0)$ depends only on $f$ in $B_{\rho+1}(0)$, so we may assume $f \in L^1(\mu)$. Let $\Lambda f(x)$ be the upper limit of the means in @eq:hmx-measure-lebesgue for $r \to 0$. For $g \in C_c(\mathbb{R}^n)$ we have $\Lambda g = 0$ by continuity. Hence $\Lambda f \le \Lambda(f - g) \le M_\mu(f - g) + |f - g|$. The set $\{\Lambda f > 2\alpha\}$ lies in the union of the sets $\{M_\mu(f - g) > \alpha\}$ and $\{|f - g| > \alpha\}$. By @thm:hmx-radon and Markov's inequality this union has a measure of at most $\frac{N_n + 1}{\alpha} \lVert f - g \rVert_1$. Such $g$ are dense in $L^1(\mu)$ (@thm:rmk-cc-dense), so $\{\Lambda f > 2\alpha\}$ lies in a set of measure $0$ for each $\alpha$. Take $\alpha = 1, \frac12, \frac13, \dots$.

*Part 2.* The function $f$ is in $L^1_{\mathrm{loc}}(\mu)$, because $\nu$ is finite on bounded sets. By part 1 it is enough to show that $\nu_s(B_r(x)) / \mu(B_r(x)) \to 0$ for $\mu$-almost every $x$. Let $Z$ be a Borel set with $\mu(Z) = 0$ and $\nu_s(\mathbb{R}^n \setminus Z) = 0$. Fix $\alpha, \rho > 0$, and let $D$ be the set of the $x \in B_\rho(0) \setminus Z$ for which all balls around $x$ have positive measure and the upper limit of the quotient is above $\alpha$.

Let $\varepsilon > 0$. The measure $\nu_s$ is finite on compact sets, so it is a Radon measure (@thm:rmk-regular). As $\nu_s(B_\rho(0) \setminus Z) = 0$, there is an open set $U \supseteq B_\rho(0) \setminus Z$ with $\nu_s(U) < \varepsilon$. For each $x \in D$ there is a ball $B_r(x) \subseteq U$ with $\nu_s(B_r(x)) > \alpha \, \mu(B_r(x))$. As in the proof of @thm:hmx-radon, there is then a closed ball in $U$ with center $x$ and the same property. @thm:hmx-besicovitch covers $D$ by $N_n$ families of disjoint balls of this kind. So $D$ lies in a Borel set of $\mu$-measure at most $\frac{N_n}{\alpha} \nu_s(U) < \frac{N_n \varepsilon}{\alpha}$. This holds for each $\varepsilon$, so $D$ is a subset of a null set. Finally take countably many $\alpha \to 0$ and $\rho \to \infty$.
:::

The proof does not use that $\mu$ is related to Lebesgue measure in any way. So the corollary holds for the length on a curve, for a sum of point masses, and for the measure on Cantor's set.

::: check chk:hmx-besicovitch
1. In the example take $N = 6$. Find the masses in a disc with center $x_1$ and a radius slightly above $1$.
2. Why does the proof of @thm:hmx-besicovitch choose a ball with $r(x_k) > \frac34 \sup_{A_k} r$ and not a largest one?
3. Let $\mu = \delta_0$ be the unit mass at $0$, and let $\nu$ be Lebesgue measure on $\mathbb{R}$. What does @eq:hmx-measure-derivative say?
:::
