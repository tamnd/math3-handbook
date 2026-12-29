---
title: The duality mapping
---

On a Hilbert space the function $\frac12 \lVert x \rVert^2$ has the gradient $x$, read as a functional by the [[riesz-frechet-theorem|Riesz-Fréchet theorem]]. On $\ell^p$ with $p \ne 2$ no such identification exists, and the subdifferential of $\frac12 \lVert \cdot \rVert^2$ takes its place. It is a map from $X$ to the subsets of $X^*$, and it records the smoothness of the norm.

## The definition

::: proposition prop:cvsd-duality-mapping (The duality mapping) {lean="none: Mathlib has no subdifferential of an extended real valued function on a normed space"}
Let $X$ be a normed space, and let $J(x) = \partial \bigl( \frac12 \lVert \cdot \rVert^2 \bigr)(x)$. Then for each $x \in X$
$$ J(x) = \{ y \in X^* : \lVert y \rVert = \lVert x \rVert , \ \langle x, y \rangle = \lVert x \rVert^2 \} , $$ {#eq:cvsd-duality}
and $J(x)$ is not empty.
:::

The set-valued map $J$ is the **duality mapping** of $X$.

::: proof
Let $F = \frac12 \lVert \cdot \rVert^2$. If $y$ lies in the set @eq:cvsd-duality, then for each $u$
$$ F(u) - F(x) - \langle u - x, y \rangle \ge \tfrac12 \lVert u \rVert^2 + \tfrac12 \lVert x \rVert^2 - \lVert u \rVert \lVert x \rVert = \tfrac12 (\lVert u \rVert - \lVert x \rVert)^2 \ge 0 . $$
Conversely, let $y \in \partial F(x)$. The test points $u = s x$ give $\frac12 (s^2 - 1) \lVert x \rVert^2 - (s - 1) \langle x, y \rangle \ge 0$ for all $s \in \mathbb{R}$. The left side is $0$ at $s = 1$, so its derivative there is $0$, and $\langle x, y \rangle = \lVert x \rVert^2$. The test points $u = x + t w$ with $t > 0$ give
$$ \langle w, y \rangle \le \frac{(\lVert x \rVert + t \lVert w \rVert)^2 - \lVert x \rVert^2}{2t} = \lVert x \rVert \lVert w \rVert + \tfrac{t}{2} \lVert w \rVert^2 , $$
and $t \downarrow 0$ gives $\lVert y \rVert \le \lVert x \rVert$. With $\lVert x \rVert^2 = \langle x, y \rangle \le \lVert y \rVert \lVert x \rVert$ this gives $\lVert y \rVert = \lVert x \rVert$, also for $x = 0$. For $x = 0$ the set is $\{ 0 \}$. For $x \ne 0$, part 2 of @thm:hahn-norming gives $f$ with $\lVert f \rVert = 1$ and $f(x) = \lVert x \rVert$, and $\lVert x \rVert f \in J(x)$.
:::

By @eq:cvsd-norm, $J(x) = \lVert x \rVert \, \partial \lVert \cdot \rVert (x)$ for $x \ne 0$. So by @cor:cvsd-gateaux, for $x \ne 0$ the set $J(x)$ has one element exactly when the norm is Gâteaux differentiable at $x$.

## Šmulian's test

::: theorem thm:cvsd-smulian (Šmulian) {lean="none: Mathlib has no subdifferential of an extended real valued function on a normed space"}
Let $X$ be a normed space and $x \ne 0$. The norm is Fréchet differentiable at $x$ if and only if each sequence $(y_n)$ in $X^*$ with $\lVert y_n \rVert = 1$ and $\langle x, y_n \rangle \to \lVert x \rVert$ converges in norm. Then all these sequences have the same limit $D$, the Fréchet derivative of the norm at $x$.
:::

::: proof
"Only if". Let $D$ be the Fréchet derivative. By @cor:cvsd-gateaux, $\partial \lVert \cdot \rVert (x) = \{ D \}$, so $\lVert D \rVert = 1$ and $\langle x, D \rangle = \lVert x \rVert$. Let $\eta > 0$, and choose $\delta > 0$ with $\lVert x + h \rVert - \lVert x \rVert - \langle h, D \rangle \le \eta \lVert h \rVert$ for $\lVert h \rVert \le \delta$. For $\lVert y \rVert = 1$ and $\lVert h \rVert = \delta$,
$$ \langle h, y - D \rangle = \langle x + h, y \rangle - \langle x, y \rangle - \langle h, D \rangle \le \lVert x \rVert + \eta \delta - \langle x, y \rangle . $$
The supremum over $h$ gives $\lVert y - D \rVert \le \eta + (\lVert x \rVert - \langle x, y \rangle)/\delta$. So $\limsup_n \lVert y_n - D \rVert \le \eta$ for each $\eta$, and $y_n \to D$.

"If". Let $D \in \partial \lVert \cdot \rVert (x)$, which exists by @ex:cvsd-norm. If the norm has no Fréchet derivative at $x$, then $D$ is not one, so some $\eta > 0$ and $h_n \to 0$ with $h_n \ne 0$ have
$$ \lVert x + h_n \rVert - \lVert x \rVert - \langle h_n, D \rangle \ge \eta \lVert h_n \rVert . $$
For large $n$ the point $x + h_n$ is not $0$. Choose $y_n \in \partial \lVert \cdot \rVert (x + h_n)$, so $\lVert y_n \rVert = 1$ and $\langle x + h_n, y_n \rangle = \lVert x + h_n \rVert$. Then $\lVert x \rVert \ge \langle x, y_n \rangle \ge \lVert x + h_n \rVert - \lVert h_n \rVert$, so $\langle x, y_n \rangle \to \lVert x \rVert$. Also
$$ \langle h_n, y_n - D \rangle = \lVert x + h_n \rVert - \langle x, y_n \rangle - \langle h_n, D \rangle \ge \lVert x + h_n \rVert - \lVert x \rVert - \langle h_n, D \rangle \ge \eta \lVert h_n \rVert , $$
so $\lVert y_n - D \rVert \ge \eta$. The sequence $D, y_1, D, y_2, \dots$ satisfies the hypothesis, so it converges, and its limit is $D$. This contradicts $\lVert y_n - D \rVert \ge \eta$. The same mixing of two sequences shows that all limits are equal.
:::

::: proposition prop:cvsd-strictly-convex-dual (A strictly convex dual) {lean="none: Mathlib has no subdifferential of an extended real valued function on a normed space"}
Let $X$ be a normed space whose dual $X^*$ is a [[strictly-convex-space|strictly convex space]]. Then $J(x)$ has exactly one element for each $x$, and the norm is Gâteaux differentiable at each $x \ne 0$.
:::

::: proof
Let $x \ne 0$ and $y, y' \in J(x)$. The set $J(x)$ is convex, so $\frac12 (y + y') \in J(x)$. All three have the norm $\lVert x \rVert$. After division by $\lVert x \rVert$, part 1 of @def:bsp-uniformly-convex gives $y = y'$. For $x = 0$, $J(0) = \{ 0 \}$. The last claim is the remark after @prop:cvsd-duality-mapping.
:::

