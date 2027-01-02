---
title: Splitting a function and the extreme points
---

A point $f$ of a convex set is extreme when it is not the midpoint of a segment in the set. In this section we split each $f \in \mathcal{K}$ as a convex combination of two other members of $\mathcal{K}$. The two parts are equal only when $f$ is one of the functions $g_\lambda$. So the functions $g_\lambda$ are the only candidates for extreme points. The splitting comes from the quotient $(f(t) - 1)/(t - 1)$, and Kraus's test gives its properties.

## Extreme points

::: definition def:mmon-extreme (Extreme point) {lean="none: Mathlib has the extreme points of a set as Set.extremePoints, but not the set of operator monotone functions"}
Let $C$ be a convex set in a real vector space. A point $x \in C$ is an extreme point of $C$ when $x = (1 - s)y + sz$ with $y, z \in C$ and $0 < s < 1$ gives $y = z = x$.
:::

The extreme points of a closed triangle are its three corners. A closed disk has all points of its boundary circle as extreme points. An open disk has no extreme point. For $\mathcal{K}$ the vector space is the space of all real functions on $(0, \infty)$.

## The quotient at the point $1$

::: lemma lem:mmon-quotient (The quotient at the point 1) {lean="none: Mathlib has no operator monotone functions as a class"}
Let $f \in \mathcal{K}$. Then $f$ is differentiable at $1$. Put
$$ k(t) = \frac{f(t) - 1}{t - 1} \quad (t \ne 1), \qquad k(1) = f'(1) . $$ {#eq:mmon-quotient}
Then:

1. $0 \le k(t) \le 1$ for all $t > 0$;
2. the function $-k$ is operator monotone on $(0, \infty)$, so $1 - k$ is operator monotone;
3. the function $tk(t)$ is operator monotone on $(0, \infty)$.
:::

::: proof
Step 1: part 1 for $t \ne 1$. Let $t > 1$. By @eq:mmon-band, $1 \le f(t) \le t$, so $0 \le f(t) - 1 \le t - 1$. Let $0 < t < 1$. Then $t \le f(t) \le 1$, so $0 \le 1 - f(t) \le 1 - t$. In both cases $0 \le k(t) \le 1$.

Step 2: the smooth case. Let $f$ have a continuous second derivative. Then $f'(1)$ exists. By @thm:mmon-concave, $h = -f$ is operator convex on $(0, \infty)$. Let $n \ge 1$ and $\lambda_1, \dots, \lambda_n > 0$. Kraus's test, @prop:mmon-kraus, with the center $u = 1$ gives
$$ \bigl[-f[\lambda_i, 1, \lambda_j]\bigr]_{i, j = 1}^n \succeq 0 . $$
We compare these entries with the divided differences of $k$. First, $f[x, 1] = k(x)$ for every $x > 0$, by @def:mmon-divided and @eq:mmon-quotient. For $x \ne y$,
$$ f[x, 1, y] = \frac{f[x, 1] - f[y, 1]}{x - y} = \frac{k(x) - k(y)}{x - y} = k[x, y] . $$
For $x = y$, the definition gives $f[x, 1, x] = k'(x)$. This derivative exists, and it is continuous. For $x \ne 1$ this holds since $k = (f - 1)/(t - 1)$ near $x$. At $x = 1$, part 2 of @lem:mmon-divided gives
$$ k'(a) = f[a, 1, a] = \frac{f'(a)(a - 1) - f(a) + f(1)}{(a - 1)^2} \quad (a \ne 1), \qquad k'(1) = \tfrac12 f''(1) . $$
By @thm:taylor-lagrange with $n = 1$, at the point $a$ and evaluated at $1$, the numerator equals $\tfrac12 f''(\xi_a)(a - 1)^2$ for some $\xi_a$ between $a$ and $1$. So $k'(a) = \tfrac12 f''(\xi_a) \to \tfrac12 f''(1)$ as $a \to 1$, since $f''$ is continuous. So $k$ has a continuous derivative, and
$$ L_{-k}(\lambda_1, \dots, \lambda_n) = \bigl[-f[\lambda_i, 1, \lambda_j]\bigr]_{i, j = 1}^n \succeq 0 . $$
By Loewner's test, @thm:mmon-loewner-matrix, the function $-k$ is monotone of order $n$. This holds for every $n$, so $-k$ is operator monotone. Adding the constant $1$ gives part 2.

For part 3 let $\eta > 0$. The function $k + \eta$ is positive, and $-(k + \eta)$ is operator monotone. So if $0 \prec A \preceq B$, then $0 \prec k(B) + \eta I \preceq k(A) + \eta I$, and part 2 of @prop:psdm-order-rules gives $(k(A) + \eta I)^{-1} \preceq (k(B) + \eta I)^{-1}$. So $1/(k + \eta)$ is a positive operator monotone function on $(0, \infty)$. By part 2 of @prop:mmon-transpose, the function $t/(1/(k(t) + \eta)) = tk(t) + \eta t$ is operator monotone. Let $\eta \to 0$. By part 2 of @lem:mmon-rules, $tk(t)$ is operator monotone.

