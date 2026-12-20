---
title: Uniform boundedness
---

A family of continuous functions can be bounded at each point and still be unbounded on each interval near some point. The theorem of Baire limits how this can happen: on a complete space, a family that is bounded at each point is uniformly bounded on some ball. For linear maps one ball is enough to bound the whole family. This is the theorem of Banach and Steinhaus, and it shows that some continuous functions have Fourier series that diverge.

## Bounded at each point, bounded on a ball

::: proposition prop:baire-osgood (Osgood's theorem)
Let $X$ be a nonempty complete metric space, and let $\mathcal{F}$ be a family of continuous functions $X \to \mathbb{R}$ such that $\sup_{f \in \mathcal{F}} |f(x)| < \infty$ for each $x \in X$. Then there are a nonempty open ball $B$ and a number $n$ with $|f(y)| \le n$ for all $f \in \mathcal{F}$ and all $y \in B$. The union of such balls is dense in $X$.
:::

::: proof
For $n \ge 1$ let $A_n = \{ x \in X : |f(x)| \le n \text{ for all } f \in \mathcal{F} \}$. It is the intersection of the closed sets $\{ x : |f(x)| \le n \}$, so it is closed. By the hypothesis each $x$ lies in $A_n$ for some $n$, so $X = \bigcup_n A_n$. By part 3 of @cor:baire-category the set $\bigcup_n \operatorname{int} A_n$ is dense. Each of its points has a ball about it inside some $A_n$, and on that ball all the $|f|$ are at most $n$.
:::

The proposition is due to Osgood, who proved it in 1897 for sequences of continuous functions on an interval [@osgood1897]. As in the theorem of Baire, completeness is needed. The family of @ex:baire-c00 below lives on an incomplete space, and it is bounded at each point but on no ball.

## The theorem of Banach and Steinhaus

For linear maps the bound on one ball spreads to the whole space by the linearity. We use the bounded linear maps and the operator norm of Chapter 7 (@def:nsp-bounded-operator, @def:nsp-operator-norm).

::: theorem thm:baire-uniform-boundedness (Uniform boundedness principle)
Let $V$ be a Banach space, let $W$ be a normed space, and let $(T_i)_{i \in I}$ be a family of bounded linear maps $V \to W$.

1. If $\sup_{i} \lVert T_i x \rVert < \infty$ for each $x \in V$, then $\sup_{i} \lVert T_i \rVert < \infty$.
2. If $\sup_{i} \lVert T_i \rVert = \infty$, then the set of the points $x \in V$ with $\sup_{i} \lVert T_i x \rVert = \infty$ is residual in $V$, and in particular dense.
:::

::: proof
For $n \ge 1$ let $A_n = \{ x \in V : \lVert T_i x \rVert \le n \text{ for all } i \in I \}$. Each function $x \mapsto \lVert T_i x \rVert$ is continuous, since $\big| \lVert T_i x \rVert - \lVert T_i y \rVert \big| \le \lVert T_i \rVert \, \lVert x - y \rVert$. So $A_n$ is closed. We show: if some $A_n$ contains a ball $B(x_0, r)$ with $r > 0$, then $\lVert T_i \rVert \le 2n/r$ for each $i$.

Let $\lVert u \rVert \le 1$ and $0 < s < r$. Then $x_0$ and $x_0 + su$ lie in $B(x_0, r)$, so by the linearity of $T_i$,
$$ s \lVert T_i u \rVert = \lVert T_i(x_0 + su) - T_i x_0 \rVert \le n + n = 2n . $$
So $\lVert T_i u \rVert \le 2n/s$, and with $s \to r$ we get $\lVert T_i u \rVert \le 2n/r$. This bounds $\lVert T_i \rVert$.

1. Under the hypothesis $V = \bigcup_n A_n$, and by @cor:baire-category some $A_n$ has a nonempty interior. So some $A_n$ contains a ball, and $\sup_i \lVert T_i \rVert \le 2n/r$.
2. If the norms are unbounded, no $A_n$ contains a ball. So each closed set $A_n$ has an empty interior, and it is nowhere dense. The points with $\sup_i \lVert T_i x \rVert < \infty$ form the meagre set $\bigcup_n A_n$. Its complement is residual, and dense by @cor:baire-category.
:::

::: lean thm:baire-uniform-boundedness
:::

Banach and Steinhaus called part 2 the principle of the condensation of singularities [@banachsteinhaus1927]. If the norms are unbounded, then the bad points are not rare, but typical.

::: corollary cor:baire-pointwise-limit (Pointwise limits of bounded linear maps)
Let $V$ be a Banach space, $W$ a normed space, and $T_k \colon V \to W$ bounded linear maps such that $T x = \lim_k T_k x$ exists for each $x \in V$. Then $T$ is a bounded linear map, and $\lVert T \rVert \le \sup_k \lVert T_k \rVert < \infty$.
:::

::: proof
The map $T$ is linear, since limits respect sums and multiples. A convergent sequence is bounded, so $\sup_k \lVert T_k x \rVert < \infty$ for each $x$, and $C = \sup_k \lVert T_k \rVert$ is finite by @thm:baire-uniform-boundedness. Then $\lVert T x \rVert = \lim_k \lVert T_k x \rVert \le C \lVert x \rVert$.
:::

::: lean cor:baire-pointwise-limit
:::

The completeness of $V$ is needed.

::: example ex:baire-c00 (A family bounded at each point on an incomplete space)
Let $c_{00}$ be the space of the real sequences with only finitely many nonzero terms, with the sup norm. It is not complete. Let $T_n x = n x_n$, a linear map $c_{00} \to \mathbb{R}$ with $|T_n x| \le n \lVert x \rVert_\infty$. For the sequence $e_n$ with the $n$th term $1$ and the others $0$, $|T_n e_n| = n$, so $\lVert T_n \rVert = n$. For a fixed $x \in c_{00}$, $x_n = 0$ for all large $n$, so $\sup_n |T_n x| < \infty$. The family is bounded at each point, but its norms are unbounded. It is also unbounded on each ball $B(x_0, r)$: for $n$ large, $x_0 + \tfrac{r}{2} e_n$ lies in the ball, and $T_n$ takes the value $\tfrac{nr}{2}$ there.
:::

## A continuous function with a divergent Fourier series

A continuous function $f$ on $[-\pi, \pi]$ has the Fourier coefficients
$$ a_k = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t) \cos kt \, dt , \qquad b_k = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t) \sin kt \, dt , $$
and its Fourier series is $\tfrac{a_0}{2} + \sum_{k \ge 1} (a_k \cos kx + b_k \sin kx)$. Its partial sum at $x = 0$ is
$$ S_n f(0) = \frac{a_0}{2} + \sum_{k=1}^n a_k = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(t) D_n(t) \, dt , \qquad D_n(t) = 1 + 2 \sum_{k=1}^n \cos kt . $$ {#eq:baire-dirichlet-kernel}
The function $D_n$ is the Dirichlet kernel. The identity $2 \cos kt \sin \tfrac{t}{2} = \sin (k + \tfrac12) t - \sin (k - \tfrac12) t$ makes the sum telescope, and gives $D_n(t) = \sin((n + \tfrac12) t)/\sin \tfrac{t}{2}$ for $0 < |t| \le \pi$.

Let $V$ be the space of the continuous functions $f$ on $[-\pi, \pi]$ with $f(-\pi) = f(\pi)$, with the max norm. It is a closed subspace of $C[-\pi, \pi]$, so it is a Banach space. For each $n$ the map $\varphi_n(f) = S_n f(0)$ is linear on $V$.

::: proposition prop:baire-lebesgue-constants (The partial sums at a point)
The linear map $\varphi_n \colon V \to \mathbb{R}$ is bounded, and
$$ \lVert \varphi_n \rVert = \frac{1}{2\pi} \int_{-\pi}^{\pi} |D_n(t)| \, dt \ge \frac{4}{\pi^2} \log(n + 1) . $$ {#eq:baire-lebesgue-constants}
:::

::: proof
Let $L_n = \tfrac{1}{2\pi} \int_{-\pi}^{\pi} |D_n|$. By @eq:baire-dirichlet-kernel, $|\varphi_n(f)| \le L_n \lVert f \rVert_\infty$, so $\lVert \varphi_n \rVert \le L_n$. For the reverse inequality, $D_n$ changes sign at finitely many points, its $2n$ zeros in $[-\pi, \pi]$. Let $g$ be the sign of $D_n$, changed into a continuous function on the intervals of length $2\eta$ about these zeros, where it goes linearly from $-1$ to $1$ or back. Then $g \in V$, since $D_n$ is even, and $\lVert g \rVert_\infty \le 1$. Since $|D_n| \le 2n + 1$, $|\varphi_n(g) - L_n| \le \tfrac{1}{2\pi} \cdot 2n \cdot 2\eta \cdot 2(2n + 1)$, which tends to $0$ as $\eta \to 0$. So $\lVert \varphi_n \rVert \ge L_n$.

For the lower bound, use $\sin \tfrac{t}{2} \le \tfrac{t}{2}$ for $t \in [0, \pi]$, the evenness of $D_n$, and the change $u = (n + \tfrac12) t$:
$$ \int_{-\pi}^{\pi} |D_n| = 2 \int_0^\pi \frac{|\sin (n + \frac12) t|}{\sin \frac{t}{2}} \, dt \ge 4 \int_0^\pi \frac{|\sin (n + \frac12) t|}{t} \, dt = 4 \int_0^{(n + \frac12)\pi} \frac{|\sin u|}{u} \, du . $$
On $[(k - 1)\pi, k\pi]$ the integrand is at least $|\sin u|/(k\pi)$, whose integral is $2/(k\pi)$. Sum over $k = 1, \dots, n$:
$$ \int_{-\pi}^{\pi} |D_n| \ge \frac{8}{\pi} \sum_{k=1}^n \frac1k \ge \frac{8}{\pi} \log(n + 1) , $$
by the comparison of the sum with $\int_1^{n+1} dx/x$. Divide by $2\pi$.
:::

The numbers $L_n$ are the Lebesgue constants. They grow like $\log n$, so $\sup_n \lVert \varphi_n \rVert = \infty$, and part 2 of @thm:baire-uniform-boundedness applies.

::: corollary cor:baire-fourier-divergence (A Fourier series that diverges)
The continuous functions $f$ with $f(-\pi) = f(\pi)$ whose Fourier series has unbounded partial sums at $0$ form a residual set of $V$. In particular there is a continuous function whose Fourier series diverges at $0$.
:::

The proof gives no formula for such a function, but it shows that they are typical. A later volume on Fourier analysis studies when Fourier series converge, and builds such functions by hand.

::: check chk:baire-uniform-boundedness
1. Let $T_n \colon \mathbb{R} \to \mathbb{R}$ be $T_n x = n x$. Is the family bounded at each point?
2. In the proof of @thm:baire-uniform-boundedness, why is $x_0 + su$ in the ball $B(x_0, r)$?
3. Compute $D_1(t)$ and $L_1 = \tfrac{1}{2\pi} \int_{-\pi}^{\pi} |1 + 2 \cos t| \, dt$.
:::