## The spaces $L^p$

Let $\mu$ be a measure, $1 < p < \infty$ and $q = p/(p - 1)$. By @thm:refl-lp-dual we read $L^p(\mu)^*$ as $L^q(\mu)$. For $u \ne 0$ in $L^p(\mu)$ let
$$ g = \lVert u \rVert_p^{2 - p} \, \lvert u \rvert^{p - 1} \operatorname{sign} u . $$
Then $\int u g \, d\mu = \lVert u \rVert_p^{2 - p} \lVert u \rVert_p^p = \lVert u \rVert_p^2$, and since $(p - 1) q = p$ and $(2 - p) q + p = q$,
$$ \lVert g \rVert_q^q = \lVert u \rVert_p^{(2 - p) q} \int \lvert u \rvert^p \, d\mu = \lVert u \rVert_p^q . $$
So $g \in J(u)$. By @prop:bsp-clarkson the space $L^q(\mu)$ is uniformly convex, hence strictly convex, and @prop:cvsd-strictly-convex-dual gives $J(u) = \{ g \}$. The function `DualityLp` computes $J$ on $\ell^p$ in finite dimension.

```go file=examples/C17/subdifferential/examples.go region=duality
norm := 0.0
for _, v := range x {
    norm += math.Pow(math.Abs(v), p)
}
norm = math.Pow(norm, 1/p)
j := make([]float64, len(x))
for i, v := range x {
    j[i] = math.Copysign(math.Pow(norm, 2-p)*math.Pow(math.Abs(v), p-1), v)
}
return j
```

