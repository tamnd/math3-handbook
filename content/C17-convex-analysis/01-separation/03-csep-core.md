---
title: Interior points without a topology
---

@thm:csep-separation needs an open set. A convex set can look interior along each line through a point and still have no interior point. This section finds when the two notions agree, and what replaces them.

## The algebraic interior

In $\mathbb{R}^2$ take the square $Q = [0, 1]^2$ and the point $a = (\frac12, \frac12)$. Along each line through $a$, a small segment around $a$ lies in $Q$. The point $(\frac12, 0)$ of the edge fails this for the direction $(0, -1)$.

::: definition def:csep-core (Algebraic interior) {lean="none: Mathlib has no algebraic interior"}
Let $A$ be a subset of a real vector space $X$. A point $a \in A$ lies in the **algebraic interior** $\operatorname{core} A$ of $A$ if for each $x \in X$ there is a $\delta > 0$ with $a + t x \in A$ for $0 \le t \le \delta$.
:::

The definition uses no topology. In a topological vector space each interior point of $A$ lies in $\operatorname{core} A$, since $t \mapsto a + t x$ is continuous. For a convex set $A$ in $\mathbb{R}^n$ the two notions agree, since the convex hull of points $a \pm \delta e_i$ of $A$ contains a ball around $a$ (@fig:csep-core).

::: figure fig:csep-core {fig=c17-csep-core width=0.7}
A convex set $C$ with a point $a$ of its algebraic interior. Each ray from $a$ stays in $C$ for a while, and the solid parts show the first segments. At the point $b$ on the flat edge the upward ray leaves $C$ at once.
:::

A convex set with a point $a$ of its core has two more properties. For $a' \in A$ and $0 < \lambda \le 1$, the point $\lambda a + (1 - \lambda) a'$ lies in $\operatorname{core} A$: if $a + t x \in A$ for $0 \le t \le \delta$, then $\lambda a + (1 - \lambda) a' + \lambda t x \in A$ for the same $t$. And the set $A - a$ is absorbing, so its Minkowski functional $p$ is finite and sublinear (@prop:hahn-gauge).

::: theorem thm:csep-core (Core and interior in a Banach space) {lean="none: Mathlib has no algebraic interior of a set"}
Let $C$ be a closed convex subset of a Banach space $X$. Then $\operatorname{core} C = \operatorname{int} C$.
:::

::: proof
Each interior point lies in the core. Conversely let $a \in \operatorname{core} C$. After a translation we can let $a = 0$. For each $x \in X$ some $t > 0$ has $t x \in C$, so $x \in n C$ for each integer $n \ge 1/t$, by convexity and $0 \in C$. Thus $X = \bigcup_{n \ge 1} n C$, and each $n C$ is closed. The space $X$ is complete, so some $n C$ has an interior point by @cor:baire-category. So $C$ has an interior point $c$, with a ball $B(c, r) \subseteq C$.

As $0 \in \operatorname{core} C$, the point $-\lambda c$ lies in $C$ for some $\lambda > 0$. By convexity $C$ contains
$$ \frac{\lambda}{1 + \lambda} B(c, r) + \frac{1}{1 + \lambda} (-\lambda c) = B\Bigl( 0, \frac{\lambda r}{1 + \lambda} \Bigr) . $$
So $0 \in \operatorname{int} C$.
:::

Both hypotheses are necessary. Without closedness, the set $\{ x : \lvert \varphi(x) \rvert \le 1 \}$ for a discontinuous linear functional $\varphi$ has $0$ in its core and no interior point (@exr:csep-discontinuous). Without completeness, take $X = c_{00}$ with the norm $\lVert x \rVert_\infty$ and
$$ C = \{ x \in c_{00} : \lvert x_n \rvert \le 1/n \text{ for each } n \} . $$
The set $C$ is convex, and it is closed, since each coordinate is a continuous functional. For $x \in c_{00}$ with $x_n = 0$ for $n > m$, the point $t x$ lies in $C$ when $t \, n \lvert x_n \rvert \le 1$ for $n \le m$. So $0 \in \operatorname{core} C$. But $C$ has no interior point. For $c \in C$ and $r > 0$, choose $n > 2/r$ with $c_n = 0$. Then $c + \frac{r}{2} e_n$ lies in the ball $B(c, r)$ and not in $C$.

## Separation with the algebraic interior

::: theorem thm:csep-core-separation (Separation with the algebraic interior) {lean="none: Mathlib has no algebraic interior"}
Let $A$ and $B$ be nonempty convex subsets of a real vector space $X$, with $\operatorname{core} A \ne \emptyset$ and $\operatorname{core} A \cap B = \emptyset$. Then there are a nonzero linear functional $f$ on $X$ and an $\alpha \in \mathbb{R}$ with
$$ f(a) \le \alpha \le f(b) \qquad (a \in A , \ b \in B) , $$
and $f(a) < \alpha$ for each $a \in \operatorname{core} A$.
:::

