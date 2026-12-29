---
title: One variable and the inequality of the Markov brothers
---

Take $\mathrm{OR}_n$ and average it over each layer of the cube, the set of points with exactly $k$ coordinates $-1$. The layer $k = 0$ is the point $(1, \dots, 1)$ with the value $1$, and every other layer has the value $-1$. Suppose a real polynomial $P$ has these $n + 1$ values at $k = 0, 1, \dots, n$. Then $P + 1$ has the $n$ roots $1, \dots, n$ and the value $2$ at $0$, so $P$ has degree at least $n$. The lemma below shows that $\deg P \le \deg \mathrm{OR}_n$ for the right choice of $P$. So $\deg \mathrm{OR}_n \ge n$, and no function of $n$ bits has a larger degree, so $\deg \mathrm{OR}_n = n$. Here $s = \mathrm{bs} = n$ as well, by @sec:dsen-sensitivity.

For a general $f$ the polynomial need not have so many roots. What remains is its slope. A polynomial of low degree that stays between $-1$ and $1$ on an interval cannot be steep, and the Markov brothers made this exact.

## A mean over the layers

For $y \in \{-1, 1\}^b$ let $|y|$ be the number of coordinates $-1$ of $y$.

::: lemma lem:dsen-symmetrization (A mean over layers is a polynomial) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Let $g \colon \{-1, 1\}^b \to \mathbb{R}$ have degree at most $d$. Then there is a real polynomial $P$ of degree at most $d$ such that, for $k = 0, 1, \dots, b$, the number $P(k)$ is the mean of $g(y)$ over the $\binom{b}{k}$ points with $|y| = k$.
:::

::: proof
The mean over a layer is linear in $g$, so it is enough to treat one character $\chi_T$ with $|T| = t \le d$. Put $w_i = \frac{1}{2}(1 - y_i)$, which is $1$ when $y_i = -1$. Then $y_i = 1 - 2 w_i$, and

$$ \chi_T(y) = \prod_{i \in T} (1 - 2 w_i) = \sum_{U \subseteq T} (-2)^{|U|} \prod_{i \in U} w_i . $$

The product $\prod_{i \in U} w_i$ is $1$ exactly when all coordinates in $U$ are $-1$. In the layer $k$, the share of such points is $\binom{b - u}{k - u} / \binom{b}{k}$ with $u = |U|$, which is

$$ \frac{k (k - 1) \cdots (k - u + 1)}{b (b - 1) \cdots (b - u + 1)} . $$

This is a polynomial in $k$ of degree $u$, and it is correct also for $k < u$, where both sides are $0$. So the mean of $\chi_T$ over the layer $k$ is a polynomial in $k$ of degree at most $t \le d$.
:::

## The inequality of the Markov brothers

::: theorem thm:dsen-markov (Inequality of the Markov brothers) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean; Mathlib has Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one, which bounds the derivatives at points x with 1 <= x"}
Let $p$ be a real polynomial of degree at most $d$ with $|p(x)| \le 1$ for all $x \in [-1, 1]$. Then $|p'(x)| \le d^2$ for all $x \in [-1, 1]$.
:::

The Chebyshev polynomial $T_d$ is the polynomial with $T_d(\cos \theta) = \cos d\theta$. It exists, since $T_0 = 1$, $T_1 = x$ and $T_{d+1} = 2x T_d - T_{d-1}$, by $\cos(d+1)\theta + \cos(d-1)\theta = 2 \cos \theta \cos d\theta$. For $d \ge 1$ it has the leading coefficient $2^{d-1}$. It stays between $-1$ and $1$ on $[-1, 1]$, and @fig:dsen-markov shows that $T_5$ reaches the slope $25$ at $x = 1$. Step 4 of the proof shows $T_d'(1) = d^2$ for every $d \ge 1$, so the bound is sharp.

::: figure fig:dsen-markov {fig=d9-dsen-markov width=0.7}
The Chebyshev polynomial $T_5(x) = 16x^5 - 20x^3 + 5x$ on $[-1, 1]$, with the band $-1 \le y \le 1$ shaded. It touches the edges of the band six times. The short line at $x = 1$ is its tangent, with the slope $T_5'(1) = 25 = 5^2$.
:::

::: proof
Plan: first prove a bound for a trigonometric polynomial by counting its zeros. Put $x = \cos \theta$; this gives $\sqrt{1 - x^2} \, |p'(x)| \le d$, which is good away from $\pm 1$. Near $\pm 1$, write $p'$ by interpolation at the zeros of $T_d$.

A *trigonometric polynomial* of degree at most $d$ is $t(\theta) = a_0 + \sum_{k=1}^d (a_k \cos k\theta + b_k \sin k\theta)$ with real coefficients. Its derivative is again one of degree at most $d$.

*Step 1: zeros.* A nonzero $t$ has at most $2d$ zeros in each interval $[\alpha, \alpha + 2\pi)$. Put $z = e^{i\theta}$. Then $\cos k\theta = \frac{1}{2}(z^k + z^{-k})$ and $\sin k\theta = \frac{1}{2i}(z^k - z^{-k})$, so $t(\theta) = z^{-d} Q(z)$ with a polynomial $Q$ of degree at most $2d$. If $Q = 0$ then $t = 0$, so $Q \ne 0$ has at most $2d$ roots. Distinct $\theta$ in the interval give distinct $z$.

