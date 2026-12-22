---
title: A positive measure
---

From here on $b = 0$ and $c = 0$. A constant is called *universal* if it depends only on $n$, $a_0$ and $a_1$. The matrix $A$ is measurable with these bounds, and nothing else is known about it. We write $Q_l(x_0)$ for the closed cube with center $x_0$ and side $l$, with sides parallel to the axes, and $Q_l = Q_l(0)$.

## The plan of the next three sections

Let $u \ge 0$ be a solution, and let $u \le 1$ at one point. Harnack's inequality says that $u$ is not large at any point nearby. We reach it in three steps.

1. In a cube $u$ is at most $M$ on a set of positive measure (this section).
2. The part of the cube where $u$ is larger than $M^k$ decays like a power (@sec:eks-covering).
3. If $u$ were large at one point, it would be larger at a point near it, then larger again, and it would not be bounded (@sec:eks-harnack).

The first step is the only one that uses the equation directly. It uses it through @thm:eks-abp. The next two steps move cubes.

## A barrier

To apply the maximum principle to $u$ we need a function to compare it with.

::: lemma lem:eks-barrier (Barrier)
There are a function $\varphi \in C^2(\mathbb{R}^n)$ and universal constants $M \ge 2$ and $C_\varphi$ with

1. $\varphi \ge 2$ on $Q_3$, and $\varphi \le M$ on $\mathbb{R}^n$;
2. $\varphi \le 0$ outside the ball $B_{2 \sqrt n}$;
3. $-A : D^2 \varphi \le C_\varphi \, \mathbf{1}_{Q_1}$ for each symmetric matrix $A$ with eigenvalues between $a_0$ and $a_1$.
:::

