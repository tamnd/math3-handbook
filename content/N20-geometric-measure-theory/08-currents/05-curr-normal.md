---
title: Normal currents
---

A current of finite mass can be as rough as one vector at one point. If the boundary has finite mass as well, much of this roughness is excluded.

::: definition def:curr-normal (Normal current)
A current $T \in \mathcal{D}_m(U)$ is a **normal current** if $\mathbf{M}(T) + \mathbf{M}(\partial T) < \infty$. It is *locally normal* if $\mathbf{M}_V(T) + \mathbf{M}_V(\partial T) < \infty$ for each open $V$ with compact closure in $U$.
:::

Some books ask for compact support too. A compact oriented surface with boundary gives a normal current. So does a mass that is spread out.

::: example ex:curr-spread (A flow through a square)
For $\omega = \omega_1 \, dx + \omega_2 \, dy$ on $\mathbb{R}^2$ let $T(\omega) = \int_{[0, 1]^2} \omega_1 \, dx \, dy$. Then $\vec{T} = e_1$, the measure $\lVert T \rVert$ is Lebesgue measure on the square, and $\mathbf{M}(T) = 1$. The boundary is
$$ \partial T(f) = \int_{[0, 1]^2} \frac{\partial f}{\partial x} \, dx \, dy = \int_0^1 f(1, y) \, dy - \int_0^1 f(0, y) \, dy , $$
so $\mathbf{M}(\partial T) = 2$. The current is the average of the horizontal segments $[\![(0, y), (1, y)]\!]$. No curve carries it.
:::

## Top dimension

::: theorem thm:curr-top-dimension (Normal currents of top dimension) {lean="none: Mathlib has no currents and no functions of bounded variation of several variables"}
Let $T \in \mathcal{D}_n(U)$ be locally normal. Then there is exactly one $u \in L^1_{\mathrm{loc}}(U)$ with $T = [\![U]\!] \llcorner u$. It has locally bounded variation, $\lVert T \rVert$ is $|u|$ times Lebesgue measure, and $\lVert \partial T \rVert = |Du|$. The current is normal if and only if $u \in BV(U)$.
:::