*Step 2: Bernstein's inequality.* If $|t| \le 1$ everywhere, then $|t'| \le d$ everywhere. For $d = 0$ the function $t$ is constant and $t' = 0$, so let $d \ge 1$. Suppose $|t'(\tau)| > d$ at some point $\tau$. Multiply $t$ by a number $\lambda < 1$ close to $1$, and by $-1$ if needed. Now $|t| < 1$ everywhere and $t'(\tau) > d$. Since $|t(\tau)| < 1$, we can choose $\alpha$ with $d(\tau - \alpha) = -\arccos t(\tau)$, and put $S(\theta) = \cos d(\theta - \alpha)$. Then $S(\tau) = t(\tau)$ and $S'(\tau) = d \sqrt{1 - t(\tau)^2} \le d < t'(\tau)$.

Let $R = S - t$, a trigonometric polynomial of degree at most $d$ with $R(\tau) = 0$ and $R'(\tau) < 0$. Since $S$ does not change when $\alpha$ moves by $2\pi/d$, we may assume $\alpha < \tau < \alpha + 2\pi$. Then $d(\tau - \alpha)$ lies in $(j\pi, (j+1)\pi)$ for an odd $j$, since its sine is negative. It is not a multiple of $\pi$, since $|S(\tau)| < 1$. At the $2d + 1$ points $\theta_i = \alpha + i\pi/d$ with $i = 0, \dots, 2d$ we have $S(\theta_i) = (-1)^i$ and $|t| < 1$, so $R(\theta_i)$ has the sign $(-1)^i$. So $R$ has a zero in each of the $2d$ intervals $(\theta_i, \theta_{i+1})$ with $0 \le i < 2d$. Now look at the interval $(\theta_j, \theta_{j+1})$ that contains $\tau$, with the odd $j$ from above. Since $j$ is odd, $R < 0$ at its left end and $R > 0$ at its right end. But $R > 0$ immediately left of $\tau$ and $R < 0$ immediately right of it, since $R'(\tau) < 0$. So this interval holds three zeros: one on each side of $\tau$, and $\tau$. In total $R$ has at least $2d + 2$ zeros in $(\alpha, \alpha + 2\pi)$, and $R \ne 0$ since $R'(\tau) \ne 0$. This contradicts Step 1.

*Step 3: the bound away from the ends.* Let $t(\theta) = p(\cos \theta)$. Each power $\cos^k \theta$ is a combination of $\cos j\theta$ with $j \le k$, by $2 \cos a \cos b = \cos(a + b) + \cos(a - b)$ and induction. So $t$ is a trigonometric polynomial of degree at most $d$ with $|t| \le 1$. Its derivative is $t'(\theta) = -\sin \theta \, p'(\cos \theta)$, and Step 2 gives

$$ \sqrt{1 - x^2} \, |p'(x)| \le d \qquad \text{for } x \in [-1, 1] . $$ {#eq:dsen-bernstein}

*Step 4: near the ends.* Let $d \ge 1$; for $d = 0$ we have $p' = 0$. The zeros of $T_d$ are $t_j = \cos \theta_j$ with $\theta_j = (2j - 1)\pi/(2d)$ for $j = 1, \dots, d$, all in $(-1, 1)$, so $T_d = 2^{d-1} \prod_j (x - t_j)$. From $T_d(\cos \theta) = \cos d\theta$ we get $T_d'(\cos \theta) \sin \theta = d \sin d\theta$. At $\theta_j$ this gives $|T_d'(t_j)| = d / \sin \theta_j$, and as $\theta \to 0$ it gives $T_d'(1) = d^2$.

The polynomial $q = p'$ has degree at most $d - 1$, so it equals its interpolation polynomial at the $d$ nodes $t_j$:

$$ q(x) = \sum_{j=1}^d q(t_j) \, \frac{T_d(x)}{(x - t_j) \, T_d'(t_j)} . $$

By @eq:dsen-bernstein, $|q(t_j)| \le d / \sin \theta_j = |T_d'(t_j)|$. Here $T_d(x)/(x - t_j)$ means the polynomial $2^{d-1} \prod_{k \ne j} (x - t_k)$. So

$$ |p'(x)| \le \sum_{j=1}^d \Big| 2^{d-1} \prod_{k \ne j} (x - t_k) \Big| . $$

For $x \ge t_1$, the largest node, all factors are at least $0$. Then the sum is $T_d'(x)$, by the product rule. No product decreases on $[t_1, \infty)$, so $|p'(x)| \le T_d'(1) = d^2$ on $[t_1, 1]$. For $x \le -t_1$, apply this to $p(-x)$. For $|x| < t_1$ we have $\sqrt{1 - x^2} > \sin \frac{\pi}{2d} \ge \frac{1}{d}$, since $\sin u \ge 2u/\pi$ for $0 \le u \le \pi/2$ by the concavity of the sine. Then @eq:dsen-bernstein gives $|p'(x)| < d^2$.
:::

## Block sensitivity and degree

::: theorem thm:dsen-degree-bs (Nisan and Szegedy) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Every Boolean function $f$ satisfies $\mathrm{bs}(f) \le 2 (\deg f)^2$.
:::

::: proof
Plan: from a point with $b$ disjoint sensitive blocks, build a function of $b$ new bits of degree at most $d$. Average it over the layers to get a polynomial $P$ that is bounded at the integers $0, \dots, b$ and falls by $2$ between $0$ and $1$. Bound $P$ on the whole interval $[0, b]$ by its largest slope $c$. Then Markov's inequality bounds $c$ by itself, and we solve for $c$.

Let $d = \deg f$ and $b = \mathrm{bs}(f)$. If $b = 0$ there is nothing to prove. Else pick $x$ and disjoint sensitive blocks $B_1, \dots, B_b$ at $x$. For $y \in \{-1, 1\}^b$ let $z(y)$ be the point with $z_j = x_j y_i$ for $j \in B_i$, and $z_j = x_j$ for $j$ in no block. Let $g(y) = f(x) f(z(y))$. In each $\chi_S(z(y))$, the coordinates of $S$ in $B_i$ give a power of $y_i$ times signs, and $y_i^2 = 1$. So each term has degree at most $|S| \le d$, and $g$ is a polynomial of degree at most $d$ in the $y_i$. Moreover $g(1, \dots, 1) = f(x)^2 = 1$, and $g = -1$ at each point with exactly one coordinate $-1$, since that point gives $z = x^{\oplus B_i}$.

By @lem:dsen-symmetrization there is a polynomial $P$ of degree at most $d$ with $|P(k)| \le 1$ for $k = 0, \dots, b$, $P(0) = 1$ and $P(1) = -1$. So $d \ge 1$. Let $c$ be the largest value of $|P'|$ on $[0, b]$. By the mean value theorem $P'(\xi) = P(1) - P(0) = -2$ for some $\xi$ in $(0, 1)$, so $c \ge 2$.

Each $u \in [0, b]$ lies within $\frac{1}{2}$ of an integer $k \in \{0, \dots, b\}$. By the mean value theorem, $|P(u)| \le |P(k)| + \frac{c}{2} \le 1 + \frac{c}{2}$. Now rescale: $Q(v) = P\big( \frac{b}{2}(1 + v) \big) / (1 + \frac{c}{2})$ has degree at most $d$ and $|Q| \le 1$ on $[-1, 1]$. Its derivative is $Q'(v) = \frac{b}{2} P'(u) / (1 + \frac{c}{2})$ with $u = \frac{b}{2}(1 + v)$. Take $u$ where $|P'(u)| = c$. Then @thm:dsen-markov gives

$$ \frac{b}{2} \cdot \frac{c}{1 + c/2} \le d^2 , \qquad \text{that is} \qquad c \le \frac{2d^2}{b} + \frac{d^2}{b} \, c . $$

The slope $c$ is on both sides, so we solve for it. Suppose $b > 2d^2$. Then $d^2/b < \frac{1}{2}$, and

$$ c \Big( 1 - \frac{d^2}{b} \Big) \le \frac{2d^2}{b} \quad \text{gives} \quad c \le \frac{2d^2}{b - d^2} < \frac{2d^2}{d^2} = 2 , $$

since $b - d^2 > d^2$. This contradicts $c \ge 2$. Hence $b \le 2d^2$.
:::

For $\mathrm{OR}_n$ the theorem gives $n \le 2 (\deg \mathrm{OR}_n)^2$, much weaker than the truth $\deg \mathrm{OR}_n = n$. A. Tal improved the bound to $\mathrm{bs}(f) \le (\deg f)^2$ [@tal2013]; the volume does not prove this.

::: corollary cor:dsen-depth-degree (All the measures are close to the degree) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Every Boolean function $f$ satisfies $\mathrm{bs}(f) \le C(f) \le D(f) \le 16 (\deg f)^8$ and $\deg f \le D(f)$.
:::

::: proof
By @prop:dsen-certificates and @eq:dsen-chain, $D \le C^0 C^1 \le C^2 \le (s \cdot \mathrm{bs})^2 \le \mathrm{bs}^4$. By @thm:dsen-degree-bs, $\mathrm{bs}^4 \le 16 (\deg f)^8$. The other inequalities are in @prop:dsen-certificates and @prop:dsen-block.
:::

The exponent 8 is far from the truth. N. Nisan and R. Smolensky proved $D \le 2 (\deg f)^4$ [@buhrmandewolf2002], and G. Midrijānis proved $D \le 2 (\deg f)^3$ [@midrijanis2004]. Only the sensitivity is still outside.

::: check chk:dsen-markov

1. Find the polynomial $P$ of @lem:dsen-symmetrization for $\mathrm{Maj}_3$, from its values at $k = 0, 1, 2, 3$.
2. Find $T_2$ and $T_3$ from the recursion, and check $T_d'(1) = d^2$ for both.
3. Which bound does @thm:dsen-degree-bs give for a function of degree 2? Compare with @thm:dsen-nisan-szegedy.
:::
