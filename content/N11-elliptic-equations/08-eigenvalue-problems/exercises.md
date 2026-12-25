---
title: Exercises
---

$U$ is bounded and open, if nothing else is said. $\varphi_1$ is the first eigenfunction or the principal eigenfunction.

::: exercise exr:eei-neumann-rectangle {level=1}
Prove @eq:eei-rectangle: show that the products of cosines satisfy @eq:eei-neumann-weak in $(0, l) \times (0, h)$, and that there are no other Neumann eigenvalues. When is $\mu_2 = \mu_3$?
:::

::: exercise exr:eei-drift-length {level=1}
Find the principal eigenvalue and the principal eigenfunction of $-u'' + bu'$ on $(0, l)$ with a constant $b$. For which $\mu$ does the maximum principle hold for $-u'' + bu' - \mu u$ on $(0, l)$ for every $l$?
:::

::: exercise exr:eei-product {level=1}
Draw the nodal set of $\sin 2x \sin 3y$ in $(0, \pi)^2$ and count the nodal domains. Which place does its eigenvalue have in the list? Compare with @thm:eei-courant.
:::

::: exercise exr:eei-tanh {level=1}
Show by differentiation that $u = \tanh(x / \sqrt2)$ satisfies $-u'' = u - u^3$. Then find a solution of $-u'' = \kappa \, (u - u^3)$ that goes from $-1$ to $1$, for $\kappa > 0$. What happens to the layer for $\kappa \to \infty$?
:::

::: exercise exr:eei-constants {level=2}
Let $\lambda_k$ be the eigenvalues of @eq:eei-drum with $A$ and $\rho$, and let $\alpha, \beta > 0$.

1. Find the eigenvalues for $\alpha A$ and $\beta \rho$.
2. Let $R > 0$. Find the eigenvalues in $RU$ for the coefficients $A(x/R)$ and $\rho(x/R)$.
3. A steel string is replaced by a string of the same length with half the diameter, with the same tension force. By which factor does each frequency $\omega_k$ change?
:::

::: exercise exr:eei-second {level=2}
Let $U$ be connected, and let $u$ be an eigenfunction of $-\Delta$ for $\lambda_2$ with zero boundary values. Show that $u$ has exactly $2$ nodal domains.
:::

::: exercise exr:eei-gradient-drift {level=2}
Let $h \in C^\infty(\bar U)$, and let $Lu = -\Delta u - 2 \nabla h \cdot \nabla u$. The boundary is of class $C^\infty$, and $U$ is connected.

1. Put $u = e^{-h} v$, and show $Lu = e^{-h} \big( -\Delta v + (|\nabla h|^2 + \Delta h) \, v \big)$.
2. Conclude that all eigenvalues of $L$ are real, and write $\lambda_1(L)$ as a minimum.
3. Show that $L$ has the form of @eq:eei-weak with $A = \rho \, I$ and $\rho = e^{2h}$.
4. Test part 1 with @ex:eei-drift.
:::

::: exercise exr:eei-neumann-proof {level=2}
Prove @prop:eei-neumann. Use the inner product $\int_U (\nabla u \cdot \nabla v + uv) \, dx$ on $H^1(U)$ and the proof of @thm:eei-spectrum.
:::

::: exercise exr:eei-simple {level=3}
Let $U$ be connected, and let $A$, $c$ and $\rho$ be as in @thm:eei-spectrum. We show that $\lambda_1$ is simple and that $\varphi_1$ has one sign.

1. Let $u$ be an eigenfunction for $\lambda_1$. Show that $|u|$ is one too, and that $u_+$ is an eigenfunction or $0$.
2. Let $w \ge 0$ be an eigenfunction for $\lambda_1$, and let $B$ be a ball whose closure is in $U$. Use the test function $\frac{\eta^2}{w + \varepsilon}$ to bound $\int_B |\nabla \log(w + \varepsilon)|^2 \, dx$ by a number that does not depend on $\varepsilon > 0$.
3. Suppose that $w = 0$ on a subset of $B$ with positive measure. Apply @prop:esm-zero-set to $\log(1 + \frac w\varepsilon)$, and show that $w = 0$ almost everywhere in $B$.
4. Conclude.
:::

