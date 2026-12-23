---
title: Quotients and complements
---

In the plane with the norm $\lVert (a, b) \rVert_\infty = \max(|a|, |b|)$, let $M$ be the line through $(1, 1)$. The classes of the [[quotient-space|quotient space]] $\mathbb{R}^2 / M$ are the lines $a - b = c$ parallel to $M$. How long is such a line? A natural answer is its distance from $M$. The distance from $(a, b)$ to the point $(t, t)$ is $\max(|a - t|, |b - t|)$, and it is least for $t = (a + b)/2$, where it equals $|a - b|/2$. So the line $a - b = c$ gets the length $|c|/2$. @fig:bsp-quotient shows these lines. The class of $(2, 0)$ is the line $a - b = 2$, with length $1$. The point of this line nearest to $0$, that is of least norm, is $(2, 0) - (1, 1) = (1, -1)$, a corner of the unit ball.

::: figure fig:bsp-quotient {fig=n7-bsp-quotient width=0.5}
The line $M$ through $(1, 1)$ and the unit square of the max norm. The lines $a - b = c$ for $c = \pm 1, \pm 2$ are classes of $\mathbb{R}^2/M$, marked with their quotient norms $\frac12$ and $1$. The class of $(2, 0)$ touches the unit square at the corner $(1, -1)$, so its norm is $1$.
:::

## The quotient norm

::: definition def:bsp-quotient-norm (Quotient norm)
Let $M$ be a closed subspace of a normed space $X$, and let $[x] = x + M$ be the class of $x$ in the quotient space $X/M$ (@def:quo-quotient-space). The **quotient norm** of $[x]$ is
$$ \lVert [x] \rVert = \inf_{m \in M} \lVert x - m \rVert , $$
the distance from $x$ to $M$. The quotient map is $\pi \colon X \to X/M$, $\pi x = [x]$.
:::

::: lean def:bsp-quotient-norm
:::

The infimum does not depend on the choice of $x$ in its class, since $x + M = x' + M$ gives the same set of differences. It is a norm. For $\lambda \ne 0$, $\lVert \lambda x - m \rVert = |\lambda| \, \lVert x - m/\lambda \rVert$, and $m/\lambda$ runs over $M$ with $m$. For the triangle inequality, $\lVert x + y - (m + m') \rVert \le \lVert x - m \rVert + \lVert y - m' \rVert$; take the infimum over $m$ and then over $m'$. If $\lVert [x] \rVert = 0$, then $x$ is a limit of points of $M$, so $x \in M$ because $M$ is closed, and $[x] = 0$. This is the step that needs $M$ closed. Taking $m = 0$ gives $\lVert \pi x \rVert \le \lVert x \rVert$, so $\pi$ is bounded with $\lVert \pi \rVert \le 1$.

::: theorem thm:bsp-quotient-banach (Quotients of Banach spaces)
Let $X$ be a Banach space and $M$ a closed subspace. Then $X/M$ with the quotient norm is a Banach space.
:::

::: lean thm:bsp-quotient-banach
:::

The proof uses the test of @thm:nsp-absolute-series. Let $\sum \lVert \xi_k \rVert$ converge in $X/M$. By the definition of an infimum, each class $\xi_k$ has a member $x_k$ with $\lVert x_k \rVert < \lVert \xi_k \rVert + 2^{-k}$. Then $\sum x_k$ converges absolutely in $X$, so it has a sum $x$. Since $\pi$ is linear and bounded, $\sum \xi_k = \pi x$. @exr:bsp-quotient-proof asks for the details.

::: example ex:bsp-quotient-c01 (Functions modulo their zeros at $0$)
In $X = C[0, 1]$ let $M = \{ f : f(0) = 0 \}$. It is closed, since $|f(0)| \le \lVert f \rVert_\infty$. For $g \in M$, $\lVert f - g \rVert_\infty \ge |f(0) - g(0)| = |f(0)|$, and $g = f - f(0)$ gives equality. So $\lVert [f] \rVert = |f(0)|$, and the map $[f] \mapsto f(0)$ is a linear bijection from $X/M$ onto $\mathbb{R}$ that keeps the norm.
:::

For a line $M$ through $0$ and a vector $v$ in $\mathbb{R}^n$, the quotient norm of $[x]$ is the least value of the convex function $t \mapsto \lVert x - t v \rVert_p$. If $|t| \, \lVert v \rVert > 2 \lVert x \rVert$, then $\lVert x - t v \rVert > \lVert x \rVert$, the value at $t = 0$. So the least value lies in $[-T, T]$ with $T = 2 \lVert x \rVert / \lVert v \rVert$, and a golden section search finds it.

::: algorithm alg:bsp-quotient (The quotient norm modulo a line)
1. given $x$, $v \ne 0$ in $\mathbb{R}^n$ and $p$; let $g(t) = \lVert x - t v \rVert_p$
2. let $T = 2 \lVert x \rVert_p / \lVert v \rVert_p$, $a = -T$, $b = T$ and $r = (\sqrt5 - 1)/2$
3. while $b - a$ is not small
4. | let $c = b - r(b - a)$ and $d = a + r(b - a)$
5. | if $g(c) \le g(d)$, let $b = d$; else let $a = c$
6. return $g((a + b)/2)$
:::

