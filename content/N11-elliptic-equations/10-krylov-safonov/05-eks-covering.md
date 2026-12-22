---
title: From one scale to all
---

## A covering lemma

The measure estimate looks at one cube and one height. We want to use it on small cubes and with the heights $M$, $M^2$, $M^3$ and so on. A lemma about sets puts the small cubes together.

Cut $Q_1$ into $2^n$ equal cubes, cut each of them into $2^n$ equal cubes, and so on. All cubes that appear are the *dyadic cubes* of $Q_1$, with $Q_1$ itself. Each dyadic cube $Q \ne Q_1$ was cut from one cube of twice the side, its *predecessor*.

::: lemma lem:eks-covering (Covering by predecessors)
Let $E \subset G \subset Q_1$ be measurable, $0 < \delta < 1$ and $|E| \le \delta$. Suppose that for each dyadic cube $Q \ne Q_1$ with $|E \cap Q| > \delta \, |Q|$ the predecessor of $Q$ lies in $G$. Then $|E| \le \delta \, |G|$.
:::

::: proof
Take the stopping cubes of @lem:ecz-stopping-cubes for the function $\mathbf{1}_E$ on $Q_1$ and the height $\delta \ge |E|$. By the construction in its proof these are dyadic cubes $Q_1', Q_2', \dots$ without common interior points, and each was cut from a cube with a mean of at most $\delta$. In each of them $|E \cap Q_k'| > \delta \, |Q_k'|$, and $\mathbf{1}_E \le \delta < 1$ almost everywhere outside of them. So almost all points of $E$ are in one of these cubes. None of them is $Q_1$, because $|E| \le \delta$. So each has a predecessor $P_k$. By hypothesis $P_k \subset G$. The cube $P_k$ was cut, so the mean of $\mathbf{1}_E$ on it was not above $\delta$: $|E \cap P_k| \le \delta \, |P_k|$.

Two of the $P_k$ can be equal, or one can lie in another. Keep only those that lie in no larger one, each of them once. They have no common interior points, and they still cover almost all of $E$. So
$$ |E| \le \sum_P |E \cap P| \le \delta \sum_P |P| \le \delta \, |G| . $$
:::

@fig:eks-covering shows the cubes and their predecessors for a set $E$ with three parts.

::: figure fig:eks-covering {fig=n11-eks-covering width=0.9}
The covering lemma with $\delta = \frac12$. (a) The set $E$ in the unit square. (b) The largest dyadic cubes in which $E$ fills more than one half, with outlines, and the union $G$ of their predecessors, light. The lemma says $|E| \le \frac12 |G|$.
:::

The lemma turns information about cubes that are almost full into a gain. If the set $E$ is dense in $Q$, then the whole predecessor is in the larger set $G$. So $G$ is larger than $E$ by a fixed factor.

## Decay of the large values

