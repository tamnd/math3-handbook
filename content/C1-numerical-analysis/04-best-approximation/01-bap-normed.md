---
title: Best approximation in a normed space
---

Which straight line is closest to $e^{x}$ on $[-1, 1]$? The question has no answer until we say how to measure the distance between two functions. @fig:bap-norms shows the errors of three lines, each the best one for a different norm.

::: figure fig:bap-norms {fig=c1-bap-norms width=0.9}
The errors $e^{x} - p(x)$ on $[-1, 1]$ of three lines $p$. The first is the best line in the max norm, $1.2643 + 1.1752 x$ (accent, labelled $\infty$). The other two are the best line in the 2-norm, $\sinh 1 + (3/e) x$ (labelled 2), and the best line in the 1-norm, $1.1276 + 1.0422 x$ (dashed, labelled 1). The largest errors are $0.2788$, $0.4394$ and $0.5485$. The dots mark the three points where the first error reaches $\pm 0.2788$.
:::

The max norm line has the smallest largest error. The least squares line has the smallest integral of the squared error, and the third line has the smallest integral of $\lvert e^{x} - p \rvert$, $0.2660$ against $0.2766$ for the least squares line. Each line wins in its own norm and loses in the others.

## Three norms on C[a, b]

On the space $C[a, b]$ of continuous real functions we use three norms:
$$ \lVert f \rVert_1 = \int_a^b \lvert f(x) \rvert \, dx , \qquad \lVert f \rVert_2 = \Bigl( \int_a^b f(x)^2 \, dx \Bigr)^{1/2} , \qquad \lVert f \rVert_\infty = \max_{a \le x \le b} \lvert f(x) \rvert . $$ {#eq:bap-norms}
Each satisfies the axioms of a [[norm]] (@def:rn-norm); for the 2-norm the triangle inequality is the Cauchy-Schwarz inequality of the inner product $\langle f, g \rangle = \int_a^b f g \, dx$. The max norm is the [[uniform-norm|uniform norm]] of N1. The Cauchy-Schwarz inequality and the bound $\lvert f \rvert \le \lVert f \rVert_\infty$ give
$$ \lVert f \rVert_1 \le \sqrt{b - a} \, \lVert f \rVert_2 \le (b - a) \lVert f \rVert_\infty . $$
There is no inequality the other way. A non-example: the tent function of height 1 on an interval of length $\varepsilon$ has $\lVert f \rVert_\infty = 1$ and $\lVert f \rVert_1 = \varepsilon/2$. So on the infinite-dimensional space $C[a, b]$ the three norms are not equivalent, in contrast to @thm:norms-equivalent on $\mathbb{R}^{m}$. A small error in the 2-norm allows a large error at some points.

## The best approximation

::: definition def:bap-best (Best approximation)
Let $V$ be a normed space, let $W$ be a linear subspace of $V$ and let $f \in V$. The distance from $f$ to $W$ is $\operatorname{dist}(f, W) = \inf_{w \in W} \lVert f - w \rVert$. An element $w^* \in W$ with $\lVert f - w^* \rVert = \operatorname{dist}(f, W)$ is a **best approximation from a subspace** $W$ to $f$. For $V = C[a, b]$ with the max norm and $W = \mathcal{P}_n$ we write
$$ E_n(f) = \min_{p \in \mathcal{P}_n} \lVert f - p \rVert_\infty . $$
:::

::: lean def:bap-best
:::

Since $\mathcal{P}_n \subseteq \mathcal{P}_{n + 1}$, the numbers $E_n(f)$ decrease as $n$ grows. By the Weierstrass approximation theorem (@thm:weierstrass-approximation) they tend to $0$ for each continuous $f$. The theorem says nothing about the rate; @sec:bap-series relates it to the smoothness of $f$. That the minimum in the definition of $E_n(f)$ is attained is the content of the next theorem.

::: theorem thm:bap-existence (Existence of a best approximation)
Let $W$ be a finite-dimensional subspace of a normed space $V$. Then each $f \in V$ has a best approximation from $W$.
:::

::: proof
Let $\varphi_1, \dots, \varphi_m$ be a basis of $W$ and put $\nu(c) = \lVert c_1 \varphi_1 + \dots + c_m \varphi_m \rVert$ for $c \in \mathbb{R}^{m}$. Since the $\varphi_i$ are independent, $\nu$ is a norm on $\mathbb{R}^{m}$, so it is equivalent to the Euclidean norm (@thm:norms-equivalent). The function $g(c) = \lVert f - \sum c_i \varphi_i \rVert$ satisfies $\lvert g(c) - g(d) \rvert \le \nu(c - d)$, so it is continuous. The set $K = \{ c : \nu(c) \le 2 \lVert f \rVert \}$ is closed, and bounded by the equivalence of norms, so it is compact (@thm:heine-borel). Thus $g$ takes a least value on $K$ at some $c^*$. For $c \notin K$,
$$ g(c) \ge \nu(c) - \lVert f \rVert > \lVert f \rVert = g(0) \ge g(c^*) , $$
since $0 \in K$. So $c^*$ gives the least value on all of $\mathbb{R}^{m}$.
:::

::: lean thm:bap-existence
:::

The proof uses the finite dimension in one place: closed bounded sets are compact. Without it the theorem fails; there are closed infinite-dimensional subspaces with no nearest point to some $f$.

## Uniqueness

In an inner product space the answer is unique, and it is the orthogonal projection.

::: proposition prop:bap-unique-2-norm (Uniqueness in the 2-norm)
Let $V$ be an inner product space and $W$ a finite-dimensional subspace. Then each $f \in V$ has exactly one best approximation $w^*$ from $W$. It is the [[orthogonal-projection|orthogonal projection]] of $f$ on $W$, so $\langle f - w^*, w \rangle = 0$ for all $w \in W$.
:::

::: proof
Let $w_1$ and $w_2$ be best approximations, with $\lVert f - w_1 \rVert = \lVert f - w_2 \rVert = d$. The parallelogram law for $u = f - w_1$ and $v = f - w_2$ gives
$$ \Bigl\lVert f - \frac{w_1 + w_2}{2} \Bigr\rVert^2 = \frac{2 \lVert u \rVert^2 + 2 \lVert v \rVert^2 - \lVert u - v \rVert^2}{4} = d^2 - \frac{\lVert w_1 - w_2 \rVert^2}{4} . $$
Since $(w_1 + w_2)/2 \in W$, the left side is at least $d^2$, so $w_1 = w_2$. By Gram-Schmidt $W$ has an orthonormal basis, so the projection exists, and by @thm:best-approximation it is nearer to $f$ than every other point of $W$.
:::

::: lean prop:bap-unique-2-norm
:::

For the line of @fig:bap-norms, the conditions $\langle e^{x} - a - bx, 1 \rangle = 0$ and $\langle e^{x} - a - bx, x \rangle = 0$ on $[-1, 1]$ give $2a = e - e^{-1}$ and $\frac{2}{3} b = 2 e^{-1}$, so $a = \sinh 1 = 1.1752$ and $b = 3/e = 1.1036$.

In the 1-norm and the max norm uniqueness can fail. Take $f = 1$ on $[-1, 1]$ and $W = \operatorname{span}\{x\}$. For $\lvert c \rvert \le 1$ the function $1 - cx$ is nonnegative, so
$$ \lVert 1 - cx \rVert_1 = \int_{-1}^{1} (1 - cx) \, dx = 2 , $$
while for $\lvert c \rvert > 1$ the integral of $\lvert 1 - cx \rvert$ is larger than that of $1 - cx$, so larger than 2. Every $cx$ with $\lvert c \rvert \le 1$ is a best approximation. An exercise gives a similar example for the max norm with the same $W$.

What goes wrong is that $x$ vanishes inside the interval. A subspace $W \subseteq C[a, b]$ of dimension $m$ satisfies the Haar condition if each nonzero $w \in W$ has at most $m - 1$ zeros in $[a, b]$. The space $\mathcal{P}_n$ satisfies it with $m = n + 1$; $\operatorname{span}\{x\}$ on $[-1, 1]$ does not. A. Haar proved in 1918 that best approximations in the max norm from $W$ are unique for every $f$ exactly when $W$ satisfies the Haar condition [@haar1918]. For $\mathcal{P}_n$, @sec:bap-minimax proves the uniqueness directly.

::: pitfall pit:bap-not-projection
In the max norm the best approximation is not a projection, and it is not linear in $f$: the best line for $f + g$ is not the sum of the best lines for $f$ and $g$. There are no normal equations to solve. @sec:bap-minimax gives an iteration instead.
:::

::: check chk:bap-normed
1. Compute $\lVert x \rVert_1$, $\lVert x \rVert_2$ and $\lVert x \rVert_\infty$ on $[-1, 1]$, and check the chain of inequalities above.
2. Why does the proof of @thm:bap-existence fail if $W$ is not finite-dimensional?
3. Find the best approximation of $x^2$ from $\operatorname{span}\{1\}$ on $[-1, 1]$ in the 2-norm.
:::
