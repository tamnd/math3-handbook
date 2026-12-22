---
title: Exercises
---

$U$ is a bounded open set, $Q$ is an operator as in @def:eql-quasilinear, and "film" means a solution of the minimal surface equation.

::: exercise exr:eql-constants {level=1}
Let $|\nabla u| \le M$. Find the best constants $a_0$ and $a_1$ for the matrix $D^2 G(\nabla u)$ of the area density and for the matrix in @eq:eql-minimal-surface-open. Compute the ratio $\frac{a_1}{a_0}$ of both for $M = 1$ and $M = 3$. Why do two forms of one equation have different ratios?
:::

::: exercise exr:eql-linear {level=1}
1. Show that each affine function solves $Qu = 0$ for every $Q$.
2. Let $u \in C^2(U)$ solve $Qu = 0$ for every $Q$ with constant coefficients. Show that $u$ is affine, if $U$ is connected.
3. Find all solutions of $Qu = 0$ for $n = 1$.
:::

::: exercise exr:eql-height {level=1}
1. Two rings have the radii $10$ cm and $15$ cm. What is the largest height of a film between them that is a graph?
2. The small ring has the radius $10$ cm. How large must the other ring be for a height of $20$ cm?
3. Find the height of the film with $c = \frac12$ between rings with the radii $1$ and $2$.
:::

::: exercise exr:eql-shift {level=1}
For which of these maps $T \colon \mathbb{R} \to \mathbb{R}$ is there a bound @eq:eql-a-priori? Which ones have a fixed point?

1. $T(x) = x + 1$.
2. $T(x) = 1 - x^3$.
3. $T(x) = x^2 + 1$.
4. $T(x) = 2x$.
:::

::: exercise exr:eql-annulus {level=2}
Let $U = \{ x \in \mathbb{R}^2 : 1 < |x| < R \}$ and $h \in \mathbb{R}$. Show that there is a film $u \in C^2(U) \cap C(\bar U)$ with $u = 0$ for $|x| = R$ and $u = h$ for $|x| = 1$ if and only if $|h| \le \operatorname{arcosh} R$. Is it radial? What changes if the inner wire has the height $0$ and the outer one the height $h$?
:::

::: exercise exr:eql-no-comparison {level=2}
Consider $-\Delta u = u + |\nabla u|^2$ in the ball $|x| < \sqrt{2n}$ with $u = 0$ on the boundary.

1. Show that $u = \frac n2 - \frac{|x|^2}{4}$ is a solution. Find another one.
2. Where does the proof of @thm:eql-comparison fail?
3. Show that there is comparison for $-\Delta u = -u + |\nabla u|^2$.
:::

::: exercise exr:eql-slope-circle {level=2}
Let $g$ satisfy the bounded slope condition with the constant $K$ on $\partial U$.

1. Show that $|g(x) - g(y)| \le K |x - y|$ on $\partial U$.
2. Show that $g = |x_1|$ on the unit circle is Lipschitz, but does not satisfy the condition with any $K$.
3. Let $\partial U$ contain a line segment. Show that $g$ is affine on the segment. What does this say about smooth data over a square?
:::

::: exercise exr:eql-scherk {level=2}
Find all solutions of @eq:eql-lagrange of the form $u(x, y) = f(x) + g(y)$. On which squares do they exist? For each disc and each $s > 0$ find a solution of this form over the disc whose largest slope is $s$.
:::

::: exercise exr:eql-first-variation {level=2}
Let $u \in C^1(\bar U)$ and $\varphi \in C_c^\infty(U)$, and let $a(s) = \mathcal{A}(u + s\varphi)$.

1. Compute $a'(0)$ and derive @eq:eql-minimal-surface for $u \in C^2(U)$.
2. Compute $a''(s)$ and show $a''(s) \ge \int_U \frac{|\nabla \varphi|^2}{W^3} \, dx$ with $W = \sqrt{1 + |\nabla (u + s\varphi)|^2}$.
3. Let $u$ be a film with $|\nabla u| \le M$ and let $|\nabla \varphi| \le 1$. Show $\mathcal{A}(u + \varphi) - \mathcal{A}(u) \ge \frac12 (1 + (M + 1)^2)^{-3/2} \int_U |\nabla \varphi|^2 \, dx$.
:::

