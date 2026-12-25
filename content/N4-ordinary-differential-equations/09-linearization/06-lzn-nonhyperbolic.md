---
title: When linearization fails
---

The theorems of the last three sections need a hyperbolic equilibrium. This section shows that the hypothesis cannot be dropped. When the linearization has eigenvalues on the imaginary axis, the terms of higher order decide what happens, and one matrix $A$ is compatible with different behaviours.

## A center that is not a center

::: proposition prop:lzn-center-fails (The linearization does not decide at a center) {lean="none: this library has only the equation of the radius and its solution, not the behaviour of the solutions for each sign of ε"}
For each $\varepsilon \in \mathbb{R}$ the system
$$ x' = -y + \varepsilon x (x^2 + y^2) , \qquad y' = x + \varepsilon y (x^2 + y^2) $$ {#eq:lzn-center-family}
has at $\mathbf{0}$ the linearization $\mathbf{y}' = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \mathbf{y}$, a center. In polar coordinates it reads $r' = \varepsilon r^3$, $\theta' = 1$, and the solution from the radius $r_0 > 0$ has
$$ r(t) = \frac{r_0}{\sqrt{1 - 2 \varepsilon r_0^2 t}} . $$ {#eq:lzn-center-radius}
So for $\varepsilon < 0$ every solution tends to $\mathbf{0}$ as $t \to \infty$. For $\varepsilon > 0$ every solution other than $\mathbf{0}$ tends to $\mathbf{0}$ as $t \to -\infty$ and is unbounded as $t$ increases, and for $\varepsilon = 0$ every orbit is a circle.
:::

::: proof
The terms $\varepsilon x(x^2 + y^2)$ and $\varepsilon y(x^2 + y^2)$ are of degree $3$, so their derivatives vanish at $\mathbf{0}$, and the Jacobian matrix there is the one shown. Let $r^2 = x^2 + y^2$. Then
$$ r r' = x x' + y y' = \varepsilon r^2 (x^2 + y^2) = \varepsilon r^4 , \qquad r^2 \theta' = x y' - y x' = x^2 + y^2 = r^2 , $$
so $r' = \varepsilon r^3$ and $\theta' = 1$ wherever $r > 0$. The equation $r' = \varepsilon r^3$ separates: $(r^{-2})' = -2 r^{-3} r' = -2\varepsilon$, so $r(t)^{-2} = r_0^{-2} - 2\varepsilon t$, which is @eq:lzn-center-radius. For $\varepsilon < 0$ it is defined for all $t \ge 0$ and tends to $0$. For $\varepsilon > 0$ it is defined for all $t \le 0$, tends to $0$ as $t \to -\infty$, and tends to $\infty$ as $t \to 1/(2\varepsilon r_0^2)$. For $\varepsilon = 0$ it is constant.
:::

So the origin is attracting for $\varepsilon < 0$, repelling for $\varepsilon > 0$, and a center for $\varepsilon = 0$. These three are pairwise not conjugate: a conjugacy maps solutions that tend to the equilibrium to solutions that do. @fig:lzn-center-spiral shows the two spirals. They are slow: for $\varepsilon < 0$ the distance falls like $t^{-1/2}$, slower than any exponential, so @thm:lzn-attracting could not hold here with any rate $\mu > 0$.

::: figure fig:lzn-center-spiral {fig=n4-lzn-center-spiral width=0.8}
The system @eq:lzn-center-family with $\varepsilon = -0.1$ (left), from $(1.2, 0)$ for $0 \le t \le 60$, and with $\varepsilon = 0.1$ (right), from $(0.3, 0)$ for $0 \le t \le 54$. The dashed circles have the starting radii. The linearization is the same center in both panels. On the left the radius has fallen to $0.28$ at $t = 60$. On the right it grows to $1.8$ at $t = 54$, and the solution blows up at $t = 1/(2 \cdot 0.1 \cdot 0.09) \approx 55.6$.
:::

The function $V(x, y) = x^2 + y^2$ detects the difference. Along solutions $V' = 2 r r' = 2\varepsilon r^4$, which has the sign of $\varepsilon$. A function that decreases along solutions and has a strict minimum at the equilibrium proves that the equilibrium attracts, even where the linearization says nothing. Chapter 10 makes this into the method of Lyapunov functions, which handles many equilibria that are not hyperbolic.

## A zero eigenvalue

A zero eigenvalue causes the same trouble. In one dimension the equations $x' = -x^3$, $x' = x^3$ and $x' = x^2$ all have the linearization $y' = 0$ at $0$. The first attracts, the second repels, and for the third solutions approach from the left and leave to the right. For the SIR model of @ex:lzn-sir every point $(S_0, 0)$ is an equilibrium, with the eigenvalues $0$ and $\beta S_0 - \gamma$. The eigenvalue $0$ has the line of equilibria as its eigenvector line. Below the threshold, $S_0 < \rho$, every nearby solution tends to an equilibrium of the line, but in general not to $(S_0, 0)$ itself. So the equilibrium is not attracting, although no eigenvalue has positive real part. Solutions that start near $(S_0, 0)$ end at other points of the line close to it.

At a non-hyperbolic equilibrium a small change of the system can also change the number of equilibria or create periodic orbits. These changes are the bifurcations of the next section.

::: check chk:lzn-nonhyperbolic
1. Is the origin of $x' = -y - x^3$, $y' = x - y^3$ attracting? Use $V = x^2 + y^2$.
2. For @eq:lzn-center-family with $\varepsilon = 1$ and $r_0 = 1$, when does the solution blow up?
3. Give a system in the plane with the linearization $\begin{pmatrix} 0 & 0 \\ 0 & -1 \end{pmatrix}$ at $\mathbf{0}$ for which $\mathbf{0}$ is attracting.
:::
