---
title: Cauchy completeness
---

The point $\sqrt 2$ is missing from $\mathbb{Q}$. But the rational numbers know the distance $|x - \sqrt 2|$ from each $x$ to the gap. By the Yoneda lemma a point is known by its distances. So which functions on a space $X$ look like the distances to a point, and is there always such a point?

## Adjoint pairs

A point $p$ of a Lawvere metric space $X$ gives two functions, the distance $f(x) = d(x, p)$ *to* $p$ and the distance $g(y) = d(p, y)$ *from* $p$. The triangle inequality gives $f(x) \le d(x, y) + f(y)$ and $g(y) \le g(x) + d(x, y)$. It also gives $d(x, y) \le f(x) + g(y)$, for the trip over $p$. And there is a point with $g(x) + f(x) = 0$, the point $p$ itself. In the last rule we allow that $p$ is missing.

::: definition def:enrc-adjoint-pair (Adjoint pair)
Let $X$ be a Lawvere metric space. An *adjoint pair* on $X$ consists of functions $f, g \colon X \to [0, \infty]$ with, for all $x$ and $y$ in $X$,
$$ f(x) \le d(x, y) + f(y) , \qquad g(y) \le g(x) + d(x, y) , $$ {#eq:enrc-modules}
$$ d(x, y) \le f(x) + g(y) , \qquad \inf_{x \in X} \bigl( g(x) + f(x) \bigr) = 0 . $$ {#eq:enrc-pair}
A point $p$ *represents* the pair if $f(x) = d(x, p)$ and $g(x) = d(p, x)$ for all $x$.
:::

The name comes from modules. By @eq:enrc-modules, $g$ is an enriched functor $X \to [0, \infty]$ and $f$ is one on $X^{\mathrm{op}}$. In the words of Section 8.6 they are two profunctors between $X$ and a point. The first rule of @eq:enrc-pair is the counit of an adjunction. The second is the unit, a morphism from $0$ to the coend $\inf (g + f)$.

::: definition def:enrc-cauchy-complete (Cauchy complete)
A Lawvere metric space is a **Cauchy complete category** over $[0, \infty]$ if each adjoint pair on it is represented by a point.
:::

::: example ex:enrc-root-two (The gap at $\sqrt 2$)
On $\mathbb{Q}$ with $|x - y|$ let $f(x) = g(x) = |x - \sqrt 2|$. The rules @eq:enrc-modules and the first rule of @eq:enrc-pair are triangle inequalities in $\mathbb{R}$. The infimum of $2 |x - \sqrt 2|$ over $\mathbb{Q}$ is $0$. For $x = 1.41$ the value is already less than $0.009$. So $(f, g)$ is an adjoint pair. A point $p$ that represents it would have $f(p) = 0$, and no rational number does (@fig:enrc-cauchy).
:::

::: figure fig:enrc-cauchy {fig=f14-enrc-cauchy width=0.9}
The function $f(x) = g(x) = |x - \sqrt 2|$ on the rational numbers. The large dots are the points $1$, $1.5$, $1.4$, $1.42$ and $1.41$, the small ones some more fractions. The ring marks the gap. At the right the part near the gap, enlarged.
:::

In this example $f = g$. This fails without symmetry: on $\mathbb{Q}$ with $d(x, y) = (y - x)^+$ the gap at $\sqrt 2$ has $f(x) = (\sqrt 2 - x)^+$ and $g(x) = (x - \sqrt 2)^+$.

## Pairs are the points of the completion

::: theorem thm:enrc-cauchy (Adjoint pairs and the completion)
Let $X$ be a metric space (@def:ms-metric-space) and $\widehat X$ its completion (@def:cmpl-completion). We treat $X$ as a subset of $\widehat X$, and $d$ is the metric of $\widehat X$.

1. For each $p \in \widehat X$ the functions $f_p(x) = g_p(x) = d(x, p)$ on $X$ form an adjoint pair. Different points $p$ give different pairs.
2. Let $(f, g)$ be an adjoint pair on $X$. Then there are points $x_n$ in $X$ with $f(x_n) + g(x_n) \to 0$. Each such sequence is a Cauchy sequence, and its limit $p$ in $\widehat X$ satisfies $f = f_p$ and $g = g_p$.
3. So $p \mapsto (f_p, g_p)$ is a bijection from $\widehat X$ to the adjoint pairs on $X$. The space $X$ is complete exactly if it is a Cauchy complete category over $[0, \infty]$.
:::

::: proof
*Part 1.* By the triangle inequality and the symmetry of $\widehat X$ we have $d(x, p) \le d(x, y) + d(y, p)$, $d(y, p) \le d(x, p) + d(x, y)$ and $d(x, y) \le d(x, p) + d(y, p)$. The set $X$ is dense in $\widehat X$, so there are $x_n$ in $X$ with $d(x_n, p) \to 0$, and $\inf (g_p + f_p) = 0$. Let $f_p = f_q$. For the same $x_n$ we get $d(x_n, q) = f_q(x_n) = f_p(x_n) = d(x_n, p) \to 0$. So the sequence converges to $p$ and to $q$, and $p = q$.

*Part 2.* The infimum in @eq:enrc-pair is $0$, so for each $n \ge 1$ there is a point $x_n$ with $g(x_n) + f(x_n) < 1/n$. Now take any sequence with $f(x_n) + g(x_n) \to 0$. Both functions are at least $0$, so $f(x_n) \to 0$ and $g(x_n) \to 0$. By the first rule of @eq:enrc-pair we have $d(x_m, x_n) \le f(x_m) + g(x_n)$, and this is less than any given $\varepsilon > 0$ for large $m$ and $n$. So $(x_n)$ is a Cauchy sequence (@def:cmpl-cauchy), and it has a limit $p$ in the complete space $\widehat X$. Let $x$ be a point of $X$. For all large $n$ the values $f(x_n)$ and $g(x_n)$ are finite, and we have $d(x, x_n) - g(x_n) \le f(x)$ by @eq:enrc-pair and $f(x) \le d(x, x_n) + f(x_n)$ by @eq:enrc-modules. For $n \to \infty$ both sides tend to $d(x, p)$, so $f(x) = d(x, p)$. In the same way $d(x_n, x) - f(x_n) \le g(x) \le g(x_n) + d(x_n, x)$ gives $g(x) = d(x, p)$.

*Part 3.* By part 2 each pair comes from a point, and by part 1 from only one. If $X$ is complete, then it is closed in $\widehat X$ (@thm:cmpl-closed-subspace) and dense, so $X = \widehat X$, and each pair is represented by a point of $X$. Conversely, let each pair be represented by a point of $X$. For $p \in \widehat X$ the pair $(f_p, g_p)$ is represented by some $q \in X$, so $f_p = f_q$, and $p = q$ by part 1. So $X = \widehat X$ is complete.
:::

The words "each adjoint pair comes from a point" make sense for each base. This is how Lawvere made completeness a notion of category theory [@lawvere1973, Section 3].

## Other bases

Let $\mathcal{V}$ be closed and symmetric with all small limits and colimits. An adjoint pair on a small $\mathcal{A}$ consists of $\mathcal{V}$-functors $f \colon \mathcal{A}^{\mathrm{op}} \to \mathcal{V}$ and $g \colon \mathcal{A} \to \mathcal{V}$ with two morphisms and the two triangle identities. The morphisms are a counit $f(x) \otimes g(y) \to \mathcal{A}(x, y)$, natural in $x$ and $y$, and a unit from $I$ to the coend of $g \otimes f$. $\mathcal{A}$ is Cauchy complete if each pair is isomorphic to $\mathcal{A}(-, p)$, $\mathcal{A}(p, -)$ for some $p$. For $\mathcal{V} = \mathsf{Set}$ this says that all idempotents of $\mathcal{A}$ split. Section 8.6 has the proof.

The Go package `enriched` checks the rules of @def:enrc-adjoint-pair on finitely many points, with the minimum in place of the infimum.

::: check chk:enrc-cauchy
1. The function $f(x) = |x - \sqrt 2| + 1$ satisfies the first rule of @eq:enrc-modules on $\mathbb{Q}$. Is there a $g$ such that $(f, g)$ is an adjoint pair?
2. Show that each adjoint pair on a finite Lawvere metric space is represented by a point.
:::
