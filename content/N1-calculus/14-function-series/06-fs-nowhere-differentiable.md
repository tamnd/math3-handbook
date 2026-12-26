---
title: A continuous function without a derivative
---

The function $|x|$ is continuous and has no derivative at 0. Adding shifted copies, as in $|x| + |x - 1| + |x - 2|$, gives more corners, but finitely many. Until the middle of the nineteenth century many mathematicians believed that a continuous function has a derivative at most points. Weierstrass gave a counterexample in 1872: the sum of a series of cosine waves, faster and smaller at each step. @fig:fs-weierstrass-function shows its partial sums.

::: figure fig:fs-weierstrass-function {fig=n1-weierstrass-function width=1}
Partial sums of Weierstrass's function $W(x) = \sum_{k \ge 0} 2^{-k} \cos(3^k \pi x)$ on $[0, 2]$. (a) The sums of the first 1 (dotted), 2 (dashed) and 3 (solid) terms. Each new term adds three times as many waves at half the height. (b) The sum of the first 6 terms. The remaining terms add up to at most $2^{-6} + 2^{-7} + \cdots = 2^{-5}$, so this graph is within $0.032$ of the graph of $W$.
:::

The M-test with $M_k = 2^{-k}$ shows at once that $W$ is continuous. The proof that it has no derivative is harder (@exr:fs-weierstrass-nowhere). We prove the same result for a function built from a sawtooth instead of a cosine, where the slopes are easy to count. Let $s(x)$ be the distance from $x$ to the nearest integer. So $s(x) = x$ on $[0, \tfrac12]$, $s(x) = 1 - x$ on $[\tfrac12, 1]$, and $s(x + 1) = s(x)$. On each interval $[\tfrac m2, \tfrac{m+1}2]$ with $m$ an integer, $s$ is linear with slope $1$ or $-1$.

