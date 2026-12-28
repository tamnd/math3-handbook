---
title: Slices by a projection
---

Section 8.7 cuts a current by one function, and the dimension falls by one. With $m$ coordinates at once the slices of an $m$-dimensional current are points. We prove that these points move slowly.

Let $I = (i_1 < \dots < i_m)$, let $\pi(x) = (x_{i_1}, \dots, x_{i_m})$ be the coordinate projection $\mathbb{R}^n \to \mathbb{R}^m$, and let $dx^I = dx^{i_1} \wedge \dots \wedge dx^{i_m}$.

::: example ex:fefl-circle-slices (Slices of a circle)
Let $T$ be the unit circle, run counterclockwise, and $\pi(x_1, x_2) = x_1$. For $|y| < 1$ let $s = \sqrt{1 - y^2}$. The lower half of the circle runs to the right and the upper half to the left, so
$$ T(\psi(x_1) \, \varphi \, dx^1) = \int_{-1}^1 \psi(y) \, \big( \varphi(y, -s) - \varphi(y, s) \big) \, dy . $$
The slice at $y$ is $[\![(y, -s)]\!] - [\![(y, s)]\!]$. For $y$ near $0$ the two points move slowly with $y$. Near $y = 1$ they move fast, with the speed $\frac{|y|}{s}$. There the projection of the length measure has the large density $\frac2s$. In @fig:fefl-slices a curve has one point over some positions and three over others.
:::

::: figure fig:fefl-slices {fig=n20-fefl-slices width=0.95}
(a) A curve and the points over two positions $y$ and $y'$, with their signs. (b) The function $y \mapsto T_y(\varphi)$ for a bump $\varphi$ around the marked point. It has bounded variation.
:::

## The slices as measures

