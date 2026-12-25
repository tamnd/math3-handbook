---
title: The contraction principle in $\mathbb{R}^n$
---

To invert a map near a point, we must solve the equation $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ for $\mathbf{x}$ when $\mathbf{y}$ is close to $\mathbf{f}(\mathbf{a})$. There is no formula for the solution in general. We write the equation as a fixed point problem $\mathbf{x} = \mathbf{g}(\mathbf{x})$ and use the contraction principle of N1 (@thm:contraction-fixed-point). In N1 the principle works on a closed interval. Here we prove it on a closed set of $\mathbb{R}^n$. The proof is the same, with the norm in place of the absolute value.

## The theorem

Let $E \subseteq \mathbb{R}^n$. A map $\mathbf{g} \colon E \to \mathbb{R}^n$ is a contraction when there is a number $L$ with $0 \le L < 1$ such that
$$ \lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert \quad \text{for all } \mathbf{x}, \mathbf{y} \in E . $$ {#eq:inv-contraction}
This is @def:contraction with the norm of $\mathbb{R}^n$. The number $L$ is a contraction constant of $\mathbf{g}$. A contraction is continuous: if $\mathbf{x}_k \to \mathbf{x}$, then $\lVert \mathbf{g}(\mathbf{x}_k) - \mathbf{g}(\mathbf{x}) \rVert \le L \lVert \mathbf{x}_k - \mathbf{x} \rVert \to 0$.

::: theorem thm:contraction-rn (Contraction mapping theorem in $\mathbb{R}^n$)
Let $E$ be a closed set of $\mathbb{R}^n$ that is not empty, and let $\mathbf{g} \colon E \to E$ be a contraction with the constant $L < 1$. Then:

1. the map $\mathbf{g}$ has exactly one fixed point $\mathbf{p}$ in $E$;
2. for each $\mathbf{x}_0$ in $E$, the sequence $\mathbf{x}_{k+1} = \mathbf{g}(\mathbf{x}_k)$ converges to $\mathbf{p}$;
3. the error satisfies
$$ \lVert \mathbf{x}_k - \mathbf{p} \rVert \le \frac{L^k}{1 - L} \, \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert \quad \text{for all } k \ge 0 . $$ {#eq:inv-contraction-error}
:::

::: proof
The map $\mathbf{g}$ sends $E$ into $E$, so all the points $\mathbf{x}_k$ lie in $E$. By @eq:inv-contraction, $\lVert \mathbf{x}_{j+1} - \mathbf{x}_j \rVert \le L \lVert \mathbf{x}_j - \mathbf{x}_{j-1} \rVert$, and by induction $\lVert \mathbf{x}_{j+1} - \mathbf{x}_j \rVert \le L^j d$ with $d = \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert$. For $m > k$ the triangle inequality gives
$$ \lVert \mathbf{x}_m - \mathbf{x}_k \rVert \le \sum_{j=k}^{m-1} \lVert \mathbf{x}_{j+1} - \mathbf{x}_j \rVert \le d \, (L^k + L^{k+1} + \dots + L^{m-1}) \le \frac{L^k}{1 - L} \, d . $$
The right side tends to $0$ as $k \to \infty$, so $(\mathbf{x}_k)$ is a Cauchy sequence. By @prop:top-cauchy-complete it converges to a point $\mathbf{p}$ of $\mathbb{R}^n$, and since $E$ is closed, $\mathbf{p}$ lies in $E$ (@prop:top-closed-sequences). The map $\mathbf{g}$ is continuous, so
$$ \mathbf{g}(\mathbf{p}) = \lim_{k \to \infty} \mathbf{g}(\mathbf{x}_k) = \lim_{k \to \infty} \mathbf{x}_{k+1} = \mathbf{p} . $$
So $\mathbf{p}$ is a fixed point. If $\mathbf{q}$ in $E$ is another fixed point, then $\lVert \mathbf{p} - \mathbf{q} \rVert = \lVert \mathbf{g}(\mathbf{p}) - \mathbf{g}(\mathbf{q}) \rVert \le L \lVert \mathbf{p} - \mathbf{q} \rVert$. Since $L < 1$, this forces $\lVert \mathbf{p} - \mathbf{q} \rVert = 0$. This proves parts 1 and 2. For part 3, let $m \to \infty$ in the bound for $\lVert \mathbf{x}_m - \mathbf{x}_k \rVert$. The norm is continuous, so $\lVert \mathbf{p} - \mathbf{x}_k \rVert \le L^k d/(1 - L)$.
:::

::: lean thm:contraction-rn
:::

The bound @eq:inv-contraction-error uses only the first step and the constant $L$. So before you compute, you know how many steps you need for a given accuracy. Both conditions of the theorem matter. The set $E$ must be closed: the map $\mathbf{x} \mapsto \mathbf{x}/2$ is a contraction of the set $\{\mathbf{x} : 0 < \lVert \mathbf{x} \rVert \le 1\}$ into itself, and it has no fixed point there, since the limit $\mathbf{0}$ of its iterates is missing. And $\mathbf{g}$ must send $E$ into $E$, or the iterates can leave the set where the bound holds.

## A bound on the derivative

How do you find a contraction constant? In N1 a bound $|g'| \le L$ on an interval gave one (@prop:num-derivative-contraction). In $\mathbb{R}^n$ the operator norm of the Jacobian matrix takes the place of $|g'|$, and the mean value inequality of Chapter 5 (@thm:mean-value-inequality) takes the place of the mean value theorem. It needs a convex set, and a closed ball is convex.

::: proposition prop:inv-derivative-contraction (A derivative bound gives a contraction)
Let $U \subseteq \mathbb{R}^n$ be open, let $\mathbf{g} \colon U \to \mathbb{R}^n$ be differentiable, and let the closed ball $\bar B = \bar B(\mathbf{c}, r)$ lie in $U$. Suppose that there is a number $L < 1$ with
$$ \lVert D\mathbf{g}(\mathbf{x}) \rVert \le L \quad \text{for all } \mathbf{x} \in \bar B, \qquad \text{and} \qquad \lVert \mathbf{g}(\mathbf{c}) - \mathbf{c} \rVert \le (1 - L) \, r . $$
Then $\mathbf{g}$ maps $\bar B$ into $\bar B$ and is a contraction of $\bar B$ with the constant $L$. So $\mathbf{g}$ has exactly one fixed point in $\bar B$.
:::

::: proof
For $\mathbf{x}, \mathbf{y}$ in $\bar B$, the segment $[\mathbf{x}, \mathbf{y}]$ lies in $\bar B$, since a ball is convex. The mean value inequality gives $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$. For $\mathbf{x}$ in $\bar B$,
$$ \lVert \mathbf{g}(\mathbf{x}) - \mathbf{c} \rVert \le \lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{c}) \rVert + \lVert \mathbf{g}(\mathbf{c}) - \mathbf{c} \rVert \le L r + (1 - L) r = r . $$
So $\mathbf{g}(\mathbf{x})$ lies in $\bar B$. A closed ball is a closed set, and @thm:contraction-rn gives the fixed point.
:::

::: lean prop:inv-derivative-contraction
:::

The second condition says that the centre does not move too far. If $\mathbf{g}$ moves the centre by more than $(1 - L)r$, the ball can be too small to hold the fixed point.

::: example ex:inv-contraction-system (A system solved by iteration)
We solve the system
$$ x = \tfrac12 \sin(x + y), \qquad y = \tfrac12 \cos(x - y) . $$
It says $\mathbf{x} = \mathbf{g}(\mathbf{x})$ for $\mathbf{g}(x, y) = \big(\tfrac12 \sin(x + y), \ \tfrac12 \cos(x - y)\big)$. The Jacobian matrix is
$$ D\mathbf{g}(x, y) = \frac12 \begin{bmatrix} c & c \\ s & -s \end{bmatrix}, \qquad c = \cos(x + y), \quad s = \sin(x - y) . $$
For a vector $\mathbf{h} = (h_1, h_2)$,
$$ \lVert D\mathbf{g}(x, y)\mathbf{h} \rVert^2 = \tfrac14 \big( c^2 (h_1 + h_2)^2 + s^2 (h_1 - h_2)^2 \big) \le \tfrac14 \big( (h_1 + h_2)^2 + (h_1 - h_2)^2 \big) = \tfrac12 \lVert \mathbf{h} \rVert^2 . $$
So $\lVert D\mathbf{g}(x, y) \rVert \le 1/\sqrt{2}$ at every point. The bound of @prop:operator-norm-bound by the square root of the sum of the squared entries gives only $\big(\tfrac14(2c^2 + 2s^2)\big)^{1/2} \le 1/\sqrt2 \cdot \sqrt2 = 1$, which is not less than $1$. Here the operator norm itself is needed.

The plane $\mathbb{R}^2$ is closed and convex, so the mean value inequality makes $\mathbf{g}$ a contraction of $\mathbb{R}^2$ with $L = 1/\sqrt2 \approx 0.7071$. By @thm:contraction-rn the system has exactly one solution $\mathbf{p}$. From $\mathbf{x}_0 = (0, 0)$ the iterates are

| $k$ | $x_k$ | $y_k$ |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 0 | 0.5 |
| 2 | 0.23971 | 0.43879 |
| 3 | 0.31381 | 0.49012 |
| 4 | 0.36005 | 0.49225 |
| 5 | 0.37640 | 0.49564 |

and they converge to $\mathbf{p} \approx (0.386451, 0.496951)$. Here $\lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert = 0.5$, so @eq:inv-contraction-error gives $\lVert \mathbf{x}_k - \mathbf{p} \rVert \le 1.7071 \cdot 0.7071^k$. For an error below $10^{-6}$ it asks for $k \ge 42$. The true error is below $10^{-6}$ from $k = 15$ on: the bound is safe, but it is not sharp. @fig:inv-contraction-balls shows the balls of the bound. Each of them holds all the later iterates and the fixed point.
:::

::: figure fig:inv-contraction-balls {fig=n2-contraction-balls width=0.6}
The iterates of the contraction $\mathbf{g}(x, y) = \big(\tfrac12\sin(x + y), \tfrac12\cos(x - y)\big)$ from $\mathbf{x}_0 = (0, 0)$, and around $\mathbf{x}_k$ for $k = 0, \dots, 4$ the closed ball of radius $L^k \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert/(1 - L)$, with $L = 1/\sqrt2$. The balls are nested, and they close in on the fixed point $\mathbf{p}$.
:::

::: check chk:inv-contraction
1. Let $\mathbf{g}(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$ with $A = \begin{bmatrix} 0.3 & 0.4 \\ 0 & 0.3 \end{bmatrix}$ and $\mathbf{b} = (1, 1)$. Show that $\lVert A \rVert < 1$, and find the fixed point of $\mathbf{g}$.
2. A contraction of $\mathbb{R}^n$ has $L = 0.5$, and its first step has the length $\lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert = 2$. How many steps does @eq:inv-contraction-error ask for an error below $10^{-3}$?
:::
