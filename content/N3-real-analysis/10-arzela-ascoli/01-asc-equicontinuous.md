---
title: Equicontinuous families
---

A closed bounded set of $C[0, 1]$ need not be compact (@cor:nsp-compact-ball). The functions $x^n$ show what goes wrong. They all lie in the closed unit ball, and they converge at each point, to $0$ on $[0, 1)$ and to $1$ at $1$. This limit is not continuous, so no subsequence converges uniformly. @fig:asc-power-functions shows the cause. Near $x = 1$ the graphs grow steeper with $n$, and for a fixed $\delta$ the later functions change by almost $1$ on the strip $[1 - \delta, 1]$.

::: figure fig:asc-power-functions {fig=n3-asc-power-functions width=0.55}
The functions $x^n$ on $[0, 1]$ for $n = 2, 5, 12, 30$ and $80$. All of them take the value $1$ at $x = 1$. On the shaded strip $[1 - \delta, 1]$ with $\delta = 0.1$, the later functions rise from almost $0$ to $1$. A smaller $\delta$ fails in the same way for larger $n$.
:::

Each function $x^n$ is continuous at $1$, but the $\delta$ for a given $\varepsilon$ shrinks as $n$ grows. The condition that forbids this asks for one $\delta$ that serves all the functions of the family.

## Definitions

Let $X$ and $Y$ be metric spaces, and let $\mathcal{F}$ be a set of maps $X \to Y$. We call $\mathcal{F}$ a family of maps.

