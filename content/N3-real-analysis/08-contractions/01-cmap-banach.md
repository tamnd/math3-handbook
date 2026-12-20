---
title: Contractions and the fixed point theorem
---

A [fixed point]{.idx} of a map $f \colon X \to X$ is a point $p$ with $f(p) = p$. A contraction of N1 is a map of an interval that shrinks all distances by a factor $L < 1$ (@def:contraction). The definition uses only the distance, so it makes sense in each metric space.

::: definition def:cmap-contraction (Contraction)
Let $(X, d)$ be a metric space. A map $f \colon X \to X$ is a **contraction mapping**, or a contraction, if there is a number $L$ with $0 \le L < 1$ and
$$ d(f(x), f(y)) \le L \, d(x, y) \qquad \text{for all } x, y \in X . $$ {#eq:cmap-contraction}
Such a number $L$ is a contraction constant of $f$.
:::

::: lean def:cmap-contraction
:::

A contraction is a Lipschitz map with a constant less than $1$ (@def:mcont-lipschitz), so it is continuous. In @fig:cmap-shrinking-images a contraction of the plane maps a disc into a smaller disc, then into a smaller one again, and the images close on one point.

::: figure fig:cmap-shrinking-images {fig=n3-cmap-shrinking-images width=0.55}
A disc $D$ and its images $f(D), \dots, f^5(D)$ under the map $f$ that turns the plane by $40^\circ$ about the origin, shrinks it by the factor $0.6$ and then moves it by the vector $(1, 0.4)$. The radii shrink by the factor $0.6$ at each step, and the discs close on the fixed point $p$ of $f$.
:::

We write $f^n$ for the composition of $n$ copies of $f$, with $f^0$ the identity. For a point $x_0$, the sequence $x_n = f^n(x_0)$ is the sequence of iterates of $x_0$, and $x_{n+1} = f(x_n)$.

::: theorem thm:cmap-banach (Banach's fixed point theorem)
Let $(X, d)$ be a nonempty complete metric space, and let $f \colon X \to X$ be a contraction with the constant $L$. Then:

1. $f$ has exactly one fixed point $p$;
2. for each $x_0 \in X$ the iterates $x_n = f^n(x_0)$ converge to $p$;
3. the a priori bound holds for each $n$:
$$ d(x_n, p) \le \frac{L^n}{1 - L} \, d(x_0, x_1) . $$ {#eq:cmap-apriori}
:::

::: proof
For $n \ge 1$, @eq:cmap-contraction gives $d(x_n, x_{n+1}) = d(f(x_{n-1}), f(x_n)) \le L \, d(x_{n-1}, x_n)$. By induction, $d(x_n, x_{n+1}) \le L^n d(x_0, x_1)$. By @prop:cmpl-geometric-steps with $C = d(x_0, x_1)$ and $r = L$, the sequence $(x_n)$ is a Cauchy sequence, and $d(x_n, x_m) \le L^n d(x_0, x_1)/(1 - L)$ for $m > n$. The space $X$ is complete, so $x_n$ has a limit $p$.

The map $f$ is continuous, so $f(x_n) \to f(p)$. But $f(x_n) = x_{n+1} \to p$, and a sequence has at most one limit (@prop:mtop-limit-unique). So $f(p) = p$. If $q$ is a second fixed point, then $d(p, q) = d(f(p), f(q)) \le L \, d(p, q)$. Since $L < 1$, this forces $d(p, q) = 0$, so $q = p$. This proves parts 1 and 2. For part 3, let $m \to \infty$ in the bound for $d(x_n, x_m)$, with the continuity of the distance.
:::

::: lean thm:cmap-banach
:::

The a priori bound tells in advance how many steps give a required accuracy. A second bound uses the last step of the iteration, and it is often much sharper.

::: proposition prop:cmap-a-posteriori (The a posteriori bound)
Let $f$, $L$ and $p$ be as in @thm:cmap-banach. Then for each $x \in X$
$$ d(x, p) \le \frac{d(x, f(x))}{1 - L} , $$ {#eq:cmap-distance-bound}
and the iterates satisfy $d(x_n, p) \le \dfrac{L}{1 - L} \, d(x_{n-1}, x_n)$ for $n \ge 1$.
:::

::: proof
By the triangle inequality, $d(x, p) \le d(x, f(x)) + d(f(x), f(p)) \le d(x, f(x)) + L \, d(x, p)$. Move the last term to the left side and divide by $1 - L$. For the second bound, $d(x_n, p) = d(f(x_{n-1}), f(p)) \le L \, d(x_{n-1}, p)$, and @eq:cmap-distance-bound with $x = x_{n-1}$ gives $d(x_{n-1}, p) \le d(x_{n-1}, x_n)/(1 - L)$.
:::

::: lean prop:cmap-a-posteriori
:::

The bound @eq:cmap-distance-bound says more than the bound on the iterates. A point that $f$ moves only a little is close to the fixed point. So the size of $d(x, f(x))$ tests any approximate solution, from any source.

## The interval case

A closed interval $I$ of $\mathbb{R}$ is a closed set of the complete space $\mathbb{R}$, so it is complete by @thm:cmpl-closed-subspace. With $X = I$, @thm:cmap-banach and @prop:cmap-a-posteriori give back @thm:contraction-fixed-point of N1. N1 found contraction constants from derivatives: if $g$ maps $I$ into itself and $|g'| \le L < 1$ on $I$, then $g$ is a contraction with the constant $L$ (@prop:num-derivative-contraction).

For $g = \cos$ on $[0, 1]$, the values lie in $[\cos 1, 1] \subseteq [0, 1]$, and $|g'| = |\sin| \le \sin 1 \approx 0.8415$. @fig:cmap-opening shows the iterates from $x_0 = 0$, and @exr:cmap-cosine compares the two bounds for them.

The same method works in the plane, with the max norm $|(x, y)|_\infty = \max(|x|, |y|)$ and the distance it gives.

::: example ex:cmap-plane-system (A system of two equations)
Consider the system
$$ x = \tfrac13 \sin(x + y) , \qquad y = \tfrac13 \cos(x - y) . $$
Let $f(x, y) = \big( \tfrac13 \sin(x + y), \tfrac13 \cos(x - y) \big)$ on $\mathbb{R}^2$. The sine and the cosine are Lipschitz functions with the constant $1$, so
$$ \tfrac13 |\sin(x + y) - \sin(x' + y')| \le \tfrac13 \big( |x - x'| + |y - y'| \big) \le \tfrac23 \, |(x, y) - (x', y')|_\infty , $$
and the same bound holds for the second coordinate. So $f$ is a contraction of the complete space $(\mathbb{R}^2, d_\infty)$ with $L = \tfrac23$, and the system has exactly one solution. From $(0, 0)$ the first iterate is $(0, \tfrac13)$, so the a priori bound needs $(\tfrac23)^n \le 10^{-6}$ for an error below $10^{-6}$, that is, $n \ge 35$. The a posteriori bound $2 \, d_\infty(x_{n-1}, x_n)$ falls below $10^{-6}$ at $n = 14$. The solution is $(0.154873, 0.328331)$, to six places.
:::

## The two conditions

Both conditions of @thm:cmap-banach matter. The map $f(x) = x/2$ on the space $(0, 1]$ is a contraction with $L = \tfrac12$, and it has no fixed point, since its iterates converge to $0$, outside the space. The space is not complete.

The factor $L < 1$ must be the same for all pairs of points. It does not suffice that $f$ shrinks each distance.

::: example ex:cmap-no-fixed-point (A map that shrinks distances and has no fixed point)
Let $f(x) = \sqrt{x^2 + 1}$ on $\mathbb{R}$. Its derivative $x/\sqrt{x^2 + 1}$ has size less than $1$, so the mean value theorem gives $|f(x) - f(y)| < |x - y|$ for $x \ne y$. But $f(x) > |x| \ge x$ for each $x$, so $f$ has no fixed point. The ratio $|f(x) - f(y)|/|x - y|$ tends to $1$ when $x$ and $y$ tend to $\infty$, so no constant $L < 1$ works.
:::

@sec:cmap-beyond shows that on a compact space the weaker condition $d(f(x), f(y)) < d(x, y)$ is enough. Chapter 6 found a fixed point of each continuous map of $[0, 1]$ into itself, with no condition on distances (@ex:mcon-fixed-point). That proof gives neither uniqueness nor a method to find the point. The contraction principle gives both, and an error bound as well.

::: check chk:cmap-banach
1. Is $f(x) = x/2 + 1$ a contraction of $\mathbb{R}$? Find its fixed point and $f^n(0)$.
2. Is $f(x) = x^2$ a contraction of $[0, \tfrac13]$? Of $[0, 1]$?
3. A contraction with $L = \tfrac12$ moves the point $x$ by $d(x, f(x)) = 10^{-3}$. Bound the distance from $x$ to the fixed point.
:::
