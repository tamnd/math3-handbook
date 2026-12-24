---
title: Rearrangement
---

Symmetrization changes a set into a ball. For a function we do this with every superlevel set. We get a function with the same distribution of values whose graph is a round hill. The integral of $|\nabla u|^p$ does not become larger, and this proves an old claim about drums.

::: definition def:isop-rearrangement (Symmetric decreasing rearrangement)
Let $u \colon \mathbb{R}^n \to \mathbb{R}$ be measurable with $|\{|u| > t\}| < \infty$ for all $t > 0$. The **symmetric decreasing rearrangement** of $u$ is
$$ u^*(x) = \sup \big\{ t > 0 : |\{|u| > t\}| > \omega_n |x|^n \big\} , $$ {#eq:isop-rearrangement}
where the supremum of the empty set is $0$. The value $u^*(0) = \infty$ is possible.
:::

For $t \ge 0$ let $\mu(t) = |\{|u| > t\}|$, and let $r(t)$ be the radius with $\omega_n r(t)^n = \mu(t)$. If $\mu(0) = \infty$, then $r(0) = \infty$ and $B(0, \infty) = \mathbb{R}^n$. The function $\mu$ decreases and is continuous from the right. So $u^*(x) > t$ holds if and only if $\mu(t) > \omega_n |x|^n$. In other words
$$ \{u^* > t\} = B(0, r(t)) \quad \text{for } t \ge 0 , \qquad |\{u^* > t\}| = |\{|u| > t\}| . $$ {#eq:isop-balls}
By the layer-cake formula $\int u^{*p} = \int |u|^p$ for $1 \le p < \infty$. We have $\lVert u^* - w^* \rVert_p \le \lVert u - w \rVert_p$ too, by @exr:isop-lp. @fig:isop-rearrangement shows an example.

::: figure fig:isop-rearrangement {fig=n20-isop-rearrangement width=0.95}
A function with two peaks and its rearrangement. (a) Three superlevel sets of $u$. (b) The superlevel sets of $u^*$ are discs with the same areas. (c) The profiles along the horizontal axis.
:::

## The inequality of Pólya and Szegő

::: theorem thm:isop-polya-szego (Pólya and Szegő)

1. If $u \in BV(\mathbb{R}^n)$, then $u^* \in BV(\mathbb{R}^n)$ and $|Du^*|(\mathbb{R}^n) \le |Du|(\mathbb{R}^n)$.
2. Let $1 < p < \infty$. If $u \in W^{1,p}(\mathbb{R}^n)$, then $u^* \in W^{1,p}(\mathbb{R}^n)$ and
$$ \int_{\mathbb{R}^n} |\nabla u^*|^p \, dx \le \int_{\mathbb{R}^n} |\nabla u|^p \, dx . $$ {#eq:isop-polya-szego}
:::

This is the **Pólya-Szegő inequality**. Part 1 follows from the inequality for sets on each level. By @thm:isop-inequality $P(\{u^* > t\}) \le P(\{|u| > t\})$ for all $t > 0$. Integrate over $t$, and use @thm:fper-coarea and @eq:isop-absolute-value.

For part 2 we first look at Lipschitz functions.

::: lemma lem:isop-lipschitz (The Lipschitz constant)
Let $u$ be Lipschitz with the constant $L$ and with compact support. Then $u^*$ is Lipschitz with the constant $L$, and it is $0$ outside the ball of volume $|\{u \ne 0\}|$ around $0$.
:::

::: proof
Let $0 \le t < s < \max |u|$. A point whose distance from $\{|u| > s\}$ is less than $\frac{s - t}{L}$ is in $\{|u| > t\}$. So by @thm:isop-brunn-minkowski
$$ r(t) \ge r(s) + \frac{s - t}{L} . $$ {#eq:isop-radii}
Let $u^*(x) > s > t > u^*(y)$ or $u^*(x) > s > t = 0 = u^*(y)$. Then $|x| < r(s)$ and $|y| \ge r(t)$, so $|x - y| \ge \frac{s - t}{L}$. Let $s \to u^*(x)$ and $t \to u^*(y)$. The last claim is @eq:isop-balls for $t = 0$.
:::

::: proof {of=thm:isop-polya-szego}
*Step 1: Lipschitz functions with compact support.* We may take $u \ge 0$, because $|\nabla |u|| = |\nabla u|$ almost everywhere. Let $m = \max u > 0$. For $0 < t < m$ let
$$ \Phi(t) = \int_{\{u = t\}} |\nabla u|^{p-1} \, d\mathcal{H}^{n-1} , \qquad G(t) = \int_{\{u = t\}} |\nabla u|^{-1} \, d\mathcal{H}^{n-1} . $$
By @prop:arco-level-sets for almost every $t$ the gradient exists and is not $0$ at $\mathcal{H}^{n-1}$-almost every point of $\{u = t\}$. By the coarea formula (@cor:arco-coarea-change)
$$ \int |\nabla u|^p \, dx = \int_0^m \Phi(t) \, dt , \qquad \int_t^s G(\tau) \, d\tau = |\{ t < u \le s, \ \nabla u \ne 0 \}| \le \mu(t) - \mu(s) . $$ {#eq:isop-two-integrals}
So $G(t) \le -\mu'(t)$ for almost every $t$. We compare the level sets with the perimeters. For $0 < a < b < m$ use @eq:fper-coarea-borel with the open set $\{a < u < b\}$. For $a < t < b$ the measure $|D1_{\{u > t\}}|$ lives on $\{u = t\}$, and for $t < a$ and $t > b$ it does not meet the open set. With @eq:arco-level-sets we get
$$ \int_a^b P(\{u > t\}) \, dt = \int_{\{a < u < b\}} |\nabla u| \, dx = \int_a^b \mathcal{H}^{n-1}(\{u = t\}) \, dt . $$ {#eq:isop-level-perimeter}
So $P(\{u > t\}) = \mathcal{H}^{n-1}(\{u = t\})$ for almost every $t$. Hölder's inequality on $\{u = t\}$ gives
$$ P(\{u > t\}) \le \Phi(t)^{1/p} \, G(t)^{(p-1)/p} \le \Phi(t)^{1/p} \, |\mu'(t)|^{(p-1)/p} . $$ {#eq:isop-holder-level}
Let $\sigma(t) = n \omega_n r(t)^{n-1}$ be the perimeter of $B(0, r(t))$. It is positive for $t < m$, and at most $P(\{u > t\})$. So $\mu'(t) < 0$ and
$$ \Phi(t) \ge \sigma(t)^p \, |\mu'(t)|^{1-p} \qquad \text{for almost every } t \in (0, m) . $$ {#eq:isop-level-bound}

*Step 2: for $u^*$ this is an equality.* By @lem:isop-lipschitz $u^*(x) = \psi(|x|)$ with a Lipschitz function $\psi$ that decreases. The set $\{u^* \ge t\}$ is the intersection of the balls $B(0, r(s))$ with $s < t$. So for all $t$ at which $r$ is continuous, that is for all but countably many, $\{u^* = t\}$ is the sphere of radius $r(t)$. We apply the facts of Step 1 to $u^*$. For almost every $t$ the function $u^*$ is differentiable at the points of this sphere, and $|\nabla u^*| = |\psi'(r(t))| = c(t) > 0$. The monotone function $r$ is differentiable at almost every $t$. The derivative of $\psi(r(t)) = t$ is $c(t) |r'(t)| = 1$. Now $\mu = \omega_n r^n$ gives $|\mu'(t)| = \sigma(t) |r'(t)| = \frac{\sigma(t)}{c(t)}$. Hence
$$ \int |\nabla u^*|^p \, dx = \int_0^m c(t)^{p-1} \sigma(t) \, dt = \int_0^m \sigma(t)^p \, |\mu'(t)|^{1-p} \, dt \le \int_0^m \Phi(t) \, dt = \int |\nabla u|^p \, dx . $$

*Step 3: any $u \in W^{1,p}(\mathbb{R}^n)$.* Take $u_j \in C_c^\infty(\mathbb{R}^n)$ with $u_j \to u$ in $W^{1,p}(\mathbb{R}^n)$ (@prop:esb-local-approximation). Then $u_j^* \to u^*$ in $L^p$ by @exr:isop-lp. By Step 2 the sequence $u_j^*$ is bounded in $W^{1,p}(\mathbb{R}^n)$. This space is reflexive, so a subsequence converges weakly in it, and the limit is $u^*$. The norm of the gradient is weakly lower semicontinuous (@cor:wtop-lower-semicontinuous). So
$$ \lVert \nabla u^* \rVert_p \le \liminf_{j \to \infty} \lVert \nabla u_j^* \rVert_p \le \lim_{j \to \infty} \lVert \nabla u_j \rVert_p = \lVert \nabla u \rVert_p . $$
:::

The inequality for $p = 1$ needs only the sets. For $p > 1$ the function $\mu'$ enters. A flat part of $u$ makes $\mu$ jump. This does no harm, because the inequality $G \le -\mu'$ goes in the right direction.

## The best drum

Let $U \subset \mathbb{R}^n$ be bounded, open and not empty. The first eigenvalue of $-\Delta$ with zero boundary values is, by @eq:eei-minmax,
$$ \lambda_1(U) = \min \Big\{ \frac{\int_U |\nabla u|^2}{\int_U u^2} : u \in H_0^1(U), \ u \ne 0 \Big\} . $$ {#eq:isop-rayleigh}
For $n = 2$ it is the square of the lowest frequency of a membrane with the shape $U$, in suitable units. N11 states that the disc is best, see @eq:eei-faber-krahn. Now we can prove it.

::: theorem thm:isop-faber-krahn (Faber and Krahn)
Let $U \subset \mathbb{R}^n$ be bounded, open and not empty, and let $B$ be a ball with $|B| = |U|$. Then $\lambda_1(U) \ge \lambda_1(B)$.
:::

::: proof
Let $B$ have the center $0$, and let $u \in C_c^\infty(U)$ with $u \ne 0$. The support of $u$ is compact, so $|\{u \ne 0\}| < |U|$. By @lem:isop-lipschitz $u^*$ is Lipschitz and $0$ outside a smaller ball around $0$. So $u^* \in H_0^1(B)$ by @prop:esb-local-approximation. With @thm:isop-polya-szego for $p = 2$
$$ \lambda_1(B) \le \frac{\int |\nabla u^*|^2}{\int u^{*2}} \le \frac{\int |\nabla u|^2}{\int u^2} . $$
By definition $C_c^\infty(U)$ is dense in $H_0^1(U)$. So the inequality holds for all $u \in H_0^1(U)$ with $u \ne 0$.
:::

::: example ex:isop-eigenvalues (Three membranes of area $1$)
- The unit square has the eigenfunction $\sin \pi x \sin \pi y$ and $\lambda_1 = 2 \pi^2 = 19.74$.
- The disc of area $1$ has $\lambda_1 = \pi j_{0,1}^2 = 18.17$, where $j_{0,1} = 2.4048$ is the first zero of the Bessel function $J_0$.
- Let $T$ be the equilateral triangle of area $1$ with the height $H$, so $H^2 = \sqrt3$. Let $d_1, d_2, d_3$ be the distances of a point from the sides. They have the sum $H$. The function $u = \sin \frac{2\pi d_1}{H} + \sin \frac{2\pi d_2}{H} + \sin \frac{2\pi d_3}{H}$ satisfies $-\Delta u = \frac{4\pi^2}{H^2} u$. For angles $\alpha_i$ with the sum $\pi$ we have $\sum \sin 2\alpha_i = 4 \prod \sin \alpha_i$. So $u = 4 \prod_i \sin \frac{\pi d_i}{H}$, which is positive in $T$ and $0$ on $\partial T$.

A positive eigenfunction belongs to $\lambda_1$. For let $\varphi$ be an eigenfunction for $\lambda_1$. Then $|\varphi|$ also gives the minimum in @eq:isop-rayleigh, so it is an eigenfunction for $\lambda_1$. Eigenfunctions for different eigenvalues are orthogonal, and $\int u |\varphi| > 0$. So the triangle has $\lambda_1 = \frac{4\pi^2}{\sqrt3} = 22.79$. The order $18.17 < 19.74 < 22.79$ agrees with @thm:isop-faber-krahn.
:::

::: check chk:isop-rearrangement
1. Let $u = 1_A + 1_B$ with $A \subset B$ and $|B| < \infty$. Describe $u^*$.
2. Let $u$ be a function of the form of a cone, moved to the center $a$. Which inequalities in Step 1 of the proof are equalities?
3. What does @thm:isop-faber-krahn say for a set $U$ of area $4$ in the plane?
:::