Let $T$ be a normal current of dimension $m \ge 1$ with compact support. For $\varphi \in C_c^\infty(\mathbb{R}^n)$ the current $T \llcorner \varphi$ is normal by @eq:curr-product-rule. Its image under $\pi$ is a normal current of top dimension in $\mathbb{R}^m$. So by @thm:curr-top-dimension there is a function $u_\varphi \in BV(\mathbb{R}^m)$ with
$$ \pi_\#( T \llcorner \varphi ) = [\![\mathbb{R}^m]\!] \llcorner u_\varphi , \qquad \int_{\mathbb{R}^m} \psi \, u_\varphi \, dy = T \big( (\psi \circ \pi) \, \varphi \, dx^I \big) $$ {#eq:fefl-slice-function}
for $\psi \in C_c^\infty(\mathbb{R}^m)$. In the example, $u_\varphi(y)$ is the value of the slice at $\varphi$. In general we use this as the definition. Let $\nu = \pi_\#( \lVert T \rVert + \lVert \partial T \rVert )$, a finite measure on $\mathbb{R}^m$. Its *maximal function* is
$$ M\nu(y) = \sup_{r > 0} \frac{\nu( \overline{B}(y, r) )}{\omega_m r^m} . $$ {#eq:fefl-maximal}

::: theorem thm:fefl-slices-bv (Slices by a projection) {lean="none: Mathlib has no currents and no functions of bounded variation of several variables"}
Let $T$ be a normal current of dimension $m \ge 1$ on $\mathbb{R}^n$ with compact support.

1. For almost every $y \in \mathbb{R}^m$ there is a finite signed measure $T_y$ on $\operatorname{supp} T \cap \pi^{-1}(y)$ such that for each $\varphi \in C_c^\infty(\mathbb{R}^n)$ we have $T_y(\varphi) = u_\varphi(y)$ for almost every $y$. The $T_y$ are unique up to a null set of $y$, and $\int_{\mathbb{R}^m} \mathbf{M}(T_y) \, dy \le \mathbf{M}(T)$.
2. $|Du_\varphi| \le \sup |\varphi| \; \pi_\# \lVert \partial T \rVert + \sup |d\varphi| \; \pi_\# \lVert T \rVert$ for $\varphi \in C_c^\infty(\mathbb{R}^n)$.
3. There are a constant $c = c(m)$ and a null set $N$ such that for $y, y' \notin N$ and all functions $\varphi$ with $|\varphi| \le 1$ and $\operatorname{Lip}(\varphi) \le 1$
$$ |T_y(\varphi) - T_{y'}(\varphi)| \le c \, |y - y'| \, \big( M\nu(y) + M\nu(y') \big) . $$ {#eq:fefl-slices-lipschitz}
:::

We write $T_y = \langle T, \pi, y \rangle$ and call it the *slice* of $T$ over $y$. For $m = 1$ and $\pi(x) = x_i$ this is the slice $\langle T, x_i, y \rangle$ of @def:curr-slice for almost every $y$. In both cases the integral of $\psi(y)$ times the slice at $\varphi$ is $T(\psi(x_i) \, \varphi \, dx^i)$, and the $T_y$ are unique. Part 3 says that the slices are a Lipschitz function of $y$ on each set $\{M\nu \le \lambda\}$, if we measure their distance with test functions $\varphi$ as in the flat norm. The next lemma shows that such sets are large.

::: lemma lem:fefl-maximal (Maximal function) {lean="none: Mathlib has no functions of bounded variation of several variables"}

1. Let $\nu$ be a finite measure on $\mathbb{R}^m$. For $\lambda > 0$ we have $|\{ M\nu > \lambda \}| \le \frac{c}{\lambda} \, \nu(\mathbb{R}^m)$.
2. Let $u \in BV(\mathbb{R}^m)$. There is a null set such that for all $y, y'$ outside it
$$ |u(y) - u(y')| \le c \, |y - y'| \, \big( M|Du|(y) + M|Du|(y') \big) . $$ {#eq:fefl-pointwise}
:::

::: proof
1. The set $A = \{M\nu > \lambda\}$ is open, because a slightly larger ball around a nearby point still has a quotient larger than $\lambda$. Each $y \in A$ is the center of a closed ball $\overline{B}$ with $|\overline{B}| < \frac1\lambda \nu(\overline{B})$. The radii of these balls are bounded. By @thm:hcov-besicovitch, $2 \cdot 9^m$ families of disjoint balls of this kind cover $A$. In each family the sum of the volumes is at most $\frac1\lambda \nu(\mathbb{R}^m)$.

2. Let $y$ be a Lebesgue point of $u$ (@cor:hcov-lebesgue-points), and let $u_{y,r}$ be the mean of $u$ over $B(y, r)$. By @thm:fper-poincare
$$ |u_{y,r/2} - u_{y,r}| \le \frac{2^m}{\omega_m r^m} \int_{B(y, r)} |u - u_{y,r}| \, dx \le \frac{c \, r}{\omega_m r^m} \, |Du|(B(y, r)) \le c \, r \, M|Du|(y) . $$
The sum over the radii $r, \frac r2, \frac r4, \dots$ gives $|u(y) - u_{y,r}| \le 2c \, r \, M|Du|(y)$. Now let $r = |y - y'|$. Since $B(y', r) \subset B(y, 2r)$, the same estimate gives $|u_{y',r} - u_{y,2r}| \le c \, r \, M|Du|(y)$. Add the three differences $u(y) - u_{y,2r}$, $u_{y,2r} - u_{y',r}$ and $u_{y',r} - u(y')$.
:::

::: proof {of=thm:fefl-slices-bv}
*Part 2.* By @eq:curr-product-rule, $\partial(T \llcorner \varphi) = (\partial T) \llcorner \varphi - T \llcorner d\varphi$. The projection does not increase masses, and by @thm:curr-top-dimension $|Du_\varphi| = \lVert \pi_\# \partial (T \llcorner \varphi) \rVert$. This is the claim.

*Part 1.* Let $g$ be the derivative of the measure $\pi_\# \lVert T \rVert$ with respect to Lebesgue measure. By @thm:hcov-differentiation it is finite almost everywhere, and $\int g \, dy \le \mathbf{M}(T)$. By @eq:fefl-slice-function and Lebesgue's theorem on points $y$, $|u_\varphi(y)| \le g(y) \sup |\varphi|$ almost everywhere. Let $\mathcal{C}$ be a countable set of functions in $C_c^\infty(\mathbb{R}^n)$ that is a vector space over $\mathbb{Q}$ and is dense in $C_c(\mathbb{R}^n)$ for the uniform norm. We take it with functions for which each ball $B(0, k)$ contains the supports of a part that is dense in $C_c(B(0, k))$. For almost every $y$ the map $\varphi \mapsto u_\varphi(y)$ is linear over $\mathbb{Q}$ on $\mathcal{C}$, with the bound $g(y) \sup |\varphi|$. So it extends to $C_c(\mathbb{R}^n)$, and it is a signed measure $T_y$ with $\mathbf{M}(T_y) \le g(y)$ by @thm:hcov-vector-riesz.

Let $\varphi \in C_c^\infty(\mathbb{R}^n)$, and let $\varphi_j \in \mathcal{C}$ converge uniformly to $\varphi$. Then $\int |u_{\varphi_j} - u_\varphi| \, dy \le \sup |\varphi_j - \varphi| \; \mathbf{M}(T) \to 0$. So for a subsequence $u_{\varphi_j}(y) \to u_\varphi(y)$ almost everywhere. Hence $u_\varphi(y) = T_y(\varphi)$ almost everywhere. The $T_y$ are unique, because their values on $\mathcal{C}$ are given outside a null set.

If the support of $\varphi$ does not meet $\operatorname{supp} T$, then $u_\varphi = 0$. With countably many $\varphi$ we see that $T_y$ lives on $\operatorname{supp} T$ for almost every $y$. Let $\zeta \in C_c^\infty(\mathbb{R}^m)$. By @eq:fefl-slice-function the function for $(\zeta \circ \pi) \varphi$ is $\zeta u_\varphi$, so $T_y((\zeta \circ \pi) \varphi) = \zeta(y) T_y(\varphi)$. Use this for countably many $\zeta$ and $\varphi$, dense in the uniform norm. For almost every $y$ it follows that $T_y$ lives on $\pi^{-1}(y)$.

*Part 3.* The set of all smooth $\varphi$ with compact support, $|\varphi| \le 1$ and $\operatorname{Lip}(\varphi) \le 1$ has a countable subset $\mathcal{L}$ that is dense in it for uniform convergence on $\operatorname{supp} T$. For $\varphi \in \mathcal{L}$ part 2 gives $|Du_\varphi| \le \nu$. So @eq:fefl-pointwise is @eq:fefl-slices-lipschitz for $\varphi$, outside a null set. Take the union of these null sets for all $\varphi \in \mathcal{L}$. Any Lipschitz $\varphi$ as in part 3 is a uniform limit on $\operatorname{supp} T$ of functions in $\mathcal{L}$. To see this, mollify it, and multiply it by a function that falls slowly from $1$ to $0$ far away. The product can have a Lipschitz constant $1 + \delta$ with a small $\delta$, so divide it by $1 + \delta$. Both sides of @eq:fefl-slices-lipschitz pass to the limit.
:::

By @eq:fefl-slice-function the measure $T_I = \langle dx^I, \vec{T} \rangle \, \lVert T \rVert$ satisfies $\int \varphi \, (\psi \circ \pi) \, dT_I = \int \psi(y) \, T_y(\varphi) \, dy$. Both sides are measures as functions of $\varphi$, so for each bounded Borel function $\varphi$
$$ \int_{\mathbb{R}^n} \varphi \, dT_I = \int_{\mathbb{R}^m} T_y(\varphi) \, dy . $$ {#eq:fefl-slice-measure}

## Slices of rectifiable currents

::: proposition prop:fefl-slices-whole (Slices of rectifiable currents are whole) {lean="none: Mathlib has no currents and no coarea formula"}
Let $T$ be rectifiable and normal, given by $E, \theta, \tau$, of dimension $m \ge 1$. For almost every $y \in \mathbb{R}^m$ the set $E \cap \pi^{-1}(y)$ is finite, and
$$ T_y = \sum_{x \in E, \, \pi(x) = y} \operatorname{sgn} \langle dx^I, \tau(x) \rangle \, \theta(x) \, [\![x]\!] . $$ {#eq:fefl-slices-whole}
:::

::: proof
The number $\langle dx^I, \tau(x) \rangle$ is the determinant of $\pi$ on an orthonormal basis of $T_xE$, so its absolute value is the Jacobian $J^E \pi(x)$. By @thm:rcfb-coarea with $k = m$
$$ \begin{aligned} T( (\psi \circ \pi) \, \varphi \, dx^I ) &= \int_E (\psi \circ \pi) \, \varphi \, \operatorname{sgn} \langle dx^I, \tau \rangle \, \theta \, J^E \pi \, d\mathcal{H}^m \\ &= \int_{\mathbb{R}^m} \psi(y) \sum_{x \in E, \, \pi(x) = y} \varphi(x) \operatorname{sgn} \langle dx^I, \tau(x) \rangle \, \theta(x) \, dy . \end{aligned} $$
With $1$ in place of the sign and $\varphi$, the integral over $y$ is at most $\mathbf{M}(T)$. So for almost every $y$ the sum of the $\theta(x)$ is finite, and there are finitely many $x$. The claim follows from the uniqueness in part 1 of @thm:fefl-slices-bv.
:::

We can also cut by one coordinate after the other. This keeps track of the boundary.

::: lemma lem:fefl-iterated (One coordinate after the other) {lean="none: Mathlib has no currents"}
Let $T$ be normal of dimension $m \ge 2$ with compact support, and let $J = (i_1 < \dots < i_{m-1})$. For almost every $y \in \mathbb{R}^{m-1}$ the slices
$$ S^1 = \langle T, x_{i_1}, y_1 \rangle , \quad S^2 = \langle S^1, x_{i_2}, y_2 \rangle , \quad \dots , \quad S_y = S^{m-1} = \langle S^{m-2}, x_{i_{m-1}}, y_{m-1} \rangle $$
exist as normal currents, and $\partial S_y = (-1)^{m-1} \, (\partial T)_y$, where $(\partial T)_y$ is the slice of $\partial T$ by the coordinates in $J$. If $T$ is rectifiable, then $S_y$ is a rectifiable current of dimension $1$ for almost every $y_1$, then for almost every $y_2$, and so on.
:::

::: proof
By @thm:curr-slicing almost every slice of a normal current is normal, so for almost every $y_1$, then for almost every $y_2$, and so on, the $S^k$ exist. By part 1 of this theorem each step gives the factor $-1$. So $\partial S_y$ is $(-1)^{m-1}$ times the current that we get from $\partial T$ by the same $m - 1$ cuts. For smooth $f$ and normal $N$ we have $\int \psi(r) \langle N, f, r \rangle(\omega) \, dr = N(\psi(f) \, df \wedge \omega)$, as in the proof of @prop:curr-integral-slices. Use this $m - 1$ times. The last slice of $\partial T$, applied to $\varphi$ and integrated against $\psi_1(y_1) \cdots \psi_{m-1}(y_{m-1})$, gives $\partial T( \psi_1(x_{i_1}) \cdots \psi_{m-1}(x_{i_{m-1}}) \, \varphi \, dx^J )$. By @eq:fefl-slice-function the slice $(\partial T)_y$ gives the same number. So the two agree for almost every $y$. If $T$ is rectifiable, then so is each $S^k$ by @prop:curr-integral-slices.

*Measurability.* The value of a slice $\langle N, f, r \rangle$ at a form is the limit for $k \to \infty$ of $N(\gamma_k(f - r) \, d\omega) - \partial N(\gamma_k(f - r) \, \omega)$, where $\gamma_k$ is continuous and decreases to the indicator function of $(-\infty, 0]$. If $N$ depends on earlier variables in a Borel way, these numbers are Borel in them and continuous in $r$. So the last slice is a Borel function of $y$, and Fubini's theorem turns the statements on normal currents and their boundaries for $y_1$, then $y_2$, and so on, into statements on almost every $y$.
:::

::: check chk:fefl-slices-bv
1. Let $T = [\![0, a]\!]$ for $a = (3, 4)$ in the plane. Compute the slices of $T$ by $x_1$ and by $x_2$, and check $\int \mathbf{M}(T_y) \, dy \le \mathbf{M}(T)$ for both.
2. Let $T$ be the flow of @ex:curr-spread. What is $T_y$ for $\pi = x_1$, and for $\pi = x_2$?
3. In @ex:fefl-circle-slices, what is $\nu$ for $\pi = x_1$? Does $M\nu(y)$ stay bounded for $y \to 1$?
:::