Part 1 at $t = 1$ follows from Step 1, since $k(1) = f'(1)$ is a limit of values $k(t)$ with $t \ne 1$.

Step 3: the derivative at $1$ in general. Let $f \in \mathcal{K}$ be arbitrary. Take $f_j = f_{\delta_j}$ of @lem:mmon-smooth with $\delta_j = 1/j$. Then $f_j \in \mathcal{K}$ has a continuous second derivative, and $f_j(t) \to f(t)$ for each $t > 0$. Let $k_j$ be the function @eq:mmon-quotient of $f_j$. By Step 2, $k_j$ is nonincreasing and $tk_j(t)$ is nondecreasing. For $0 < t < 1$ this gives
$$ tk_j(t) \le 1 \cdot k_j(1) = f_j'(1) \le k_j(t) , $$
and for $t > 1$ it gives $k_j(t) \le f_j'(1) \le tk_j(t)$. The numbers $f_j'(1)$ lie in $[0, 1]$. By @thm:bolzano-weierstrass, a subsequence $f_{j_i}'(1)$ converges to a number $c \in [0, 1]$. For $t \ne 1$ we have $k_j(t) \to k(t)$, since $f_j(t) \to f(t)$. In the limit along the subsequence,
$$ tk(t) \le c \le k(t) \quad (0 < t < 1), \qquad k(t) \le c \le tk(t) \quad (t > 1) . $$
So $c \le k(t) \le c/t$ for $0 < t < 1$, and $c/t \le k(t) \le c$ for $t > 1$. As $t \to 1$, both bounds tend to $c$. So $k(t) \to c$, which means that $f$ is differentiable at $1$ with $f'(1) = c$.

Step 4: parts 2 and 3 in general. Along the subsequence of Step 3, $k_{j_i}(t) \to k(t)$ for $t \ne 1$, and $k_{j_i}(1) = f_{j_i}'(1) \to c = k(1)$. So $k_{j_i} \to k$ at each point. Each $-k_{j_i}$ and each $tk_{j_i}(t)$ is operator monotone by Step 2. By part 2 of @lem:mmon-rules, so are $-k$ and $tk(t)$. Part 1 for $t = 1$ follows from Step 1 as before.
:::

The identity $f[x, 1, y] = k[x, y]$ is the heart of the proof. The second divided differences of $f$ with the center $1$ are the first divided differences of $k$. So Kraus's test for the concave function $f$ becomes Loewner's test for $-k$.

::: example ex:mmon-root-quotient (The quotient for the square root)
For $f(t) = \sqrt t$,
$$ k(t) = \frac{\sqrt t - 1}{t - 1} = \frac{1}{1 + \sqrt t} , \qquad k(1) = \tfrac12 = f'(1) . $$
The function $-k(t) = -1/(1 + \sqrt t)$ is operator monotone, as part 2 of @lem:mmon-quotient says. Here we see it directly: $1 + \sqrt t$ is operator monotone and positive, and $-1/t$ is operator monotone on $(0, \infty)$. Part 5 of @lem:mmon-rules gives the composite. Also $tk(t) = t/(1 + \sqrt t)$, and $1 - k(t) = \sqrt t/(1 + \sqrt t)$.
:::

## The splitting

For $f \in \mathcal{K}$ and the function $k$ of @eq:mmon-quotient we have $f(t) - 1 = (t - 1)k(t)$ for all $t > 0$. So
$$ f(t) = \bigl(1 - k(t)\bigr) + tk(t) . $$ {#eq:mmon-split}
Both terms are operator monotone by @lem:mmon-quotient, and both are at least $0$. At $t = 1$ they have the values $1 - f'(1)$ and $f'(1)$.

::: theorem thm:mmon-extreme (Extreme points of $\mathcal{K}$) {lean="none: Mathlib has the Krein-Milman theorem, but no operator monotone functions"}
Let $f \in \mathcal{K}$, and put $c = f'(1)$. Then $0 \le c \le 1$.

1. If $c = 0$, then $f = 1$. If $c = 1$, then $f(t) = t$.
2. If $0 < c < 1$, then the functions
$$ f_1(t) = \frac{1 - k(t)}{1 - c} , \qquad f_2(t) = \frac{tk(t)}{c} $$
lie in $\mathcal{K}$, and $f = (1 - c)f_1 + cf_2$.
3. If $f$ is an extreme point of $\mathcal{K}$, then $f = g_c$, where $g_c(t) = t/(c + (1 - c)t)$.
:::

::: proof
By part 1 of @lem:mmon-quotient, $c = k(1)$ lies in $[0, 1]$.

Part 1. Let $c = 0$. The function $k$ is nonincreasing and at least $0$, so $k(t) = 0$ for $t \ge 1$. The function $tk(t)$ is nondecreasing and at least $0$, so $tk(t) \le 1 \cdot k(1) = 0$ for $t < 1$. So $k = 0$, and $f = 1$ by @eq:mmon-split.

Let $c = 1$. By part 5 of @prop:mmon-normalized-bounds, the function $h(t) = t/f(t)$ lies in $\mathcal{K}$. It is differentiable at $1$, with $h'(1) = \bigl(f(1) - f'(1)\bigr)/f(1)^2 = 0$. By the case $c = 0$, applied to $h$, we get $h = 1$. So $f(t) = t$.

