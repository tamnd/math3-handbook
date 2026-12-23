---
title: De Giorgi's structure theorem
---

At a point of the reduced boundary the normals agree in small balls. This section shows that then the set itself looks like a half-space, and that the measure $|D1_E|$ is the area of the reduced boundary.

For $x \in U$ and $r > 0$ let $E_{x,r} = \{ \frac{y - x}{r} : y \in E \}$. It is $E$ seen through a magnifying glass at $x$, and it is a subset of $\frac{U - x}{r}$. For a unit vector $\nu$ let $H_\nu = \{ z \in \mathbb{R}^n : z \cdot \nu < 0 \}$, and let $\nu^\perp$ be its boundary plane.

::: theorem thm:fper-degiorgi (De Giorgi)
Let $n \ge 2$, and let $E$ have locally finite perimeter in the open set $U \subset \mathbb{R}^n$.

1. Let $x \in \partial^*E$ and $\nu = \nu_E(x)$. For $r \to 0$ we have $E_{x,r} \to H_\nu$ in $L^1_{\mathrm{loc}}(\mathbb{R}^n)$, and
$$ r^{1-n} \int_U \varphi \Big( \frac{y - x}{r} \Big) \, d|D1_E|(y) \to \int_{\nu^\perp} \varphi \, d\mathcal{H}^{n-1} \qquad \text{for all } \varphi \in C_c(\mathbb{R}^n) . $$ {#eq:fper-blow-up}
In particular $\frac{P(E; B(x, r))}{\omega_{n-1} r^{n-1}} \to 1$.
2. The reduced boundary is $(n-1)$-rectifiable, and
$$ |D1_E| = \mathcal{H}^{n-1} \llcorner \partial^*E , \qquad D1_E = -\nu_E \, \mathcal{H}^{n-1} \llcorner \partial^*E . $$ {#eq:fper-structure}
At every $x \in \partial^*E$ the plane $\nu_E(x)^\perp$ is the approximate tangent plane of $\partial^*E$.
:::

This is **De Giorgi's structure theorem**. Every set of finite perimeter has a boundary that is covered by countably many surfaces of class $C^1$, up to a null set (@thm:rcfb-c1). The area of this boundary is the perimeter. @fig:fper-blowup shows the first part.

::: figure fig:fper-blowup {fig=n20-fper-blowup width=0.95}
The set of @ex:fper-bubbles in the unit disc around $0$, magnified by $1$, $4$ and $16$. These are the sets $E_{0,r}$ for $r = 1, \frac14, \frac1{16}$. The last picture is the half-plane $H_\nu$ with $\nu = (0, 1)$. Each of the first three pictures has discs near $0$, but they get small compared with the picture.
:::

*Plan of the proof.* The sets $E_{x,r}$ have bounded perimeters in each ball, so they have limits. In the limit the normal is the constant $\nu$, and this forces a half-space. The density bounds put $0$ on its boundary. Then Chapter 4 gives the rectifiability.

::: proof
*Step 1: scaling.* Let $x \in \partial^*E$, $\nu = \nu_E(x)$, and write $F_r = E_{x,r}$. For $X \in C_c^1(\frac{U - x}{r}; \mathbb{R}^n)$ put $Y(y) = X(\frac{y - x}{r})$. Then $\operatorname{div} Y = \frac1r (\operatorname{div} X)(\frac{y - x}{r})$, and a change of variables gives $\int_{F_r} \operatorname{div} X \, dz = r^{1-n} \int_E \operatorname{div} Y \, dy$. So for each Borel set $A$ with compact closure and small $r$
$$ D1_{F_r}(A) = r^{1-n} D1_E(x + rA) , \qquad |D1_{F_r}|(A) = r^{1-n} |D1_E|(x + rA) . $$ {#eq:fper-scaling}
The left side of @eq:fper-blow-up is $\int \varphi \, d|D1_{F_r}|$.

*Step 2: a limit.* Let $r_j \to 0$. By @lem:fper-density we have $P(F_{r_j}; B(0, R)) \le 2n \omega_n R^{n-1}$ for each $R$ and all large $j$. So by @thm:fper-compactness a subsequence of $F_{r_j}$ converges in $L^1_{\mathrm{loc}}(\mathbb{R}^n)$ to a set $F$ of locally finite perimeter, and $D1_{F_{r_j}} \to D1_F$ weak-star. By @thm:hcov-weak-compactness we may also assume $|D1_{F_{r_j}}| \to \lambda$ weak-star for a Radon measure $\lambda$.

Let $K = \overline{B}(0, R)$ with $\lambda(\partial K) = 0$, which holds for all $R$ up to countably many. By @prop:hcov-weak-limits $D1_{F_{r_j}}(K) \to D1_F(K)$ and $|D1_{F_{r_j}}|(K) \to \lambda(K)$. By @eq:fper-scaling and @eq:fper-normal-limit the quotient of $-\nu \cdot D1_{F_{r_j}}(K)$ and $|D1_{F_{r_j}}|(K)$ tends to $1$. Hence
$$ \lambda(K) = -\nu \cdot D1_F(K) \le |D1_F|(K) \le \lambda(K) . $$ {#eq:fper-no-loss}
The last inequality is part 3 of @prop:hcov-weak-limits, which says $|D1_F| \le \lambda$ for all Borel sets. So we have equality. Since $R$ can be arbitrarily large, $\lambda = |D1_F|$. Also $\int_K (1 - \nu \cdot \nu_F) \, d|D1_F| = 0$, so $\nu_F = \nu$ almost everywhere for $|D1_F|$, and $D1_F = -\nu \lambda$.

*Step 3: a constant normal gives a half-space.* Let $u_\varepsilon = 1_F * \rho_\varepsilon$. By @eq:fper-parts $\nabla u_\varepsilon(z) = -\nu \int \rho_\varepsilon(z - y) \, d\lambda(y)$. So $u_\varepsilon$ does not change in directions orthogonal to $\nu$, and it does not increase in the direction $\nu$. It is $u_\varepsilon(z) = g_\varepsilon(z \cdot \nu)$ with a decreasing function $g_\varepsilon$. For a sequence $\varepsilon \to 0$ we have $u_\varepsilon \to 1_F$ almost everywhere. So $1_F(z) = g(z \cdot \nu)$ almost everywhere, with a decreasing $g$ that has only the values $0$ and $1$. Hence $F = \{ z \cdot \nu < a \}$ for some $a \in [-\infty, \infty]$.

*Step 4: the plane contains $0$.* The bounds @eq:fper-volume-density hold for $E$ in $B(x, r_j R)$ for large $j$. After scaling and in the limit $|F \cap B(0, R)| \ge c R^n$ and $|B(0, R) \setminus F| \ge c R^n$ for every $R > 0$. If $a > 0$, then the second one fails for $R < a$. If $a < 0$, then the first one fails for $R < |a|$. So $a = 0$, $F = H_\nu$, and $\lambda = \mathcal{H}^{n-1} \llcorner \nu^\perp$ by @prop:fper-lipschitz.

Each sequence $r_j \to 0$ has a subsequence with this same limit. So the convergence holds for $r \to 0$. The sphere $\partial B(0, 1)$ is a null set for $\lambda$, and part 2 of @prop:hcov-weak-limits gives $r^{1-n} P(E; B(x, r)) \to \mathcal{H}^{n-1}(\nu^\perp \cap B(0, 1)) = \omega_{n-1}$.

*Step 5: the measure.* By @prop:fper-reduced-full and part 1 the measure $\mu = |D1_E|$ satisfies the hypothesis of @thm:rcfb-measure with $m = n - 1$, $T_x = \nu_E(x)^\perp$ and $\Theta(x) = 1$. The theorem holds for a Radon measure on an open set too, as @sec:rcfb-area says. So there is an $(n-1)$-rectifiable Borel set $M \subset U$ with $\mu = \mathcal{H}^{n-1} \llcorner M$. We compare $M$ with $\partial^*E$. First, $\mathcal{H}^{n-1}(M \setminus \partial^*E) = \mu(M \setminus \partial^*E) = 0$. Second, let $N = \partial^*E \setminus M$. Then $\mu(N) = 0$. At each $x \in N$ the density $\Theta^{n-1}(\mu, x)$ is $1$ by part 1. So part 1 of @thm:hcov-density-comparison gives $\mathcal{H}^{n-1}(N) \le \mu(N) = 0$. Hence $\mu = \mathcal{H}^{n-1} \llcorner \partial^*E$, and $\partial^*E$ is rectifiable. Now @eq:fper-blow-up says that $\nu_E(x)^\perp$ is the approximate tangent plane at each $x \in \partial^*E$.
:::

Step 2 is the place where the reduced boundary enters. In general a limit of measures can lose variation, as the pixel sets show. Here nothing is lost, because the normals agree.

For $n = 1$ the theorem holds with $\mathcal{H}^0$, the counting measure. By @prop:fper-line, near a point of $\partial^*E$ the set is a half-line.

::: example ex:fper-bubbles (Many small discs near a point)
Let $E \subset \mathbb{R}^2$ be the union of $\{ y < \frac{x^2}{2} \}$ and of the discs $D_j$ with the centers $(0, 2^{-j})$ and the radii $\frac12 4^{-j}$ for $j \ge 1$. The discs are disjoint, and they do not meet the parabola. Is $0 \in \partial^*E$?

A disc $D_j$ meets $\overline{B}(0, r)$ only if $2^{-j} - \frac12 4^{-j} \le r$, so only if $2^{-j} \le 2r$. The lengths of these circles have the sum
$$ \sum_{2^{-j} \le 2r} \pi 4^{-j} \le \tfrac43 \pi (2r)^2 = \tfrac{16}{3} \pi r^2 . $$
The measure $D1_E$ is the sum of the measures of the parts, because the finite unions converge to $E$ and the sum of all lengths is finite. The arc of the parabola in the disc has a length of $2r + O(r^3)$, and its normals tend to $(0, 1)$. So the quotient in @eq:fper-normal-limit tends to $(0, 1)$, and $0 \in \partial^*E$ with $\nu_E(0) = (0, 1)$. But no neighborhood of $0$ has a boundary that is one curve. The reduced boundary is not a surface near each of its points. It only looks like one in the sense of measures.
:::

::: check chk:fper-degiorgi
1. Which step of the proof fails at the corner of a square, and what is the limit of $E_{x,r}$ there?
2. Find the density of $E$ at a point $x \in \partial^*E$.
3. Let $E$ be the set of @ex:fper-bubbles. What does part 2 of the theorem say about $P(E; B(0, 1))$?
:::