::: exercise exr:eei-triangle {level=3}
Let $U$ be bounded and open, without any condition on the boundary.

1. Let $w > 0$ be of class $C^2$ on $U$ with $-\Delta w \ge \kappa w$. Show that $\lambda_1(U) \ge \kappa$ for the first eigenvalue of $-\Delta$. The proof of @prop:eei-positive-stable helps.
2. Let $U$ be the triangle with three sides of length $1$. Let $l_1, l_2, l_3$ be the distances of $x$ to the three lines through the sides. Show that $w = l_1 l_2 l_3$ gives the lower bound $36$.
3. Show that $w$ as a trial function gives the upper bound $56$. (For whole numbers $a, b, c \ge 0$ the mean of $l_1^a l_2^b l_3^c$ over $U$ is $\frac{2 \, a! \, b! \, c!}{(a + b + c + 2)!} \, h^{a+b+c}$, where $h$ is the height of the triangle.)
4. Show with $v = \sum_i \sin \frac{2 \pi l_i}{h}$ that $\lambda_1(U) = \frac{16 \pi^2}{3} = 52.64$.
:::

::: exercise exr:eei-translation {level=3}
Let $\partial U$ be of class $C^\infty$.

1. Which identities does @eq:eei-hadamard give for $V(x) = e$ with a constant vector $e$, and, in the plane, for $V(x, y) = (-y, x)$?
2. Let $F$ be of class $C^1$ on $\mathbb{R}$ with $f = F'$ and $F(0) = 0$. Let $u$ be a solution of $-\Delta u = f(u)$ of class $C^2$ on $\bar U$ with $u = 0$ on $\partial U$. Show that $\int_{\partial U} (\partial_\nu u)^2 \, \nu \, dS = 0$, also if $u$ does not come from an eigenvalue.
3. Let $u$ be as in part 2. Can $\partial_\nu u$ vanish on all of $\partial U$ except on the part where $\nu_1 > 0$?
:::

::: exercise exr:eei-pohozaev-ball {level=3}
Let $B$ be the unit ball in $\mathbb{R}^3$.

1. Let $u > 0$ be of class $C^2$ on $\bar B$ with $-\Delta u = \mu u + u^5$ in $B$ and $u = 0$ on $\partial B$. Show
$$ \mu \int_B u^2 \, dx = \frac12 \int_{\partial B} (\partial_\nu u)^2 \, dS , $$
and conclude $0 < \mu < \pi^2$.
2. Show that $w(x) = \big( 1 + \frac{|x|^2}{3} \big)^{-1/2}$ satisfies $-\Delta w = w^5$ in $\mathbb{R}^3$. So the radial solution with $w(0) = 1$ has no zero.
3. For $\varepsilon > 0$ let $w_\varepsilon(x) = \varepsilon^{-1/2} \, w(x / \varepsilon)$. Show that it solves the same equation, and that $w_\varepsilon \to 0$ on $\partial B$ for $\varepsilon \to 0$. Compare with @fig:eei-pohozaev.
:::

::: exercise exr:eei-minimizer {level=3}
Let $u$ be a solution of $-\Delta u = u - u^3$ in $\mathbb{R}^n$. We call $u$ a *minimizer* if $E_B(u) \le E_B(u + \xi)$ for each ball $B$ and each $\xi \in C_c^\infty(B)$, where $E_B$ is the integral @eq:eei-allen-cahn-energy over $B$.

