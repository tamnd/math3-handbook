---
title: Nullclines and regions
---

The equilibria and their types describe the portrait near a few points. The nullclines describe it everywhere at a coarse level: they cut the plane into regions, and in each region the field points into one fixed quadrant. Often this is enough to decide where each orbit goes.

::: definition def:phpl-nullcline (Nullcline)
The **nullcline** of $x'$ for the system @eq:phpl-system is the set $\{ f = 0 \}$, and the nullcline of $y'$ is the set $\{ g = 0 \}$.
:::

::: lean def:phpl-nullcline
:::

The equilibria are the points where the two nullclines meet. On the nullcline of $x'$ the field $(0, g)$ is vertical, and on the nullcline of $y'$ it is horizontal. Chapter 1 used the same idea for one equation, where the isocline of slope $0$ is the curve on which solutions are flat.

Let $U$ be the set of the points of $W$ that lie on neither nullcline. It is open, and on each connected component $R$ of $U$ the functions $f$ and $g$ have no zero. By the intermediate value theorem along paths in $R$, each of them keeps one sign on $R$. So in $R$ the field points into one open quadrant: to the upper right where $f > 0$ and $g > 0$, to the upper left where $f < 0$ and $g > 0$, and so on. Along each orbit in $R$ both coordinates are monotone.

::: proposition prop:phpl-monotone (Bounded orbits in a region converge)
Let $R$ be a connected component of $U$, and let $\mathbf{x}$ be a solution of @eq:phpl-system with $\mathbf{x}(t) \in R$ for all $t \ge t_0$ whose orbit is bounded. Then $\mathbf{x}(t)$ converges to a point $\mathbf{p}$ of the closure of $R$ as $t \to \infty$. If $\mathbf{p} \in W$, then $\mathbf{p}$ is an equilibrium.
:::

::: proof
Both coordinates of $\mathbf{x}(t)$ are monotone for $t \ge t_0$ and bounded, so they converge, and $\mathbf{x}(t) \to \mathbf{p}$ in the closure of $R$. Let $\mathbf{p} \in W$ and suppose that $f(\mathbf{p}) = c \ne 0$. By continuity $|f(\mathbf{x}(t)) - c| < |c|/2$ for all large $t$, and then
$$ \big| x(t + 1) - x(t) \big| = \Big| \int_t^{t + 1} f(\mathbf{x}(s)) \, ds \Big| \ge \frac{|c|}{2} , $$
which contradicts the convergence of $x(t)$. So $f(\mathbf{p}) = 0$, and in the same way $g(\mathbf{p}) = 0$.
:::

The same argument shows a general fact, which we use often: if a solution converges to a point of $W$ as $t \to \infty$, the point is an equilibrium.

## Competing species

Chapter 9 studies two species that compete for the same food,
$$ x' = x (3 - x - 2y) , \qquad y' = y (2 - x - y) , $$ {#eq:phpl-competition}
on the closed quadrant $x, y \ge 0$. The axes are invariant: if $x = 0$ at one time, then $x = 0$ for all time, by uniqueness. So the open quadrant is invariant too. The equilibria are $(0, 0)$, $(3, 0)$, $(0, 2)$ and $(1, 1)$. The Jacobian matrices give an unstable node at $(0, 0)$, stable nodes at $(3, 0)$ and $(0, 2)$, and a saddle at $(1, 1)$ with eigenvalues $-1 \pm \sqrt{2}$.

::: example ex:phpl-competition (The nullclines decide the winner)
In the open quadrant the nullcline of $x'$ is the line $x + 2y = 3$ and that of $y'$ is the line $x + y = 2$. They meet at $(1, 1)$ and cut the quadrant into four regions, as in @fig:phpl-nullclines. Below both lines the field points to the upper right, and above both lines to the lower left.

Consider the region $L$ between the lines to the left of $(1, 1)$, where $x + 2y > 3$ and $x + y < 2$. In $L$ we have $x' < 0$ and $y' > 0$. On the edge $x + 2y = 3$ with $0 < x < 1$ the field is vertical with $y' > 0$. Moving up increases $x + 2y$, so the field points into $L$. On the edge $x + y = 2$ with $0 < x < 1$ the field is horizontal with $x' = x(x - 1) < 0$. Moving left decreases $x + y$, so the field points into $L$ again. An orbit in $L$ therefore never leaves $L$: at a first exit time it would sit on an edge with the field pointing inward, and just before that time it would be outside $L$. The orbit is bounded, so by @prop:phpl-monotone it converges to an equilibrium in the closure of $L$. These are $(1, 1)$ and $(0, 2)$. Since $x(t)$ decreases strictly from a value below $1$, the limit is $(0, 2)$. In the same way every orbit in the region to the right of $(1, 1)$ tends to $(3, 0)$.

An orbit in the lower region moves to the upper right. It enters $L$ or the right region, or it stays in the lower region for all $t \ge 0$. In the last case it converges to an equilibrium by @prop:phpl-monotone, and since both coordinates increase, the limit is $(1, 1)$. An orbit in the upper region moves to the lower left and ends in the same three ways, or it tends to a node from inside the upper region. So every orbit in the open quadrant tends to $(3, 0)$, to $(0, 2)$ or to the saddle $(1, 1)$. The orbits that tend to $(1, 1)$ are the two separatrices into the saddle. Together they form a curve that divides the open quadrant: above it species $y$ wins and $x$ dies out, below it species $x$ wins.
:::

::: figure fig:phpl-nullclines {fig=n4-phpl-nullclines width=1.0}
The nullclines $x + 2y = 3$ of $x'$ (dashed) and $x + y = 2$ of $y'$ (dotted) for the competing species @eq:phpl-competition, with arrows for the direction of the field in each of the four regions. Grey orbits run to the nodes $(3, 0)$ and $(0, 2)$. The separatrices into the saddle $(1, 1)$ (accent) divide the quadrant between them.
:::

The analysis used no numbers beyond the equilibria and the signs. It does not say how fast the orbits move or where the separatrix lies exactly. A program finds the separatrix, as in @pit:phpl-grid-misses.

::: check chk:phpl-nullclines
1. Find the nullclines of $x' = y - x^2$, $y' = x - 2$ and their point of intersection.
2. In @ex:phpl-competition, which way does the field point in the region above both lines?
3. A solution converges to $(2, 5)$ as $t \to \infty$. What is $\mathbf{f}(2, 5)$?
:::
