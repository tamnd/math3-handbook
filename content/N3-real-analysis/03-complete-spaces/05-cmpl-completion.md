---
title: The completion
---

The space $\mathbb{Q}$ is not complete, but it sits inside the complete space $\mathbb{R}$, and each real number is a limit of rational numbers. This section shows that each metric space sits in a complete space in the same way, and that the larger space is unique up to an isometry.

::: definition def:cmpl-completion (Completion)
A **completion** of a metric space $X$ is a complete metric space $\widehat{X}$ together with an isometric embedding $\iota \colon X \to \widehat{X}$ whose image $\iota(X)$ is dense in $\widehat{X}$.
:::

::: lean def:cmpl-completion
:::

So $\mathbb{R}$, with the inclusion of $\mathbb{Q}$, is a completion of $\mathbb{Q}$. More generally, if $X$ is a subset of a complete space $Y$, then the closure $\overline{X}$ is complete by @thm:cmpl-closed-subspace, and $X$ is dense in it. So $\overline{X}$ with the inclusion is a completion of $X$. This gives the completions of $(0, 1)$, which is $[0, 1]$, and of $\{ 1/n : n \ge 1 \}$, which is the same set with the point $0$ added. A complete space is its own completion.

When no larger complete space is at hand, we build one. The idea comes from @fig:cmpl-opening: a gap of $X$ is known by the Cauchy sequences that close in on it. Two Cauchy sequences close in on the same gap when the distance between their terms tends to $0$, as for the two sequences of @fig:cmpl-completion-classes. So we take as new points the classes of Cauchy sequences, with two sequences in one class when their distance tends to $0$.

::: figure fig:cmpl-completion-classes {fig=n3-cmpl-completion-classes width=1}
Two Cauchy sequences of rational numbers against $n$: the approximations $a_n$ of $\sqrt 2$ from below, drawn as dots, and $b_n = a_n + 10^{1-n}$ from above, drawn as rings. The gap $b_n - a_n$ tends to $0$, so the two sequences are equivalent. From $n = 3$ on, the dot and the ring overlap at this scale. In the completion of $\mathbb{Q}$ both stand for one point, the number $\sqrt 2$.
:::

## The construction

Let $(X, d)$ be a metric space, and let $\mathcal{C}$ be the set of the Cauchy sequences in $X$. We need one lemma.

::: lemma lem:cmpl-distance-limit (Distances of Cauchy sequences)
If $(x_n)$ and $(y_n)$ are Cauchy sequences in $X$, then the real numbers $d(x_n, y_n)$ form a Cauchy sequence, so they have a limit.
:::

::: proof
By the reverse triangle inequality (@prop:ms-reverse-triangle), used twice,
$$ |d(x_m, y_m) - d(x_n, y_n)| \le |d(x_m, y_m) - d(x_n, y_m)| + |d(x_n, y_m) - d(x_n, y_n)| \le d(x_m, x_n) + d(y_m, y_n) . $$
The right side is less than $\varepsilon$ for $m$ and $n$ large. So $(d(x_n, y_n))$ is a Cauchy sequence of real numbers, and it converges by the Cauchy criterion.
:::

::: lean lem:cmpl-distance-limit
:::