::: definition def:asc-equicontinuous-at (Equicontinuous at a point)
The family $\mathcal{F}$ is **equicontinuous** at the point $x_0 \in X$ when for each $\varepsilon > 0$ there is a $\delta > 0$ such that
$$ d_Y(f(x), f(x_0)) < \varepsilon \qquad \text{for all } f \in \mathcal{F} \text{ and all } x \in X \text{ with } d_X(x, x_0) < \delta . $$ {#eq:asc-equicontinuous-at}
:::

::: lean def:asc-equicontinuous-at
:::

::: definition def:asc-equicontinuous (Equicontinuous family)
The family $\mathcal{F}$ is an **equicontinuous family** when it is equicontinuous at each point of $X$.
:::

::: lean def:asc-equicontinuous
:::

The number $\delta$ in @eq:asc-equicontinuous-at may depend on $\varepsilon$ and on $x_0$, but not on $f$. Each map of an equicontinuous family is continuous. A sequence $(f_n)$ is equicontinuous when the family $\{ f_n : n \ge 1 \}$ is. When $\delta$ does not depend on $x_0$ either, we get the uniform form.

::: definition def:asc-uniformly-equicontinuous (Uniformly equicontinuous family)
The family $\mathcal{F}$ is **uniformly equicontinuous** when for each $\varepsilon > 0$ there is a $\delta > 0$ such that
$$ d_Y(f(x), f(x')) < \varepsilon \qquad \text{for all } f \in \mathcal{F} \text{ and all } x, x' \in X \text{ with } d_X(x, x') < \delta . $$ {#eq:asc-uniformly-equicontinuous}
:::

::: lean def:asc-uniformly-equicontinuous
:::

In the words of @def:mcont-modulus, the family is uniformly equicontinuous exactly when $\sup_{f \in \mathcal{F}} \omega_f(\delta) \to 0$ as $\delta \to 0$. So the maps share one modulus of continuity. @fig:asc-equicontinuous-delta shows three functions with slopes at most $1$. A box of width $2\delta$ and height $2\varepsilon$, with $\delta = \varepsilon$, fits each graph at each point.

::: figure fig:asc-equicontinuous-delta {fig=n3-asc-equicontinuous-delta width=0.7}
Three functions $0.6 \sin(1.5 x + c) + 0.9 c$ for $c = 0, 1, 2$, with slopes at most $1$. At the points $x_0$ and $x_1$ each graph has a box of width $2\delta$ and height $2\varepsilon$ about it, with $\varepsilon = 0.3$ and $\delta = \varepsilon$. Each graph leaves its box through the two vertical sides. The same $\delta$ serves each function and each point.
:::

::: example ex:asc-equicontinuous (Families that are equicontinuous or not)
1. A finite family of continuous maps is equicontinuous. At $x_0$, take the least of the numbers $\delta$ for the maps of the family.
2. The functions $f_n(x) = x^n$ on $[0, 1]$ are equicontinuous at each point $x_0 < 1$, but not at $1$. Let $q = (1 + x_0)/2$. On $[0, q]$ the mean value theorem gives $|x^n - x_0^n| \le n q^{n-1} |x - x_0|$. The numbers $n q^{n-1}$ tend to $0$, so they have a bound $C$. For $\delta = \min(\varepsilon/C, q - x_0)$ the condition @eq:asc-equicontinuous-at holds for all $n$. At $x_0 = 1$, let $\delta > 0$ and take $n > 1/\delta$ and $x = 1 - \tfrac1n$. Then $|x - 1| < \delta$ and $1 - x^n \ge 1 - e^{-1} > \tfrac12$, since $(1 - \tfrac1n)^n \le e^{-1}$. So $\varepsilon = \tfrac12$ has no $\delta$.
3. The functions $f_n(x) = \sin(nx)$ on $[0, \pi]$ are not equicontinuous at any point (@exr:asc-equicontinuous-or-not). The functions $\sin(x + n)$ on $\mathbb{R}$ have slopes at most $1$, so they are uniformly equicontinuous by the next proposition.
:::

## Lipschitz families

The examples suggest a test by slopes. A family of maps with one Lipschitz constant is uniformly equicontinuous.

::: proposition prop:asc-lipschitz-family (Families with one Lipschitz constant)
Let $L \ge 0$, and let each map $f \in \mathcal{F}$ satisfy $d_Y(f(x), f(x')) \le L \, d_X(x, x')$ for all $x, x' \in X$. Then $\mathcal{F}$ is uniformly equicontinuous. In particular, a family of differentiable functions on an interval with $|f'| \le L$ for each $f$ is uniformly equicontinuous.
:::

::: proof
Let $\varepsilon > 0$ and $\delta = \varepsilon/(L + 1)$. If $d_X(x, x') < \delta$, then $d_Y(f(x), f(x')) \le L\delta < \varepsilon$ for each $f \in \mathcal{F}$. For differentiable functions on an interval, the mean value theorem gives $|f(x) - f(x')| \le L |x - x'|$.
:::

::: lean prop:asc-lipschitz-family
:::

Two families of this kind appear often. For each $g \in C[a, b]$ with $\lVert g \rVert_\infty \le 1$ the function $F_g(x) = \int_a^x g$ satisfies $|F_g(x) - F_g(x')| \le |x - x'|$. So the family of the functions $F_g$ is uniformly equicontinuous. And a solution of $y' = f(t, y)$ with $|f| \le M$ has slopes at most $M$, so the solutions of one such equation form a uniformly equicontinuous family. @sec:asc-peano uses this.

## Compact spaces

On a compact space each continuous map is uniformly continuous (@thm:mcont-heine-cantor). The same proof works for families.

::: theorem thm:asc-uniform-equicontinuity (Equicontinuity on a compact space is uniform)
Let $K$ be a compact metric space, and let $\mathcal{F}$ be an equicontinuous family of maps $K \to Y$. Then $\mathcal{F}$ is uniformly equicontinuous.
:::

::: proof
Suppose not. Then there is an $\varepsilon > 0$ such that no $\delta$ satisfies @eq:asc-uniformly-equicontinuous. With $\delta = \tfrac1n$ we get points $x_n, x_n' \in K$ and maps $f_n \in \mathcal{F}$ with
$$ d(x_n, x_n') < \tfrac1n \qquad \text{and} \qquad d(f_n(x_n), f_n(x_n')) \ge \varepsilon . $$
The space $K$ is sequentially compact (@thm:cpt-sequential-equivalence), so a subsequence $x_{n_k}$ converges to a point $x \in K$. Then $x_{n_k}' \to x$ as well. Equicontinuity at $x$ gives a $\delta > 0$ with $d(f(z), f(x)) < \varepsilon/2$ for all $f \in \mathcal{F}$ and all $z$ with $d(z, x) < \delta$. For large $k$ both $x_{n_k}$ and $x_{n_k}'$ lie within $\delta$ of $x$, and the triangle inequality gives $d(f_{n_k}(x_{n_k}), f_{n_k}(x_{n_k}')) < \varepsilon$. This is a contradiction.
:::

::: lean thm:asc-uniform-equicontinuity
:::

The family $x^n$ shows that the theorem needs equicontinuity at each point of $K$, including the points where it is hardest. On $[0, q]$ with $q < 1$ these functions are equicontinuous, and so uniformly equicontinuous.

::: check chk:asc-equicontinuous
1. Is the family of all constant functions on $\mathbb{R}$ equicontinuous? Is it bounded?
2. Is the family $\{ x \mapsto cx : |c| \le 3 \}$ of functions on $\mathbb{R}$ uniformly equicontinuous? Is the family $\{ x \mapsto cx : c \in \mathbb{R} \}$ equicontinuous at $0$?
3. Show that the functions $f_n(x) = x/n$ on $\mathbb{R}$ form a uniformly equicontinuous family, although no single number bounds all their values.
:::