1. Show that a minimizer is stable.
2. Let $n = 1$. Show for each function $w$ of class $C^1$ that
$$ \tfrac12 w'^2 + \tfrac14 (1 - w^2)^2 \ge \frac{d}{dx} \, \frac{1}{\sqrt2} \Big( w - \frac{w^3}{3} \Big) , $$
with equality everywhere for $w = \tanh(x / \sqrt2)$. Conclude that this profile is a minimizer.
3. Show that $u = 0$ is not a minimizer, by comparison with a function that is $1$ in a large ball. Are the constants $\pm 1$ minimizers?
:::

::: exercise exr:eei-perron {level=3}
Let $M$ be an $n \times n$ matrix with positive entries.

1. Let $\Sigma$ be the set of the vectors with entries $\ge 0$ and sum $1$. Show with @thm:fred-schauder-fixed-point, which for $\mathbb{R}^n$ is Brouwer's theorem, that $M$ has an eigenvector in $\Sigma$. Show that its entries and its eigenvalue $\mu$ are positive.
2. Apply part 1 to the transposed matrix, and show that each complex eigenvalue $\lambda$ of $M$ satisfies $|\lambda| \le \mu$.
3. Show that every eigenvector of $M$ with entries $\ge 0$ is a multiple of the one in part 1.
4. Which steps in the proof of @thm:eei-principal correspond to parts 1 and 3?
:::

::: exercise exr:eei-general-domains {level=4 source=berestycki1994}
Let $U$ be bounded and connected, without any condition on the boundary. Let $L$ be as in @eq:eei-operator, with coefficients in $C^{0,\gamma}(\bar U)$. Define $\lambda_1(L, U)$ as the supremum of all $\lambda$ for which there is a function $w > 0$ of class $C^2$ on $U$ with $Lw \ge \lambda w$.

1. Show that this agrees with @thm:eei-principal if $\partial U$ is of class $C^\infty$.
2. Let $U_1, U_2, \dots$ be connected domains with smooth boundaries, with $\bar U_j \subset U_{j+1}$ and with the union $U$. Show that $\lambda_1(L, U_j)$ decreases, and that its limit is $\lambda_1(L, U)$.
3. Show that there is a function $\varphi > 0$ in $U$ with $L \varphi = \lambda_1(L, U) \, \varphi$.
:::

::: exercise exr:eei-three-dimensions {level=4 source=ambrosiocabre2000}
Let $u$ be a bounded solution of $-\Delta u = u - u^3$ in $\mathbb{R}^3$ with $\partial_3 u > 0$. Suppose also that $u(x', x_3) \to 1$ for $x_3 \to \infty$, for each $x' \in \mathbb{R}^2$. Let $E_R(u)$ be the energy @eq:eei-allen-cahn-energy in the ball $B_R$.

1. Let $u^t(x) = u(x', x_3 + t)$. Show $\frac{d}{dt} E_R(u^t) = \int_{\partial B_R} \partial_\nu u^t \, \partial_t u^t \, dS$.
2. Integrate from $t = 0$ to $\infty$, and show $E_R(u) \le C R^2$ for $R \ge 1$.
3. Conclude with @lem:eei-liouville that the level sets of $u$ are planes.
4. How do Ambrosio and Cabré remove the additional condition?
:::

::: exercise exr:eei-compute-nodal {level=2 compute=true}
On the rectangle $(0, 1) \times (0, \sqrt2)$ list the first fifty eigenfunctions $\sin j \pi x \, \sin \frac{k \pi y}{\sqrt2}$ of $-\Delta$. For each one find its place in the list, where equal eigenvalues share the first place, and count its nodal domains with @alg:eei-nodal. For which places is the count equal to the place? How large is the quotient of the count and the place for the last ten? Compare with @eq:eei-pleijel.
:::

::: exercise exr:eei-lean-perron {level=1 lean=true}
State and prove in Lean: a real $2 \times 2$ matrix with positive entries has a positive eigenvalue with an eigenvector whose two entries are positive.
:::
