---
title: The saddle-node theorem
---

The saddle-node bifurcation of N4 is the typical way for equilibria to appear and disappear: two of them come together, meet and are gone. For maps the same event is a **fold bifurcation**: the graph of $f_\mu$ becomes tangent to the diagonal, touches it, and lifts off it (@fig:bif-fold-map). This section proves the test for maps, computes the multipliers of the two fixed points, and explains how the test applies in higher dimension.

## The test for maps

::: theorem thm:bif-saddle-node (Saddle-node theorem for maps)
Let $f(x, \mu)$ be a $C^2$ family of maps of an interval, with
$$ f(0, 0) = 0 , \qquad f_x(0, 0) = 1 , \qquad f_{xx}(0, 0) \ne 0 , \qquad f_\mu(0, 0) \ne 0 . $$ {#eq:bif-fold-test}
Then there are $\varepsilon, \delta > 0$ and a $C^2$ function $\rho$ on $(-\delta, \delta)$ with
$$ \rho(0) = 0 , \qquad \rho'(0) = 0 , \qquad \rho''(0) = -\frac{f_{xx}(0, 0)}{f_\mu(0, 0)} , $$ {#eq:bif-fold-curve}
such that for $|x| < \delta$ and $|\mu| < \varepsilon$ the point $x$ is a fixed point of $f_\mu$ exactly when $\mu = \rho(x)$. So on one side of $\mu = 0$ the map $f_\mu$ has two fixed points near $0$, and on the other side none. The multiplier of the fixed point $x$ is
$$ f_x(x, \rho(x)) = 1 + f_{xx}(0, 0) \, x + o(x) , $$ {#eq:bif-fold-multipliers}
so for small $x \ne 0$ one of the two fixed points attracts and the other repels.
:::

::: proof
The fixed points of $f_\mu$ are the zeros of $G(x, \mu) = f(x, \mu) - x$. Here $G(0, 0) = 0$, $G_x(0, 0) = 0$, $G_{xx}(0, 0) = f_{xx}(0, 0) \ne 0$ and $G_\mu(0, 0) = f_\mu(0, 0) \ne 0$. These are the conditions of @prop:foe-saddle-node for the equation $y' = f(r, y)$ with $f(r, y) = G(y, r)$, $r = \mu$ and $y = x$. Its proof applies @thm:bder-implicit-function to solve $G = 0$ for $\mu = \rho(x)$, which is $C^2$ since $G$ is, and then differentiates $G(x, \rho(x)) = 0$ twice to get @eq:bif-fold-curve. Since $\rho''(0) \ne 0$, the function $\rho$ has a strict extremum at $0$. If it is a minimum, $\rho(x) = \mu$ has two solutions near $0$ for small $\mu > 0$ and none for $\mu < 0$; a maximum gives the reverse.

For the multipliers, $f_x$ is $C^1$, so $f_x(x, \mu) = 1 + f_{xx}(0, 0)x + f_{x\mu}(0, 0)\mu + o(|x| + |\mu|)$. On the curve $\mu = \rho(x) = O(x^2)$, which gives @eq:bif-fold-multipliers. For small $x \ne 0$ the multiplier lies in $(0, 1)$ on one side of $0$ and exceeds $1$ on the other. By @thm:orb-attracting and @prop:orb-repelling the first fixed point attracts and the second repels.
:::

The flow version is @prop:foe-saddle-node itself, with $f_x(0, 0) = 0$ in place of $f_x(0, 0) = 1$: then $\rho''(0) = -f_{xx}/f_\mu$ again, and the eigenvalues of the two equilibria are $f_{xx}(0, 0) \, x + o(x)$, of opposite signs. In the model $x' = \mu - x^2$ of @fig:bif-opening (a) the curve is $\rho(x) = x^2$ exactly.

::: example ex:bif-exp-fold (A fold of $x \mapsto \mu e^x$)
Let $f(x, \mu) = \mu e^x$ for $\mu > 0$. A fixed point satisfies $\mu e^x = x$, that is $\mu = x e^{-x}$. So the curve of fixed points is the graph of $\rho(x) = x e^{-x}$, over the whole line and not only near the fold. Its derivative $(1 - x)e^{-x}$ vanishes at $x = 1$, where $\mu = 1/e$. At $(1, 1/e)$ we have $f = 1$, $f_x = \mu e^x = 1$, $f_{xx} = 1$ and $f_\mu = e^x = e$. So @eq:bif-fold-test holds, after moving the point to $(1, 1/e)$, and @eq:bif-fold-curve predicts $\rho''(1) = -1/e$. Indeed $\rho''(x) = (x - 2)e^{-x}$ gives $-1/e$ at $x = 1$.

For $0 < \mu < 1/e$ there are two fixed points $x_- < 1 < x_+$, and for $\mu > 1/e$ there are none. At a fixed point the multiplier is $\mu e^x = x$, so here @eq:bif-fold-multipliers is exact: $x_-$ attracts, since $0 < x_- < 1$, and $x_+$ repels. For $\mu = 0.3$ the fixed points are $x_- = 0.4894$ and $x_+ = 1.7813$. For $\mu > 1/e$ the graph lies above the diagonal, and every orbit increases to $\infty$ (@fig:bif-fold-map).
:::

::: figure fig:bif-fold-map {fig=n10-bif-fold-map width=0.62}
The graphs of $x \mapsto \mu e^x$ and the diagonal, for $\mu = 0.3$ (two fixed points, the attracting one solid and the repelling one hollow), $\mu = 1/e$ (tangent at $x = 1$) and $\mu = 0.39$ (no fixed point). The cobweb of the orbit of $0$ for $\mu = 0.39$ passes slowly through the gap near $x = 1$, with $11$ steps in $[0.5, 1.5]$.
:::

For $\mu$ a little past the fold an orbit still passes slowly through the narrow gap between the graph and the diagonal. Near $(1, 1/e)$ put $x = 1 + u$ and $\mu = 1/e + \nu$. Then $f(x) - x = e\nu + \frac12 u^2 + O(|\nu u| + |u|^3)$, so each step moves $u$ by about $e\nu + \frac12 u^2$. The flow $u' = e\nu + \frac12 u^2$ crosses the whole line in the time
$$ \int_{-\infty}^{\infty} \frac{du}{e\nu + \frac12 u^2} = \pi \sqrt{\frac{2}{e\nu}} , $$
which grows like $\nu^{-1/2}$ as $\nu \to 0$. For $\mu = 0.39$ the orbit of $0$ spends $11$ steps in $[0.5, 1.5]$, and the flow needs the time $11.1$ to cross $[-\frac12, \frac12]$. The same square root returns in the period of @prop:bif-snic-period.

## Higher dimension

Let $f(x, \mu)$ be a family of maps of $\mathbb{R}^n$ with a fixed point $0$ of $f_0$, at which $D_x f_0(0)$ has a simple eigenvalue $1$ and no other eigenvalue on the unit circle. Then the fold happens in the direction of the eigenvector, and the other directions only attract or repel. To make this precise, add the parameter as a variable. The map $F(x, \mu) = (f(x, \mu), \mu)$ of $\mathbb{R}^{n + 1}$ has the fixed point $(0, 0)$, and its derivative there has the eigenvalue $1$ twice, once along the eigenvector and once in the direction of $\mu$. By the centre manifold theorem (@thm:stm-center-manifold, with the remark after it that it holds for maps) there is a locally invariant surface of dimension $2$ through $(0, 0)$, tangent to these directions. On it $\mu$ is constant along orbits, so it is a family of curves, one for each $\mu$, and $F$ restricts to a one-dimensional family $x_c \mapsto g(x_c, \mu)$ on them. All fixed points near $0$ lie on the centre manifold, since every bounded orbit near $0$ does [@kuznetsov2004, Section 5.1]. So @thm:bif-saddle-node applied to $g$ describes all the fixed points of $f_\mu$ near $0$. The derivatives of $g$ come from those of $f$ by the power series method of @eq:stm-center-equation, applied to the invariance equation of the map.

::: example ex:bif-henon-fold (The fold of the Hénon map)
For the Hénon map $(x, y) \mapsto (1 - ax^2 + y, \, bx)$ with $0 < b < 1$, a fixed point has $y = bx$ and $ax^2 + (1 - b)x - 1 = 0$. For $a \ne 0$ the roots are real when $(1 - b)^2 + 4a \ge 0$, so there are two fixed points for $a > a_0 = -(1 - b)^2/4$ with $a \ne 0$ and none for $a < a_0$. At $a = a_0$ the double root is $x_0 = 2/(1 - b)$, and the Jacobian matrix
$$ \begin{pmatrix} -2ax & 1 \\ b & 0 \end{pmatrix} $$
has the characteristic polynomial $\lambda^2 + 2ax\lambda - b$. At $(x_0, a_0)$ it is $\lambda^2 - (1 - b)\lambda - b = (\lambda - 1)(\lambda + b)$. So the multipliers are $1$ and $-b$, and the fold takes place along the eigenvector of $1$ while the direction of $-b$ contracts. For $b = 0.3$ the fold is at $a_0 = -0.1225$.
:::

::: check chk:bif-saddle-node
1. Show that $x \mapsto x + \mu - x^2$ satisfies @eq:bif-fold-test at $(0, 0)$, and find $\rho$ exactly.
2. For $x \mapsto \mu e^x$ with $\mu = 0.2$, which fixed point attracts, and what is its multiplier?
3. Why does @thm:bif-saddle-node fail for $x \mapsto \mu x(1 - x)$ at $(0, 1)$?
:::
