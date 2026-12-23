---
title: Projections
---

How large is the shadow of a plane set? For $\theta \in [0, \pi)$ let $p_\theta(x) = x \cdot (\cos \theta, \sin \theta)$ be the projection onto the line in the direction $\theta$. It has the Lipschitz constant $1$, and it maps into $\mathbb{R}$. So for every set $A \subset \mathbb{R}^2$ and every $\theta$
$$ \dim_H p_\theta(A) \le \min(\dim_H A, 1) . $$ {#eq:mdns-projection-above}
A set can hide in some directions. A segment has a shadow of dimension $0$ in one direction. Marstrand proved that a set hides only in a null set of directions. We follow the later proof of Kaufman with energies [@kaufman1968].

## Almost every direction

::: theorem thm:mdns-projections (Marstrand's projection theorem)
Let $A \subset \mathbb{R}^2$ be compact.

1. For Lebesgue almost every $\theta \in [0, \pi)$ we have $\dim_H p_\theta(A) = \min(\dim_H A, 1)$.
2. If $\dim_H A > 1$, then $p_\theta(A)$ has positive length for almost every $\theta \in [0, \pi)$.
:::

This is **Marstrand's projection theorem** [@marstrand1954]. "Almost every" means that the exceptional directions lie in a Lebesgue null set. We do not need to know that $\theta \mapsto \dim_H p_\theta(A)$ is measurable, because the null set comes from the energy of a measure.

::: proof
For a finite measure $\mu$ on $A$ let $\mu_\theta(B) = \mu(p_\theta^{-1}(B))$ be its image on the line. It lives on the compact set $p_\theta(A)$ and has the same total mass. For $z = |z| (\cos \alpha, \sin \alpha)$ we have $p_\theta(z) = |z| \cos(\theta - \alpha)$.

*Part 1.* By @eq:mdns-projection-above only the lower bound is open. Let $0 < t < \min(\dim_H A, 1)$. By @cor:mdns-energy-dimension there is a finite measure $\mu \ne 0$ on $A$ with $I_t(\mu) < \infty$. Tonelli's theorem (@thm:fub-tonelli) gives
$$ \int_0^\pi I_t(\mu_\theta) \, d\theta = \int \int \int_0^\pi \frac{d\theta}{|p_\theta(x - y)|^t} \, d\mu(x) \, d\mu(y) = c_t \, I_t(\mu) , \qquad c_t = \int_0^\pi \frac{d\theta}{|\cos \theta|^t} . $$ {#eq:mdns-kaufman-integral}
Here $|\cos \theta| \ge \frac{2}{\pi} |\theta - \frac{\pi}{2}|$ on $[0, \pi]$, so $c_t \le \frac{\pi}{1 - t} < \infty$. This is the place where we need $t < 1$. So $I_t(\mu_\theta) < \infty$ for almost every $\theta$, and then $\dim_H p_\theta(A) \ge t$ by @cor:mdns-energy-dimension. We do this for a sequence of numbers $t$ that increases to $\min(\dim_H A, 1)$. The union of the null sets is a null set.

*Part 2.* Now there is a finite measure $\mu \ne 0$ on $A$ with $I_1(\mu) < \infty$. For $z \ne 0$ and $r > 0$ the set of the $\theta \in [0, \pi)$ with $|p_\theta(z)| \le r$ has at most the measure $\pi r/|z|$, by the same bound for the cosine. For $r_j = \frac1j$ the lemma of Fatou and Tonelli's theorem give
$$ \int_0^\pi \int \liminf_{j \to \infty} \frac{\mu_\theta(\overline{B}(u, r_j))}{2 r_j} \, d\mu_\theta(u) \, d\theta \le \liminf_{j \to \infty} \frac{1}{2 r_j} \int \int \frac{\pi r_j}{|x - y|} \, d\mu(x) \, d\mu(y) = \frac{\pi}{2} I_1(\mu) , $$ {#eq:mdns-fatou}
because $\mu_\theta(\overline{B}(p_\theta(x), r))$ is the measure $\mu$ of the points $y$ with $|p_\theta(x - y)| \le r$. So for almost every $\theta$ the lower derivative of $\mu_\theta$ by Lebesgue measure is finite at $\mu_\theta$-almost every $u$. Fix such a $\theta$, and let $N$ be a null set of the line. For $k \ge 1$ let $N_k$ be the set of the $u \in N$ where the lower derivative is at most $k$. By @lem:hcov-derivative-bounds $\mu_\theta(N_k) \le k \, |N_k| = 0$. Hence $\mu_\theta(N) = 0$. So every null set has measure $0$ for $\mu_\theta$. But $\mu_\theta(p_\theta(A)) = \mu(A) > 0$, and $p_\theta(A)$ is not a null set.
:::

In part 2 the measure $\mu_\theta$ has a density $f_\theta$ by @thm:hcov-differentiation. The inner integral in @eq:mdns-fatou is $\int f_\theta \, d\mu_\theta = \int f_\theta^2 \, du$. So $f_\theta \in L^2(\mathbb{R})$ for almost every $\theta$.

Part 2 cannot hold for all sets of dimension $1$, since the length can be $0$ for almost every direction. This is the dividing line of Section 4.6: there a set of finite length has null projections in almost every direction if and only if it is purely unrectifiable.

::: example ex:mdns-product (Products of Cantor sets)
*Dimension $1$.* The four-corner set of @def:rcfb-four-corner is $F = C_4 \times C_4$, where $C_4$ is the Cantor set with the digits $0$ and $3$ in base $4$. Two similarities with the ratio $\frac14$ build $C_4$, so $\dim_H C_4 = \log 2/\log 4 = \frac12$, and $\dim_H F = 1$. By @thm:mdns-projections almost every projection of $F$ has the dimension $1$. By @thm:rcfb-four-corner almost every projection has the length $0$. In the direction $\theta = 0$ we get $p_0(F) = C_4$, with the dimension $\frac12$. In the direction $\theta = \arctan 2$ the projection is an interval. So in three directions we see three different sizes.

*Dimension above $1$.* The product $C \times C$ of two middle thirds Cantor sets is the attractor of four similarities with the ratio $\frac13$. Its dimension is $\log 4/\log 3 = 1.2619$. So almost every projection has positive length. The direction $\theta = 0$ is exceptional: $p_0(C \times C) = C$ has the dimension $0.6309$. For $\theta = \frac{\pi}{4}$ the projection is $\frac{1}{\sqrt2} (C + C)$. Since $\frac{x + y}{2}$ with $x, y \in C$ can have all digits $0$, $1$, $2$ in base $3$, we get $C + C = [0, 2]$, and the projection is an interval of length $\sqrt2$. @fig:mdns-projection shows both directions.
:::

::: figure fig:mdns-projection {fig=n20-mdns-projection width=0.95}
The third stage of $C \times C$ and its projections. In the direction $\theta = 0$ the shadow is a stage of the Cantor set. In the direction $\theta = \frac{\pi}{4}$ the shadows of the squares cover an interval.
:::

## How many exceptional directions?

A null set of directions can still have a large dimension. Kaufman's method gives more, if we replace $d\theta$ by a measure on the exceptional set.

::: proposition prop:mdns-kaufman (Kaufman's bound)
Let $A \subset \mathbb{R}^2$ be compact and $0 < u \le \min(\dim_H A, 1)$. Then
$$ \dim_H \{ \theta \in [0, \pi) : \dim_H p_\theta(A) < u \} \le u . $$ {#eq:mdns-kaufman}
:::

The set of directions need not be compact, so Frostman's lemma does not apply to it. We take an open set around it and use @lem:mdns-greedy with constants that do not depend on the open set.

::: proof
For $0 < t < u$ let $S_t = \{ \theta \in [0, \pi) : \mathcal{H}^t(p_\theta(A)) = 0 \}$. If $\dim_H p_\theta(A) < u$, then $\theta \in S_t$ for a rational $t$ with $\dim_H p_\theta(A) < t < u$. A countable union has the supremum of the dimensions (@prop:haus-countable-stability). So it is enough to show $\dim_H S_t \le t$.

Suppose that $\dim_H S_t > t$. Then there is $\tau$ with $t < \tau \le 1$ and $\mathcal{H}^\tau(S_t) > 0$. As in @thm:mdns-frostman, where this step holds for every set, $h = \mathcal{H}^\tau_\infty(S_t) > 0$. Since $t < \dim_H A$, there is a measure $\mu$ on $A$ with mass $M > 0$ and $I_t(\mu) < \infty$. Let $\varepsilon > 0$.

*An open set.* Let $G$ be the set of the $\theta \in (0, \pi)$ with $\mathcal{H}^t_\infty(p_\theta(A)) < \varepsilon$. It contains $S_t$ except perhaps the point $0$, so $\mathcal{H}^\tau_\infty(G) \ge h$. And $G$ is open. For if $\theta \in G$, then we can enlarge the sets of a cover a little, so that they are open and their sum is still less than $\varepsilon$. They cover the compact set $p_\theta(A)$ and also $p_{\theta'}(A)$ for $\theta'$ near $\theta$, because $|p_\theta(x) - p_{\theta'}(x)| \le |x| \, |\theta - \theta'|$.

*A measure on $G$.* The set $G$ is the union of the dyadic intervals in $[0, 4)$ that it contains, and so it is the disjoint union of the maximal ones. Let $\lambda$ be the measure of @lem:mdns-greedy for them, with $n = 1$ and the exponent $\tau$. It lives on $G$, and with $\kappa = 2^\tau/\omega_\tau$
$$ \kappa h \le \lambda(G) \le 4^\tau \le 4 . $$ {#eq:mdns-lambda-mass}
An interval of length $r$ meets at most two dyadic intervals with a side $\ell \in (r, 2r]$. So its measure $\lambda$ is at most $2 (2r)^\tau \le 4 r^\tau$, as in the proof of @thm:mdns-frostman.

*An average with $\lambda$.* Let $z \ne 0$. For $0 < \varrho < |z|$ the set of the $\theta \in [0, \pi)$ with $|p_\theta(z)| \le \varrho$ consists of at most two intervals of length at most $\pi \varrho/|z|$. So its measure is at most $8 (\pi \varrho/|z|)^\tau$. The layer-cake formula with $\varrho = v^{-1/t}$ gives
$$ \int \frac{d\lambda(\theta)}{|p_\theta(z)|^t} \le \int_0^{|z|^{-t}} 4 \, dv + \int_{|z|^{-t}}^\infty \frac{8 \pi^\tau}{|z|^\tau} v^{-\tau/t} \, dv = \Big( 4 + \frac{8 \pi^\tau t}{\tau - t} \Big) \frac{1}{|z|^t} . $$ {#eq:mdns-lambda-average}
Let $c$ be the constant in the bracket. By Tonelli's theorem $\int I_t(\mu_\theta) \, d\lambda(\theta) \le c \, I_t(\mu)$. So there is $\theta \in G$ with $I_t(\mu_\theta) \le c \, I_t(\mu)/\lambda(G)$. By @eq:mdns-energy-content and @eq:mdns-lambda-mass
$$ \varepsilon > \mathcal{H}^t_\infty(p_\theta(A)) \ge \frac{\omega_t}{2^t} \cdot \frac{M^2 \, \kappa h}{4 c \, I_t(\mu)} . $$
The right side is positive and does not depend on $\varepsilon$. For small $\varepsilon$ this is a contradiction.
:::

For $u = 1$ and $\dim_H A \ge 1$ the bound $1$ says nothing, since every set of directions has at most this dimension. But for each $u < 1$ it is new information: the set of the directions with $\dim_H p_\theta(A) < u$ has a dimension less than $1$. The question for the best bound was open for more than fifty years. The next section has the answer.

::: check chk:mdns-projections
1. Where does the proof of part 1 of @thm:mdns-projections use $t < 1$?
2. Let $A$ be a segment. Which directions are exceptional for $u = 1$, and what does @prop:mdns-kaufman say for $u < 1$?
3. Does part 2 of the theorem say that $p_\theta(A)$ contains an interval?
:::