::: proof
*A measure.* The space $\Lambda_n \mathbb{R}^n$ is a line. By @prop:curr-finite-mass there is a signed Radon measure $\mu$ with $T(\varphi \, dx^1 \wedge \dots \wedge dx^n) = \int \varphi \, d\mu$, and $|\mu| = \lVert T \rVert$. By @eq:curr-field-form, $\partial T(\omega_X) = \int \operatorname{div} X \, d\mu$ and $\sup \lVert \omega_X \rVert = \sup |X|$. Every $(n-1)$-form is an $\omega_X$, so for open $V$
$$ \mathbf{M}_V(\partial T) = \sup \Big\{ \int \operatorname{div} X \, d\mu : X \in C_c^\infty(V; \mathbb{R}^n), \ |X| \le 1 \Big\} . $$ {#eq:curr-boundary-variation}

*The measure is a function.* Let $W$ be open with compact closure in $V$, and let $V$ have compact closure in $U$. For small $\varepsilon$ let $u_\varepsilon(x) = \int \rho_\varepsilon(x - y) \, d\mu(y)$ on $W$, with an even mollifier $\rho_\varepsilon$. This function is smooth, and $\int_W |u_\varepsilon| \, dx \le |\mu|(V)$. For $X \in C_c^\infty(W; \mathbb{R}^n)$ with $|X| \le 1$ the field $X * \rho_\varepsilon$ has support in $V$ and length at most $1$, so
$$ \int_W u_\varepsilon \operatorname{div} X \, dx = \int \operatorname{div} (X * \rho_\varepsilon) \, d\mu \le \mathbf{M}_V(\partial T) . $$
So the $u_\varepsilon$ are bounded in $L^1(W)$, with bounded variation $|Du_\varepsilon|(W)$. By @thm:fper-compactness a sequence $\varepsilon_j \to 0$ has $u_{\varepsilon_j} \to u$ in $L^1_{\mathrm{loc}}(W)$. For $\varphi \in C_c^\infty(W)$ we have $\int u_\varepsilon \varphi \, dx = \int \varphi * \rho_\varepsilon \, d\mu \to \int \varphi \, d\mu$. So $\mu$ has the density $u$ on $W$. The densities on two sets $W$ agree almost everywhere on the common part, so we get one function $u \in L^1_{\mathrm{loc}}(U)$.

*The boundary.* Now @eq:curr-boundary-variation has $\int_V u \operatorname{div} X \, dx$ in the supremum. This is the definition of $|Du|(V)$. The two Radon measures $\lVert \partial T \rVert$ and $|Du|$ agree on open sets, so they are equal. The last claim is $\mathbf{M}(T) = \int_U |u| \, dx$ and $\mathbf{M}(\partial T) = |Du|(U)$.
:::

So $\partial([\![U]\!] \llcorner u)$ is the derivative of $u$ in the language of forms. For $u = \mathbf{1}_E$ its mass in $V$ is the perimeter of $E$ in $V$. If the boundary is $0$, then the derivative of the function is $0$.

::: corollary cor:curr-constancy (Constancy theorem) {lean="none: Mathlib has no currents"}
Let $U$ be connected and let $T \in \mathcal{D}_n(U)$ have $\partial T = 0$. Then $T = c \, [\![U]\!]$ for a real number $c$. No finite mass is assumed.
:::

This is the **constancy theorem**.

::: proof
Let $\Phi(\varphi) = T(\varphi \, dx^1 \wedge \dots \wedge dx^n)$ for $\varphi \in C_c^\infty(U)$. For $X = \varphi e_i$, @eq:curr-field-form gives $\Phi(\partial_i \varphi) = \partial T(\omega_X) = 0$. We show first that $\Phi$ is constant on an open cube $Q \subset U$ with sides parallel to the axes.

Let $\varphi \in C_c^\infty(Q)$ have the integral $0$. We claim $\varphi = \sum_i \partial_i X_i$ with $X_i \in C_c^\infty(Q)$, so that $\Phi(\varphi) = 0$. For $n = 1$ take $X_1(x) = \int_{-\infty}^x \varphi$. For $n > 1$ let $\varphi_1(x_2, \dots, x_n) = \int \varphi \, dx_1$, and let $\eta$ be a smooth function of $x_1$ with integral $1$ and support in the side of $Q$. For fixed $x_2, \dots, x_n$ the function $\varphi - \eta \varphi_1$ has the integral $0$ in $x_1$, so it is $\partial_1 X_1$ as before. The function $\varphi_1$ has the integral $0$ in $n - 1$ variables, and we use induction for it and multiply by $\eta$.

Fix $\psi \in C_c^\infty(Q)$ with integral $1$. For each $\varphi \in C_c^\infty(Q)$ the function $\varphi - (\int \varphi) \psi$ has the integral $0$, so $\Phi(\varphi) = \Phi(\psi) \int \varphi \, dx$. So $T = c_Q [\![Q]\!]$ on forms with support in $Q$. For two cubes that meet, the constants are equal. For each number $c$ the union of the cubes with $c_Q = c$ is open, and $U$ is the disjoint union of these sets. Since $U$ is connected, there is only one $c$. A partition of unity gives $T = c [\![U]\!]$ on all forms.
:::

The theorem says that a sheet without boundary cannot have a hole or change its density. If $U$ is not connected, each component has its own constant. For the circle see @exr:curr-circle-constancy.

## Small sets

::: theorem thm:curr-absolute (Normal currents do not see small sets) {lean="none: Mathlib has no currents"}
Let $T \in \mathcal{D}_m(U)$ be locally normal with $m \ge 1$, and let $A \subset U$ with $\mathcal{H}^m(A) = 0$. Then $\lVert T \rVert(A) = 0$. For a Borel set $A$ it is enough that $p_I(A)$ is a null set in $\mathbb{R}^m$ for each of the coordinate projections $p_I(x) = (x_{i_1}, \dots, x_{i_m})$.
:::

::: proof
*Borel sets.* Let $T_I = \langle dx^I, \vec{T} \rangle \, \lVert T \rVert$, a signed Radon measure for each $I$. Fix $I$ and $\varphi \in C_c^\infty(U)$. By @eq:curr-product-rule the current $T \llcorner \varphi$ is normal, and it has compact support. So $S = p_{I\#}(T \llcorner \varphi)$ is a normal current of dimension $m$ on $\mathbb{R}^m$. By @thm:curr-top-dimension there is a $u \in L^1(\mathbb{R}^m)$ with
$$ \int_{\mathbb{R}^m} \psi u \, dy = S(\psi \, dy^1 \wedge \dots \wedge dy^m) = T(\varphi \cdot (\psi \circ p_I) \, dx^I) = \int_U (\psi \circ p_I) \, \varphi \, dT_I $$
for $\psi \in C_c^\infty(\mathbb{R}^m)$. So the image under $p_I$ of the measure $\varphi \, T_I$ has a density. Let $N \supset p_I(A)$ be a Borel null set. Then $\int_{p_I^{-1}(N)} \varphi \, dT_I = 0$. This holds for every $\varphi$, so the measure $T_I$ is $0$ on all Borel subsets of $p_I^{-1}(N)$, and $T_I(A') = 0$ for each Borel set $A' \subset A$. This is true for each $I$. So the vector measure $\vec{T} \, \lVert T \rVert$ is $0$ on $A$, and $\lVert T \rVert(A) = 0$ because $\vec{T} \ne 0$ almost everywhere.

*All sets with $\mathcal{H}^m(A) = 0$.* The measure $\mathcal{H}^m$ is Borel regular, so $A$ lies in a Borel set $A' \subset U$ with $\mathcal{H}^m(A') = 0$. The projections $p_I$ have the Lipschitz constant $1$, so $p_I(A')$ is a null set.
:::

So $T(\omega) = \omega_1(0)$ in the plane is not normal.

::: check chk:curr-normal
1. Let $u = \mathbf{1}_{(0, 1)} + 2 \cdot \mathbf{1}_{(1, 3)}$ on $\mathbb{R}$. Compute $\partial([\![\mathbb{R}]\!] \llcorner u)$ and its mass.
2. A current $T \in \mathcal{D}_2(\mathbb{R}^2)$ has $\partial T = 0$ and compact support. What is $T$?
3. Is the bound $\mathcal{H}^m(A) = 0$ in @thm:curr-absolute sharp? Compare $[\![S]\!]$ and $A = S$ for a circle.
:::