::: exercise exr:eql-bounded-right {level=3}
Let $U$ be smooth. Consider
$$ -\Delta u = f(\nabla u) \ \text{ in } U , \qquad u = 0 \ \text{ on } \partial U , $$
with $f \in C^\infty(\mathbb{R}^n)$.

1. Let $f(p) = \frac{1}{1 + |p|^2}$. Show with @thm:eql-leray-schauder and @thm:ecz-solvability that there is a solution $u \in C^{2,\gamma}(\bar U)$.
2. Show that it is the only one.
3. Let $|f(p)| \le C_0 (1 + |p|)^\beta$ with $\beta < 1$. Show that there is a solution.
:::

::: exercise exr:eql-one-plus {level=3}
Let $U$ be smooth and connected, and let $\lambda_1$ be the principal eigenvalue of $-\Delta$ in $U$ with boundary value $0$. Consider $-\Delta u = 1 + |\nabla u|^2$ in $U$ with $u = 0$ on $\partial U$.

1. Which linear problem does $w = e^u$ solve?
2. Show that there is a solution $u \in C^2(\bar U)$ if and only if $\lambda_1 > 1$.
3. Let $U$ be a ball with the radius $R$ in $\mathbb{R}^3$. For which $R$ is there a solution? Write it down.
4. What are the critical sizes for a disc and for an interval? Compare with @ex:eql-one-dimension.
:::

::: exercise exr:eql-curvature {level=3}
Let $U \subset \mathbb{R}^2$ be bounded with a smooth boundary curve whose curvature is at least $\frac1R > 0$ at each point. The boundary then has a parametrization $x(\theta)$ by the angle $\theta$ of the outer normal vector $e(\theta) = (\cos \theta, \sin \theta)$, and $x'(\theta) = \varrho(\theta) \, (-\sin \theta, \cos \theta)$, where $\varrho \le R$ is the radius of curvature.

1. Compute $(x(\theta) - x(0)) \cdot e(\theta)$ as an integral of $\varrho$.
2. Show that $U$ is uniformly convex with the radius $R$.
3. Write the constant @eq:eql-slope-constant with the smallest curvature of $\partial U$.
4. Find the smallest $R$ for the ellipse with the half-axes $a > b$. Compare the bound $K$ for $a = 2$, $b = 1$ and $g = x_1^2$ with the bound for the unit disc.
:::

::: exercise exr:eql-interior-bound {level=3}
Let $u > 0$ be a film of class $C^3$ in $B_R \subset \mathbb{R}^n$. Let $a_{ij}$ be the matrix of @eq:eql-minimal-surface-open, $W = \sqrt{1 + |\nabla u|^2}$ and $u_0 = u(0)$.

1. Take the derivative of the equation and show $\sum a_{ij} \, \partial_{ij} W \ge \frac2W \sum a_{ij} \, \partial_i W \, \partial_j W$.
2. Let $\varphi = \big( 1 - \frac{|x|^2}{R^2} - \frac{u}{2u_0} \big)_+$ and $\eta = e^{\kappa \varphi} - 1$ with $\kappa > 0$. Show that $\sum a_{ij} \, \partial_{ij} \eta \le 0$ at a point where $\eta W$ has a positive maximum.
3. Let $W^* = \max \big( \sqrt2, \frac{32 u_0}{R} \big)$ and $\kappa = \frac{32 n u_0^2}{R^2} + 1$. Show that $W \le W^*$ at such a point.
4. Conclude $W(0) \le (e^{\kappa / 2} + 1) \, W^*$, and derive @eq:eql-interior-bound.
:::

::: exercise exr:eql-far-change {level=3}
This is a second proof of existence, without a fixed point and for domains that need not be smooth. Let $G$ be as in @eq:eql-divergence. Let $g$ be Lipschitz on $\bar U$ and let it satisfy the bounded slope condition with the constant $K$ on $\partial U$.

1. Find a function $\tilde G \in C^\infty(\mathbb{R}^n)$ with $\tilde G = G$ for $|p| \le K$ that satisfies @eq:edg-convex.
2. Show that $\int_U \tilde G(\nabla v) \, dx$ has a minimum $u$ among the $v \in H^1(U)$ with $v - g \in H_0^1(U)$.
3. Show $|u(x) - g(x_0)| \le K |x - x_0|$ for $x \in U$ and $x_0 \in \partial U$.
4. Show that $u$ is Lipschitz with the constant $K$ and solves $\operatorname{div} \nabla G(\nabla u) = 0$ in $U$.
:::