::: proof
*A power of $|x|$.* Let $\alpha = n \, \frac{a_1}{a_0}$. For $x \ne 0$ the Hessian of $|x|^{-\alpha}$ is $\alpha |x|^{-\alpha - 2} \big( (\alpha + 2) \frac{x \otimes x}{|x|^2} - I \big)$. So
$$ A : D^2 |x|^{-\alpha} = \alpha \, |x|^{-\alpha - 2} \Big( (\alpha + 2) \frac{Ax \cdot x}{|x|^2} - \operatorname{tr} A \Big) \ge \alpha \, |x|^{-\alpha - 2} \big( (\alpha + 2) a_0 - n a_1 \big) > 0 . $$ {#eq:eks-power}
A high power beats the trace, because the one positive second derivative wins against $n - 1$ negative ones.

*Repair at $0$.* Let $g(s) = s^{-\alpha/2}$ for $s \ge \frac1{16}$, and for $0 \le s < \frac1{16}$ let $g$ be the Taylor polynomial of degree $2$ of this function at $\frac1{16}$. Then $g$ is of class $C^2$. It is decreasing, because on $[0, \frac1{16}]$ the derivative $g'(s) = g'(\frac1{16}) + g''(\frac1{16}) (s - \frac1{16})$ is negative. Let
$$ \varphi(x) = K \big( g(|x|^2) - (4n)^{-\alpha/2} \big) , \qquad K = \frac{2}{(9n/4)^{-\alpha/2} - (4n)^{-\alpha/2}} . $$ {#eq:eks-barrier}

*The three claims (@fig:eks-barrier).* For $x \in Q_3$ we have $|x|^2 \le \frac{9n}{4}$, so $\varphi(x) \ge 2$. For $|x|^2 \ge 4n$ we have $\varphi(x) \le 0$. Let $M = \varphi(0)$, the maximum. For $|x| \ge \frac14$ claim 3 follows from @eq:eks-power. The ball $B_{1/4}$ lies in $Q_1$, and there $-A : D^2 \varphi \le \sqrt n \, a_1 \sup_{B_{1/4}} |D^2 \varphi| = C_\varphi$.
:::

::: figure fig:eks-barrier {fig=n11-eks-barrier width=0.85}
The barrier @eq:eks-barrier in the plane as a function of $|x|$, on a logarithmic scale, for $\frac{a_1}{a_0} = 1$ (lower curve at $0$) and $\frac{a_1}{a_0} = 2$ (upper curve). It is a power minus a constant for $|x| \ge \frac14$. It is $2$ at the corners of $Q_3$, where $|x| = \frac{3}{\sqrt2}$, and $0$ for $|x| = 2 \sqrt2$. The heights at $0$ are $985$ and about $91000$.
:::

## The measure estimate

::: lemma lem:eks-measure (Measure estimate)
There are universal constants $\varepsilon_0 > 0$ and $\mu \in (0, \frac12]$ such that, with $M$ from @lem:eks-barrier, the following is true. Let $Q_{4 \sqrt n} \subset U$, and let $u \in W^{2,n}_{\mathrm{loc}}(U)$ with $u \ge 0$ in $Q_{4 \sqrt n}$. Let $-A : D^2 u \ge f$ almost everywhere in $Q_{4 \sqrt n}$ with $\lVert f_- \rVert_{L^n(Q_{4 \sqrt n})} \le \varepsilon_0$, and let $\min_{Q_3} u \le 1$. Then
$$ |\{ x \in Q_1 : u(x) < M \}| \ge \mu . $$ {#eq:eks-measure}
:::

The statement is the **measure estimate**. Functions in $W^{2,n}_{\mathrm{loc}}(U)$ are continuous by @thm:esm-embedding, so the minimum over $Q_3$ is attained.

::: proof
Let $B = B_{2 \sqrt n}$ and $w = \varphi - u$. The closure of $B$ is in $Q_{4 \sqrt n}$, and $w \le 0$ on $\partial B$, because there $\varphi \le 0 \le u$. At a point of $Q_3$ with $u \le 1$ we have $w \ge 2 - 1 = 1$, and $Q_3 \subset B$. Almost everywhere in $B$
$$ -A : D^2 w \le C_\varphi \, \mathbf{1}_{Q_1} + f_- . $$
We apply @thm:eks-abp to $w$ in $B$ with $m = 0$. The diameter of $B$ is $4 \sqrt n$. With $C_* = \frac{4 \sqrt n}{a_0} C_n$ and Minkowski's inequality
$$ 1 \le \max_{\bar B} w \le C_* \Big( C_\varphi \, |\{ w > 0 \} \cap Q_1|^{1/n} + \lVert f_- \rVert_{L^n(B)} \Big) . $$
Let $\varepsilon_0 = \frac{1}{2 C_*}$. Then the last term contributes at most $\frac12$. Where $w > 0$, we have $u < \varphi \le M$. So $\frac12 \le C_* C_\varphi \, |\{ u < M \} \cap Q_1|^{1/n}$, and @eq:eks-measure holds with the smaller one of $\frac12$ and $(2 C_* C_\varphi)^{-n}$ as $\mu$.
:::

The integral in @eq:eks-abp runs only over the set where the function is positive. This is where the measure comes from. A bound with the norm over all of $B$ would say nothing.

Why is the estimate true? If $u$ were larger than $M$ almost everywhere in $Q_1$, the barrier would lie below $u$ there, and outside $Q_1$ the barrier is a subsolution. So $u$ would stay above the barrier up to $Q_3$, and it could not be $\le 1$ there. In the words of probability: a random walk that starts in $Q_3$ enters $Q_1$ with a positive probability, and it even hits each set of almost full measure in $Q_1$. The end of @sec:eks-computing has more on this walk.

::: check chk:eks-measure
1. Let $n = 1$. A concave function $u \ge 0$ on $[-2, 2]$ has $u(x_0) \le 1$ for a point $x_0 \in [-\frac32, \frac32]$. Show that $u \le 7$ on $[-\frac32, \frac32]$.
2. Which property of $\varphi$ fails if we take $\varphi = K(|x|^{-\alpha} - (4n)^{-\alpha/2})$ without the repair?
3. Suppose that @eq:eks-abp held only with the norm of $L^p$ for one $p > n$, and with another constant. Would the lemma still follow? Which numbers change?
:::
