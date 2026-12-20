---
title: Normed spaces
---

Most metrics of Chapter 1 have one form. On $\mathbb{R}^n$, on $\ell^1$, $\ell^2$ and $\ell^\infty$ and on $B(X)$, the distance from $x$ to $y$ is the length of the difference $x - y$. To speak of a difference we need an addition and a subtraction of points, and to speak of a length we need a rule for it.

A real [vector space]{.idx} is a set $V$ with an addition $x + y$ and a multiplication $cx$ by real numbers $c$, which obey the rules of the vectors of $\mathbb{R}^n$. The addition is associative and commutative, there is a zero vector $0$ with $x + 0 = x$, and each $x$ has a negative $-x$ with $x + (-x) = 0$. The multiplication satisfies $c(x + y) = cx + cy$, $(c + c')x = cx + c'x$, $c(c'x) = (cc')x$ and $1x = x$. The real functions on a set $X$ form a vector space, with the sum $(f + g)(x) = f(x) + g(x)$ and the multiple $(cf)(x) = c f(x)$. So do the real sequences, which are the functions on $\{ 1, 2, 3, \dots \}$. A subset of a vector space that contains $0$ and is closed under sums and multiples is a vector space with the same operations, a [subspace]{.idx}.

::: definition def:nsp-normed-space (Normed space)
A [norm]{.idx} on a real vector space $V$ is a function $x \mapsto \lVert x \rVert$ from $V$ to $\mathbb{R}$ with these three properties, for all $x, y \in V$ and $c \in \mathbb{R}$:

1. $\lVert x \rVert \ge 0$, and $\lVert x \rVert = 0$ only for $x = 0$;
2. $\lVert c x \rVert = |c| \, \lVert x \rVert$;
3. $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$.

A vector space with a norm is a **normed space**.
:::

::: lean def:nsp-normed-space
:::

The third property is the triangle inequality. The second gives $\lVert 0 \rVert = 0$ and $\lVert -x \rVert = \lVert x \rVert$.

::: proposition prop:nsp-norm-metric (The metric of a norm)
Let $V$ be a normed space. Then $d(x, y) = \lVert x - y \rVert$ is a metric on $V$. For all $x, y, z \in V$ and $c \in \mathbb{R}$,
$$ d(x + z, y + z) = d(x, y) , \qquad d(cx, cy) = |c| \, d(x, y) , \qquad \big| \lVert x \rVert - \lVert y \rVert \big| \le \lVert x - y \rVert . $$
:::

::: proof
The first property of the norm gives $d(x, y) \ge 0$, with equality only for $x = y$. Since $y - x = (-1)(x - y)$, the second property gives symmetry. Since $x - z = (x - y) + (y - z)$, the third gives the triangle inequality. The two rules for $d$ follow from $(x + z) - (y + z) = x - y$ and $cx - cy = c(x - y)$. Finally $\lVert x \rVert \le \lVert x - y \rVert + \lVert y \rVert$, and the same with $x$ and $y$ exchanged.
:::

::: lean prop:nsp-norm-metric
:::

So each normed space is a metric space, and all the notions of Chapters 2 to 6 apply to it: open sets, limits, Cauchy sequences, compact sets. A sequence $x_n$ converges to $x$ exactly when $\lVert x_n - x \rVert \to 0$. The last inequality of the proposition says that the norm is a Lipschitz function with the constant $1$.

::: example ex:nsp-normed-spaces (Normed spaces of sequences and functions)
1. The space $\mathbb{R}^n$ with $\lVert x \rVert_1 = \sum |x_k|$, with $\lVert x \rVert_2 = (\sum x_k^2)^{1/2}$ or with $\lVert x \rVert_\infty = \max |x_k|$.
2. The spaces $\ell^1$, $\ell^2$ and $\ell^\infty$ with the norms of @def:ms-sequence-spaces, and $\ell^p$ for $1 \le p \le \infty$ with the norm of @exr:ms-lp-spaces. The triangle inequality for the norm shows that a sum of two sequences of $\ell^p$ lies in $\ell^p$, so $\ell^p$ is a subspace of the space of all sequences.
3. The space $B(X)$ of the bounded functions on a set $X$, with $\lVert f \rVert_\infty = \sup_X |f|$ (@thm:ms-uniform-distance).
4. Let $K$ be a compact metric space. Each continuous $f \colon K \to \mathbb{R}$ is bounded, by @thm:mcont-extreme-value, and sums and multiples of continuous functions are continuous. So the continuous functions form a subspace $C(K)$ of $B(K)$, with the norm $\lVert f \rVert_\infty = \max_K |f|$. For $K = [a, b]$ this is the space $C[a, b]$.
5. The space $C[a, b]$ with the norm $\lVert f \rVert_1 = \int_a^b |f|$, whose metric is the $L^1$ distance of @prop:ms-l1-distance.
6. The sequences that tend to $0$ form a subspace $c_0$ of $\ell^\infty$. The sequences with only finitely many terms other than $0$ form a smaller subspace $c_{00}$. Both carry the norm $\lVert \cdot \rVert_\infty$.
7. The functions on $[a, b]$ with a continuous derivative form a vector space $C^1[a, b]$. It carries the sup norm, and also the norm $\lVert f \rVert_{C^1} = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$.
:::

Not every metric on a vector space comes from a norm. The metric of a norm grows with the factor $|c|$ under $x \mapsto cx$, by @prop:nsp-norm-metric. The discrete metric on $\mathbb{R}$ has $d(2, 0) = 1 = d(1, 0)$, so it comes from no norm. Neither does the bounded metric $|x - y|/(1 + |x - y|)$ of @exr:ms-truncated-metric, whose values stay below $1$.

The operations of a normed space are continuous maps. This allows us to pass to the limit in sums and multiples.

::: proposition prop:nsp-operations (The operations are continuous)
Let $V$ be a normed space. If $x_n \to x$ and $y_n \to y$ in $V$, and $c_n \to c$ in $\mathbb{R}$, then $x_n + y_n \to x + y$ and $c_n x_n \to c x$. The closure of a subspace of $V$ is a subspace.
:::

::: proof
The triangle inequality gives $\lVert (x_n + y_n) - (x + y) \rVert \le \lVert x_n - x \rVert + \lVert y_n - y \rVert \to 0$. For the multiples,
$$ \lVert c_n x_n - c x \rVert \le |c_n| \, \lVert x_n - x \rVert + |c_n - c| \, \lVert x \rVert . $$
The numbers $|c_n|$ are bounded, so the right side tends to $0$. Let $W$ be a subspace and let $x, y$ lie in its closure. By @thm:mtop-closure-limits there are $x_n \to x$ and $y_n \to y$ with $x_n, y_n \in W$. Then $x_n + y_n \in W$ and $c x_n \in W$ tend to $x + y$ and $c x$, which therefore lie in the closure.
:::

::: lean prop:nsp-operations
:::

## Balls and equivalent norms

In a normed space each ball is a copy of the unit ball. The map $y \mapsto x + r y$ sends $B(0, 1)$ onto $B(x, r)$, by the two rules of @prop:nsp-norm-metric. The unit ball also contains the segment between any two of its points: if $\lVert x \rVert, \lVert y \rVert < 1$ and $0 \le t \le 1$, then
$$ \lVert t x + (1 - t) y \rVert \le t \lVert x \rVert + (1 - t) \lVert y \rVert < 1 . $$
So the shape of the unit ball holds all the information of the norm. @fig:nsp-unit-balls-sequences shows the points of the closed unit balls of $\ell^1$, $\ell^2$ and $\ell^\infty$ with only two terms other than $0$.

::: figure fig:nsp-unit-balls-sequences {fig=n3-nsp-unit-balls-sequences width=0.45}
The sequences $(x_1, x_2, 0, 0, \dots)$ in the closed unit balls of $\ell^1$ (the diamond), $\ell^2$ (the disc) and $\ell^\infty$ (the square). The balls are nested, since $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1$.
:::

Two norms on one space can give the same convergent sequences even when their balls differ, as the three norms of $\mathbb{R}^n$ do.

::: definition def:nsp-equivalent-norms (Equivalent norms)
Two norms $\lVert \cdot \rVert$ and $\lVert \cdot \rVert'$ on a vector space $V$ are [equivalent norms]{.idx} when there are constants $a, b > 0$ with
$$ a \lVert x \rVert \le \lVert x \rVert' \le b \lVert x \rVert \quad \text{for all } x \in V . $$
:::

::: lean def:nsp-equivalent-norms
:::

For equivalent norms the identity map of $V$ is a Lipschitz map in both directions. So the two norms give the same open sets, by @prop:mtop-equivalent-same-open, and the same convergent sequences and Cauchy sequences. In particular $V$ is complete for one norm exactly when it is complete for the other. On $\mathbb{R}^n$ the inequalities $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1 \le n \lVert x \rVert_\infty$ show that the three norms are equivalent, and @sec:nsp-finite-dim proves that all norms on $\mathbb{R}^n$ are equivalent.

On spaces of functions this fails. On $C[0, 1]$ we have $\lVert f \rVert_1 \le \lVert f \rVert_\infty$, but for $f_n(x) = x^n$,
$$ \lVert f_n \rVert_1 = \frac{1}{n + 1} \to 0 , \qquad \lVert f_n \rVert_\infty = 1 . $$
So no constant $b$ gives $\lVert f \rVert_\infty \le b \lVert f \rVert_1$, and the two norms are not equivalent. The sequence $f_n$ tends to $0$ for one norm and not for the other. Chapter 3 found the same difference in completeness: $C[0, 1]$ is complete with $\lVert \cdot \rVert_\infty$ (@cor:cmpl-continuous-functions) and not with $\lVert \cdot \rVert_1$ (@prop:cmpl-l1-incomplete).

::: check chk:nsp-normed
1. Compute $\lVert f \rVert_\infty$ and $\lVert f \rVert_1$ for $f(x) = x - x^2$ on $[0, 1]$.
2. Is $\lVert x \rVert = |x_1|$ a norm on $\mathbb{R}^2$? Is $\lVert x \rVert = |x_1| + 2|x_2|$?
3. Show that $c_{00}$ is not a closed set of $\ell^\infty$. Use the sequences $(1, \tfrac12, \dots, \tfrac1n, 0, 0, \dots)$.
:::