::: exercise exr:eql-leray-schauder {level=4 source=lerayschauder1934}
Leray and Schauder proved more than a fixed point for $t = 1$. Let $X$ and $T$ be as in @thm:eql-leray-schauder, and let $\Sigma$ be the set of all $(t, x) \in [0, 1] \times X$ with $x = tT(x)$.

1. Show that $\Sigma$ is compact.
2. Suppose that no connected component of $\Sigma$ meets both $t = 0$ and $t = 1$. Then $\Sigma = \Sigma_0 \cup \Sigma_1$ with disjoint compact sets such that $(0, 0) \in \Sigma_0$ and all points of $\Sigma$ with $t = 1$ are in $\Sigma_1$. Why?
3. Let $\chi$ be a continuous function with $\chi = 1$ on $\Sigma_0$, $\chi = 0$ on $\Sigma_1$ and $0 \le \chi \le 1$. Find a contradiction with a fixed point of $(t, x) \mapsto \big( \chi(t, x), \, \rho(tT(x)) \big)$, where $\rho$ is the map in the proof of @thm:eql-leray-schauder.
4. State the result, and check it on @fig:eql-homotopy (a).
:::

::: exercise exr:eql-serrin {level=4 source=serrin1969}
Let $U$ be smooth, let the mean curvature of $\partial U$ be nowhere negative, and let $g \in C^\infty(\bar U)$. Let $d(x)$ be the distance to $\partial U$. You may use that $d$ is smooth on $\{ x \in \bar U : d(x) \le \delta_0 \}$ for some $\delta_0 > 0$, and that there $\Delta d = - \sum_i \frac{\kappa_i}{1 - \kappa_i d}$, with the principal curvatures $\kappa_i$ of $\partial U$ at the nearest point.

1. Show $\Delta d \le 0$ for $d \le \delta_0$.
2. For $v = g + \psi(d)$ with $\psi' \ge 1$ and $\psi'' \le 0$ show
$$ (1 + |\nabla v|^2) \, \Delta v - \sum_{i,j} \partial_i v \, \partial_j v \, \partial_{ij} v \le \psi'' + C_1 \, (\psi')^2 , $$
where $C_1$ depends only on $U$ and $\lVert g \rVert_{C^2(\bar U)}$.
3. Find $\psi$ with $\psi(0) = 0$, $\psi' \ge 1$ and $\psi'' + C_1 (\psi')^2 \le 0$ on $[0, \delta]$ and $\psi(\delta) \ge 2 \max |g|$, for some $\delta \le \delta_0$.
4. Conclude that the Dirichlet problem for the minimal surface equation has a smooth solution.
:::

::: exercise exr:eql-critical {level=2 compute=true}
The outer ring has the radius $3$ and the height $0$. Use @alg:eql-newton on meshes with $16$, $32$ and $64$ steps along the radius.

1. Take a level inner ring with the radius $1$ and the height $h$. Find the critical height from the slopes in the innermost triangles, and compare with $\operatorname{arcosh} 3$.
2. Tilt the inner ring, so that its height at the angle $\theta$ is $h \, (1 + \frac12 \cos \theta)$. For which $h$ does @prop:eql-annulus exclude a film? What do the slopes at the highest point say?
:::

::: exercise exr:eql-lean-catenary {level=2 lean=true}
Let $c > 0$. Prove in Lean that the catenary $r(s) = c \cosh \frac sc$ satisfies $\frac{r}{\sqrt{1 + (r')^2}} = c$. This is the first integral @eq:eql-first-integral, with the height $s$ as the variable.
:::

## Talk about it

1. Step 2 of the plan uses planes, and planes solve every equation $Qu = 0$. What does this method give for free, and what can it not see?
2. A program computes a film over a ring, and the picture looks good. Which numbers would you ask for before you believe it?
3. The theorem of Leray and Schauder gives a solution but no way to compute it, and the frozen iteration computes one. When would you prefer the first?

Project: let the program of @sec:eql-computing refine the mesh near the inner ring. Find the critical height for an inner ring that is an ellipse, and draw it against the ratio of the half-axes.
