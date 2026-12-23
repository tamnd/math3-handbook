---
title: Mixtures on a small scale
---

## A material with a hidden pattern

Concrete, bone and carbon fiber are mixtures. Seen from afar they look uniform, and an engineer wants one number for the conductivity. @prop:ewk-harmonic-mean gave this number for thin layers: across the layers it is the harmonic mean. What is it in the plane and in space?

Let $A$ have the period $1$ in each variable, and let $Y = (0, 1)^n$. For $\varepsilon > 0$ we look at the equation
$$ -\operatorname{div} \big( A(\tfrac x\varepsilon) \nabla u_\varepsilon \big) = f \quad \text{in } U , \qquad u_\varepsilon \in H_0^1(U) . $$ {#eq:edg-periodic}
**Periodic homogenization** is the study of the limit $\varepsilon \to 0$ for such an equation. Let $H_{\mathrm{per}}^1$ be the space of the functions on $\mathbb{R}^n$ with the period $1$ in each variable that are in $H^1$ of each ball.

Look at a piece of the material that is large for the pattern and small for $U$. There $\nabla u_\varepsilon$ has a mean value $e$. In the cell the solution is $e \cdot y$ plus a periodic correction. So for $e \in \mathbb{R}^n$ let $\chi_e \in H_{\mathrm{per}}^1$ be the function with mean $0$ over $Y$ and
$$ \int_Y A (e + \nabla \chi_e) \cdot \nabla \varphi \, dy = 0 \qquad \text{for all } \varphi \in H_{\mathrm{per}}^1 . $$ {#eq:edg-cell}
It exists and is unique by @thm:hilb-lax-milgram, because @thm:esm-poincare-wirtinger bounds the norm by $\lVert \nabla \chi \rVert$ on the functions with mean $0$. The mean flux
$$ \bar A e = \int_Y A (e + \nabla \chi_e) \, dy $$ {#eq:edg-homogenized}
is linear in $e$. The matrix $\bar A$ is the **homogenized coefficient** of $A$. It is constant.

::: proposition prop:edg-homogenization (Homogenization)
Let $U$ be bounded, $f \in L^2(U)$, and let $A$ satisfy @eq:ewk-elliptic and have the period $1$ in each variable. As $\varepsilon \to 0$, the solutions $u_\varepsilon$ of @eq:edg-periodic converge in $L^2(U)$ and weakly in $H_0^1(U)$ to the solution $u \in H_0^1(U)$ of
$$ -\operatorname{div}(\bar A \nabla u) = f \quad \text{in } U . $$ {#eq:edg-limit}
The fluxes $A(\frac x\varepsilon) \nabla u_\varepsilon$ converge weakly in $L^2(U)$ to $\bar A \nabla u$.
:::

::: proof
*Plan.* Two sequences that converge only weakly cannot be multiplied. The product of $A(\frac x\varepsilon)$ and $\nabla u_\varepsilon$ is of this kind. We test with functions that oscillate too, and that are built from $A$ itself. Then the bad products cancel. This is Tartar's idea.

*Averages.* If $\psi \in L^2(Y)$ is extended with the period $1$, then $\psi(\frac x\varepsilon) \rightharpoonup \int_Y \psi \, dy$ weakly in $L^2(U)$. The norms are bounded, and for the indicator function of a cube both sides agree up to the cells that meet the boundary of the cube.

*The matrix $\bar A$.* With $\varphi = \chi_e$ in @eq:edg-cell we get
$$ \bar A e \cdot e = \int_Y A (e + \nabla \chi_e) \cdot (e + \nabla \chi_e) \, dy \ge a_0 \int_Y |e + \nabla \chi_e|^2 \, dy \ge a_0 |e|^2 , $$
because $\nabla \chi_e$ has the mean $0$. Let $\chi_e'$ be the functions for the transposed matrix $A^{\mathsf T}$. By @eq:edg-cell for $A$ and for $A^{\mathsf T}$
$$ \int_Y A^{\mathsf T} (e' + \nabla \chi_{e'}') \, dy \cdot e = \int_Y A (e + \nabla \chi_e) \cdot (e' + \nabla \chi_{e'}') \, dy = \bar A e \cdot e' . $$
So the homogenized coefficient of $A^{\mathsf T}$ is $\bar A^{\mathsf T}$.

*Weak limits.* The test function $u_\varepsilon$ shows that $u_\varepsilon$ is bounded in $H_0^1(U)$. So the fluxes $\sigma_\varepsilon = A(\frac x\varepsilon) \nabla u_\varepsilon$ are bounded in $L^2(U)$. By @thm:wtop-reflexive-ball and @thm:esm-rellich-kondrachov there is a sequence $\varepsilon \to 0$ with $u_\varepsilon \rightharpoonup u$ weakly in $H_0^1(U)$, $u_\varepsilon \to u$ in $L^2(U)$ and $\sigma_\varepsilon \rightharpoonup \sigma$ weakly in $L^2(U)$. The limit satisfies $\int_U \sigma \cdot \nabla v \, dx = \int_U f v \, dx$ for all $v \in H_0^1(U)$. We must show $\sigma = \bar A \nabla u$.

*Test functions that oscillate.* Let $e \in \mathbb{R}^n$ and $w_\varepsilon(x) = e \cdot x + \varepsilon \chi_e'(\frac x\varepsilon)$. Then $w_\varepsilon \to e \cdot x$ in $L^2(U)$. The field $\tau_\varepsilon = A^{\mathsf T}(\frac x\varepsilon) \nabla w_\varepsilon$ satisfies $\int \tau_\varepsilon \cdot \nabla v \, dx = 0$ for all $v \in H_0^1(U)$ with compact support. To see this, use @eq:edg-cell for $A^{\mathsf T}$, where $\varphi$ is the sum of the translates of $v(\varepsilon y)$ by integer vectors. Moreover $\tau_\varepsilon \rightharpoonup \bar A^{\mathsf T} e$ weakly. Let $\varphi \in C_c^\infty(U)$. We put $\varphi w_\varepsilon$ into the equation for $u_\varepsilon$ and $\varphi u_\varepsilon$ into the equation for $w_\varepsilon$:
$$ \int_U \varphi \, \sigma_\varepsilon \cdot \nabla w_\varepsilon + \int_U w_\varepsilon \, \sigma_\varepsilon \cdot \nabla \varphi = \int_U f \varphi w_\varepsilon , \qquad \int_U \varphi \, \tau_\varepsilon \cdot \nabla u_\varepsilon + \int_U u_\varepsilon \, \tau_\varepsilon \cdot \nabla \varphi = 0 . $$ {#eq:edg-tartar}
The first integrals are the same: both are $\int \varphi \, A(\frac x\varepsilon) \nabla u_\varepsilon \cdot \nabla w_\varepsilon$. We subtract, and they are gone. In all other integrals one factor converges weakly and the other in the norm. In the limit
$$ \int_U (e \cdot x) \, \sigma \cdot \nabla \varphi \, dx - \int_U u \, \bar A^{\mathsf T} e \cdot \nabla \varphi \, dx = \int_U f \varphi \, (e \cdot x) \, dx = \int_U \sigma \cdot \nabla \big( \varphi \, (e \cdot x) \big) \, dx . $$
So $\int \varphi \, \sigma \cdot e \, dx = - \int u \, \bar A^{\mathsf T} e \cdot \nabla \varphi \, dx = \int \varphi \, \bar A \nabla u \cdot e \, dx$. This holds for all $\varphi$ and $e$, and hence $\sigma = \bar A \nabla u$. The solution of @eq:edg-limit is unique. So each sequence $\varepsilon \to 0$ has a subsequence with the same limits, and the whole family converges.
:::

The weak limit of $A(\frac x\varepsilon)$ is the arithmetic mean, and it is in general not $\bar A$. Now this section meets the main theorem. The matrices $A(\frac x\varepsilon)$ all have the same constants $a_0$ and $a_1$. Let $f \in L^2(U) \cap L^{q/2}(U)$ with $q > n$, and let $U$ have a thick complement. By @thm:edg-boundary the functions $u_\varepsilon$ are bounded in $C^{0,\gamma}(\bar U)$, with one $\gamma$ for all $\varepsilon$. By @thm:asc-arzela-ascoli they converge *uniformly* to $u$ (@fig:edg-homogenization). An estimate that uses the smoothness of $A$ cannot show this, because the derivatives of $A(\frac x\varepsilon)$ grow like $\frac1\varepsilon$.

::: figure fig:edg-homogenization {fig=n11-edg-homogenization width=0.95}
Solutions of @eq:edg-periodic in the unit square with $f = 1$, on the line $x_2 = 0.45$. The material is a checkerboard with the conductivities $1$ and $9$. The thick curve is the limit for $\bar A = 3$. (a) $\varepsilon = \frac14$. (b) $\varepsilon = \frac1{16}$.
:::

## Bounds and an exact value

Let $A = k(y) I$ with a scalar function $k$. By @eq:edg-cell the number $\bar A e \cdot e$ is the minimum of $\int_Y k \, |e + \nabla \varphi|^2 \, dy$ over all $\varphi \in H_{\mathrm{per}}^1$. The choice $\varphi = 0$ gives a bound from above. The inequality of Cauchy and Schwarz gives $|e|^2 = \big| \int_Y (e + \nabla \varphi) \, dy \big|^2 \le \int_Y \frac{dy}{k} \int_Y k \, |e + \nabla \varphi|^2 \, dy$. So
$$ \Big( \int_Y \frac{dy}{k} \Big)^{-1} |e|^2 \le \bar A e \cdot e \le \int_Y k \, dy \; |e|^2 . $$ {#eq:edg-means}
For layers both ends occur, across and along the layers (@ex:ewk-means).

::: proposition prop:edg-checkerboard (The checkerboard)
Divide the plane into squares of side $\frac12$, colored like a checkerboard, and let $A = a I$ on the white and $A = b I$ on the black squares, with $a, b > 0$. Then $\bar A = \sqrt{ab} \, I$.
:::

@exr:edg-turn asks for the proof. A turn by $90$ degrees changes a gradient into a field with divergence $0$. So it changes the problem for $A$ into the problem for $A^{-1}$, and up to the factor $ab$ this is the same checkerboard with the colors exchanged.

::: example ex:edg-checkerboard (Conductivities 1 and 4)
The checkerboard of $1$ and $4$ conducts like a uniform plate with the conductivity $2$. The harmonic mean is $1.6$ and the arithmetic mean is $2.5$, and $2$ is between them. The proportion of the materials does not decide. Layers of the same two materials, half and half, have $1.6$ in one direction and $2.5$ in the other.
:::

The grains in @fig:edg-opening are not periodic. Each grain gets its material by the toss of a coin. For random patterns with the same law everywhere, and with parts far away from each other almost independent, there is also a constant matrix $\bar A$. The cell is replaced by a large box. The mean over the box is random, and the question is how fast it settles. The book of Armstrong, Kuusi and Mourrat [@armstrong2019] gives sharp answers. The idea that they start from is close to this chapter: on large scales the solutions behave like solutions with constant coefficients. So they are *more* regular on large scales than on small ones. @exr:edg-random measures the spread for boxes of side $16$, $32$ and $64$.

::: check chk:edg-homogenization
1. Compute $\chi_e$ and $\bar A$ from @eq:edg-cell for $n = 1$.
2. Which two sequences in each equation of @eq:edg-tartar converge only weakly, and why does their product not appear in the limit?
3. A checkerboard has the conductivities $1$ and $100$. Compare $\bar A$ with the bounds in @eq:edg-means.
4. Does $\nabla u_\varepsilon \to \nabla u$ hold in the norm of $L^2(U)$?
:::