::: theorem thm:eks-weak-harnack (Weak Harnack inequality)
There are universal constants $\varepsilon \in (0, 1)$ and $C$ with the following property. Let $R > 0$ and $Q_{4 \sqrt n R}(x_0) \subset U$. Let $u \in W^{2,n}_{\mathrm{loc}}(U)$ with $u \ge 0$ and $-A : D^2 u \ge f$ almost everywhere in $Q_{4 \sqrt n R}(x_0)$, with $f_- \in L^n(Q_{4 \sqrt n R}(x_0))$. Let
$$ N = \min_{Q_{3R}(x_0)} u + R \, \lVert f_- \rVert_{L^n(Q_{4 \sqrt n R}(x_0))} . $$ {#eq:eks-n}
Then for all $t > 0$
$$ |\{ x \in Q_R(x_0) : u(x) > t \}| \le C \, |Q_R| \, \Big( \frac Nt \Big)^\varepsilon . $$ {#eq:eks-decay}
:::

::: proof
*The normalized case.* Let first $x_0 = 0$, $R = 1$, $\min_{Q_3} u \le 1$ and $\lVert f_- \rVert_{L^n(Q_{4 \sqrt n})} \le \varepsilon_0$, as in @lem:eks-measure. We show by induction
$$ |\{ x \in Q_1 : u(x) > M^k \}| \le (1 - \mu)^k \qquad (k = 1, 2, \dots) . $$ {#eq:eks-induction}
For $k = 1$ this follows from @eq:eks-measure. Let $k \ge 2$, and let it be true for $k - 1$. We use @lem:eks-covering with
$$ E = \{ x \in Q_1 : u > M^k \} , \qquad G = \{ x \in Q_1 : u > M^{k-1} \} , \qquad \delta = 1 - \mu . $$
We have $E \subset G$ and $|E| \le |\{ x \in Q_1 : u > M \}| \le \delta$.

Let $Q = Q_{2^{-i}}(y_0)$ with $i \ge 1$ be a dyadic cube with $|E \cap Q| > \delta |Q|$, and let $P$ be its predecessor. Suppose that $P$ is not in $G$, so that $u(z) \le M^{k-1}$ for some $z \in P$. We look at $Q$ with a magnifying glass. Let
$$ v(y) = M^{-(k-1)} \, u(y_0 + 2^{-i} y) . $$ {#eq:eks-rescaled}
The map $y \mapsto y_0 + 2^{-i} y$ takes $Q_1$ to $Q$. It takes $Q_3$ to a cube that contains $P$, so $\min_{Q_3} v \le 1$. It takes $Q_{4 \sqrt n}$ into $Q_{4 \sqrt n}$, because $\frac12 + 2^{-i} \cdot 2 \sqrt n \le \frac12 + \sqrt n \le 2 \sqrt n$. So $v$ is defined and $\ge 0$ there. Its matrix is $A(y_0 + 2^{-i} y)$, with the same bounds, and its right side is $\tilde f(y) = 2^{-2i} M^{-(k-1)} f(y_0 + 2^{-i} y)$. The change of variables gives
$$ \lVert \tilde f_- \rVert_{L^n(Q_{4 \sqrt n})} \le 2^{-2i} \, 2^i \, M^{-(k-1)} \lVert f_- \rVert_{L^n(Q_{4 \sqrt n})} \le \varepsilon_0 . $$ {#eq:eks-rescaled-norm}
So @lem:eks-measure holds for $v$, and $|\{ y \in Q_1 : v \ge M \}| \le 1 - \mu$. In the old variables $|\{ x \in Q : u > M^k \}| \le \delta |Q|$. This contradicts the choice of $Q$, so $P \subset G$. The lemma gives $|E| \le \delta |G| \le (1 - \mu)^k$.

*A power.* Let $\varepsilon = - \frac{\log(1 - \mu)}{\log M}$, so that $M^{-\varepsilon} = 1 - \mu$. We have $0 < \varepsilon \le 1$, because $\mu \le \frac12$ and $M \ge 2$. For $s \ge 1$ take $k \ge 0$ with $M^k \le s < M^{k+1}$. Then
$$ |\{ x \in Q_1 : u > s \}| \le (1 - \mu)^k = \frac{M^{-\varepsilon (k+1)}}{1 - \mu} \le 2 s^{-\varepsilon} . $$ {#eq:eks-decay-one}
For $s < 1$ the right side is larger than $1 = |Q_1|$, so @eq:eks-decay-one holds for all $s > 0$.

*The general case.* Let $N > 0$ and $N' = (1 + \frac{1}{\varepsilon_0}) N$. The function $v(y) = \frac{1}{N'} u(x_0 + Ry)$ satisfies $\min_{Q_3} v \le 1$. Its right side is $\frac{R^2}{N'} f(x_0 + Ry)$, and the negative part of it has the norm $\frac{R}{N'} \lVert f_- \rVert_{L^n(Q_{4 \sqrt n R}(x_0))} \le \varepsilon_0$. So @eq:eks-decay-one holds for $v$. With $t = N' s$ this is @eq:eks-decay with $C = 2 (1 + \frac{1}{\varepsilon_0})^\varepsilon$. If $N = 0$, use the same argument with any number $N > 0$, and let it go to $0$.
:::

In the theorem we can make $\varepsilon$ smaller, since for $N > t$ the bound is trivial. So $\varepsilon < 1$ is no restriction. The proof shows why the exponent $n$ is right for $f$ also here: by @eq:eks-rescaled-norm the norm of $f$ in $L^n$ gets smaller on small cubes, by the factor $2^{-i}$. A change of scale does not hurt.

The name comes from the following form. Harnack's inequality bounds $\sup u$ by $\inf u$. For a supersolution we get only a mean value of a small power. By the layer-cake formula (@prop:fub-layer-cake), applied to $u^q$ with $q = \frac\varepsilon2$, and with $|\{ u > t \}| \le |Q_R|$ for $t \le N$,
$$ \frac{1}{|Q_R|} \int_{Q_R(x_0)} u^q \, dx \le N^q + C \int_N^\infty q \, t^{q-1} \Big( \frac Nt \Big)^{2q} dt = (1 + C) \, N^q . $$ {#eq:eks-mean}

::: example ex:eks-tiny (The size of the constants)
Let $n = 2$ and $a_0 = a_1 = 1$. Then $\alpha = 2$, $K = 20.57$ and $M = 985$. At $0$ we have $-\Delta \varphi = 63195$, and this is $C_\varphi$. With $C_* = \frac{4 \sqrt2}{2 \sqrt\pi} = 1.596$ the proof gives $\mu = (2 \cdot 1.596 \cdot 63195)^{-2} = 2.46 \cdot 10^{-11}$ and $\varepsilon = 3.6 \cdot 10^{-12}$. For $-\Delta$ and $f = 0$ a chain of mean values gives $\varepsilon = 1$. So the proof shows that $\varepsilon$ is positive, and nothing more.
:::

::: example ex:eks-decay (The exponent must be small)
The small $\varepsilon$ is not only a weakness of the proof. Let $n \ge 2$, and let $A(x)$ have the eigenvalue $a_0$ in the direction of $x$ and $a_1$ in the orthogonal directions. Let $q = (n - 1) \frac{a_1}{a_0} - 1 > 0$ and $u(x) = (|x|^2 + \delta^2)^{-q/2}$ with $\delta > 0$. The second derivatives of $u$ give
$$ A : D^2 u = q \, (|x|^2 + \delta^2)^{-\frac q2 - 2} \big( (q + 2) a_0 |x|^2 - (a_0 + (n - 1) a_1) (|x|^2 + \delta^2) \big) . $$
Since $(q + 2) a_0 = a_0 + (n-1) a_1$, this is negative. So $u$ is a positive supersolution, and $\min_{Q_3} u \le (\frac{9n}{4})^{-q/2}$ for all $\delta$. But for $\delta \to 0$ and large $t$ the set $\{ u > t \}$ tends to a ball of radius $t^{-1/q}$, with the measure $\omega_n \, t^{-n/q}$. So @eq:eks-decay can hold only with $\varepsilon \le \frac nq$, and this bound tends to $0$ as $\frac{a_1}{a_0} \to \infty$. @fig:eks-decay shows three cases.
:::

::: figure fig:eks-decay {fig=n11-eks-decay width=0.8}
The measure of $\{ u > t \} \cap Q_1$ against $t$ for the functions of @ex:eks-decay in the plane with $a_0 = 1$, $a_1 = k$ and $\delta = 0.001$. On the logarithmic scales the slopes are $-\frac{2}{k-1}$: $-2$ for $k = 2$, $-1$ for $k = 3$ and $-\frac12$ for $k = 5$.
:::

::: check chk:eks-covering
1. In @lem:eks-covering let $\delta = \frac12$ and $E = [0, \frac14]$, in dimension $1$ with $[0, 1]$ in the place of $Q_1$. Which set $G$ is the smallest one that is allowed?
2. Why does the proof of @thm:eks-weak-harnack need @lem:eks-measure for all matrices with the same bounds, and not only for the given $A$?
3. Let $u \ge 0$ with $-A : D^2 u \ge 0$ in $Q_{4 \sqrt n}$ and $u(x) = 0$ for some $x \in Q_3$. What does @thm:eks-weak-harnack say about $u$ in $Q_1$?
:::