::: definition def:fs-takagi (Takagi's function)
**Takagi's function** is
$$ T(x) = \sum_{k=0}^\infty \frac{s(2^k x)}{2^k} , \qquad x \in \mathbb{R} . $$ {#eq:fs-takagi}
:::

::: lean def:fs-takagi
:::

The terms satisfy $0 \le s(2^k x)/2^k \le 2^{-k-1}$, and $\sum_{k \ge 0} 2^{-k-1} = 1$, so the series converges at each $x$ and $0 \le T(x) \le 1$. Each term is continuous, since $|s(x) - s(y)| \le |x - y|$: for each integer $m$, $|x - m| \le |x - y| + |y - m|$, so $s(x) \le |x - y| + s(y)$, and the same with $x$ and $y$ exchanged. By @cor:fs-termwise, $T$ is continuous on each $[a, b]$, so on $\mathbb{R}$. Its graph is in @fig:fs-blancmange.

::: example ex:fs-takagi-values (Values of Takagi's function)
1. $T(0) = 0$, and $T(x + 1) = T(x)$, since $2^k$ is an integer.
2. $T(\tfrac12) = s(\tfrac12) = \tfrac12$, since $2^k \cdot \tfrac12$ is an integer for $k \ge 1$. In the same way $T(\tfrac14) = s(\tfrac14) + \tfrac12 s(\tfrac12) = \tfrac14 + \tfrac14 = \tfrac12$.
3. $T(\tfrac13) = \tfrac23$. For each $k$ the number $2^k$ leaves the remainder 1 or 2 on division by 3, so $s(2^k/3) = \tfrac13$, and $T(\tfrac13) = \tfrac13 \sum_{k \ge 0} 2^{-k} = \tfrac23$. This is the largest value of $T$ [@allaart2012].
:::

::: figure fig:fs-blancmange {fig=n1-blancmange width=1}
Takagi's function. (a) The sums $T_1$, $T_2$ and $T_3$ of the first 1, 2 and 3 terms of @eq:fs-takagi (dashed, dotted, dash-dotted), and $T$ (solid). Each partial sum is a broken line; the corners never stop. (b) $T$ on $[\tfrac14, \tfrac12]$. There $T(\tfrac14 + \tfrac t4) = \tfrac12 + \tfrac14 T(t)$ for $t \in [0, 1]$, so the window holds a copy of the whole graph, a quarter as high, on the dashed line at height $\tfrac12$.
:::

To show that $T$ has no derivative, we compare slopes of chords. A chord of a differentiable function whose ends lie on both sides of $x$ has a slope close to $f'(x)$.

::: lemma lem:fs-straddle (Chords that straddle a point)
Let $f$ be differentiable at $x$, and let $u_n \le x \le v_n$ with $u_n < v_n$ and $v_n - u_n \to 0$. Then
$$ \frac{f(v_n) - f(u_n)}{v_n - u_n} \to f'(x) . $$
:::

::: proof
For $y \ne x$ put $r(y) = \dfrac{f(y) - f(x)}{y - x} - f'(x)$, and put $r(x) = 0$. By @def:derivative, $r(y) \to 0$ as $y \to x$, and $f(y) = f(x) + f'(x)(y - x) + r(y)(y - x)$ for all $y$. Subtract this at $y = u_n$ from this at $y = v_n$ and divide by $v_n - u_n$:
$$ \frac{f(v_n) - f(u_n)}{v_n - u_n} - f'(x) = r(v_n)\frac{v_n - x}{v_n - u_n} + r(u_n)\frac{x - u_n}{v_n - u_n} . $$
Both fractions lie in $[0, 1]$, so the right side has absolute value at most $|r(v_n)| + |r(u_n)|$. Since $|v_n - x| \le v_n - u_n$ and $|x - u_n| \le v_n - u_n$, both $u_n$ and $v_n$ tend to $x$, so $r(u_n) \to 0$ and $r(v_n) \to 0$ by @cor:cont-sequential.
:::

::: lean lem:fs-straddle
:::

::: theorem thm:fs-takagi-nowhere (Takagi's function has no derivative)
Takagi's function $T$ is continuous on $\mathbb{R}$, and it is differentiable at no point of $\mathbb{R}$.
:::

::: proof
Continuity was shown above. Fix $x \in \mathbb{R}$, and for $n \ge 1$ let $j_n$ be the integer with $u_n = j_n/2^n \le x < (j_n + 1)/2^n = v_n$. Let $D_n$ be the slope of $T$ between $u_n$ and $v_n$. By @eq:fs-takagi,
$$ D_n = \frac{T(v_n) - T(u_n)}{2^{-n}} = \sum_{k=0}^\infty 2^{n-k} \big( s(2^k v_n) - s(2^k u_n) \big) . $$
For $k \ge n$ the numbers $2^k u_n$ and $2^k v_n$ are integers, so the term is 0. For $k < n$ the points $2^k u_n$ and $2^k v_n$ are neighbouring multiples of $2^{k-n}$. Each half-integer $\tfrac m2$ is a multiple of $2^{k-n}$, since $n - k \ge 1$, so no half-integer lies strictly between the two points. Hence $s$ is linear on the interval between them, with slope $\pm 1$, and $s(2^k v_n) - s(2^k u_n) = \pm 2^{k-n}$. So
$$ D_n = \sum_{k=0}^{n-1} (\pm 1) , $$
a sum of $n$ terms, each $1$ or $-1$. Such a sum is an even integer when $n$ is even and an odd integer when $n$ is odd. So $D_{n+1} - D_n$ is an odd integer, and $|D_{n+1} - D_n| \ge 1$ for all $n$. The sequence $(D_n)$ is not a Cauchy sequence, so it has no limit. If $T$ had a derivative at $x$, @lem:fs-straddle would give $D_n \to T'(x)$. Hence $T$ has no derivative at $x$.
:::

::: lean thm:fs-takagi-nowhere
:::

For $x = \tfrac13$ the first slopes are $D_1, \dots, D_6 = 1, 0, 1, 0, 1, 0$, and for $x = 0$ they are $D_n = n$. In both cases the chords near $x$ do not settle to one slope. Each window of the graph contains a copy of the whole graph, as in @fig:fs-blancmange (b), so the corners repeat at every scale.

::: pitfall pit:fs-chord-straddle
@lem:fs-straddle needs chords with ends on both sides of $x$. For chords on one side the slopes can fail to tend to $f'(x)$. Let $f(x) = x^2 \sin(1/x)$ for $x \ne 0$ and $f(0) = 0$, with $\sin$ from Chapter 16. Then $|f(x)| \le x^2$ gives $f'(0) = 0$. For $u_n = 1/(2\pi n + \pi/2)$ and $v_n = 1/(2\pi n - \pi/2)$, both positive, $f(u_n) = u_n^2$ and $f(v_n) = -v_n^2$, and the slopes of the chords tend to $-2/\pi$, not to 0 (@exr:fs-one-sided-chords). So in the proof above the points $u_n \le x < v_n$ must straddle $x$.
:::

::: check chk:fs-nowhere-differentiable
1. Compute $T(\tfrac18)$ and $T(\tfrac34)$.
2. Compute the slopes $D_1$, $D_2$ and $D_3$ of the proof for $x = 0$.
3. Why does the M-test show that Weierstrass's function $W$ of @fig:fs-weierstrass-function is continuous?
:::
