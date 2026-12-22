---
title: Films over convex domains
---

## The theorem

Now we collect the four steps.

::: theorem thm:eql-minimal-surface (The Dirichlet problem for soap films)
Let $U$ be smooth and uniformly convex with the radius $R$, and let $g \in C^\infty(\bar U)$. Then there is exactly one $u \in C^2(U) \cap C(\bar U)$ with
$$ \operatorname{div} \frac{\nabla u}{\sqrt{1 + |\nabla u|^2}} = 0 \ \text{ in } U , \qquad u = g \ \text{ on } \partial U . $$
It is smooth on $\bar U$, and $|\nabla u| \le K = \sup_U |\nabla g| + R \sup_U |D^2 g|$. Its graph has a smaller area than the graph of any other $v \in C^1(\bar U)$ with $v = g$ on $\partial U$.
:::

::: proof
*Existence.* Let $G(p) = \sqrt{1 + |p|^2}$. The equation has the form @eq:eql-divergence, and $a_{ij} = \partial_{ij} G$ satisfies @def:eql-quasilinear. Let $t \in [0, 1]$ and let $u \in C^2(\bar U)$ solve it with $u = tg$ on $\partial U$. @cor:eql-gradient-bound for the function $tg$ gives $|\nabla u| \le tK \le K$. By @thm:eql-gradient-holder $\lVert u \rVert_{C^{1,\gamma}(\bar U)} \le C$ with $\gamma$ and $C$ that do not depend on $t$. This is the assumption @eq:eql-gradient-bound of @thm:eql-reduction. So there is exactly one solution for $t = 1$, and it is smooth on $\bar U$.

*Least area.* The function $G$ is strictly convex, so
$$ G(\nabla v) \ge G(\nabla u) + \nabla G(\nabla u) \cdot \nabla (v - u) , $$
with equality only where $\nabla v = \nabla u$. The function $v - u$ is in $C^1(\bar U)$ and is $0$ on $\partial U$. By the divergence theorem $\int_U \nabla G(\nabla u) \cdot \nabla (v - u) \, dx = - \int_U (v - u) \operatorname{div} \nabla G(\nabla u) \, dx = 0$. So $\mathcal{A}(v) \ge \mathcal{A}(u)$. If the areas are equal, then $\nabla v = \nabla u$ in $U$. The function $v - u$ is then constant on each component of $U$, and it is $0$ on $\partial U$. So $v = u$.
:::

We found the minimum without a minimizing sequence. The direct method of Chapter 3 has a difficulty here: the area controls only $\int |\nabla u| \, dx$, and $W^{1,1}(U)$ is not reflexive. A minimizing sequence can tend to a function with jumps. The a priori estimate replaces the missing compactness.

The special form of $G$ was used nowhere in the first part.

::: corollary cor:eql-divergence-type (Other densities)
Let $U$ be smooth and uniformly convex, let $G$ be as in @eq:eql-divergence, and let $g \in C^\infty(\bar U)$. Then $\operatorname{div} \nabla G(\nabla u) = 0$ in $U$, $u = g$ on $\partial U$ has exactly one solution $u \in C^2(U) \cap C(\bar U)$. It is smooth on $\bar U$ with $|\nabla u| \le K$, and it minimizes $\int_U G(\nabla v) \, dx$ among all $v \in C^1(\bar U)$ with $v = g$ on $\partial U$.
:::

::: proof
The proof of @thm:eql-minimal-surface uses only that $D^2 G$ is positive definite and smooth.
:::

The corollary asks for no bound of $D^2 G$ on all of $\mathbb{R}^n$. For example $G(p) = e^{|p|^2}$ is allowed, with $D^2 G = e^{|p|^2} (2I + 4 p \, p^{\mathsf T})$. This matrix grows faster than each power of $|p|$, and the ratio of its eigenvalues has no bound. The solution never sees the large $p$. In @thm:edg-smooth we had to assume the bounds @eq:edg-convex, and the gain comes from the convex domain and the smooth data.

## A surface that one can write down

::: example ex:eql-scherk (Scherk's surface)
In the square $|x| < \frac\pi2$, $|y| < \frac\pi2$ let
$$ u(x, y) = \log \frac{\cos y}{\cos x} . $$ {#eq:eql-scherk}
Then $u_x = \tan x$, $u_y = - \tan y$, $u_{xy} = 0$, $u_{xx} = 1 + \tan^2 x$ and $u_{yy} = - (1 + \tan^2 y)$. So @eq:eql-lagrange holds:
$$ (1 + \tan^2 y)(1 + \tan^2 x) - (1 + \tan^2 x)(1 + \tan^2 y) = 0 . $$
The unit disc lies in the square. So $u$ is the solution of @thm:eql-minimal-surface over the disc for its own boundary values. The largest slope is at $(\pm 1, 0)$ and $(0, \pm 1)$, and it is $\tan 1 = 1.557$. There also $|D^2 u|$ is largest, with the value $1 + \tan^2 1 = 3.426$. With $g = u$ the bound of the theorem is $K = 4.983$. The true slope is below it, by a factor of about $3$. @fig:eql-scherk shows the surface.
:::

::: figure fig:eql-scherk {fig=n11-eql-scherk width=0.95}
Scherk's surface. (a) Level curves of @eq:eql-scherk in the square. The two diagonals have the height $0$. At the vertical sides $u \to +\infty$, and at the horizontal sides $u \to -\infty$. The dashed circle is the boundary of the unit disc. (b) The boundary values on the unit circle, against the angle. The dotted curve is $\frac12 (x^2 - y^2)$, the part of degree $2$ of $u$.
:::

The figure shows more than the example needs. Over the full square $u$ is a solution with infinite boundary values. A harmonic function cannot do this on a whole side of a square. Suppose that it tends to $+\infty$ on a side. Take a half-disc at this side and let $\omega > 0$ be the harmonic function in it that is $1$ on the straight part and $0$ on the round part. By the maximum principle our function is at least $N \omega - M$ for each $N$, with one number $M$. So it would be infinite in the half-disc. For the minimal surface equation such solutions exist because a steep film pulls only with the force $1$ per unit length.

## Data that are only continuous

@thm:eql-minimal-surface asks for smooth data. Let $g$ be continuous on $\partial U$. Then there are $g_j \in C^\infty(\bar U)$ that converge to $g$ uniformly on $\partial U$. By @cor:eql-unique the films $u_j$ satisfy $\max |u_i - u_j| = \max_{\partial U} |g_i - g_j|$, so they converge uniformly on $\bar U$ to a function $u$ with $u = g$ on $\partial U$. Does $u$ solve the equation? The bounds $K_j$ may tend to infinity. But the interior bound @eq:eql-interior-bound, for $u_j$ plus a constant, holds in each ball inside $U$ with a number that does not depend on $j$. Then the first step of the proof of @thm:eql-gradient-holder and the Schauder estimates bound all derivatives inside, and $u$ is a smooth solution in $U$. So over a smooth uniformly convex domain the Dirichlet problem is solvable for all continuous $g$. The only fact that we have not proved here is the interior bound, and @exr:eql-interior-bound proves it.

::: check chk:eql-existence
1. Which of the four steps fails over the ring $1 < |x| < 2$?
2. Let $U$ be a disc and let $g$ depend on $x_1$ only. Is the film a function of $x_1$ only?
3. The theorem compares $u$ with graphs only. Give the idea why no other surface with the same boundary curve has a smaller area. Use the vector field $\big( - \frac{\nabla u}{W}, \frac1W \big)$ on $U \times \mathbb{R}$.
4. Is the function $u$ of @ex:eql-scherk in $H^1$ of the square?
:::
