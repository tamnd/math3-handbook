---
title: The oscillation decreases
---

## The price of a step

@thm:edg-bounded controls the size of $u$, and not its changes. A bounded function can jump. What forbids a jump is the energy: a function in $W^{1,2}$ cannot go from one level to another without a gradient in between, and a gradient on a small set is expensive (@fig:edg-isoperimetric).

::: lemma lem:edg-isoperimetric (The price of a step)
Let $u \in W^{1,2}(B_r)$ and $k < l$. Let $P = \{ u \le k \}$, $Q = \{ u \ge l \}$ and $M = \{ k < u < l \}$ be the parts of $B_r$. Then
$$ (l - k) \, |P| \, |Q| \le C \, r^{n+1} \int_M |\nabla u| \, dx \le C \, r^{n+1} \, |M|^{1/2} \Big( \int_M |\nabla u|^2 \, dx \Big)^{1/2} , $$ {#eq:edg-isoperimetric}
where $C$ depends only on $n$.
:::

::: figure fig:edg-isoperimetric {fig=n11-edg-isoperimetric width=0.9}
(a) The three sets of @lem:edg-isoperimetric in a disc. (b) A section of $u$ along the dashed line. The function climbs from $k$ to $l$ over the shaded set $M$. If $M$ is thin, the slope is steep.
:::

::: proof
Let $v = \min \big( (u - k)_+ , \, l - k \big)$. Then $v = 0$ on $P$, $v = l - k$ on $Q$, and $\nabla v$ is $\nabla u$ on $M$ and $0$ elsewhere (@lem:esb-truncation). Let $m$ be the mean of $v$ over $B_r$. By @thm:esm-poincare-wirtinger with $p = 1$, scaled to $B_r$,
$$ m \, |P| + (l - k - m) \, |Q| \le \int_{B_r} |v - m| \, dx \le C r \int_M |\nabla u| \, dx . $$
The left side is at least $(l - k) \min(|P|, |Q|) \ge (l - k) \, |P| \, |Q| / |B_r|$. The second inequality is that of Cauchy and Schwarz.
:::

So if $u$ has an energy bound and $P$ and $Q$ both have a definite size, then $M$ has a definite size too. This is De Giorgi's second idea, and here is how he used it.

::: lemma lem:edg-oscillation (A gap below the maximum)
Let $\theta \in (0, 1)$. There is $\eta \in (0, \frac12)$ that depends only on $n$, $q$, $a_0$, $a_1$ and $\theta$ with the following property. Let $w$ satisfy the level inequalities @eq:edg-levels in $B_R$ with a number $N \le \eta$, let $w \le 1$ in $B_R$, and
$$ |\{ w \le 0 \} \cap B_{R/2}| \ge \theta \, |B_{R/2}| . $$
Then $w \le 1 - \eta$ in $B_{R/4}$.
:::

::: proof
*Plan.* We look at $w$ through a glass that enlarges the zone below $1$ by $2$, again and again. At each step the zero set keeps its size. If the set of large values also kept its size, then the zone between would have a definite volume at each step, and these zones are disjoint. So after a bounded number of steps the set of large values is small. Then @thm:edg-bounded says that there are none in the smaller ball.

Let $R = 1$. For $j \ge 0$ let
$$ w_j = 2^j (w - 1) + 1 , \qquad \text{so that} \quad w_0 = w , \quad w_{j+1} = 2 w_j - 1 , \quad w_j \le 1 . $$
Then $w_j = 2^j (w - (1 - 2^{-j}))$ satisfies the level inequalities with the number $2^j N$. Let
$$ P_j = \{ w_j \le 0 \} , \quad M_j = \{ 0 < w_j < \tfrac12 \} , \quad Q_j = \{ w_j \ge \tfrac12 \} = \{ w_{j+1} \ge 0 \} $$
be the parts of $B_{1/2}$. We have $P_j \supset P_0$, so $|P_j| \ge \theta |B_{1/2}|$. The set $M_j$ is $\{ 1 - 2^{-j} < w < 1 - 2^{-j-1} \}$. So the sets $M_j$ are disjoint.

Let $J \ge 1$ and $2^J N \le 1$. For $j < J$ use @eq:edg-levels with $k = 0$ and a fixed cutoff function that is $1$ on $B_{1/2}$. Because $0 \le (w_j)_+ \le 1$, this gives $\int_{B_{1/2}} |\nabla (w_j)_+|^2 \, dx \le C$. Now @lem:edg-isoperimetric for $(w_j)_+$ with the levels $0$ and $\frac12$ shows
$$ \tfrac12 \, \theta \, |B_{1/2}| \, |Q_j| \le C |M_j|^{1/2} , \qquad \text{so} \quad |Q_j|^2 \le C_1 |M_j| . $$ {#eq:edg-thin-zone}
Let $\mu > 0$. If $|Q_j| > \mu$ for all $j < J$, then $J \mu^2 \le C_1 \sum_j |M_j| \le C_1 |B_{1/2}|$. So for $J > C_1 |B_{1/2}| / \mu^2$ there is a $j < J$ with $|Q_j| \le \mu$.

For this $j$ we have $0 \le (w_{j+1})_+ \le 1$, and $(w_{j+1})_+ = 0$ in $B_{1/2} \setminus Q_j$. With the constant $C_2 \ge 1$ of @thm:edg-bounded, in the ball $B_{1/2}$,
$$ \sup_{B_{1/4}} w_{j+1} \le C_2 \Big( \Big( \frac{\mu}{|B_{1/2}|} \Big)^{1/2} + 2^{j+1} N \Big) . $$
Choose first $\mu = |B_{1/2}| / (4 C_2)^2$, then $J$, and then $\eta = 2^{-J} / (4 C_2)$. For $N \le \eta$ the right side is at most $\frac14 + \frac14$. So $w_{j+1} \le \frac12$ in $B_{1/4}$, which means $w \le 1 - 2^{-j-2} \le 1 - 2^{-J-1} \le 1 - \eta$.
:::

The number $J$ of steps is large. So $\eta$ is tiny, but it depends on nothing that we do not know.

## Hölder continuity

::: lemma lem:edg-decay (From one step to all scales)
Let $\omega \colon (0, \rho] \to [0, \infty)$ be increasing, and let $0 < \eta < 1$, $\sigma > 0$ and $K \ge 0$ with
$$ \omega(r/4) \le (1 - \eta) \, \omega(r) + K (r/\rho)^\sigma \qquad \text{for } 0 < r \le \rho . $$ {#eq:edg-decay-step}
Let $0 < \gamma \le \min(\sigma, 1)$ with $4^\gamma (1 - \eta) \le 1 - \frac\eta2$. Then $\omega(r) \le C (r/\rho)^\gamma ( \omega(\rho) + K )$ for $0 < r \le \rho$, where $C$ depends only on $\eta$.
:::

::: proof
Let $z_j = 4^{j\gamma} \omega(4^{-j} \rho)$. Then $z_{j+1} \le (1 - \frac\eta2) z_j + 4K$, because $4^{j\gamma} 4^{-j\sigma} \le 1$ and $4^\gamma \le 4$. By induction $z_j \le \omega(\rho) + \frac{8K}{\eta}$. If $4^{-j-1} \rho < r \le 4^{-j} \rho$, then $\omega(r) \le 4^{-j\gamma} z_j \le 4 \, (r/\rho)^\gamma z_j$.
:::

::: theorem thm:edg-holder (De Giorgi-Nash-Moser theorem)
Let $U \subset \mathbb{R}^n$ be open and bounded, $q > n$, $f \in L^{q/2}(U)$ and $F \in L^q(U; \mathbb{R}^n)$. There are $\gamma \in (0, 1)$ and $C$ that depend only on $n$, $q$, $a_0$ and $a_1$ with the following property. Let $u \in H^1(U)$ be a weak solution of $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ in $U$. After a change on a null set $u$ is continuous, and for each ball $B_R = B_R(x_0) \subset U$ and each $m \in \mathbb{R}$
$$ |u(x) - u(y)| \le C \Big( \frac{|x - y|}{R} \Big)^\gamma \big( m_2(u - m, B_R) + N_R \big) \qquad \text{for } x, y \in B_{R/2} . $$ {#eq:edg-holder}
If $f = 0$ and $F = 0$, then $\gamma$ and $C$ depend only on $n$, $a_0$ and $a_1$.
:::

This is the **De Giorgi-Nash-Moser theorem**.

::: proof
Let $x \in B_{R/2}(x_0)$ and $\rho = \frac R4$. All balls $B_r$ in this proof have the center $x$. We have $B_{2\rho} \subset B_R(x_0)$, so @thm:edg-bounded for $u - m$ gives
$$ \sup_{B_\rho} |u - m| \le C E , \qquad E = m_2(u - m, B_R(x_0)) + N_R . $$
Let $\omega(r) = \sup_{B_r} u - \inf_{B_r} u$ be the *oscillation* of $u$ in $B_r$ for $r \le \rho$. The number of the data in $B_r$ is at most $(r/\rho)^\delta N_R$.

*One step.* Let $\omega(r) > 0$ and let $c$ be the middle between $\sup_{B_r} u$ and $\inf_{B_r} u$. The function $w = \frac{2}{\omega(r)} (u - c)$ has $|w| \le 1$ in $B_r$. One of the sets $\{ w \le 0 \}$ and $\{ -w \le 0 \}$ fills at least half of $B_{r/2}$. We may assume that it is the first one, because $-u$ solves an equation of the same form. Let $\eta$ be the number of @lem:edg-oscillation for $\theta = \frac12$. The function $w$ satisfies the level inequalities with the number $\frac{2}{\omega(r)} (r/\rho)^\delta N_R$. If this number is at most $\eta$, then $w \le 1 - \eta$ in $B_{r/4}$, and so $\omega(r/4) \le (1 - \frac\eta2) \, \omega(r)$. If not, then $\omega(r) < \frac2\eta (r/\rho)^\delta N_R$. In both cases
$$ \omega(r/4) \le \Big( 1 - \frac\eta2 \Big) \, \omega(r) + \frac2\eta \Big( \frac r\rho \Big)^\delta N_R . $$ {#eq:edg-one-step}

*All steps.* By @lem:edg-decay there is $\gamma$ that depends only on $\eta$ and $\delta$ with $\omega(r) \le C (r/\rho)^\gamma (\omega(\rho) + N_R) \le C (r/R)^\gamma E$. Let $x, y \in B_{R/2}(x_0)$ be Lebesgue points of $u$. If $|x - y| < \frac\rho2$, then $B_{2|x-y|}(x)$ is a neighborhood of both, and $|u(x) - u(y)| \le \omega(2|x - y|)$. This is @eq:edg-holder. If $|x - y| \ge \frac\rho2$, use $|u(x) - u(y)| \le 2CE$. So $u$ is uniformly continuous on the Lebesgue points of $B_{R/2}(x_0)$, which are almost all points, and it extends to a continuous function with the same inequality. Without right side take $q = 2n$.
:::

The step @eq:edg-one-step says that the oscillation loses a fixed part of itself from ball to ball. This is the **decay of oscillation** (@fig:edg-oscillation). It is a statement about one scale, and it holds at every scale with the same number $\eta$, because $a_0$ and $a_1$ do not change when we scale. For a continuous $A$ the operator would look more and more like one with constant coefficients. Here nothing improves in small balls. So we get an exponent, but not a derivative.

::: figure fig:edg-oscillation {fig=n11-edg-oscillation width=0.75}
The largest and the smallest value of $u = r^{1/2} \cos \theta$ in the balls with the radii $4^{-j}$, for $j = 0, \dots, 4$. The boxes show the band of values in each ball. From box to box the width goes down by the factor $\frac12$, which means $4^{-1/2}$.
:::

What is $\gamma$? The proof gives a number that is far smaller than $\sqrt{a_0 / a_1}$. For most uses this does not matter: any $\gamma > 0$ is a start, and a second argument then improves it. @sec:edg-hilbert is the best example.

::: check chk:edg-oscillation
1. In @lem:edg-isoperimetric let $n = 1$, $r = 1$, and let $u$ climb from $k$ to $l$ on an interval of length $\varepsilon$ in the middle. Compute both sides of the first inequality without $C$.
2. The function that is $0$ in the left half of the ball and $1$ in the right half is bounded and satisfies $w \le 1$. Which hypothesis of @lem:edg-oscillation fails?
3. Suppose that $\omega(r/4) \le \frac12 \omega(r)$ for all $r \le 1$. Which exponent follows?
4. Where does the proof of @thm:edg-holder use that $u$ is a solution, and not only a subsolution?
:::