For $p = \frac32$ and $x = (1, 4)$ we get $q = 3$, $\lVert x \rVert_{3/2} = (1 + 8)^{2/3} = 3^{4/3} = 4.326749$ and
$$ J(x) = 3^{2/3} (1, 2) = (2.080084, 4.160168) , \qquad \langle x, J(x) \rangle = 3^{8/3} = 18.720754 = \lVert x \rVert^2 . $$
@fig:cvsd-duality-mapping shows the ball of radius $\lVert x \rVert$ and the line $\langle u, J(x) \rangle = \lVert x \rVert^2$, which touches the ball at $x$. The vector $J(x)$ is normal to this line and is not parallel to $x$.

::: figure fig:cvsd-duality-mapping {fig=c17-cvsd-duality-mapping width=0.6}
The ball $\lVert u \rVert_{3/2} \le \lVert x \rVert$ in $\mathbb{R}^2$ for $x = (1, 4)$, the supporting line $\langle u, J(x) \rangle = \lVert x \rVert^2$ at $x$, and the direction of $J(x) = 3^{2/3}(1, 2)$ at $x$ (arrow). The direction of $x$ (dashed) is different.
:::

On $L^1[0, 1]$ the map $J$ has many values. As in @ex:cvsd-ell-one, for $u \ne 0$
$$ J(u) = \{ \lVert u \rVert_1 g : g \in L^\infty , \ g = \operatorname{sign} u \text{ where } u \ne 0 , \ \lvert g \rvert \le 1 \text{ where } u = 0 \} . $$
For $u = \mathbf{1}_{[0, 1/2]}$ the values of $g$ on $(\frac12, 1]$ are free in $[-1, 1]$.

## When $J$ is onto

::: proposition prop:cvsd-onto (Onto exactly for reflexive spaces) {lean="none: the proof uses James's theorem, which Mathlib does not have"}
Let $X$ be a Banach space. Each $y \in X^*$ lies in $J(x)$ for some $x \in X$ if and only if $X$ is reflexive.
:::

::: proof
"If". Let $y \ne 0$. By @prop:refl-attain some $x_0$ with $\lVert x_0 \rVert \le 1$ has $\langle x_0, y \rangle = \lVert y \rVert$, so $\lVert x_0 \rVert = 1$. Then $x = \lVert y \rVert x_0$ has $\lVert x \rVert = \lVert y \rVert$ and $\langle x, y \rangle = \lVert x \rVert^2$, so $y \in J(x)$. Also $0 \in J(0)$.

"Only if". Let $y \ne 0$ lie in $J(x)$. Then $x \ne 0$ and $\langle x / \lVert x \rVert, y \rangle = \lVert y \rVert$, so $y$ attains its norm on $\overline{B}_X$. This holds for each $y$, so $X$ is reflexive by @thm:csep-james. Only this direction uses James's theorem, which Chapter 1 states without proof [@james1964].
:::

The space $c_0$ shows the failure. Its dual is $\ell^1$, and $y = (2^{-n})$ has $\lVert y \rVert_1 = 1$. For $x \in c_0$ with $\lVert x \rVert_\infty \le 1$ some $\lvert x_n \rvert$ is less than $1$, since $x_n \to 0$, so $\sum 2^{-n} x_n < 1$. So $y$ does not attain its norm, and $y$ lies in no $J(x)$.

::: check chk:cvsd-duality-mapping
1. On $\mathbb{R}^2$ with the norm $\max(\lvert x_1 \rvert, \lvert x_2 \rvert)$, find $J(1, 0)$ and $J(1, 1)$.
2. Compute $J(1, 1)$ on $\ell^4$ in $\mathbb{R}^2$, and check @eq:cvsd-duality.
3. Show that $J(t x) = t J(x)$ for each real $t$.
:::
