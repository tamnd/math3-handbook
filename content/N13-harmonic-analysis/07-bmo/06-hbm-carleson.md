---
title: Carleson measures
---

Let $u$ be the Poisson extension of $f \in L^p(\mathbb{R}^n)$ to the half-space $\{(y, t) : y \in \mathbb{R}^n, \ t > 0\}$. For which measures $\mu$ on the half-space is $\int |u|^p \, d\mu \le C \lVert f \rVert_p^p$? For $f = 1_B$ with a ball $B$ of radius $r$, the function $u$ is not small at the points $(y, t)$ whose shadow $B_t(y)$ lies in $B$. So $\mu$ of this set must be at most a constant times $|B|$. Carleson's theorem says that this necessary condition is also sufficient.

For an open set $O \subseteq \mathbb{R}^n$ the **tent** over $O$ is
$$ \mathcal{T}(O) = \{ (y, t) : t > 0, \ B_t(y) \subseteq O \} . $$ {#eq:hbm-tent}
For a ball this is a cone, $\mathcal{T}(B_r(x)) = \{ (y, t) : t > 0, \ |y - x| + t \le r \}$.

::: definition def:hbm-carleson-measure (Carleson measure) {lean="none: Mathlib has no Carleson measures"}
A Borel measure $\mu$ on the half-space is a **Carleson measure** with the constant $A$ if
$$ \mu(\mathcal{T}(B)) \le A \, |B| \qquad \text{for all balls } B \subset \mathbb{R}^n . $$ {#eq:hbm-carleson-measure}
:::

Two examples show the scale of the condition. The Lebesgue measure on the plane $\{t = t_0\}$ is a Carleson measure with $A = 1$. For $n = 1$ the length on the vertical line $\{(0, t) : t > 0\}$ is one too, because the tent over $(x - r, x + r)$ contains at most the length $r$ of it. But $\frac1t \, dy \, dt$ is not a Carleson measure. The integral of $\frac1t$ diverges at $t = 0$ in each tent.

::: figure fig:hbm-tent {fig=n13-hbm-tent width=0.95}
Left: an interval $B$ and the tent over it. A point $(y, t)$ of the tent has its shadow $(y - t, y + t)$ in $B$. Right: the proof of @thm:hbm-carleson. The small tents stand over the chosen intervals, and the tents over the intervals of four times the length cover the set where $|F| > \alpha$.
:::

For a function $F$ on the half-space let
$$ NF(x) = \sup_{|y - x| < t} |F(y, t)| , $$ {#eq:hbm-nontangential}
the supremum over the cone with the vertex $x$. The set $\{NF > \alpha\}$ is the union of the balls $B_t(y)$ with $|F(y, t)| > \alpha$, so it is open.

::: theorem thm:hbm-carleson (Carleson's embedding theorem) {lean="none: new; Mathlib has no Carleson measures"}
Let $\mu$ be a Borel measure on the half-space.

1. Let $\mu$ be a Carleson measure with the constant $A$. For each Borel function $F$, all $\alpha > 0$ and all $0 < p < \infty$
$$ \mu\{ |F| > \alpha \} \le 4^n A \, |\{ NF > \alpha \}| , \qquad \int |F|^p \, d\mu \le 4^n A \int_{\mathbb{R}^n} (NF)^p \, dx . $$ {#eq:hbm-carleson-general}
2. Let $\mu$ be a Carleson measure with the constant $A$, and let $1 < p < \infty$. There is $C$ that depends only on $n$ and $p$ such that the Poisson extension $u$ of each $f \in L^p(\mathbb{R}^n)$ satisfies
$$ \int |u|^p \, d\mu \le C A \, \lVert f \rVert_p^p . $$ {#eq:hbm-carleson}
3. If $1 < p < \infty$ and $\int |u|^p \, d\mu \le A' \lVert f \rVert_p^p$ for all $f \in L^p(\mathbb{R}^n)$, then $\mu$ is a Carleson measure with the constant $A' c_0^{-p}$, where $c_0 = \int_{|z| < 1} P_1(z) \, dz$.
:::

The idea is a covering lemma for tents. A point $(y, t)$ with $|F(y, t)| > \alpha$ lies in the tent over $\{NF > \alpha\}$. We cover all these points by the tents over a few balls, whose total measure we know.

::: proof
*Part 1.* Let $E = \{|F| > \alpha\}$ and $O = \{NF > \alpha\}$. We may assume that $|O| < \infty$. For $(y, t) \in E$ we have $B_t(y) \subseteq O$, so $t$ is bounded on $E$. Let $R_1$ be the supremum of these $t$, and choose $(y_1, t_1) \in E$ with $t_1 \ge \frac23 R_1$. Remove from $E$ all points $(y, t)$ for which $B_t(y)$ meets $B_{t_1}(y_1)$. In the rest choose $(y_2, t_2)$ in the same way, and so on, as long as points remain.

The balls $B_k = B_{t_k}(y_k)$ are disjoint and lie in $O$. So $\sum_k |B_k| \le |O| < \infty$, and $t_k \to 0$ if there are infinitely many. Hence each $(y, t) \in E$ is removed at some step $k$, because $t_k \ge \frac23 t$ as long as $(y, t)$ remains. At this step $t \le \frac32 t_k$, and $B_t(y)$ meets $B_k$. So
$$ |y - y_k| + t < (t + t_k) + t \le 4 t_k , $$ {#eq:hbm-four}
which means that $(y, t)$ lies in the tent over $B_{4 t_k}(y_k)$. Therefore $\mu(E) \le \sum_k A \, 4^n |B_k| \le 4^n A \, |O|$. The second inequality is the integral of the first one against $p \alpha^{p-1} d\alpha$, by @prop:fub-layer-cake. The half-space is a countable union of tents, so $\mu$ is $\sigma$-finite.

*Part 2.* By @eq:hmx-cone-maximal with $\beta = 1$ we have $Nu \le 2^{n+1} Mf$. Now use part 1 and @prop:ldiff-maximal-lp.

*Part 3.* Let $B$ be a ball and $f = 1_B$. For $(y, t) \in \mathcal{T}(B)$
$$ u(y, t) \ge \int_{B_t(y)} P_t(y - z) \, dz = c_0 . $$
So $c_0^p \, \mu(\mathcal{T}(B)) \le A' \, |B|$.
:::

For the vertical line and $n = 1$ part 2 says that $\int_0^\infty |u(0, t)|^p \, dt \le C \lVert f \rVert_p^p$. The point $0$ has measure zero in $\mathbb{R}$. The values of $u$ above it still have an $L^p$ bound.

## The gradient of the Poisson extension

Functions of BMO give Carleson measures. Let $b \in \mathrm{BMO}(\mathbb{R}^n)$. By @eq:hbm-growth with $\delta = 1$ the integral $u(x, t) = \int P_t(x - z) \, b(z) \, dz$ converges. For the Poisson kernel
$$ |\nabla P_t(w)| \le C \, (|w| + t)^{-n-1} , \qquad \nabla = (\partial_{w_1}, \dots, \partial_{w_n}, \partial_t) , $$ {#eq:hbm-poisson-gradient}
because each derivative of $t \, (t^2 + |w|^2)^{-(n+1)/2}$ is at most $(n + 2) (t^2 + |w|^2)^{-(n+1)/2}$. So we can differentiate under the integral sign, and $\nabla u$ does not change if we add a constant to $b$.

For $f \in L^2$ we need the square function with all $n + 1$ derivatives. In @eq:hlp-g-l2 we had only $\partial_t$. The transform of $\partial_{x_i} u(\cdot, t)$ is $2 \pi i \xi_i e^{-2\pi t|\xi|} \hat f(\xi)$. So the derivatives in $x$ together have the same norm in $L^2$ as $\partial_t u(\cdot, t)$, and
$$ \int_0^\infty \! \int_{\mathbb{R}^n} |\nabla u|^2 \, t \, dx \, dt = \int |\hat f(\xi)|^2 \int_0^\infty 8 \pi^2 |\xi|^2 e^{-4 \pi t |\xi|} \, t \, dt \, d\xi = \frac12 \lVert f \rVert_2^2 . $$ {#eq:hbm-full-gradient}

::: theorem thm:hbm-bmo-carleson (BMO and Carleson measures) {lean="none: new; Mathlib has neither BMO nor Carleson measures"}
Let $b \in \mathrm{BMO}(\mathbb{R}^n)$ and let $u$ be its Poisson extension. Then $|\nabla u(x, t)|^2 \, t \, dx \, dt$ is a Carleson measure with the constant $C \lVert b \rVert_{\mathrm{BMO}}^2$, where $C$ depends only on $n$.
:::

::: proof
Let $B = B_r(x_0)$, and let $Q$ be the cube with the center $x_0$ and the side $4r$. Write
$$ b = b_Q + f_1 + f_2 , \qquad f_1 = (b - b_Q) 1_Q , \qquad f_2 = (b - b_Q) 1_{\mathbb{R}^n \setminus Q} , $$
and let $u_1$, $u_2$ be the Poisson extensions of $f_1$ and $f_2$. Then $\nabla u = \nabla u_1 + \nabla u_2$.

*Near part.* By @eq:hbm-full-gradient and @cor:hbm-lp-norms with $p = 2$
$$ \int_{\mathcal{T}(B)} |\nabla u_1|^2 \, t \, dx \, dt \le \frac12 \int_Q |b - b_Q|^2 \, dx \le C |Q| \, \lVert b \rVert_{\mathrm{BMO}}^2 = C' |B| \, \lVert b \rVert_{\mathrm{BMO}}^2 . $$

*Far part.* Let $(x, t) \in \mathcal{T}(B)$ and $z \notin Q$. Then $|x - x_0| \le r$ and $|z - x_0| \ge 2r$, so $|x - z| \ge \frac12 |z - x_0|$. By @eq:hbm-poisson-gradient and @lem:hbm-tail with $\delta = 1$
$$ |\nabla u_2(x, t)| \le C \int_{\mathbb{R}^n \setminus Q} \frac{|b(z) - b_Q|}{|z - x_0|^{n+1}} \, dz \le \frac{C'}{r} \, \lVert b \rVert_{\mathrm{BMO}} . $$
The tent lies in $B \times (0, r]$, and $\int_0^r t \, dt = \frac12 r^2$. So the integral of $|\nabla u_2|^2 t$ over the tent is at most $C |B| \, \lVert b \rVert_{\mathrm{BMO}}^2$. Now use $|\nabla u|^2 \le 2 |\nabla u_1|^2 + 2 |\nabla u_2|^2$.
:::

The proof follows the pattern of @thm:hbm-singular: the bound on $L^2$ near the ball, decay of the kernel far from it, and a constant that does not matter. The converse is also true. If $f(x) (1 + |x|)^{-n-1}$ is integrable and $|\nabla u|^2 \, t \, dx \, dt$ is a Carleson measure, then $f \in \mathrm{BMO}$ [@stein1993, Chapter IV]. We do not use it.

::: example ex:hbm-sgn-measure (A jump)
Let $n = 1$ and $b = \operatorname{sgn}$. Then $u(x, t) = \frac2\pi \arctan \frac xt$, and $|\nabla u|^2 = \frac{4}{\pi^2} \cdot \frac{1}{x^2 + t^2}$. In polar coordinates $x = \rho \cos \theta$, $t = \rho \sin \theta$ the tent over $(-r, r)$ is $\rho \le \frac{r}{|\cos \theta| + \sin \theta}$. So
$$ \int_{\mathcal{T}((-r, r))} |\nabla u|^2 \, t \, dx \, dt = \frac{4}{\pi^2} \int_0^\pi \frac{r \sin \theta}{|\cos \theta| + \sin \theta} \, d\theta = \frac{4}{\pi^2} \cdot \frac{\pi r}{2} = \frac{2r}{\pi} . $$ {#eq:hbm-sgn-measure}
This is the share $\frac1\pi$ of the length of the interval, for all $r$. Without the factor $t$ the integral of $|\nabla u|^2$ over the tent is infinite.
:::

::: check chk:hbm-carleson
1. For which real $a$ is $t^a \, dy \, dt$ a Carleson measure?
2. Where does the proof of part 1 of @thm:hbm-carleson use that $|O|$ is finite?
3. Let $f \in L^2(\mathbb{R}^n)$. Is $|\nabla u|^2 \, t \, dx \, dt$ always a Carleson measure?
:::