On $\mathcal{C}$ define the relation $(x_n) \sim (y_n)$ when $d(x_n, y_n) \to 0$. It is reflexive and symmetric, and it is transitive by the triangle inequality $d(x_n, z_n) \le d(x_n, y_n) + d(y_n, z_n)$. So it is an equivalence relation (@def:equivalence-relation). Let $\widehat{X} = \mathcal{C}/{\sim}$ be the quotient set (@def:quotient-set), and write $[x_n]$ for the class of $(x_n)$. For two classes put
$$ \widehat{d}\big([x_n], [y_n]\big) = \lim_{n \to \infty} d(x_n, y_n) . $$ {#eq:cmpl-completion-metric}
The limit exists by @lem:cmpl-distance-limit. It does not depend on the sequences chosen in the classes: if $(x'_n) \sim (x_n)$, then $|d(x'_n, y_n) - d(x_n, y_n)| \le d(x'_n, x_n) \to 0$, and the same holds in the second place. So $\widehat{d}$ is a well defined function on pairs of classes, in the sense of @prop:well-defined-quotient-map. Finally, let $\iota(x)$ be the class of the constant sequence $x, x, x, \dots$.

::: theorem thm:cmpl-completion-exists (Existence and uniqueness of the completion)
Let $X$ be a metric space.

1. The function $\widehat{d}$ is a metric on $\widehat{X}$, and $(\widehat{X}, \widehat{d})$ with the map $\iota$ is a completion of $X$.
2. If $(Y, j)$ is a second completion of $X$, then there is exactly one isometry $\varphi$ from $\widehat{X}$ onto $Y$ with $\varphi \circ \iota = j$.
:::

::: proof
We prove part 1. The rules of a metric for $\widehat{d}$ follow from those of $d$ by taking limits: $\widehat{d} \ge 0$, it is symmetric, and the triangle inequality holds for the terms and so for the limits. If $\widehat{d}([x_n], [y_n]) = 0$, then $d(x_n, y_n) \to 0$, so the two classes are equal. The map $\iota$ is an isometric embedding, since $\widehat{d}(\iota(x), \iota(y)) = \lim d(x, y) = d(x, y)$.

The image of $\iota$ is dense. Let $\xi = [x_n]$ and $\varepsilon > 0$, and choose $N$ with $d(x_m, x_n) < \varepsilon$ for $m, n \ge N$. For $m \ge N$,
$$ \widehat{d}(\iota(x_m), \xi) = \lim_{n \to \infty} d(x_m, x_n) \le \varepsilon . $$ {#eq:cmpl-iota-limit}
So the ball of radius $2\varepsilon$ about $\xi$ meets $\iota(X)$, and in fact $\iota(x_m) \to \xi$ in $\widehat{X}$.

The space $\widehat{X}$ is complete. Let $(\xi_k)$ be a Cauchy sequence of $\widehat{X}$. Since $\iota(X)$ is dense, we can choose $x_k \in X$ with $\widehat{d}(\iota(x_k), \xi_k) < 1/k$. Then
$$ d(x_k, x_l) = \widehat{d}(\iota(x_k), \iota(x_l)) < \tfrac1k + \widehat{d}(\xi_k, \xi_l) + \tfrac1l , $$
so $(x_k)$ is a Cauchy sequence of $X$. Let $\xi$ be its class. By @eq:cmpl-iota-limit, $\iota(x_k) \to \xi$, and so $\widehat{d}(\xi_k, \xi) < 1/k + \widehat{d}(\iota(x_k), \xi) \to 0$. So $\xi_k \to \xi$.

Part 2 follows from the extension theorem of the next section, and we prove it there.
:::

::: lean thm:cmpl-completion-exists
:::

The proof shows what the new points are. The class $\xi = [x_n]$ is the limit in $\widehat{X}$ of the points $\iota(x_n)$, so each Cauchy sequence of $X$ converges in $\widehat{X}$ to the class it defines. The space $X$ is complete exactly when $\iota$ is onto, that is, when each class contains a constant sequence.

::: example ex:cmpl-completions (Completions)
1. The completion of $(0, 1)$ with the usual metric is $[0, 1]$. The new points are $0$, the class of $(1/n)$, and $1$, the class of $(1 - 1/n)$.
2. The completion of $\mathbb{R}$ with the metric $|\arctan x - \arctan y|$ adds two points, the classes of $(n)$ and of $(-n)$. The map $x \mapsto \arctan x$ is an isometric embedding of this space onto the dense subset $(-\tfrac{\pi}{2}, \tfrac{\pi}{2})$ of the complete space $[-\tfrac{\pi}{2}, \tfrac{\pi}{2}]$, which is therefore a completion.
3. The polynomials on $[a, b]$ with the uniform distance are dense in the complete space $C[a, b]$ by the Weierstrass approximation theorem (@thm:weierstrass-approximation). So their completion is $C[a, b]$.
4. The completion of $C[0, 1]$ with the $L^1$ distance is a new space. Chapter 13 identifies its points with classes of integrable functions.
:::

The construction gives $\widehat{X}$ as a set of classes of sequences, which is far from the picture of a space with its gaps filled. Part 2 of the theorem shows that the picture is all that matters: any two completions agree up to an isometry that fixes the copies of $X$. In practice one finds a completion by finding a complete space in which $X$ sits as a dense subset, as in the examples, and the construction is needed only to know that one exists.

::: check chk:cmpl-completion
1. Find a completion of $\mathbb{Q} \cap [0, 1]$, and of the set $\{ 2^{-n} : n \ge 0 \}$ with the usual distance.
2. In the construction, show that $\iota(x) = \iota(y)$ only for $x = y$.
3. Let $(x_n)$ be a Cauchy sequence of $X$ and $(x_{n_k})$ a subsequence. Show that $[x_{n_k}] = [x_n]$.
:::
