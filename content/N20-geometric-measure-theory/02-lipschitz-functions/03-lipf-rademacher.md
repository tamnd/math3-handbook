---
title: Rademacher's theorem
---

A Lipschitz function on the line is absolutely continuous, so it has a derivative almost everywhere. In several variables this gives the partial derivatives almost everywhere. The example of @sec:lipf-opening shows that partial derivatives are not enough at one point. We show that they are enough at almost every point.

Let $U \subseteq \mathbb{R}^n$ be open. A map $f \colon U \to \mathbb{R}^N$ is differentiable at $x \in U$ with the derivative $M$, a matrix with $N$ rows and $n$ columns, if
$$ \lim_{y \to x} \frac{|f(y) - f(x) - M(y - x)|}{|y - x|} = 0 . $$ {#eq:lipf-differentiable}
Then $M$ is unique, and we write $Df(x) = M$.

## The theorem

::: theorem thm:lipf-rademacher (Rademacher)
Let $U \subseteq \mathbb{R}^n$ be open, and let $f \colon U \to \mathbb{R}^N$ be Lipschitz on each compact subset of $U$. Then $f$ is differentiable at almost every point of $U$. If $f$ has the constant $L$ on a neighborhood of $x$ and is differentiable at $x$, then $|Df(x)| \le L$.
:::

::: proof
For $U = \mathbb{R}^n$, $N = 1$ and a function that is Lipschitz on all of $\mathbb{R}^n$ this is @prop:phj-rademacher. A map $f = (f_1, \dots, f_N)$ is differentiable at $x$ exactly when all $f_i$ are, and a union of $N$ null sets is a null set. So it is enough to treat a real function on $U$.

Let $\overline{B}(a, 2r) \subset U$. The function $\zeta(y) = \min \big( 1, \max(0, \, 2 - \frac1r |y - a|) \big)$ is $1$ on $B(a, r)$ and $0$ outside $B(a, 2r)$, and it has the constant $\frac1r$. On the compact ball $\overline{B}(a, 2r)$ both $\zeta$ and $f$ are bounded and Lipschitz, so $\zeta f$ is Lipschitz there. We extend $\zeta f$ by $0$. If $y$ is in the ball and $z$ is not, then the segment from $y$ to $z$ contains a point $w$ with $|w - a| = 2r$. There $\zeta f$ is $0$, and $|\zeta f(y) - \zeta f(z)| = |\zeta f(y) - \zeta f(w)|$ is at most a constant times $|y - w| \le |y - z|$. So $\zeta f$ is Lipschitz on $\mathbb{R}^n$, and it is differentiable almost everywhere. On $B(a, r)$ it is equal to $f$.

Countably many balls $B(a, r)$ of this kind cover $U$, for instance those with rational $r$ and with centers whose coordinates are rational. So $f$ is differentiable at almost every point of $U$.

For the bound let $|v| = 1$. Then $|f(x + tv) - f(x)| \le L|t|$ for small $t$. Divide by $|t|$ and let $t \to 0$.
:::

This is **Rademacher's theorem**. For the integrals of the next chapters we also need that the derivative is a measurable function. We show a little more.

::: lemma lem:lipf-borel (The derivative is a Borel function)
Let $f \colon U \to \mathbb{R}^N$ be continuous on the open set $U \subseteq \mathbb{R}^n$. The set $D$ of the points of $U$ at which $f$ is differentiable is a Borel set, and $Df$ is a Borel function on $D$.
:::

::: proof
For a matrix $M$ with rational entries and $j, k \in \mathbb{N}$ let $A(M, j, k)$ be the set of the points $x \in U$ with
$$ |f(y) - f(x) - M(y - x)| \le \tfrac1j |y - x| \qquad \text{for all } y \in U \text{ with } |y - x| < \tfrac1k . $$
This set is closed in $U$. Let $x_i \in A(M, j, k)$ tend to $x \in U$. If $y \in U$ and $|y - x| < \frac1k$, then $|y - x_i| < \frac1k$ for large $i$, and the inequality for $x_i$ passes to the limit, because $f$ is continuous. We claim
$$ D = \bigcap_{j} \bigcup_{k} \bigcup_{M} A(M, j, k) . $$ {#eq:lipf-borel}
If $f$ is differentiable at $x$, choose for each $j$ a rational $M$ with $|M - Df(x)| \le \frac{1}{2j}$. Then $x \in A(M, j, k)$ for large $k$. Conversely let $x$ be in the set on the right, with $M_j$ and $k_j$ for each $j$. For $y$ near $x$ we get $|(M_i - M_j)(y - x)| \le (\frac1i + \frac1j) |y - x|$, so $|M_i - M_j| \le \frac1i + \frac1j$. The matrices $M_j$ have a limit $M$, and $|M - M_j| \le \frac1j$. So the quotient in @eq:lipf-differentiable is at most $\frac2j$ near $x$, for each $j$, and $f$ is differentiable at $x$.

On $D$ the column $i$ of $Df$ is the limit of $k \big( f(x + \frac1k e_i) - f(x) \big)$ for $k \to \infty$. We set the term to $0$ if $x + \frac1k e_i \notin U$. Then each term is a Borel function, and so is the limit.
:::

## A second proof, from Morrey's inequality

The Lipschitz condition bounds the slope everywhere. A weaker condition bounds the slope in the mean. For $1 \le p \le \infty$ let $W_{\mathrm{loc}}^{1,p}(U)$ be the set of the functions that are in $W^{1,p}(V)$ for each open $V$ whose closure is a compact subset of $U$. If $p > n$, then by @thm:esm-morrey such a function is equal almost everywhere to a continuous one. To see this near a point, multiply $u$ by a smooth function with compact support in $U$ that is $1$ near the point. The product is in $W^{1,q}(\mathbb{R}^n)$ for $n < q < \infty$, $q \le p$.

::: theorem thm:lipf-sobolev-differentiable (Sobolev functions with p > n)
Let $U \subseteq \mathbb{R}^n$ be open, let $n < p \le \infty$, and let $u \in W_{\mathrm{loc}}^{1,p}(U)$ be continuous. Then $u$ is differentiable at almost every point of $U$, and its derivative is the weak gradient $\nabla u$ almost everywhere.
:::

::: proof
A function in $W_{\mathrm{loc}}^{1,\infty}(U)$ is in $W_{\mathrm{loc}}^{1,p}(U)$ for each finite $p$, so let $p < \infty$. Write $h = \nabla u$ for one choice of the weak gradient.

*Good points.* At almost every $x \in U$ we have
$$ \lim_{r \to 0} \frac{1}{|B(x, r)|} \int_{B(x, r)} |h(y) - h(x)|^p \, dy = 0 . $$ {#eq:lipf-good-point}
For a vector $q$ with rational coordinates the function $|h - q|^p$ is integrable on compact subsets of $U$. So by @thm:ldiff-lebesgue-differentiation its means over $B(x, r)$ tend to $|h(x) - q|^p$, outside a null set $Z_q$. Let $x$ be outside the union of the countably many sets $Z_q$. Since $|h(y) - h(x)|^p \le 2^{p-1} \big( |h(y) - q|^p + |q - h(x)|^p \big)$, the upper limit of the means in @eq:lipf-good-point is at most $2^p |h(x) - q|^p$. This is as small as we like for a suitable $q$.

*The derivative.* Let $x$ be a good point. Consider the function
$$ w(y) = u(y) - u(x) - h(x) \cdot (y - x) $$
with $w(x) = 0$ and the weak gradient $h - h(x)$. Let $\overline{B}(x, 2\rho) \subset U$, and let $\zeta$ be smooth with compact support in $B(x, 2\rho)$ and $\zeta = 1$ on $B(x, \rho)$. Then $\zeta w \in W^{1,p}(\mathbb{R}^n)$. Let $0 < |y - x| = r \le \frac\rho2$. The ball $B(x, 2r)$ lies in $B(x, \rho)$, where $\zeta w = w$. So Morrey's inequality @eq:esm-morrey gives
$$ |w(y)| = |w(y) - w(x)| \le C \, r^{1 - n/p} \Big( \int_{B(x, 2r)} |h - h(x)|^p \, dz \Big)^{1/p} = C' \, r \Big( \frac{1}{|B(x, 2r)|} \int_{B(x, 2r)} |h - h(x)|^p \, dz \Big)^{1/p} , $$ {#eq:lipf-morrey-remainder}
because $|B(x, 2r)|^{1/p}$ is a constant times $r^{n/p}$. By @eq:lipf-good-point the right side is $r$ times a quantity that tends to $0$. So $u$ is differentiable at $x$ with the derivative $h(x)$.
:::

This gives Rademacher's theorem again, and this time we use no result on Lipschitz functions of several variables. Let $f$ be a real function on $\mathbb{R}^n$ with the constant $L$. On each line parallel to an axis $f$ is absolutely continuous. So the partial derivative $\partial_i f$ exists at almost every point of the line, its absolute value is at most $L$, and we can integrate by parts against a test function (@thm:ldiff-ftc). The set where $\partial_i f$ exists is a Borel set, as in @lem:lipf-borel. By Tonelli's theorem (@thm:fub-tonelli) its complement is a null set, and the function $\partial_i f$ is the weak derivative. So $f \in W_{\mathrm{loc}}^{1,\infty}(\mathbb{R}^n)$, and @thm:lipf-sobolev-differentiable applies.

Where did the step from lines to all directions happen? A point is good for the vector $h$ as a whole: near it $h$ is close to one constant vector in the mean. At the origin of @ex:lipf-slopes this fails, since $\nabla g$ takes the same values on every circle around $0$.

## The limits of the method

The condition $p > n$ is needed.

::: example ex:lipf-poles (The exponent n)
Let $n \ge 2$, and let $\varphi(x) = \log \big( 1 + \log \frac{1}{|x|} \big)$ for $0 < |x| < 1$ and $\varphi(x) = 0$ for $|x| \ge 1$. It tends to infinity at $0$. With $s = 1 + \log \frac1r$ we have $|\nabla \varphi| = \frac{1}{rs}$ for $r = |x| < 1$, and
$$ \int_{\mathbb{R}^n} |\nabla \varphi|^n \, dx = n \omega_n \int_0^1 \frac{r^{n-1} \, dr}{r^n s^n} = n \omega_n \int_1^\infty \frac{ds}{s^n} = \frac{n \omega_n}{n - 1} , $$ {#eq:lipf-pole-energy}
where $\omega_n$ is the measure of the unit ball. For $n = 2$ this is the function of @ex:esb-loglog with the energy $2\pi$. So $\varphi \in W^{1,n}(\mathbb{R}^n)$.

Let $q_1, q_2, \dots$ be the points of $\mathbb{R}^n$ with rational coordinates. The series $u(x) = \sum_j 2^{-j} \varphi(x - q_j)$ converges in $W^{1,n}(\mathbb{R}^n)$. Each term is at least $0$, so $u \ge 2^{-j} \varphi(\cdot - q_j)$ almost everywhere for each $j$. In every ball $u$ is larger than any given number on a set of positive measure. So no function that is equal to $u$ almost everywhere is continuous at any point, and none is differentiable at any point. @exr:lipf-dense-poles has the details for $n = 2$.
:::

For $n = 1$ there is no such example: a function in $W^{1,1}$ of an interval is absolutely continuous.

## The distance function

::: example ex:lipf-distance (The distance from a closed set)
Let $F \subset \mathbb{R}^n$ be closed, $\varnothing \ne F \ne \mathbb{R}^n$, and $d(x) = d(x, F)$. This function has the constant $1$, so it is differentiable at almost every $x$. We can say where.

*Points outside $F$.* Let $x \notin F$. *The function $d$ is differentiable at $x$ if and only if $x$ has exactly one nearest point in $F$.*

Let $d$ be differentiable at $x$, and let $a \in F$ be a nearest point. Let $e = \frac{x - a}{|x - a|}$. For small $t > 0$ we have $d(x - te) = d(x) - t$, because $a$ has this distance from $x - te$ and $d$ has the constant $1$. So $\nabla d(x) \cdot e = 1$, and $|\nabla d(x)| \le 1$. Hence $\nabla d(x) = e$ and $a = x - d(x) \nabla d(x)$. There is only one such point.

Now let $a$ be the only nearest point of $x$, and let $a_y$ be a nearest point of $y$. For $y \to x$ the points $a_y$ are bounded, and each limit of a subsequence is a nearest point of $x$. So $a_y \to a$. Since $d(y) \le |y - a|$ and $d(x) \le |x - a_y|$,
$$ 2 (x - a_y) \cdot (y - x) + |y - x|^2 \le d(y)^2 - d(x)^2 \le 2 (x - a) \cdot (y - x) + |y - x|^2 . $$ {#eq:lipf-distance}
So $d^2$ is differentiable at $x$ with the gradient $2(x - a)$. Since $d(x) > 0$, the root $d$ is differentiable at $x$ too.

*Points of $F$.* At $x \in F$ the function $d \ge 0$ has a minimum. If $d$ is differentiable at $x$, the derivative is $0$. This is the case at almost every point of $F$.

A result on geometry comes for free: the points of $\mathbb{R}^n$ with two or more nearest points in $F$ form a set of measure $0$.
:::

::: check chk:lipf-rademacher
1. Where is $x \mapsto |x|$ on $\mathbb{R}^2$ not differentiable? Take $F = \{0\}$ in @ex:lipf-distance.
2. In the proof of @thm:lipf-sobolev-differentiable, which step fails for $p = n$?
3. Let $f \colon \mathbb{R}^2 \to \mathbb{R}^2$ have the constant $1$. Can $Df(x)$ be the matrix with the rows $(1, 1)$ and $(0, 0)$ at some point?
:::
