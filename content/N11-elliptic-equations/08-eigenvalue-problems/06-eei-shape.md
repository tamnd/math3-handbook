---
title: The shape of the domain
---

## A boundary that moves

A drum maker sands the rim a little on one side. How much does the tone change? The min-max formula tells us the direction. Now we compute the rate.

Let $U$ be bounded with a boundary of class $C^\infty$, and let $V \colon \mathbb{R}^n \to \mathbb{R}^n$ be of class $C^\infty$. Each point $x$ moves to $\Phi_t(x) = x + t V(x)$, and $U_t = \Phi_t(U)$. For small $|t|$ the map $\Phi_t$ is a diffeomorphism from a neighborhood of $\bar U$ onto its image.

::: proposition prop:eei-hadamard (Hadamard's variation formula)
Let $\lambda = \lambda_k(U)$ be a simple eigenvalue of $-\Delta$ with zero boundary values, and let $\varphi$ be its eigenfunction with $\lVert \varphi \rVert = 1$. Then $t \mapsto \lambda_k(U_t)$ has a derivative at $t = 0$, and
$$ \frac{d}{dt} \lambda_k(U_t) \Big|_{t=0} = - \int_{\partial U} (\partial_\nu \varphi)^2 \; V \cdot \nu \, dS . $$ {#eq:eei-hadamard}
:::

::: proof
*Back to a fixed domain.* Put $J_t = \det D\Phi_t > 0$ and $A_t = J_t \, (D\Phi_t)^{-1} (D\Phi_t)^{-\mathsf T}$. By @prop:esb-change the map $u \mapsto v = u \circ \Phi_t$ takes $H_0^1(U_t)$ onto $H_0^1(U)$, and
$$ \int_{U_t} \nabla u \cdot \nabla \tilde u \, dy = \int_U A_t \nabla v \cdot \nabla \tilde v \, dx , \qquad \int_{U_t} u \tilde u \, dy = \int_U J_t \, v \tilde v \, dx . $$
So $\lambda(t) = \lambda_k(U_t)$ is the $k$-th eigenvalue in $U$ for the matrix $A_t$ and the density $\rho = J_t$. Since $D\Phi_t = I + t \, DV$, we have uniformly on $\bar U$
$$ A_t = I + t A' + O(t^2) , \quad A' = (\operatorname{div} V) I - DV - (DV)^{\mathsf T} , \qquad J_t = 1 + t \operatorname{div} V + O(t^2) . $$
By @cor:eei-monotone $\lambda(t) \to \lambda$ for $t \to 0$.

*The eigenfunctions converge.* Let $v_t \in H_0^1(U)$ be an eigenfunction for $\lambda(t)$ with $\int_U J_t v_t^2 \, dx = 1$ and $\int_U v_t \varphi \, dx \ge 0$. These functions are bounded in $H_0^1(U)$. Let $t_j \to 0$. A subsequence of $v_{t_j}$ converges weakly in $H_0^1(U)$ and strongly in $L^2(U)$ to a function $v$. The limit of the equations is $\int \nabla v \cdot \nabla \psi = \lambda \int v \psi$ for all $\psi$, and $\lVert v \rVert = 1$. Since $\lambda$ is simple, $v = \varphi$ or $v = -\varphi$, and the sign condition leaves $v = \varphi$. So $v_t \rightharpoonup \varphi$ in $H_0^1(U)$ for $t \to 0$.

*The derivative.* Test the equation for $v_t$ with $\varphi$, and the equation for $\varphi$ with $v_t$. The difference of the two is
$$ \int_U (A_t - I) \nabla v_t \cdot \nabla \varphi \, dx = \lambda(t) \int_U (J_t - 1) \, v_t \varphi \, dx + \big( \lambda(t) - \lambda \big) \int_U v_t \varphi \, dx . $$
Divide by $t$ and let $t \to 0$. The last integral converges to $1$. So the derivative exists, and
$$ \lambda'(0) = \int_U \big( A' \nabla \varphi \cdot \nabla \varphi - \lambda \, (\operatorname{div} V) \, \varphi^2 \big) \, dx . $$ {#eq:eei-hadamard-volume}

*An integral over the boundary.* By @prop:eei-regularity $\varphi \in C^\infty(\bar U)$. We claim that the integrand is the divergence of
$$ F = \big( |\nabla \varphi|^2 - \lambda \varphi^2 \big) V - 2 (V \cdot \nabla \varphi) \nabla \varphi . $$
Indeed,
$$ \operatorname{div} F = \big( |\nabla \varphi|^2 - \lambda \varphi^2 \big) \operatorname{div} V + V \cdot \nabla |\nabla \varphi|^2 - 2 \lambda \varphi \, V \cdot \nabla \varphi - 2 \nabla (V \cdot \nabla \varphi) \cdot \nabla \varphi - 2 (V \cdot \nabla \varphi) \Delta \varphi . $$
The third and the last term cancel, since $\Delta \varphi = -\lambda \varphi$. The fourth one is $-2 \, DV \, \nabla \varphi \cdot \nabla \varphi - V \cdot \nabla |\nabla \varphi|^2$. The sum is the integrand. On $\partial U$ we have $\varphi = 0$ and $\nabla \varphi = (\partial_\nu \varphi) \nu$. So $F \cdot \nu = (\partial_\nu \varphi)^2 \, V \cdot \nu - 2 (\partial_\nu \varphi)^2 \, V \cdot \nu$, and the divergence theorem gives @eq:eei-hadamard.
:::

This is **Hadamard's variation formula**. Only the normal part of $V$ on the boundary counts, as it must: a motion along the boundary changes the domain only to second order in $t$. The weight $(\partial_\nu \varphi)^2$ says where the boundary is sensitive. Near a corner of angle less than $\pi$ it is small, so a cut at the corner changes the tone little. In the middle of a side it is large.

::: example ex:eei-disc-grows (The disc grows)
Let $U$ be the unit disc and $V(x) = x$. Then $U_t$ is the disc of radius $1 + t$, and $\lambda_1(U_t) = \frac{j_{0,1}^2}{(1 + t)^2}$. The derivative at $0$ is $-2 j_{0,1}^2 = -11.566$. The formula says the same in other words:
$$ \int_{\partial U} (\partial_\nu \varphi)^2 \; x \cdot \nu \, dS = 2 \lambda . $$ {#eq:eei-rellich}
The scaling $\lambda_k((1 + t)U) = (1 + t)^{-2} \lambda_k(U)$ holds for each $U$, so @eq:eei-rellich holds for each $U$ and $\lambda$ as in @prop:eei-hadamard. A program that computes $\varphi$ can use it as a test. For the disc $\partial_\nu \varphi$ is constant on the circle, and its value is $-\sqrt{\lambda / \pi} = -1.357$. For a field $V$ that also changes the shape see @fig:eei-hadamard.
:::

::: figure fig:eei-hadamard {fig=n11-eei-hadamard width=0.95}
(a) The unit disc and the sets $U_t$ for $V(x, y) = \big( \frac14 (1 + x)^2, 0 \big)$ with $t = 0.2$ and $0.4$. The arrows show the motion of the boundary. (b) The eigenvalue $\lambda_1(U_t)$, computed with trial functions, and the line with the slope $-\frac12 j_{0,1}^2 = -2.892$ of @eq:eei-hadamard.
:::

## The best shape

Among all membranes with the same area, which has the lowest tone? Let $V$ be such that the area stays the same to first order, which means $\int_{\partial U} V \cdot \nu \, dS = 0$. If $U$ is best, then the derivative @eq:eei-hadamard is $0$ for all these $V$. So $(\partial_\nu \varphi)^2$ is constant on $\partial U$. The disc has this property, and it is the answer. The **Faber-Krahn inequality** states: for each bounded open set $U \subset \mathbb{R}^2$
$$ \lambda_1(U) \ge \frac{\pi \, j_{0,1}^2}{|U|} = \frac{18.168}{|U|} , $$ {#eq:eei-faber-krahn}
with equality for a disc. In $\mathbb{R}^n$ the ball with the volume $|U|$ has the smallest first eigenvalue. Faber and Krahn proved the case of the plane in 1923 and 1925 [@faber1923; @krahn1925]. The proof replaces the level sets of $\varphi_1$ by balls of the same volume, and it needs the sharp isoperimetric inequality. The volume N20 gives it. We use this inequality only for a remark in @sec:eei-computing.

A weaker bound costs nothing here. @lem:emx-volume with $v = \varphi_1$ gives $\lVert \varphi_1 \rVert^2 \le C_n^2 \, |U|^{2/n} \, \lVert \nabla \varphi_1 \rVert^2$, so
$$ \lambda_1(U) \ge \frac{1}{C_n^2 \, |U|^{2/n}} , \qquad \text{for } n = 2 : \quad \lambda_1(U) \ge \frac{8}{|U|} . $$ {#eq:eei-volume}
The unit square has $19.74$. The three numbers $8 < 18.17 < 19.74$ show how close a square is to a disc.

For the second eigenvalue the disc is not the best shape. Two equal discs with the total area $1$ have $\lambda_2 = \lambda_1 = 2 \pi j_{0,1}^2 = 36.34$, and one disc with the area $1$ has $\lambda_2 = \pi j_{1,1}^2 = 46.12$.

::: check chk:eei-shape
1. Test @eq:eei-hadamard on the interval $(0, l)$ with $V(x) = x$ and $\varphi = \sqrt{2/l} \, \sin \frac{\pi x}{l}$.
2. In the unit square the right side moves outward with the speed $1$. Find the rate of change of $\lambda_1$ from @eq:eei-hadamard, and compare with $\pi^2 (1 + \frac{1}{(1 + t)^2})$.
3. Why can @eq:eei-hadamard fail for the eigenvalue $\lambda_2 = \lambda_3$ of a square?
4. Which bound does @eq:eei-volume give for $\lambda_k$ in dimension $1$ and $k = 1$? Compare with the true value.
:::
