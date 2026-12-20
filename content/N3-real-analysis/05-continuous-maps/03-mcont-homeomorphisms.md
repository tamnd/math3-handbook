---
title: Homeomorphisms
---

An isometry keeps all distances, and so it keeps everything that the metric defines. A weaker form of sameness keeps only the open sets. Then the two spaces have the same convergent sequences and the same continuous maps, but distances may change.

::: definition def:mcont-homeomorphism (Homeomorphism)
A **homeomorphism** from $X$ to $Y$ is a bijection $f \colon X \to Y$ such that $f$ and its inverse map $f^{-1} \colon Y \to X$ are both continuous. Two metric spaces are homeomorphic when there is a homeomorphism from one to the other.
:::

::: lean def:mcont-homeomorphism
:::

By @thm:mcont-open-preimage, a bijection $f$ is a homeomorphism exactly when for each $U \subseteq X$ the set $U$ is open in $X$ exactly when $f(U)$ is open in $Y$. Indeed, $f(U)$ is the preimage of $U$ under $f^{-1}$. So a homeomorphism matches the open sets of $X$ with those of $Y$. The inverse of a homeomorphism and the composition of two homeomorphisms are homeomorphisms, by @prop:mcont-composition.

Each isometry from $X$ onto $Y$ is a homeomorphism. Two metrics $d$ and $d'$ on one set are equivalent exactly when the identity map from $(X, d)$ to $(X, d')$ is a homeomorphism, by @cor:mcont-equivalent-metrics.

::: example ex:mcont-line-homeomorphism (An interval and the line)
Any two open intervals $(a, b)$ and $(c, d)$ are homeomorphic, by the affine map $x \mapsto c + (d - c)(x - a)/(b - a)$. The bounded interval $(-1, 1)$ and the line $\mathbb{R}$ are homeomorphic too. The map
$$ h(x) = \frac{x}{1 - |x|} , \qquad x \in (-1, 1) , $$
is continuous and increasing. It tends to $+\infty$ at $1$ and to $-\infty$ at $-1$, so it maps $(-1, 1)$ onto $\mathbb{R}$, as @fig:mcont-line-homeomorphism shows. Its inverse is $y \mapsto y/(1 + |y|)$, which is again continuous. So $h$ is a homeomorphism.
:::

::: figure fig:mcont-line-homeomorphism {fig=n3-mcont-line-homeomorphism width=0.55}
The graph of $h(x) = x/(1 - |x|)$ on $(-1, 1)$. The function is continuous and increasing, and it takes each real value once. Its inverse $y \mapsto y/(1 + |y|)$ is continuous, so $h$ is a homeomorphism from $(-1, 1)$ onto $\mathbb{R}$.
:::

The example shows that a homeomorphism can change much. The interval $(-1, 1)$ is bounded, and $\mathbb{R}$ is not. The line $\mathbb{R}$ is complete, and $(-1, 1)$ is not: the sequence $1 - 1/n$ is a Cauchy sequence of $(-1, 1)$ without a limit, and its image under $h$ is $n - 1$, which is not a Cauchy sequence.

For a real function on an interval, N1 proved that a continuous bijection onto an interval has a continuous inverse (@thm:continuous-inverse). In metric spaces this fails.

::: example ex:mcont-circle-bijection (A continuous bijection that is not a homeomorphism)
Let $S$ be the unit circle of $\mathbb{R}^2$, and let $f(t) = (\cos t, \sin t)$ for $t \in [0, 2\pi)$. The map $f$ is continuous, and it is a bijection from $[0, 2\pi)$ onto $S$. Its inverse is not continuous at the point $(1, 0) = f(0)$. The points $t_n = 2\pi - 1/n$ satisfy $f(t_n) \to f(0)$, as @fig:mcont-circle-bijection shows, while $t_n \to 2\pi$ and not to $0$.
:::