::: proof
Fix $a_0 \in \operatorname{core} A$, and let $p$ be the Minkowski functional of $A - a_0$. We claim $\operatorname{core} A = a_0 + \{ x : p(x) < 1 \}$. If $a_0 + x \in \operatorname{core} A$, then $a_0 + (1 + \delta) x \in A$ for some $\delta > 0$, so $p(x) < 1$. If $p(x) < 1$, then $x \in t (A - a_0)$ for some $t < 1$, so $a_0 + x = (1 - t) a_0 + t a$ with $a \in A$, and this point lies in $\operatorname{core} A$ by the property above.

So $\operatorname{core} A$ is convex. It is also equal to its own core: if $p(x) < 1$, then $p(x + t v) \le p(x) + t p(v) < 1$ for small $t > 0$. Fix $b_0 \in B$, put $z_0 = b_0 - a_0$, and let $D = \operatorname{core} A - B + z_0$. Then $D$ is convex, each point of $D$ lies in $\operatorname{core} D$, and $0 \in D$. Also $z_0 \notin D$, since $\operatorname{core} A \cap B = \emptyset$.

Let $q$ be the Minkowski functional of $D$. As in the proof of @thm:csep-separation, $D = \{ x : q(x) < 1 \}$, now with the core in place of the interior. So $q(z_0) \ge 1$, and @thm:hahn-dominated gives a linear $f \le q$ with $f(z_0) = 1$. For $a \in \operatorname{core} A$ and $b \in B$ we get $f(a) - f(b) + 1 < 1$. Let $\alpha = \inf_B f$, so $f \le \alpha$ on $\operatorname{core} A$.

For $a \in A$ the points $\lambda a_0 + (1 - \lambda) a$ with $0 < \lambda \le 1$ lie in $\operatorname{core} A$. Let $\lambda \to 0$ to get $f(a) \le \alpha$. Finally, for $a \in \operatorname{core} A$ we have $a + t z_0 \in \operatorname{core} A$ for small $t > 0$, so $f(a) + t \le \alpha$, and $f(a) < \alpha$.
:::

The functional $f$ need not be continuous. If $X$ is a normed space and $A$ has an interior point $a$ with $B(a, r) \subseteq A$, then $f(a + z) \le \alpha$ for $\lVert z \rVert < r$. So $f(z) \le (\alpha - f(a)) / r$ on the unit ball, and $f$ is continuous. By @thm:csep-core this holds when $X$ is a Banach space and $A$ is closed with $\operatorname{core} A \ne \emptyset$.

::: example ex:csep-last-entry (A convex set without a separating functional)
In $c_{00}$ let $A$ be the set of the $x \ne 0$ whose last nonzero entry is positive. Then $A$ is convex, $0 \notin A$, and no nonzero linear functional separates $A$ from $\{ 0 \}$.
:::

