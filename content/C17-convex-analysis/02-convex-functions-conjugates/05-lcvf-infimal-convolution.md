---
title: Infimal convolution
---

Which operation does the conjugate turn into a sum? On $\mathbb{R}$ take $f(x) = \lvert x \rvert$ and $g(x) = \frac12 x^2$, so $f^* + g^*$ is $\frac12 y^2$ on $[-1, 1]$ and $+\infty$ outside. Its conjugate is the Huber function, which is $\frac12 x^2$ near $0$ and grows like $\lvert x \rvert$. We build it from $f$ and $g$ directly.

In this section $(X, Y)$ is a dual pair as in @sec:lcvf-conjugate, and the functions take values in $(-\infty, +\infty]$.

## Definition and epigraphs

::: definition def:lcvf-infimal-convolution (Infimal convolution) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
The **infimal convolution** of $f, g \colon X \to (-\infty, +\infty]$ is the function
$$ (f \mathbin{\square} g)(x) = \inf_{u \in X} \big( f(u) + g(x - u) \big) , $$ {#eq:lcvf-inf-conv}
with values in $\overline{\mathbb{R}}$. The strict epigraph of $h \colon X \to \overline{\mathbb{R}}$ is $\operatorname{epi}_s h = \{ (x, s) \in X \times \mathbb{R} : h(x) < s \}$.
:::

The infimum can be $-\infty$: on $\mathbb{R}$ this is so at every point for $f(x) = x$ and $g = 0$. Two simple cases are $f \mathbin{\square} \iota_{\{0\}} = f$, and $\iota_A \mathbin{\square} \iota_B = \iota_{A + B}$ for two sets $A$ and $B$.

The strict epigraphs add: $\operatorname{epi}_s (f \mathbin{\square} g) = \operatorname{epi}_s f + \operatorname{epi}_s g$ (@fig:lcvf-inf-conv). Indeed, if $(f \mathbin{\square} g)(x) < s$, some $u$ has $f(u) + g(x - u) < s$. Put $s_1 = f(u) + \varepsilon$ with $2 \varepsilon = s - f(u) - g(x - u)$. Then $(x, s) = (u, s_1) + (x - u, s - s_1)$ is a sum of points of the two strict epigraphs. Conversely, if $f(u) < s_1$ and $g(v) < s_2$, then $(f \mathbin{\square} g)(u + v) \le f(u) + g(v) < s_1 + s_2$.

A function is convex if and only if its strict epigraph is convex, since $\operatorname{epi} h = \bigcap_{\varepsilon > 0} (\operatorname{epi}_s h - (0, \varepsilon))$ and $\operatorname{epi}_s h = \bigcup_{\varepsilon > 0} (\operatorname{epi} h + (0, \varepsilon))$. A sum of convex sets is convex, so $f \mathbin{\square} g$ is convex when $f$ and $g$ are convex.

::: figure fig:lcvf-inf-conv {fig=c17-lcvf-inf-conv width=0.95}
The epigraph of $\lvert x \rvert$ (left), the epigraph of $\frac12 x^2$ (middle) and their sum (right). The sum is the epigraph of the Huber function $\lvert x \rvert \mathbin{\square} \frac12 x^2$, a parabola on $[-1, 1]$ continued by two lines of slope $\pm 1$.
:::

## The conjugate of an infimal convolution

::: theorem thm:lcvf-inf-conv-conjugate (Conjugate of an infimal convolution) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $f, g \colon X \to (-\infty, +\infty]$ be proper. Then $(f \mathbin{\square} g)^* = f^* + g^*$.
:::

::: proof
For real $t$ and a set $S \subseteq \overline{\mathbb{R}}$ we have $t - \inf S = \sup (t - S)$, also when $\inf S = -\infty$. So, with $v = x - u$,
$$ (f \mathbin{\square} g)^*(y) = \sup_{x} \sup_{u} \big( \langle x, y \rangle - f(u) - g(x - u) \big) = \sup_{u, v} \big( \langle u, y \rangle - f(u) + \langle v, y \rangle - g(v) \big) . $$
The pair $(u, v)$ runs over all of $X \times X$. The first term depends only on $u$ and the second only on $v$, and their suprema $f^*(y)$ and $g^*(y)$ are $> -\infty$ because $f$ and $g$ are proper. So the supremum of the sum is $f^*(y) + g^*(y)$.
:::

Convexity is not used, and the theorem holds on $Y$ too.

::: corollary cor:lcvf-sum-conjugate (Conjugate of a sum) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $f, g \in \Gamma_0(X)$ with $\operatorname{dom} f \cap \operatorname{dom} g \ne \emptyset$. Then $(f + g)^* = \operatorname{cl} (f^* \mathbin{\square} g^*)$, where the closure is taken in $\sigma(Y, X)$.
:::

::: proof
By @thm:lcvf-fenchel-moreau, $f^*$ and $g^*$ are in $\Gamma_0(Y)$, so they are proper. Let $h = f^* \mathbin{\square} g^*$. It is convex, and the theorem on $Y$ gives $h^* = f^{**} + g^{**} = f + g$. This sum is proper, since $f$ and $g$ are $> -\infty$ and have a common point of finite value $x_0$. Then $h(y) \ge \langle x_0, y \rangle - h^*(x_0)$ for all $y$, so $h$ has a continuous affine minorant. By @cor:lcvf-closed-hull, $(f + g)^* = h^{**} = \overline{\operatorname{co}} \, h$. Since $h$ is convex, $\operatorname{cl} h$ is convex by @prop:lcvf-closure, and it is the largest lower semicontinuous function below $h$. So $\overline{\operatorname{co}} \, h = \operatorname{cl} h$.
:::

The hypothesis on the domains is needed. In $\mathbb{R}^2$ let $A = \{ x_2 = 1 \}$ and $B = \{ x_2 = 0 \}$. Then $(\iota_A + \iota_B)^* \equiv -\infty$. But $\sigma_A(y) = y_2$ and $\sigma_B(y) = 0$ on the line $\{ y_1 = 0 \}$, and both are $+\infty$ off it. So $\sigma_A \mathbin{\square} \sigma_B$ is $-\infty$ on the line and $+\infty$ elsewhere, and it is lower semicontinuous.

::: example ex:lcvf-huber (The Huber function)
Let $f(x) = \lvert x \rvert$ and $g(x) = \frac12 x^2$ on $\mathbb{R}$. The function $f \mathbin{\square} g$ is convex and finite, so it is continuous and in $\Gamma_0(\mathbb{R})$. By the theorem $(f \mathbin{\square} g)^* = \iota_{[-1, 1]} + \frac12 y^2$, so $f \mathbin{\square} g = \sup_{\lvert y \rvert \le 1} (xy - \frac12 y^2)$. The best $y$ is $x$ for $\lvert x \rvert \le 1$ and $\operatorname{sign} x$ otherwise. This gives $\frac12 x^2$ and $\lvert x \rvert - \frac12$. The value at $0.5$ is $0.1250$, and the value at $3$ is $2.5000$.
:::

## Three regularizations

Three kernels are common.

1. The distance $d_C(x) = \inf_{c \in C} \lVert x - c \rVert$ to a nonempty set $C$ of a normed space is $\iota_C \mathbin{\square} \lVert \cdot \rVert$. Its conjugate on $X^*$ is $\sigma_C + \iota_{B_*}$, by the table of @sec:lcvf-conjugate.
2. On a real Hilbert space, $f \mathbin{\square} \frac{1}{2\lambda} \lVert \cdot \rVert^2$ with $\lambda > 0$ is the [[moreau-envelope|Moreau envelope]] of $f$. By rule 3 of @prop:lcvf-conjugate-rules its conjugate is $f^* + \frac{\lambda}{2} \lVert \cdot \rVert^2$. The Huber function is the Moreau envelope of $\lvert x \rvert$ with $\lambda = 1$.
3. On a normed space, $f \mathbin{\square} L \lVert \cdot \rVert$ with $L > 0$ is the subject of the next result.

::: proposition prop:lcvf-lipschitz-envelope (Lipschitz envelope) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $X$ be a normed space, $f \colon X \to (-\infty, +\infty]$ proper, $L > 0$ and $h = f \mathbin{\square} L \lVert \cdot \rVert$. Either $h \equiv -\infty$, or $h$ is real valued and is the largest function $g \le f$ with $\lvert g(x) - g(x') \rvert \le L \lVert x - x' \rVert$ for all $x, x'$. In both cases $h^* = f^* + \iota_{L B_*}$ on $X^*$.
:::

::: proof
The choice $u = x$ in @eq:lcvf-inf-conv gives $h \le f$. For all $u$, $x$ and $x'$ the triangle inequality gives $f(u) + L \lVert x - u \rVert \le f(u) + L \lVert x' - u \rVert + L \lVert x - x' \rVert$. The infimum over $u$ gives $h(x) \le h(x') + L \lVert x - x' \rVert$ in $\overline{\mathbb{R}}$. With $x' \in \operatorname{dom} f$ we get $h < +\infty$ everywhere. If $h(x') = -\infty$ for one $x'$, then $h \equiv -\infty$. Otherwise $h$ is real valued, and the inequality with $x$ and $x'$ exchanged makes $h$ Lipschitz with the constant $L$. If $g \le f$ has the constant $L$, then $g(x) \le g(u) + L \lVert x - u \rVert \le f(u) + L \lVert x - u \rVert$, and the infimum over $u$ gives $g \le h$. Finally, $(L \lVert \cdot \rVert)^* = \iota_{L B_*}$ by rule 3 and the table, and @thm:lcvf-inf-conv-conjugate gives $h^*$.
:::

On $\mathbb{R}$, $f(x) = -x^2$ gives $h \equiv -\infty$. @exr:lcvf-lipschitz-x2 computes $h$ for $f(x) = x^2$.

## Distances through conjugates

Let $C$ be a nonempty closed convex set of a real Hilbert space $H$. Then $d_C$ is convex and continuous, so $d_C = d_C^{**}$, and item 1 gives
$$ d_C(x) = \sup_{\lVert y \rVert \le 1} \big( \langle x, y \rangle - \sigma_C(y) \big) . $$ {#eq:lcvf-distance-dual}

::: example ex:lcvf-distances (Three distances)
**A half-space.** Let $C = \{ x : \langle a, x \rangle \le \beta \}$ with $\lVert a \rVert = 1$. Then $\sigma_C(ta) = t \beta$ for $t \ge 0$, and $\sigma_C(y) = +\infty$ for every other $y$. Indeed, for such a $y$ there is a $d$ with $\langle a, d \rangle \le 0 < \langle d, y \rangle$, and $C$ contains rays in the direction $d$. So $d_C(x) = \sup_{0 \le t \le 1} t (\langle a, x \rangle - \beta) = \max(\langle a, x \rangle - \beta, 0)$.

**The unit ball.** Here $\sigma_B(y) = \lVert y \rVert$, so $d_B(x) = \sup_{0 \le t \le 1} t (\lVert x \rVert - 1) = \max(\lVert x \rVert - 1, 0)$.

**A closed subspace.** For a closed subspace $M$ we have $\sigma_M = \iota_{M^\perp}$. Write $x = m + z$ with $m \in M$ and $z \in M^\perp$ (@thm:hilb-decomposition). The supremum of $\langle x, y \rangle = \langle z, y \rangle$ over $y \in M^\perp$ with $\lVert y \rVert \le 1$ is $\lVert z \rVert$. So $d_M(x)$ is the norm of the [[orthogonal-projection|orthogonal projection]] of $x$ onto $M^\perp$.

At the point $(3, 4)$ of $\mathbb{R}^2$ the three formulas give $2.0000$ for the half-plane $x_1 \le 1$ and $4.0000$ for the unit disk. For the line spanned by $(1, 1)$ the projection onto $M^\perp$ has the norm $\lvert 3 - 4 \rvert / \sqrt 2 = 0.7071$.
:::

## A sum of closed sets that is not closed

An infimal convolution of functions in $\Gamma_0(X)$ need not be lower semicontinuous. Take the two subspaces of @sec:csep-opening. In $\ell^2$ let $M$ be the vectors with $x_{2n} = 0$ for all $n$, and let $N$ be those with $y_{2n} = 2^{-n} y_{2n - 1}$. Both are closed, and $\iota_M \mathbin{\square} \iota_N = \iota_{M + N}$.

::: example ex:lcvf-inf-conv-not-lsc (Two closed subspaces)
The sum $M + N$ holds all the finite sequences. Indeed, $e_{2n - 1} \in M$, and $e_{2n} = -2^n e_{2n - 1} + (2^n e_{2n - 1} + e_{2n})$ with the first vector in $M$ and the second in $N$. So $M + N$ is dense. Let $c_{2n} = 2^{-n}$ and $c_{2n - 1} = 0$. A sum $x + y = c$ with $x \in M$ and $y \in N$ needs $y_{2n} = 2^{-n}$, so $y_{2n - 1} = 1$ for all $n$, and $y \notin \ell^2$. So $c \notin M + N$, and $\iota_{M + N}$ is not lower semicontinuous.

The conjugates see only the closure: $\iota_{M + N}^* = \sigma_M + \sigma_N = \iota_{M^\perp \cap N^\perp} = \iota_{\{0\}}$, whose conjugate $0$ is the closure of $\iota_{M + N}$. With $f = \iota_{M^\perp}$ and $g = \iota_{N^\perp}$ the example also shows that the closure in @cor:lcvf-sum-conjugate is needed: $(f + g)^* = 0$, while $f^* \mathbin{\square} g^* = \iota_{M + N}$.
:::

## Computing with convex data

Let $x_0 < \dots < x_n$ carry values $f_i$ with slopes that do not decrease. The discrete conjugate $g(s) = \max_i (s x_i - f_i)$ is reached at the first index where the next slope of the data exceeds $s$. This index moves right as $s$ grows, so one pass of $O(n + m)$ steps gives $g$ at $m$ increasing slopes. The function `Legendre` of `examples/C17/conjugate` does this.

```go file=examples/C17/conjugate/conjugate.go region=legendre
// move right while the next slope of the data is at most s_j
for k+1 < len(x) && f[k+1]-f[k] <= sj*(x[k+1]-x[k]) {
    k++
}
g[j] = sj*x[k] - f[k] // the line of slope s_j through (x_k, f_k) lies below all the data
```

For convex piecewise linear $p$ and $q$ on bounded intervals the epigraphs add, so $p \mathbin{\square} q$ runs through all the pieces of $p$ and $q$ in the order of their slopes. The function `InfConv` merges the two lists of pieces as merge sort does.

The tests compare both functions with exact formulas and with a search over all the points. For $\frac14 x^4$ sampled on $[-2, 2]$, the largest error of the discrete conjugate at the slopes in $[-1, 1]$ goes from $3.375 \times 10^{-3}$ for the step $0.1$ to $5.540 \times 10^{-5}$ for the step $0.0125$. @exr:lcvf-grid asks you to find the order of this error.

::: check chk:lcvf-infimal-convolution
(a) Find $f \mathbin{\square} f$ for $f(x) = \frac12 x^2$ on $\mathbb{R}$, once from the definition and once through the conjugates. (b) For $C = [0, 1] \subseteq \mathbb{R}$ use @eq:lcvf-distance-dual to find $d_C(3)$.
:::