```go file=examples/N7/normspace/normspace.go region=quotient
T := 2 * PNorm(x, p) / PNorm(v, p)
a, b := -T, T
r := (math.Sqrt(5) - 1) / 2
for b-a > 1e-12*(1+T) {
    c, d := b-r*(b-a), a+r*(b-a)
    if g(c) <= g(d) {
        b = d
    } else {
        a = c
    }
}
return g((a + b) / 2)
```

For convex $g$, if $g(c) \le g(d)$ then a least point lies in $[a, d]$, so each step keeps one. The tests find $1$, $\sqrt2$ and $2$ for the class of $(2, 0)$ modulo the line through $(1, 1)$, with $p = \infty$, $2$ and $1$.

## Complemented subspaces

In linear algebra, each subspace $M$ has a complement $N$, with $M \cap N = \{0\}$ and $M + N = X$. In a Banach space we want $N$ closed too.

::: definition def:bsp-complemented (Complemented subspace)
A closed subspace $M$ of a Banach space $X$ is **complemented** if there is a closed subspace $N$ with $M \cap N = \{0\}$ and $M + N = X$.
:::

::: lean def:bsp-complemented
:::

A bounded linear map $P \colon X \to X$ with $P^2 = P$ is a bounded [[projection-operator|projection]]. If its range is $M$, then $M$ is complemented. Indeed, the kernel $N$ of $P$ is closed, $x = Px + (x - Px)$ with $x - Px \in N$, and $x \in M \cap N$ gives $x = Px = 0$. Section 5.6 proves the converse with the closed graph theorem.

The map $P f = f - f(0)$ is a bounded projection of $C[0, 1]$ onto the subspace $M$ of @ex:bsp-quotient-c01, with the constants as kernel. In the same way $P x = x - (\lim x_n) \mathbf{1}$, with $\mathbf{1} = (1, 1, \ldots)$, projects $c$ onto $c_0$. In both cases $X/M$ has dimension $1$, and this is the general pattern.

::: proposition prop:bsp-finite-codim (Finite codimension)
Let $M$ be a closed subspace of a Banach space $X$ with $X/M$ of finite dimension $n$. Then $M$ is complemented.
:::

::: proof
Take a basis $\xi_1, \dots, \xi_n$ of $X/M$ and points $x_k \in X$ with $\pi x_k = \xi_k$. Write each $\xi \in X/M$ as $\xi = \sum_k c_k(\xi) \xi_k$. The coordinate maps $c_k$ are linear on a space of finite dimension, so they are bounded (@cor:nsp-finite-dim). So $Q x = \sum_k c_k(\pi x) \, x_k$ is a bounded linear map with $\pi Q x = \pi x$. Let $P = I - Q$. Then $\pi P x = 0$, so $P x \in M$. For $m \in M$, $\pi m = 0$ gives $Q m = 0$ and $P m = m$. So $P$ is a bounded projection with range $M$.
:::

::: lean prop:bsp-finite-codim
:::

::: example ex:bsp-codim-two (Functions that vanish at both ends)
In $X = C[0, 1]$ let $M = \{ f : f(0) = f(1) = 0 \}$. The map $f \mapsto (f(0), f(1))$ is linear from $X$ onto $\mathbb{R}^2$ with kernel $M$, so $X/M$ has dimension $2$. The proof above, with $x_1(t) = 1 - t$ and $x_2(t) = t$, gives $Q f(t) = f(0) (1 - t) + f(1) t$, the line through the end points of the graph of $f$, and the projection $P f = f - Q f$ onto $M$. Each value $Q f(t)$ lies between $f(0)$ and $f(1)$, so
$$ \lVert Q f \rVert_\infty = \max(|f(0)|, |f(1)|) \le \lVert f \rVert_\infty , \qquad \lVert P \rVert \le 2 . $$
For $q(x) = 1 - 8x(1 - x)$ of @ex:bsp-quadratics, $Q q = 1$ and $P q(\frac12) = -2$, while $\lVert q \rVert_\infty = 1$. So $\lVert P \rVert = 2$. Each $g \in M$ has $\lVert f - g \rVert_\infty \ge |f(0)|$ and $\lVert f - g \rVert_\infty \ge |f(1)|$, and $g = P f$ gives $f - g = Q f$. So the quotient norm is $\lVert [f] \rVert = \max(|f(0)|, |f(1)|)$.
:::

Chapter 4 proves that a subspace of finite dimension is complemented too. Not every closed subspace is complemented: Section 5.6 states Phillips's theorem that $c_0$ is not complemented in $\ell^\infty$.

::: check chk:bsp-quotient
1. In the plane with $\lVert \cdot \rVert_1$, find the norm of the class of $(2, 0)$ modulo the line through $(1, 1)$.
2. Show that $P x = x - (\lim x_n) \mathbf{1}$ has $\lVert P \rVert = 2$ on $c$.
3. Why must $M$ be closed in @def:bsp-quotient-norm?
:::