::: proof
Let $x, y \in A$ have their last nonzero entries at $m$ and $m'$, with $m \le m'$, and let $0 < \lambda < 1$. If $m < m'$, then entry $m'$ of $\lambda x + (1 - \lambda) y$ is $(1 - \lambda) y_{m'} > 0$. If $m = m'$, this entry is $\lambda x_m + (1 - \lambda) y_m > 0$. In both cases the later entries vanish, so $\lambda x + (1 - \lambda) y \in A$.

Let $f$ be linear with $f(a) \ge 0$ for each $a \in A$. For $x \in c_{00}$ choose $m$ beyond the last nonzero entry of $x$. For $t > 0$ both $x + t e_m$ and $-x + t e_m$ lie in $A$. So $f(x) + t f(e_m) \ge 0$ and $-f(x) + t f(e_m) \ge 0$, and $t \to 0$ gives $f(x) = 0$. The inequality $f(a) \le 0$ on $A$ gives $f = 0$ in the same way.
:::

The example does not contradict @thm:csep-core-separation, since $\operatorname{core} A$ is empty. For $a \in A$ with its last nonzero entry at $m$, the points $a - t e_{m+1}$ with $t > 0$ are not in $A$.

## The quasi-relative interior

Many convex sets of analysis have an empty core. In $\ell^2$ the cone $\ell^2_+$ of the sequences with $x_n \ge 0$ has no interior point: for $x \in \ell^2_+$ and $r > 0$, some $n$ has $x_n < r$, so $x - r e_n \notin \ell^2_+$. The cone is closed and $\ell^2$ is complete, so its core is empty too (@thm:csep-core). A weaker notion of interior keeps the separation property.

::: definition def:csep-quasi-relative-interior (Quasi-relative interior) {lean="none: Mathlib has no quasi-relative interior"}
Let $A$ be a convex subset of a locally convex space $X$. A point $x \in A$ lies in the **quasi-relative interior** $\operatorname{qri} A$ if the closure of the cone $\{ t (a - x) : t \ge 0 , \ a \in A \}$ is a linear subspace of $X$.
:::

::: proposition prop:csep-quasi-relative-interior (Points outside the quasi-relative interior) {lean="none: Mathlib has no quasi-relative interior"}
Let $A$ be a convex subset of a locally convex space $X$, and let $x \in A$. Then $x \notin \operatorname{qri} A$ exactly when there is an $f \in X^*$ with $f(x) = \sup_A f$ that is not constant on $A$.
:::

::: proof
Let $K$ be the closure of the cone of $A - x$. It is a closed convex cone. First let $f$ be as in the statement. Then $f(a - x) \le 0$ for $a \in A$, so $f \le 0$ on the cone and on $K$. If $K$ were a subspace, then $f \le 0$ on $K$ and on $-K = K$ would give $f = 0$ on $K$, and $f$ would be constant on $A$.

Conversely let $K$ not be a subspace. A convex cone $K$ with $K = -K$ is a subspace, so some $z \in K$ has $-z \notin K$. Part 2 of @thm:csep-separation separates the point $-z$ from $K$: some $f \in X^*$ has $f(-z) > \sup_K f$. As $K$ is a cone that contains $0$, $\sup_K f = 0$. So $f \le 0$ on $K$, and $f(z) < 0$. The first fact gives $f(a) \le f(x)$ for $a \in A$, so $f(x) = \sup_A f$. If $f$ were constant on $A$, then $f$ would vanish on the cone of $A - x$ and on its closure $K$, against $f(z) < 0$.
:::

For $\ell^2_+$ the quasi-relative interior is the set of the $x$ with $x_n > 0$ for each $n$. If $x_m = 0$, the functional $f(z) = -z_m$ has $f(x) = 0 = \sup f(\ell^2_+)$, and it is not constant. If $x_n > 0$ for each $n$, let $z \in \ell^2$ and let $z^N$ keep the first $N$ entries of $z$. For $t \ge \max_{n \le N} \lvert z_n \rvert / x_n$ we have $x + z^N / t \in \ell^2_+$. So $z^N$ lies in the cone of $\ell^2_+ - x$, and $z^N \to z$. The closure of the cone is $\ell^2$.

::: theorem thm:csep-qri-nonempty (The quasi-relative interior is not empty) {lean="none: Mathlib has no quasi-relative interior"}
Let $A$ be a nonempty closed convex subset of a separable Banach space $X$. Then $\operatorname{qri} A \ne \emptyset$.
:::

::: proof
A subset of a separable metric space is separable, so $A$ has a dense sequence $(a_n)$. Let $\mu_n = 2^{-n} / (1 + \lVert a_n \rVert)$, let $s = \sum_n \mu_n$, and let $\lambda_n = \mu_n / s$. Then $\lambda_n > 0$, $\sum_n \lambda_n = 1$, and $\sum_n \lambda_n \lVert a_n \rVert \le 1/s$. So the series $x = \sum_n \lambda_n a_n$ converges, because $X$ is complete. The points $\bigl( \sum_{n \le N} \lambda_n a_n \bigr) / \sum_{n \le N} \lambda_n$ lie in $A$ and tend to $x$, so $x \in A$.

Let $f \in X^*$ have $f(x) = \sup_A f$. Then
$$ \sum_n \lambda_n \bigl( f(x) - f(a_n) \bigr) = f(x) - f(x) = 0 , $$
and each term is $\ge 0$. So $f(a_n) = f(x)$ for each $n$, and $f$ is constant on $A$ by density. @prop:csep-quasi-relative-interior gives $x \in \operatorname{qri} A$.
:::

Separability is necessary: in $\ell^2(I)$ with an uncountable set $I$, the quasi-relative interior of the nonnegative cone is empty (@exr:csep-qri-uncountable).

::: check chk:csep-core
1. Find $\operatorname{core} A$ for $A = \{ (s, t) \in \mathbb{R}^2 : t \ge s^2 \}$.
2. In $c_{00}$, is $e_1$ a point of the core of the set $C$ of the example after @thm:csep-core?
3. Find the quasi-relative interior of $\{ x \in \ell^2 : x_1 \ge 0 \}$.
:::
