---
title: Morrey's inequality
---

For $p > n$ a thin spike is expensive. The energy $\int |\nabla u|^p \, dx = \omega_n \varepsilon^{n-p}$ of the cone of height $1$ tends to $\infty$ for $\varepsilon \to 0$. So we expect that $\nabla u \in L^p$ bounds the difference of $u$ at two near points. For the proof we compare $u(x)$ with a mean.

## A function against its mean

::: definition def:esm-riesz-potential (Riesz potential)
Let $f \colon \mathbb{R}^n \to [0, \infty]$ be measurable. The **Riesz potential** of order $1$ of $f$ is
$$ I_1 f(x) = \int_{\mathbb{R}^n} \frac{f(y)}{|x - y|^{n-1}} \, dy \in [0, \infty] , \qquad x \in \mathbb{R}^n . $$ {#eq:esm-riesz-potential}
For a function $f$ on a subset we take $f = 0$ outside the subset.
:::

With $|x - y|^{\alpha - n}$, $0 < \alpha < n$, one gets the potential of order $\alpha$. Many books put a constant factor in front. For $n = 3$ and $\alpha = 2$ it is the Newtonian potential of N9 up to the factor $\frac{1}{4\pi}$.

::: lemma lem:esm-riesz-potential (A function against its mean)
Let $K \subset \mathbb{R}^n$ be open, bounded and convex, let $d$ be its diameter, and let $u \in W^{1,1}(K)$. Then for almost every $x \in K$
$$ |u(x) - u_K| \le \frac{d^n}{n |K|} \int_K \frac{|\nabla u(y)|}{|x - y|^{n-1}} \, dy . $$ {#eq:esm-mean-bound}
If $u$ is also of class $C^1$ in $K$, this holds for every $x \in K$.
:::

::: proof
The plan: for a function of class $C^1$ go from $x$ to $y$ along the segment and take the mean over $y$. For general $u$ take limits.

*The case $u \in C^1(K) \cap W^{1,1}(K)$.* Let $g = |\nabla u|$ on $K$ and $g = 0$ outside. For $x, y \in K$, $x \ne y$, let $\xi = \frac{y - x}{|y - x|}$. The segment from $x$ to $y$ lies in $K$, so
$$ |u(x) - u(y)| \le \int_0^{|y - x|} g(x + \rho \xi) \, d\rho \le \int_0^\infty g(x + \rho \xi) \, d\rho . $$
Take the mean over $y \in K$. The last integral depends only on the direction $\xi$, and $K \subset B_d(x)$, since $K$ is open. In polar coordinates around $x$ (@thm:cvar-polar; for $n = 1$ the sphere is $\{-1, 1\}$ with the counting measure)
$$ |u(x) - u_K| \le \frac{1}{|K|} \int_0^d t^{n-1} \, dt \int_{S^{n-1}} \int_0^\infty g(x + \rho \xi) \, d\rho \, d\sigma(\xi) = \frac{d^n}{n |K|} \int_{\mathbb{R}^n} \frac{g(y)}{|x - y|^{n-1}} \, dy . $$
In the last step we wrote $d\rho = \rho^{1-n} \rho^{n-1} \, d\rho$ and went back from polar coordinates.

*The general case.* By @thm:esb-meyers-serrin there are $u_j \in C^\infty(K) \cap W^{1,1}(K)$ with $u_j \to u$ in $W^{1,1}(K)$. The means converge. For $f \in L^1(K)$, $f \ge 0$, Tonelli's theorem gives
$$ \int_K I_1 f \, dx = \int_K f(y) \int_K \frac{dx}{|x - y|^{n-1}} \, dy \le n \omega_n d \int_K f \, dy , $$ {#eq:esm-potential-l1}
because $K \subset B_d(y)$ and $\int_{B_d} |z|^{1-n} \, dz = n \omega_n d$. With $f = \big| |\nabla u_j| - |\nabla u| \big| \le |\nabla u_j - \nabla u|$ we see that $I_1 |\nabla u_j| \to I_1 |\nabla u|$ in $L^1(K)$. For a subsequence $u_j$ and $I_1 |\nabla u_j|$ converge almost everywhere in $K$, and @eq:esm-mean-bound passes to the limit.
:::

For a ball $K$ of radius $r$ the factor is $\frac{(2r)^n}{n \omega_n r^n} = \frac{2^n}{n \omega_n}$. It does not depend on $r$.

## Hölder continuity

::: definition def:esm-holder-space (Hölder spaces)
Let $U \subset \mathbb{R}^n$ be open, $0 < \gamma \le 1$, and let $m \ge 0$ be an integer. For $u \colon U \to \mathbb{R}$ let
$$ [u]_\gamma = \sup_{x, y \in U, \, x \ne y} \frac{|u(x) - u(y)|}{|x - y|^\gamma} . $$ {#eq:esm-seminorm}
The *Hölder space* $C^{m,\gamma}(\bar U)$ is the set of all $u \in C^m(U)$ for which all $\partial^\alpha u$ with $|\alpha| \le m$ are bounded, and $[\partial^\alpha u]_\gamma < \infty$ for $|\alpha| = m$. Its norm is
$$ \lVert u \rVert_{C^{m,\gamma}(\bar U)} = \sum_{|\alpha| \le m} \sup_U |\partial^\alpha u| + \sum_{|\alpha| = m} [\partial^\alpha u]_\gamma . $$
:::

If $[u]_\gamma < \infty$, then $u$ is uniformly continuous. So it has one continuous extension to $\bar U$, and the bar in the notation is justified.

::: theorem thm:esm-morrey (Morrey's inequality)
Let $n \ge 1$, $n < p < \infty$ and $\gamma = 1 - \frac np$. Each $u \in W^{1,p}(\mathbb{R}^n)$ is equal almost everywhere to a continuous function, which we also call $u$. With constants $C$ that depend only on $n$ and $p$ we have **Morrey's inequality**
$$ |u(x) - u(y)| \le C \, |x - y|^\gamma \, \lVert \nabla u \rVert_{L^p(B)} , \qquad B = B_{2|x-y|}(x) , $$ {#eq:esm-morrey}
for all $x \ne y$ in $\mathbb{R}^n$, and $\sup |u| \le C \lVert u \rVert_{W^{1,p}(\mathbb{R}^n)}$. In particular $u \in C^{0,\gamma}(\mathbb{R}^n)$.
:::

::: proof
The plan: for a test function we apply the lemma to one convex set that contains both points. Hölder's inequality bounds the potential, since $|z|^{1-n}$ is in $L^{p'}$ near $0$ for $p > n$. Then we take limits.

*The potential.* Let $R > 0$ and $f \in L^p(B_R(x))$, $f \ge 0$. By Hölder's inequality and @prop:cvar-power-integrable
$$ \int_{B_R(x)} \frac{f(y)}{|x - y|^{n-1}} \, dy \le \lVert f \rVert_{L^p(B_R(x))} \Big( \int_{B_R} |z|^{-(n-1)p'} \, dz \Big)^{1/p'} = \Big( \frac{n \omega_n}{\gamma p'} \Big)^{1/p'} R^\gamma \, \lVert f \rVert_{L^p(B_R(x))} . $$ {#eq:esm-potential-holder}
Here $n - (n-1) p' = p' \big( \frac{n}{p'} - n + 1 \big) = p' \big( 1 - \frac np \big) = \gamma p' > 0$.

*Two points.* Let $u$ be a test function, $x \ne y$ and $r = |x - y|$. The *lens* $K = B_{2r}(x) \cap B_{2r}(y)$ in @fig:esm-morrey is convex and contains $x$ and $y$. Its diameter is at most $4r$. It contains the ball of radius $r$ around the middle of $x$ and $y$, so $|K| \ge \omega_n r^n$. The lemma for the point $x$ and @eq:esm-potential-holder with $R = 2r$ and $f = |\nabla u|$ on $K$, $f = 0$ outside $K$, give
$$ |u(x) - u_K| \le \frac{(4r)^n}{n \omega_n r^n} \Big( \frac{n \omega_n}{\gamma p'} \Big)^{1/p'} (2r)^\gamma \, \lVert \nabla u \rVert_{L^p(K)} = C r^\gamma \, \lVert \nabla u \rVert_{L^p(K)} . $$
The same bound holds for $|u(y) - u_K|$. The sum of both is @eq:esm-morrey, since $K \subset B_{2r}(x)$.

*The size.* Let $u$ be a test function and $B = B_1(x)$. Then $|u_B| \le |B|^{-1/p} \lVert u \rVert_{L^p(B)}$ by Hölder's inequality. The lemma for $K = B$ and @eq:esm-potential-holder with $R = 1$ bound $|u(x) - u_B|$ by $C \lVert \nabla u \rVert_{L^p}$. So $|u(x)| \le C \lVert u \rVert_{W^{1,p}}$ for all $x$.

*Limits.* Let $u \in W^{1,p}(\mathbb{R}^n)$, and take test functions $u_j \to u$ in $W^{1,p}(\mathbb{R}^n)$. By the last bound for $u_j - u_k$ they converge uniformly. The limit is continuous and equal to $u$ almost everywhere. Both inequalities pass to the limit.
:::

::: figure fig:esm-morrey {fig=n11-esm-morrey width=0.7}
Two points $x$ and $y$ at the distance $r$, the balls of radius $2r$ around them, and their lens $K$. The value at each point is compared with the mean over $K$. The dashed ball of radius $r$ around the middle lies in $K$.
:::

::: example ex:esm-morrey-sharp (The exponent is the best one)
Let $p > n$, $\gamma = 1 - \frac np$ and $\gamma < \beta \le 1$. Choose $b$ with $\gamma < b < \beta$. By @prop:esb-powers with $a = -b$ the function $|x|^b$ is in $W^{1,p}(B_1)$, because $(1 - b) p < (1 - \gamma) p = n$. But $\frac{|x|^b - 0}{|x|^\beta} \to \infty$ for $x \to 0$. So no exponent $\beta > \gamma$ is possible. For $n = 2$ and $p = 4$ the exponent is $\gamma = \frac12$.
:::

Scaling gives the exponent $\gamma$ too: if $|u(x) - u(y)| \le C |x - y|^\gamma \lVert \nabla u \rVert_{L^p}$ holds for all test functions, then @eq:esm-scaling for $u_r$ leads to $r^\gamma = r^{1 - n/p}$. For $n = 1$ the lemma is not needed. There Hölder's inequality for $u(x) - u(y) = \int_y^x u' \, dt$ gives $\gamma = 1 - \frac1p$ with the constant $1$.

::: check chk:esm-morrey
The constant in @eq:esm-potential-holder tends to $\infty$ for $p \to n$. Which integral causes this? Is it an accident of the proof?
:::
