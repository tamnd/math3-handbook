---
title: The definition
---

In this chapter $U \subset \mathbb{R}^n$ is open, $n \ge 1$, and $V \Subset U$ means that $V$ is open with compact closure in $U$. All sets $E$ are measurable, and we take them up to null sets: $E$ and $E'$ are the same if $|E \Delta E'| = 0$. We say that $E_h \to E$ in $L^1_{\mathrm{loc}}(U)$ if $|(E_h \Delta E) \cap K| \to 0$ for every compact $K \subset U$. This is the convergence of the functions $1_{E_h}$.

## Functions of bounded variation

::: definition def:fper-bv (BV functions on an open set)
Let $u \in L^1_{\mathrm{loc}}(U)$. For an open set $V \subset U$ the *variation* of $u$ in $V$ is
$$ |Du|(V) = \sup \Big\{ \int_V u \operatorname{div} X \, dx : X \in C_c^\infty(V; \mathbb{R}^n), \ |X| \le 1 \Big\} \in [0, \infty] . $$ {#eq:fper-variation}
A **BV function on a domain** $U$ is a $u \in L^1(U)$ with $|Du|(U) < \infty$. The space of these functions is $BV(U)$. We write $u \in BV_{\mathrm{loc}}(U)$ if $|Du|(V) < \infty$ for every $V \Subset U$.
:::

The letters $Du$ stand for a measure, and the next result says which one.

::: proposition prop:fper-derivative (The derivative is a measure)
Let $u \in BV_{\mathrm{loc}}(U)$. There is exactly one vector Radon measure $Du$ on $U$ with
$$ \int_U u \operatorname{div} X \, dx = - \int_U X \cdot dDu \qquad \text{for all } X \in C_c^1(U; \mathbb{R}^n) . $$ {#eq:fper-parts}
Its total variation of each open $V \subset U$ is the number in @eq:fper-variation. Conversely, if @eq:fper-parts holds for a vector Radon measure in place of $Du$ and all $X \in C_c^\infty(U; \mathbb{R}^n)$, then $u \in BV_{\mathrm{loc}}(U)$.
:::

::: proof
For $X \in C_c^\infty(U; \mathbb{R}^n)$ let $L(X) = -\int u \operatorname{div} X$. If the support of $X$ lies in $V \Subset U$, then $|L(X)| \le |Du|(V) \sup |X|$. For $X \in C_c(U; \mathbb{R}^n)$ the mollified fields $X_\varepsilon$ have supports in one such $V$ for small $\varepsilon$, and they converge uniformly. So $L(X_\varepsilon)$ has a limit $L(X)$, with the same bound. By @thm:hcov-vector-riesz there is exactly one vector Radon measure $Du$ with $L(X) = \int X \cdot dDu$. If $X$ is of class $C^1$, then $\operatorname{div} X_\varepsilon \to \operatorname{div} X$ uniformly, so @eq:fper-parts holds for $X$.

By @eq:hcov-variation-sup the total variation of $V$ is the supremum of $L(X)$ over $X \in C_c(V; \mathbb{R}^n)$ with $|X| \le 1$. Mollification keeps $|X| \le 1$, so fields of class $C_c^\infty$ give the same supremum, and we can replace $X$ by $-X$. For the converse let @eq:fper-parts hold with a measure $\mu$. For $|X| \le 1$ with support in $V \Subset U$ both sides are at most $|\mu|(V) < \infty$.
:::

A Lipschitz field with compact support works in @eq:fper-parts too. Its mollified fields converge uniformly, and their divergences are bounded and converge almost everywhere. If $u$ has a weak gradient $\nabla u \in L^1_{\mathrm{loc}}(U; \mathbb{R}^n)$, then @eq:fper-parts holds with the measure $Du = \nabla u \, dx$. So
$$ |Du|(V) = \int_V |\nabla u| \, dx , \qquad W^{1,1}(U) \subset BV(U) . $$ {#eq:fper-gradient}
The next example shows a BV function that has no weak gradient.

::: example ex:fper-cantor (The derivative of Cantor's function)
Let $c$ be the function of Cantor on $U = (0, 1)$ (@prop:bv-cantor-function). It is continuous and increasing. By @prop:omeas-cantor-measure it is the distribution function $c(x) = \mu_c([0, x])$ of a probability measure $\mu_c$ without point masses on the Cantor set. For $X \in C_c^1(0, 1)$ the theorem of Fubini gives
$$ \int_0^1 c X' \, dx = \int \int_y^1 X'(x) \, dx \, d\mu_c(y) = - \int X \, d\mu_c . $$
So $Dc = \mu_c$ and $|Dc|(0, 1) = 1$. The derivative $c'$ is $0$ almost everywhere, and $\int |c'| = 0$. The measure $Dc$ lives on a set of length $0$. So $c$ is in $BV(0, 1)$ but not in $W^{1,1}(0, 1)$.
:::

## Sets of finite perimeter

::: definition def:fper-perimeter (Perimeter)
The *perimeter* of $E$ in the open set $U$ is $P(E; U) = |D1_E|(U)$, and $P(E) = P(E; \mathbb{R}^n)$. We say that $E$ is a **set of finite perimeter** in $U$ if $P(E; U) < \infty$. The set $E$ has *locally finite perimeter* in $U$ if $P(E; V) < \infty$ for all $V \Subset U$. Then we write $P(E; B) = |D1_E|(B)$ for each Borel set $B \subset U$.
:::

If $E$ has locally finite perimeter, then @prop:hcov-polar gives a Borel function $\nu_E \colon U \to \mathbb{R}^n$ with $|\nu_E| = 1$ and $D1_E = -\nu_E |D1_E|$. We choose this sign because the derivative of $1_E$ points into $E$, and we want the *outer normal*. So @eq:fper-parts becomes
$$ \int_E \operatorname{div} X \, dx = \int_U X \cdot \nu_E \, d|D1_E| \qquad \text{for all } X \in C_c^1(U; \mathbb{R}^n) . $$ {#eq:fper-normal}
The definition does not see null sets. An empty set, and a set with $|U \setminus E| = 0$, have the perimeter $0$ in $U$. The complement $U \setminus E$ has the measure $-D1_E$, so it has the same perimeter in $U$ and the opposite normal.

::: proposition prop:fper-lipschitz (Sets with a Lipschitz boundary)
Let $E$ be open. Suppose that each point of $U \cap \partial E$ is the center of a ball $B \subset U$ in which $E \cap B = \{ y \in B : y_n > \psi(y') \}$, after a rotation, with a Lipschitz function $\psi$. For $n = 1$ the reflection $y \mapsto -y$ may take the place of the rotation. Then $E$ has locally finite perimeter in $U$. Moreover $P(E; U) = \mathcal{H}^{n-1}(U \cap \partial E)$, and $\nu_E$ is the outer unit normal of $E$ at $\mathcal{H}^{n-1}$-almost every point of $U \cap \partial E$.
:::

::: proof
Let $\nu = \frac{(\nabla \psi, -1)}{\sqrt{1 + |\nabla \psi|^2}}$, the outer unit normal at almost every point of the graph. Let $X \in C_c^1(U; \mathbb{R}^n)$. The support of $X$ is covered by finitely many balls: balls as in the statement, and balls that do not meet $\partial E$. With a smooth partition of unity $X$ is a sum of fields with support in one ball. For a ball without boundary points $\int_E \operatorname{div} X = 0$, since $E$ contains all or nothing of it. For the other balls @lem:esb-one-chart and @eq:arco-graph give
$$ \int_E \operatorname{div} X \, dx = \int_{\mathbb{R}^{n-1}} X \cdot (\nabla \psi, -1) \, dy' = \int_{\partial E} X \cdot \nu \, d\mathcal{H}^{n-1} . $$
The measure $\mu = \mathcal{H}^{n-1} \llcorner (U \cap \partial E)$ is finite on compact sets. So $D1_E = -\nu \mu$ by @prop:fper-derivative, and its total variation is $\mu$, because $|\nu| = 1$. For $n = 1$ a chart is a half-line, and $\mathcal{H}^0$ counts the end points.
:::

For example, a ball of radius $r$ has the perimeter $n \omega_n r^{n-1}$, and the half-space $\{ x \cdot \nu < 0 \}$ has the perimeter $\omega_{n-1} r^{n-1}$ in the ball $B(0, r)$. A polygon is a Lipschitz set, except when a corner touches another side. The square shows how one field sees the whole length.

::: example ex:fper-square (A field for the square)
Let $Q = (-1, 1)^2$ and $0 < \delta < 1$. By @prop:fper-lipschitz its perimeter is $8$, so no field with $|X| \le 1$ gives more than $8$. At a corner a continuous field cannot be equal to two normals. Let $f$ be the odd function that is $0$ on $[0, 1 - \delta]$, grows linearly to $1$ at $1$, and falls linearly to $0$ at $1 + \delta$, with $f = 0$ after that. Let $g$ be the even function that is $1$ on $[0, 1 - \delta]$, falls linearly to $0$ at $1$, and is $0$ after that. The field
$$ X(x, y) = \big( f(x) g(y), \ f(y) g(x) \big) $$
is Lipschitz with compact support. For $s = |f(x)|$ and $t = |f(y)|$ with $|x|, |y| \le 1$ we have $g(x) = 1 - s$ and $g(y) = 1 - t$. So $|X| \le s(1 - t) + t(1 - s) \le 1$, and outside $Q$ the bound is not harder. On the side $x = 1$ we have $X \cdot \nu = g(y)$, and $\int_{-1}^1 g = 2 - \delta$. Hence
$$ \int_Q \operatorname{div} X \, dx = 4(2 - \delta) = 8 - 4\delta . $$
This tends to $8 = P(Q)$. @fig:fper-field shows the field for $\delta = 0.3$.
:::

::: figure fig:fper-field {fig=n20-fper-field width=0.95}
(a) The field of @ex:fper-square for $\delta = 0.3$. It is nearly the outer normal on the sides and $0$ in the corners. (b) The part $X \cdot \nu$ along the right side.
:::

On the line there are no other sets than the expected ones.

::: proposition prop:fper-line (The case of the line)
Let $I$ be an open interval. A set $E \subset I$ has locally finite perimeter in $I$ if and only if, up to a null set, it is a union of intervals of positive length of the following kind. Each compact subset of $I$ contains only finitely many of their end points. For disjoint intervals that have no common end points, $P(E; I)$ is the number of the end points in $I$.
:::

::: proof
Such a union has the stated perimeter by @prop:fper-lipschitz. Conversely let $E$ have locally finite perimeter and $a \in I$. Let $F(x) = D1_E((a, x])$ for $x \ge a$ and $F(x) = -D1_E((x, a])$ for $x < a$. As in @ex:fper-cantor, $F$ has the derivative $D1_E$. So $1_E - F$ has the weak derivative $0$, and by @prop:esb-constant it is a constant $k$ almost everywhere. The function $F + k$ is continuous from the right, and almost everywhere it is $0$ or $1$. So it has only the values $0$ and $1$. A point where it is not continuous is a point $x$ with $|D1_E(\{x\})| = 1$. In each compact set there are finitely many such points. Between them the function is constant.
:::

## Lower semicontinuity

::: proposition prop:fper-semicontinuous (Lower semicontinuity)
Let $u_h \to u$ in $L^1_{\mathrm{loc}}(U)$. Then for every open $V \subset U$
$$ |Du|(V) \le \liminf_{h \to \infty} |Du_h|(V) . $$ {#eq:fper-lsc}
In particular $P(E; U) \le \liminf_h P(E_h; U)$ if $E_h \to E$ in $L^1_{\mathrm{loc}}(U)$. If also $\sup_h |Du_h|(V) < \infty$ for each $V \Subset U$, then $Du_h \to Du$ weak-star as measures on $U$.
:::

::: proof
Let $X \in C_c^\infty(V; \mathbb{R}^n)$ with $|X| \le 1$. The function $\operatorname{div} X$ is bounded with compact support. So
$$ \int_V u \operatorname{div} X \, dx = \lim_{h \to \infty} \int_V u_h \operatorname{div} X \, dx \le \liminf_{h \to \infty} |Du_h|(V) . $$
Take the supremum over $X$. For the last sentence let $\varphi \in C_c(U; \mathbb{R}^n)$ have its support in $V \Subset U$, and let $X \in C_c^\infty(V; \mathbb{R}^n)$. By the first step $\int X \cdot dDu_h \to \int X \cdot dDu$. The integrals of $\varphi$ and of $X$ for each of these measures differ by at most $\sup |\varphi - X| \cdot \sup_h |Du_h|(V)$, and we can choose $X$ with $\sup |\varphi - X|$ as small as we like.
:::

This is the property that we asked for in @sec:fper-opening. For the pixel sets $P(E_h) \to 8r$ and $P(D) = 2\pi r$. The normals $\nu_{E_h}$ jump between four directions. In the weak-star limit of the measures $D1_{E_h}$ a part of the length cancels.

*Mollification.* We often use the following estimate. Let $u_\varepsilon = u * \rho_\varepsilon$ for a mollifier $\rho_\varepsilon$ with support in $\overline{B}(0, \varepsilon)$ and $\rho_\varepsilon(-z) = \rho_\varepsilon(z)$. Let the $\varepsilon$-neighborhood $V_\varepsilon$ of $V$ lie in $U$. Then
$$ \int_V |\nabla u_\varepsilon| \, dx \le |Du|(V_\varepsilon) . $$ {#eq:fper-mollified}
For $X \in C_c^\infty(V; \mathbb{R}^n)$ with $|X| \le 1$ we have $\int u_\varepsilon \operatorname{div} X = \int u \operatorname{div} (X * \rho_\varepsilon)$. The field $X * \rho_\varepsilon$ has its support in $V_\varepsilon$ and the length at most $1$.

::: check chk:fper-definition
1. What is $D1_E$ for $E = (0, 1) \cup (1, 2)$ in $\mathbb{R}$, and what is $P(E)$?
2. For $u \in C_c^1(U)$, in which direction must $X$ point so that $\int u \operatorname{div} X$ is nearly $\int |\nabla u|$?
3. Find sets $E_h$ with $E_h \to E$ and $P(E_h) \to \infty$, where $P(E) < \infty$.
:::
