---
title: When there is no solution
---

## A circle that is curved the wrong way

For the rings we found no *radial* film above the height $\operatorname{arcosh} R$. Perhaps there is another film? And if the inner boundary values vary, can there be a film that is high on one side only? The next proposition gives a bound for all solutions at once. It uses the values on the outer circle and nothing else.

::: proposition prop:eql-annulus (A bound that does not see the inner ring)
Let $U = \{ x \in \mathbb{R}^2 : 1 < |x| < R \}$. Let $u \in C^2(U)$ solve the minimal surface equation, let $u$ be continuous on $\{ 1 < |x| \le R \}$, and let $u \le 0$ for $|x| = R$. Then
$$ u(x) \le \operatorname{arcosh} R - \operatorname{arcosh} |x| \qquad \text{for } 1 < |x| \le R . $$ {#eq:eql-annulus}
:::

::: proof
Let $1 < \varrho < R$. The film @eq:eql-catenoid with $c = \varrho$ is
$$ v_\varrho(x) = \varrho \, \Big( \operatorname{arcosh} \frac R\varrho - \operatorname{arcosh} \frac{|x|}\varrho \Big) , \qquad \varrho \le |x| \le R . $$
It is $0$ for $|x| = R$, and its slope at $|x| = \varrho$ is $-\infty$. Let $m$ be the maximum of $u - v_\varrho$ on the boundary of the ring $\varrho < |x| < R$. By @thm:eql-comparison $u \le v_\varrho + m$ in this ring. Suppose that $m > 0$. Since $u - v_\varrho \le 0$ for $|x| = R$, there is a point $x_1$ with $|x_1| = \varrho$ and $u(x_1) = v_\varrho(x_1) + m$. For $s > 0$ and $e = \frac{x_1}{\varrho}$ we get
$$ \frac{u(x_1 + se) - u(x_1)}{s} \le \frac{v_\varrho(x_1 + se) - v_\varrho(x_1)}{s} . $$
As $s \to 0$, the right side tends to $-\infty$. The left side tends to $\nabla u(x_1) \cdot e$, which is a finite number, because $x_1$ is a point of $U$. This is a contradiction. So $m \le 0$ and $u \le v_\varrho$ for $\varrho \le |x| \le R$. We let $\varrho \to 1$.
:::

Let $u$ be a solution that is continuous on $\bar U$. Then $u \le \operatorname{arcosh} R$ on the inner circle. So the Dirichlet problem has no solution if the wire over the outer circle is flat and the wire over the inner circle is higher than $\operatorname{arcosh} R$ at a single point.

The vertical slope is what makes the proof work. A comparison function with a vertical slope can never be touched there by a solution. In a harmonic problem there is no such function.

::: corollary cor:eql-puncture (A point cannot hold a film)
Let $u \in C^2$ solve the minimal surface equation for $0 < |x| < R$ in the plane, let $u$ be continuous for $0 < |x| \le R$, and let $u \le 0$ for $|x| = R$. Then $u \le 0$.
:::

::: proof
Let $0 < \varepsilon < R$. The function $\frac1\varepsilon u(\varepsilon x)$ solves the equation for $1 < |x| < \frac R\varepsilon$. By @prop:eql-annulus $u(x) \le \varepsilon \operatorname{arcosh} \frac R\varepsilon - \varepsilon \operatorname{arcosh} \frac{|x|}\varepsilon$ for $|x| > \varepsilon$. Both terms tend to $0$ with $\varepsilon$, because $\operatorname{arcosh} s \le \log 2s$.
:::

Nothing was assumed about $u$ near $0$. The harmonic function $\log \frac{R}{|x|}$ shows that $\Delta u = 0$ allows a singular point. A soap film slides off the tip of a needle.

::: remark rem:eql-jenkins-serrin (Which domains are good)
Let $U \subset \mathbb{R}^n$ be bounded with a boundary of class $C^2$. The *mean curvature* of $\partial U$ is the mean of its principal curvatures, positive for a ball. Jenkins and Serrin found the exact condition in 1968 [@jenkinsserrin1968]. The Dirichlet problem for the minimal surface equation has a solution for all boundary values of class $C^2$ if and only if the mean curvature of $\partial U$ is nowhere negative. In the plane this means that $U$ is convex, if $U$ is connected. In space it is weaker. Take a solid ring whose center line is a circle of radius $\varrho_1$ and whose cross section is a disc of radius $\varrho_2$. It is not convex, but the mean curvature of its surface is nowhere negative if $\varrho_1 \ge 2 \varrho_2$. @exr:eql-serrin leads through the existence part. There curved barriers take the place of the planes of @sec:eql-boundary-gradient.
:::

## A right side that is too strong

The domain is not the only possible obstacle. In dimension $1$ every domain is an interval, so it is convex, and still the following problem can fail.

::: example ex:eql-one-dimension (A bridge that breaks)
Consider $-u'' = 1 + (u')^2$ on $(0, \ell)$ with $u(0) = u(\ell) = 0$. The function $\theta = \arctan u'$ has the derivative $\frac{u''}{1 + (u')^2} = -1$. So $\theta(x) = a - x$ and $u(x) = \log \cos(x - a) + b$. The two boundary values are equal only for $a = \frac \ell2$. The angle $\theta$ must stay between $- \frac\pi2$ and $\frac\pi2$ in $(0, \ell)$, so we need $\ell \le \pi$. For $\ell < \pi$ the solution is
$$ u(x) = \log \frac{\cos(x - \ell/2)}{\cos(\ell/2)} , \qquad \max u = - \log \cos \frac \ell2 . $$ {#eq:eql-one-dimension}
For $\ell = \pi$ the function $\log \cos (x - a)$ is not bounded, and there is no solution. As $\ell \to \pi$, the maximum of $u$ tends to infinity. For $\ell = 3$ it is $2.65$, and for $\ell = 3.1$ it is $3.87$.
:::

Here step 1 of the plan fails first: there is no bound for $|u|$. Let $Tv$ be the solution of $-u'' = 1 + (v')^2$ with the value $0$ at both ends. Then $u = tTu$ means $-u'' = t \, (1 + (u')^2)$, and as above this has a solution exactly for $t\ell < \pi$. As $t \to \frac\pi\ell$, the solutions run off to infinity, as in @fig:eql-homotopy (b). In a ball in $\mathbb{R}^n$ the equation $-\Delta u = 1 + |\nabla u|^2$ behaves in the same way, and the critical size is given by an eigenvalue (@exr:eql-one-plus). If the right side is bounded, then no such thing can happen (@exr:eql-bounded-right).

| Problem | What is bounded | What is lost |
|:--|:--|:--|
| film over a uniformly convex domain | $\lvert u\rvert$, $\lvert\nabla u\rvert$, $[\nabla u]_\gamma$ | nothing |
| film over a ring | $\lvert u\rvert$ | $\lvert\nabla u\rvert$ at the inner circle |
| $-u'' = 1 + (u')^2$, $\ell \ge \pi$ | nothing | $\lvert u\rvert$ |

::: check chk:eql-nonconvex
1. The rings have the radii $1$ and $3$, and the outer wire has the height $0$. The inner wire has heights between $1.5$ and $1.8$. Is there a film that is a graph?
2. In the proof of @prop:eql-annulus, why is $\varrho > 1$ needed?
3. Give a function that shows that @cor:eql-puncture is false for $\Delta u = 0$ and $n = 3$.
4. Check the condition $\varrho_1 \ge 2 \varrho_2$ of @rem:eql-jenkins-serrin at the points of the solid ring that are nearest to its axis.
:::
