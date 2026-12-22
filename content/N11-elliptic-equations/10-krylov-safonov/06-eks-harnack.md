---
title: The theorem of Krylov and Safonov
---

## Harnack's inequality

So far $u$ was a supersolution. If $u$ is a solution, the decay holds for $u$ and also for each function $K - u$ that is $\ge 0$. The two together give a bound at every point.

::: theorem thm:eks-harnack (Harnack inequality of Krylov and Safonov)
There is a universal constant $C$ with the following property. Let $B_{2R}(x_0) \subset U$, let $u \in W^{2,n}_{\mathrm{loc}}(U)$ with $u \ge 0$ in $B_{2R}(x_0)$ and $-A : D^2 u = f$ almost everywhere in $B_{2R}(x_0)$, with $f \in L^n(B_{2R}(x_0))$. Then
$$ \sup_{B_R(x_0)} u \le C \Big( \inf_{B_R(x_0)} u + R \, \lVert f \rVert_{L^n(B_{2R}(x_0))} \Big) . $$ {#eq:eks-harnack}
:::

This and @thm:eks-holder form the **Krylov-Safonov theorem**. For harmonic functions such an inequality follows from the mean value formula, and for smooth coefficients from the estimates of Chapter 6. The new fact is that $C$ knows only $n$, $a_0$ and $a_1$.

::: proof
*A normalized cube.* We claim: there is a universal $M_0$ such that $\max_{Q_{1/2}} u \le M_0$ if $Q_{4 \sqrt n} \subset U$, $u \ge 0$ and $-A : D^2 u = f$ in $Q_{4 \sqrt n}$, $\min_{Q_3} u \le 1$ and $\lVert f \rVert_{L^n(Q_{4 \sqrt n})} \le \varepsilon_0$. Under these conditions @eq:eks-decay-one says $|\{ u > s \} \cap Q_1| \le 2 s^{-\varepsilon}$ for all $s > 0$.

*A large value makes a larger one.* Let $\nu > 1$ be so close to $1$ that $(2(\nu - 1))^\varepsilon \le \frac16$. Suppose that $u(z) = h$ for some $z \in Q_{3/4}$ and a large $h$. Let $r$ be the number with
$$ r^n = 6 \, \Big( \frac h2 \Big)^{-\varepsilon} . $$ {#eq:eks-radius}
If $h \ge M_0$ and $M_0$ is large enough, then $r \le \frac14$ and $(\nu - 1) h \ge 1$. We show
$$ \max_{Q_{4 \sqrt n \, r}(z)} u > \nu h . $$ {#eq:eks-growth}
Suppose not. We have $Q_r(z) \subset Q_1$ and $Q_{4 \sqrt n \, r}(z) \subset Q_{4 \sqrt n}$, because $\frac38 + \frac{\sqrt n}{2} \le 2 \sqrt n$. By @eq:eks-decay-one
$$ \big| \{ u > \tfrac h2 \} \cap Q_r(z) \big| \le 2 \, \Big( \frac h2 \Big)^{-\varepsilon} = \frac{r^n}{3} . $$ {#eq:eks-large-part}
Now look at $u$ from above. The function
$$ v(y) = \frac{\nu h - u(z + ry)}{(\nu - 1) h} $$
is $\ge 0$ on $Q_{4 \sqrt n}$, and $v(0) = 1$. Its right side has the norm $\frac{r}{(\nu - 1) h} \lVert f \rVert_{L^n(Q_{4 \sqrt n \, r}(z))} \le \varepsilon_0$, as in @eq:eks-rescaled-norm. So @eq:eks-decay-one holds for $v$. If $u(z + ry) \le \frac h2$, then $v(y) \ge \frac{\nu - 1/2}{\nu - 1} > \frac{1}{2(\nu - 1)}$. So
$$ \big| \{ u \le \tfrac h2 \} \cap Q_r(z) \big| \le r^n \cdot 2 \, \big( 2 (\nu - 1) \big)^\varepsilon \le \frac{r^n}{3} . $$ {#eq:eks-small-part}
The two sets cover $Q_r(z)$, whose measure is $r^n$. This is a contradiction, and @eq:eks-growth holds.

*Repeat.* Suppose that $u(z_0) = h_0 > M_0$ for some $z_0 \in Q_{1/2}$. As long as $z_j \in Q_{3/4}$, @eq:eks-growth gives a point $z_{j+1}$ with
$$ h_{j+1} = u(z_{j+1}) > \nu h_j , \qquad |z_{j+1} - z_j|_\infty \le 2 \sqrt n \, r_j , \qquad r_j^n \le 6 \, \Big( \frac{\nu^j M_0}{2} \Big)^{-\varepsilon} . $$
The numbers $r_j$ are at most the terms of a geometric sequence, whose factor $\nu^{-\varepsilon/n}$ is universal. So if $M_0$ is large enough, $2 \sqrt n \sum_j r_j \le \frac18$. Then all $z_j$ are in $Q_{3/4}$, and $u(z_j) \to \infty$. But $u$ is continuous on the compact set $Q_{3/4}$. So there is no such $z_0$, and the claim is proved.

*A cube of any size.* Let $Q_{4 \sqrt n \, r}(x) \subset U$ and $u \ge 0$ there. For $N = \min_{Q_{3r}(x)} u + r \lVert f \rVert_{L^n(Q_{4 \sqrt n \, r}(x))} > 0$ the claim for $\frac{1}{N'} u(x + ry)$ with $N' = (1 + \frac{1}{\varepsilon_0}) N$ gives
$$ \max_{Q_{r/2}(x)} u \le C_H \, \Big( \min_{Q_{3r}(x)} u + r \, \lVert f \rVert_{L^n(Q_{4 \sqrt n \, r}(x))} \Big) . $$ {#eq:eks-harnack-cube}
For $N = 0$ use small numbers $N > 0$, as in the last proof.

*From cubes to balls.* Let $r = \frac{R}{4n}$ and $x \in B_R(x_0)$. The points of $Q_{4 \sqrt n \, r}(x)$ have a distance of at most $2 \sqrt n \, r \cdot \sqrt n = \frac R2$ from $x$, so this cube is in $B_{2R}(x_0)$. For $y \in B_R(x_0)$ cut the segment from $x$ to $y$ by points $x = z_0, z_1, \dots, z_{8n} = y$ into $8n$ equal parts. Each has a length of at most $\frac{2R}{8n} = r$, so $z_{i+1} \in Q_{3r}(z_i)$, and by @eq:eks-harnack-cube $u(z_i) \le C_H (u(z_{i+1}) + r F)$ with $F = \lVert f \rVert_{L^n(B_{2R}(x_0))}$. After $8n$ steps
$$ u(x) \le C_H^{8n} \, u(y) + 8n \, C_H^{8n} \, r F , $$
where we took $C_H \ge 1$. This is @eq:eks-harnack.
:::

The step from $h$ to $\nu h$ is a duel between two estimates. The set where $u$ is large is small, because $u$ is somewhere at most $1$. The set where $u$ is not large is small, because $u$ is $h$ at $z$ and at most $\nu h$ around it. A cube is not the union of two sets that are each at most a third of it.

## Hölder continuity

::: theorem thm:eks-holder (Hölder estimate of Krylov and Safonov)
There are universal constants $\gamma \in (0, 1)$ and $C$ with the following property. Let $B_{2R}(x_0) \subset U$, and let $u \in W^{2,n}_{\mathrm{loc}}(U)$ with $-A : D^2 u = f$ almost everywhere in $B_{2R}(x_0)$ and $f \in L^n(B_{2R}(x_0))$. Then for all $x, y \in B_R(x_0)$
$$ |u(x) - u(y)| \le C \, \Big( \frac{|x - y|}{R} \Big)^\gamma \Big( \sup_{B_{2R}(x_0)} |u| + R \, \lVert f \rVert_{L^n(B_{2R}(x_0))} \Big) . $$ {#eq:eks-holder}
:::

::: proof
Let $\sup_{B_{2R}(x_0)} |u| < \infty$, and let $F = \lVert f \rVert_{L^n(B_{2R}(x_0))}$. For $x \in B_R(x_0)$ and $0 < s \le R$ let $\omega(s)$ be the [[oscillation|oscillation]] $\sup u - \inf u$ of $u$ on $B_s(x)$, which is a subset of $B_{2R}(x_0)$.

*Two scales.* Let $0 < s \le \frac R2$, and let $m$ and $M$ be the infimum and the supremum of $u$ on $B_{2s}(x)$. The functions $u - m$ and $M - u$ are $\ge 0$ there, and they solve the equation with $f$ and $-f$. With $C$ from @thm:eks-harnack
$$ \sup_{B_s(x)} u - m \le C \big( \inf_{B_s(x)} u - m + sF \big) , \qquad M - \inf_{B_s(x)} u \le C \big( M - \sup_{B_s(x)} u + sF \big) . $$
The sum is $\omega(s) + \omega(2s) \le C (\omega(2s) - \omega(s)) + 2CsF$. So
$$ \omega(s) \le \theta \, \omega(2s) + 2sF , \qquad \theta = \max \Big( \frac{C-1}{C+1} , \frac34 \Big) < 1 . $$ {#eq:eks-osc}

*All scales.* From $s = 2^{-1} R$ down to $s = 2^{-k} R$ this gives
$$ \omega(2^{-k} R) \le \theta^k \, \omega(R) + 2RF \sum_{j=1}^k \theta^{k-j} 2^{-j} \le \theta^k \big( \omega(R) + 4RF \big) , $$ {#eq:eks-osc-all}
because $\frac{1}{2 \theta} \le \frac23$ and the powers of $\frac23$ have the sum $2$.

*Two points.* Let $\gamma = \log_2 \frac1\theta$, so $0 < \gamma < 1$. If $0 < |x - y| < R$, take $k \ge 0$ with $2^{-k-1} R \le |x - y| < 2^{-k} R$. Then
$$ |u(x) - u(y)| \le \omega(2^{-k} R) \le 2^{-k \gamma} \big( \omega(R) + 4RF \big) \le \Big( \frac{2 |x - y|}{R} \Big)^\gamma \big( 2 \sup_{B_{2R}(x_0)} |u| + 4RF \big) . $$
If $|x - y| \ge R$, the left side is at most $2 \sup |u|$, and there is nothing to show.
:::

The idea is that each time the radius is halved, a fixed part of the oscillation is lost. If $\frac{a_1}{a_0}$ is large, then $C$ is large, $\theta$ is close to $1$, and $\gamma$ is small.

Chapter 9 has the same two statements for divergence form, @thm:edg-harnack and @thm:edg-holder. The proofs have the same shape at the end and nothing in common at the start. There the energy gives an inequality for the level sets $\{ u > k \}$ in $L^2$. Here the contact set gives an inequality in $L^n$. Neither theorem follows from the other, since in general an operator with measurable coefficients in one form cannot be written in the other form.

::: example ex:eks-power-holder (The function of the opening)
Let $A$ and $\gamma$ be as in @prop:eks-nonuniqueness. The function $|x|^\gamma$ is not in $W^{2,n}(B_1)$, so @thm:eks-holder does not apply to it. But it is the limit of $u_\delta = (|x|^2 + \delta^2)^{\gamma/2}$, and these functions are smooth. The formula of @ex:eks-decay holds with $-\gamma$, $1 + b$ and $1$ in the place of $q$, $a_0$ and $a_1$. Since $(2 - \gamma)(1 + b) = n + b$, it gives
$$ A : D^2 u_\delta = \gamma \, (n + b) \, \delta^2 \, (|x|^2 + \delta^2)^{\frac\gamma2 - 2} . $$ {#eq:eks-power-delta}
As $\delta \to 0$ this tends to $0$ at each $x \ne 0$. Its norm in $L^n(B_1)$ is $\delta^{\gamma - 1}$ times a number with a positive limit, and it tends to $\infty$. So the uniqueness of @cor:eks-uniqueness and the example are compatible: seen in $L^n$, $u_\delta$ is far from a solution with the right side $0$.
:::

The estimate is also useful for smooth coefficients. If $A_k \to A$ almost everywhere with common bounds $a_0$ and $a_1$, the solutions $u_k$ have a common modulus of continuity inside $U$. So a subsequence converges uniformly on compact sets. For a rough $A$ one can take such a limit as a generalized solution. It may depend on the subsequence: Nadirashvili found a bounded measurable $A$ with two different limits [@nadirashvili1997].

::: check chk:eks-harnack
1. Why does the proof of @eq:eks-growth need that $u$ is a solution, and not only a supersolution?
2. Suppose that @thm:eks-harnack holds with $C = 9$ for some class of matrices. Which exponent $\gamma$ does the proof of @thm:eks-holder give?
3. Let $u \ge 0$ satisfy $A : D^2 u = 0$ in $\mathbb{R}^n$ and $u(0) = 0$. Show that $u = 0$.
:::