Part 2. Let $0 < c < 1$. The functions $1 - k$ and $tk(t)$ are operator monotone and at least $0$ by @lem:mmon-quotient. Their values at $1$ are $1 - c > 0$ and $c > 0$. By @lem:mmon-zero, neither function has a zero, so both are positive. So $f_1$ and $f_2$ are positive operator monotone functions with $f_1(1) = f_2(1) = 1$, and they lie in $\mathcal{K}$. By @eq:mmon-split, $(1 - c)f_1 + cf_2 = (1 - k) + tk = f$.

Part 3. Let $f$ be extreme. If $c = 0$, then $f = 1 = g_0$, and if $c = 1$, then $f = t = g_1$. Let $0 < c < 1$. Part 2 writes $f$ as a convex combination of $f_1$ and $f_2$ with the weight $c \in (0, 1)$. Since $f$ is extreme, $f_2 = f$, so $tk(t) = cf(t)$ for all $t$. For $t \ne 1$ this says
$$ \frac{t(f(t) - 1)}{t - 1} = cf(t) , \qquad \text{so} \qquad f(t)\bigl(t - c(t - 1)\bigr) = t . $$
The factor $t - c(t - 1) = c + (1 - c)t$ is positive, so $f(t) = t/(c + (1 - c)t) = g_c(t)$. At $t = 1$ both sides are $1$.
:::

The theorem does not say that each $g_\lambda$ is extreme. That is true, and @exr:mmon-unique proves it. The proof of Loewner's theorem in @sec:mmon-loewner needs only the direction of the theorem.

::: example ex:mmon-split-examples (Two splittings)
For $f(t) = \sqrt t$ we have $c = \tfrac12$ and $k(t) = 1/(1 + \sqrt t)$, by @ex:mmon-root-quotient. The splitting is
$$ \sqrt t = \frac12\cdot\frac{2\sqrt t}{1 + \sqrt t} + \frac12\cdot\frac{2t}{1 + \sqrt t} . $$
Both parts lie in $\mathcal{K}$, and they are different. So $\sqrt t$ is not an extreme point of $\mathcal{K}$.

For $f = g_\lambda$ with $0 < \lambda < 1$ we have
$$ g_\lambda(t) - 1 = \frac{t - \lambda - (1 - \lambda)t}{\lambda + (1 - \lambda)t} = \frac{\lambda(t - 1)}{\lambda + (1 - \lambda)t} , \qquad k(t) = \frac{\lambda}{\lambda + (1 - \lambda)t} . $$
So $c = k(1) = \lambda$, and
$$ 1 - k(t) = \frac{(1 - \lambda)t}{\lambda + (1 - \lambda)t} = (1 - \lambda)g_\lambda(t) , \qquad tk(t) = \lambda g_\lambda(t) . $$
So $f_1 = f_2 = g_\lambda$: the splitting of $g_\lambda$ gives $g_\lambda$ twice.
:::

@fig:mmon-extreme shows the extreme points $g_\lambda$ and the measure of the square root, which @sec:mmon-loewner computes.

::: figure fig:mmon-extreme {fig=a17-mmon-extreme width=0.95}
Left: the functions $g_\lambda(t) = t/(\lambda + (1 - \lambda)t)$ on $[0, 4]$ for $\lambda = 0, \tfrac18, \tfrac14, \tfrac12, \tfrac34, 1$. The case $\lambda = 0$ is the constant $1$, the case $\lambda = 1$ is the line $t$, and all graphs pass through $(1, 1)$. Each $g_\lambda$ with $0 < \lambda < 1$ tends to $1/(1 - \lambda)$ as $t \to \infty$. Right: the integrator $\alpha(\lambda) = (2/\pi)\arcsin\sqrt\lambda$ of the square root from @ex:mmon-root-measure, on $[0, 1]$. It grows fast near both ends, so the square root gives much weight to $g_\lambda$ with $\lambda$ near $0$ and near $1$.
:::

::: check chk:mmon-splitting
1. Compute $k$, $c$, $f_1$ and $f_2$ for $f(t) = \tfrac12(1 + t)$. Is $\tfrac12(1 + t)$ an extreme point of $\mathcal{K}$?
2. Let $f \in \mathcal{K}$ and $h(t) = t/f(t)$. Show that $h'(1) = 1 - f'(1)$.
3. Show that the point $(0, 0)$ is an extreme point of the closed square $[0, 1]^2$, and that $(\tfrac12, 0)$ is not.
:::
