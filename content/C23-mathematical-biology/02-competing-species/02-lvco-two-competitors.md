---
title: Two competitors
---

Take two species that compete in the scaled form @eq:lvco-scaling. For each start with both sizes positive, where does the pair go? The answer depends only on whether $a$ and $b$ are below or above $1$.

## The four outcomes

::: definition def:lvco-competition (Two competitors) {lean="none: a definition of a model, with no statement to check"}
Let $a, b, \rho > 0$. The **Lotka-Volterra competition model** of two competitors is
$$ x' = x (1 - x - a y) , \qquad y' = \rho \, y (1 - y - b x) , $$ {#eq:lvco-competition}
with the sizes $x, y \ge 0$ in units of their carrying capacities. If $ab \ne 1$, its inner equilibrium is
$$ E = (x^*, y^*) = \Big( \frac{1 - a}{1 - ab} , \frac{1 - b}{1 - ab} \Big) . $$ {#eq:lvco-inner}
:::

The other equilibria are $(0, 0)$, $(1, 0)$ and $(0, 1)$. The point $E$ is the crossing of the two lines $x + ay = 1$ and $y + bx = 1$, on which $x' = 0$ and $y' = 0$. It lies in the open quadrant exactly when $a, b < 1$ or $a, b > 1$, since $1 - a$, $1 - b$ and $1 - ab$ must then have one sign.

::: theorem thm:lvco-two-competitors (The outcome of competition) {lean="none: Mathlib has no theory of planar systems, of limit sets or of stable curves"}
Let $(x, y)$ solve @eq:lvco-competition with $x(0) > 0$ and $y(0) > 0$. Then the solution exists for all $t \ge 0$, and:

1. if $a < 1 < b$, then $(x, y) \to (1, 0)$;
2. if $b < 1 < a$, then $(x, y) \to (0, 1)$;
3. if $a < 1$ and $b < 1$, then $(x, y) \to E$;
4. if $a > 1$ and $b > 1$, then $E$ is a saddle. The starts in the open quadrant whose solutions tend to $E$ form $E$ and two orbits. Every other start tends to $(1, 0)$ or to $(0, 1)$, and the two sets of starts are open and nonempty.
:::

::: proof
Step 1: existence and bounds. The axes are invariant: the solution with $y(0) = 0$ is $(x(t), 0)$, where $x$ solves the logistic equation, and the same holds for $x(0) = 0$. Orbits do not cross (@prop:exu-orbits-disjoint), so a solution with $x(0), y(0) > 0$ keeps $x, y > 0$. Then $x' \le x(1 - x)$. Let $M = \max(x(0), 1)$, and suppose that $x(t) > M$ for some $t$. Let $s < t$ be the last time before $t$ with $x(s) = M$. On $(s, t]$ we have $x > 1$, so $x' < 0$ and $x(t) < x(s) = M$, which is false. So $x \le \max(x(0), 1)$, and in the same way $y \le \max(y(0), 1)$. The solution stays in a compact set, so it exists for all $t \ge 0$ by @thm:exu-blowup.

Step 2: a limit. In the open quadrant $\partial x'/\partial y = -ax < 0$ and $\partial y'/\partial x = -\rho b y < 0$. So @eq:lvco-competition is a competitive system there, and by @cor:lvco-planar-convergence of the next section the solution tends to a point $p$ of the closed quadrant, and $p$ is an equilibrium. Here we use that the field is a polynomial, so it is continuous at $p$.

Step 3: which equilibria are possible. The limit is not $(0, 0)$: near $(0, 0)$ we have $x'/x = 1 - x - ay > 1/2$, so $x$ would increase from some time on, but it tends to $0$. If $b < 1$, the limit is not $(1, 0)$: near $(1, 0)$ we have $y'/y = \rho(1 - y - bx) > \rho(1 - b)/2 > 0$, and again $y$ would increase but tend to $0$. In the same way, if $a < 1$ the limit is not $(0, 1)$.

Step 4: the first three cases. If $a < 1 < b$, then $E$ is not in the closed quadrant, $(0, 0)$ and $(0, 1)$ are excluded, and the limit is $(1, 0)$. The case $b < 1 < a$ is the same with the species exchanged. If $a, b < 1$, the three equilibria on the axes are excluded, and the limit is $E$.

Step 5: the saddle. Let $a, b > 1$. At $E$ we have $1 - x^* - ay^* = 0$ and $1 - y^* - bx^* = 0$, so the Jacobian matrix there is
$$ J = \begin{pmatrix} -x^* & -a x^* \\ -\rho b y^* & -\rho y^* \end{pmatrix} , \qquad \det J = \rho x^* y^* (1 - ab) < 0 . $$
So the two eigenvalues are real with opposite signs, and $E$ is a saddle. By @thm:lzn-stable-manifold its stable set is a curve through $E$, made of $E$ and of the two orbits that tend to $E$ from the two sides. A start off this curve tends to $(1, 0)$ or to $(0, 1)$ by Steps 2 and 3. At $(1, 0)$ the eigenvalues are $-1$ and $\rho(1 - b) < 0$, so $(1, 0)$ attracts a neighbourhood by @thm:lzn-attracting, and its basin is open (@def:lyap-basin) and contains positive starts. The same holds for $(0, 1)$.
:::

The number $\rho$ does not enter the four conditions. A species can win with the lower growth rate, if it is the better competitor.

::: example ex:lvco-four-cases (Four pairs of numbers)
Take $\rho = 1$ and the four pairs below. The Jacobian matrix of @eq:lvco-competition has the eigenvalues $1$ and $\rho$ at $(0, 0)$, $-1$ and $\rho(1 - b)$ at $(1, 0)$, and $-\rho$ and $1 - a$ at $(0, 1)$. The last column gives the state at $t = 50$ of the solution from $(0.2, 0.3)$.

| $(a, b)$ | $E$ | eigenvalues at $E$ | at $(1, 0)$ | at $(0, 1)$ | state at $t = 50$ |
| --- | --- | --- | --- | --- | --- |
| $(0.5, 1.5)$ | $(2, -2)$, outside | none | $-1$, $-0.5$ | $-1$, $0.5$ | $(1.00000, 0.00000)$ |
| $(1.5, 0.5)$ | $(-2, 2)$, outside | none | $-1$, $0.5$ | $-1$, $-0.5$ | $(0.00000, 1.00000)$ |
| $(0.5, 0.5)$ | $(0.6667, 0.6667)$ | $-1$, $-0.3333$ | $-1$, $0.5$ | $-1$, $0.5$ | $(0.66667, 0.66667)$ |
| $(1.5, 1.5)$ | $(0.4, 0.4)$ | $-1$, $0.2$ | $-1$, $-0.5$ | $-1$, $-0.5$ | $(0.00000, 1.00000)$ |

In the last row the stable curve of $E$ is the diagonal $y = x$, by the symmetry of the equations (@exr:lvco-diagonal-separatrix). The start $(0.2, 0.3)$ lies above it and the second species wins. From $(0.3, 0.29)$ the first species wins, and from $(0.3, 0.31)$ the second one wins, both at $t = 50$ to five decimals. @fig:lvco-four-cases shows the four phase portraits. The functions `Inner` and `Jacobian` of the examples compute the equilibria and the matrices.

```go file=examples/C23/competition/two.go region=equilibria
// Inner returns the inner equilibrium of two competitors and whether it is positive.
func Inner(a, b float64) (x, y float64, ok bool) {
    if a*b == 1 {
        return 0, 0, false
    }
    x, y = (1-a)/(1-a*b), (1-b)/(1-a*b)
    return x, y, x > 0 && y > 0
}

// Jacobian returns the matrix of partial derivatives of the two competitors at (x, y).
func Jacobian(a, b, rho, x, y float64) [2][2]float64 {
    return [2][2]float64{
        {1 - 2*x - a*y, -a * x},
        {-rho * b * y, rho * (1 - 2*y - b*x)},
    }
}
```
:::

::: example ex:lvco-slow-winner (The slow species wins)
Take $a = 0.5$, $b = 1.5$ and $\rho = 10$, so that the second species grows ten times faster than the first. From $(0.01, 0.01)$ the second species reaches its largest size $y = 0.9671$ at $t = 1.123$, while $x$ is still $0.0219$. At $t = 5$ the state is $(0.1418, 0.7988)$. Then the first species takes over: the two sizes are equal, both $0.4194$, at $t = 7.568$. At $t = 10$ the state is $(0.8282, 0.0192)$, and at $t = 20$ it is $(0.99999, 6.17 \cdot 10^{-23})$. The second species wins the race at the start and loses the competition.
:::

::: pitfall pit:lvco-positive-start (A start on an axis)
In @thm:lvco-two-competitors both starting sizes must be positive. Take $a = 1.5$ and $b = 0.5$, the second case, where the second species wins. The start $(0.2, 0)$ has no second species, and its solution is the logistic curve $x(t) \to 1$ on the axis. It tends to $(1, 0)$, an equilibrium that is a saddle and that the theorem excludes for positive starts. The theorem fails here only because $y(0) = 0$.
:::

::: check chk:lvco-two-competitors
1. Find $E$ and the eigenvalues at $E$ for $a = 0.25$, $b = 0.5$ and $\rho = 2$. Which case of @thm:lvco-two-competitors is it?
2. Show that $\operatorname{tr} J = -(x^* + \rho y^*)$ at $E$, and deduce that $E$ is a stable node or focus when $a, b < 1$.
3. For $a = b = 2$ and $\rho = 1$, where does the solution from $(0.5, 0.5)$ go?
:::