::: figure fig:mcont-circle-bijection {fig=n3-mcont-circle-bijection width=0.95}
The map $f(t) = (\cos t, \sin t)$ wraps the interval $[0, 2\pi)$ once around the circle $S$. The points $t_n$ near $2\pi$ have images close to $f(0)$, while they stay far from $0$. So the inverse map from $S$ to $[0, 2\pi)$ is not continuous at $f(0)$.
:::

## Topological properties

A property that the open sets determine passes from a space to each space homeomorphic to it. Such properties have a name.

::: definition def:mcont-topological-property (Topological property)
A property of metric spaces is a **topological property** when each metric space homeomorphic to a space with the property has the property too.
:::

::: lean def:mcont-topological-property
:::

Being bounded and being complete are not topological properties, by @ex:mcont-line-homeomorphism. Being totally bounded is not one either, since $(-1, 1)$ is totally bounded and $\mathbb{R}$ is not. The next proposition lists properties that are topological.

::: proposition prop:mcont-topological (Properties kept by homeomorphisms)
Let $f \colon X \to Y$ be a homeomorphism. Then:

1. a sequence $x_n$ converges to $x$ in $X$ exactly when $f(x_n)$ converges to $f(x)$ in $Y$;
2. a set $A$ is open, or closed, or dense in $X$ exactly when $f(A)$ is open, or closed, or dense in $Y$, and $f$ maps the closure of $A$ onto the closure of $f(A)$;
3. a point $x$ is isolated in $X$ exactly when $f(x)$ is isolated in $Y$;
4. $X$ is separable exactly when $Y$ is separable;
5. $X$ is compact exactly when $Y$ is compact.
:::

::: proof
1. One direction is @prop:mcont-sequential for $f$, and the other is @prop:mcont-sequential for $f^{-1}$.
2. For open sets, this is the remark after @def:mcont-homeomorphism, and closed sets are the complements of open sets. The closure of $A$ is the set of the limits of sequences of $A$ (@thm:mtop-closure-limits), so part 1 gives $f(\overline{A}) = \overline{f(A)}$. A set is dense when its closure is the whole space, and $f$ is onto.
3. A point $x$ is isolated when $\{ x \}$ is open.
4. A countable dense set of $X$ goes to a countable dense set of $Y$, by part 2, and $f^{-1}$ does the same in the other direction.
5. A space is compact exactly when it is sequentially compact (@thm:cpt-sequential-equivalence). Let $X$ be sequentially compact, and let $(y_n)$ be a sequence of $Y$. A subsequence of $(f^{-1}(y_n))$ converges, and by part 1 the same subsequence of $(y_n)$ converges. The other direction follows in the same way with $f^{-1}$.
:::

::: lean prop:mcont-topological
:::

So $[0, 1]$ and $(0, 1)$ are not homeomorphic, since one is compact and the other is not. The circle $S$ and $[0, 2\pi)$ are not homeomorphic for the same reason, and so no map at all repairs @ex:mcont-circle-bijection. Other pairs need other properties. The intervals $[0, 1)$ and $(0, 1)$ are both separable, not compact and without isolated points. They are not homeomorphic: removing the point $0$ from $[0, 1)$ leaves an interval, while removing any point from $(0, 1)$ leaves two pieces. Chapter 6 makes the word pieces precise, and @exr:mcont-circle-interval uses this idea with the intermediate value theorem.

::: check chk:mcont-homeomorphisms
1. Find a homeomorphism from $(0, 1)$ onto $(1, \infty)$ and one from $\mathbb{R}$ onto $(0, \infty)$.
2. Show that the map $x \mapsto x^3$ is a homeomorphism of $\mathbb{R}$. Deduce that $d(x, y) = |x^3 - y^3|$ is a metric on $\mathbb{R}$ equivalent to $|x - y|$.
3. Show that being finite and being countable are topological properties. Is the property that each ball is a finite set a topological property?
:::
