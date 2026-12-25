---
title: The convex conjugate
---

A convex function is the supremum of the affine functions below it. The conjugate records these affine functions: for each slope $y$ it gives the highest line of slope $y$ that lies below the graph. Lagrange duality in Chapter 4 and the proximal methods of Chapter 10 are built on it.

## Definition and first examples

::: definition def:cvxf-conjugate (Convex conjugate)
Let $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ be proper. Its **convex conjugate** is
$$ f^*(y) = \sup_{x \in \operatorname{dom} f} \big( \langle y, x \rangle - f(x) \big) , \qquad y \in \mathbb{R}^n . $$ {#eq:cvxf-conjugate}
:::

::: lean def:cvxf-conjugate
:::

The affine function $x \mapsto \langle y, x \rangle - c$ lies below $f$ exactly when $c \ge \langle y, x \rangle - f(x)$ for all $x$, that is, when $c \ge f^*(y)$. So $-f^*(y)$ is the largest intercept of a line of slope $y$ below the graph of $f$, as in @fig:cvxf-conjugate (a). For each $x$ the function $y \mapsto \langle y, x \rangle - f(x)$ is affine, so $f^*$ is a supremum of affine functions and is convex by @prop:cvxf-supremum, even when $f$ is not convex. Its epigraph is an intersection of closed half-spaces, so it is closed.

::: figure fig:cvxf-conjugate {fig=c4-cvxf-conjugate width=0.95}
(a) The function $e^x$ and the line of slope $2$ that touches it at $x = \log 2$. The line meets the vertical axis at $2 - 2 \log 2 \approx 0.614$, so $f^*(2) = 2 \log 2 - 2 \approx -0.614$. (b) The double well $(x^2 - 1)^2$ and its biconjugate, the largest convex function below it: equal to $0$ on $[-1, 1]$ and to the well outside.
:::

For a differentiable convex $f$ on $\mathbb{R}^n$ the conjugate is a computation in calculus: the supremum in @eq:cvxf-conjugate is attained where $\nabla f(x) = y$, if there is such an $x$, by @prop:cvxf-minimizers.

1. $f(x) = \frac12 \lVert x \rVert^2$. The supremum is at $x = y$, and $f^*(y) = \frac12 \lVert y \rVert^2$. This is the only function equal to its conjugate (@exr:cvxf-self-conjugate).
2. $f(x) = \frac12 x^{\mathsf T} A x$ with $A$ symmetric positive definite. The supremum is at $x = A^{-1} y$, and $f^*(y) = \frac12 y^{\mathsf T} A^{-1} y$.
3. $f(x) = e^x$ on $\mathbb{R}$. For $y > 0$ the supremum is at $x = \log y$, and $f^*(y) = y \log y - y$. For $y = 0$ it is $\sup_x (-e^x) = 0$, and for $y < 0$ it is $+\infty$, since $yx - e^x \to \infty$ as $x \to -\infty$.
4. The indicator $\iota_C$ of a nonempty set $C$ has $\iota_C^*(y) = \sup_{x \in C} \langle y, x \rangle$, the support function of $C$ from @sec:cvxf-operations.
5. A norm $\lVert \cdot \rVert$ has the conjugate $\iota_B$, the indicator of the unit ball $B = \{ y : \lVert y \rVert_* \le 1 \}$ of the dual norm $\lVert y \rVert_* = \sup_{\lVert x \rVert \le 1} \langle y, x \rangle$. For the Euclidean norm the dual norm is the same norm; the dual of the 1-norm is the max norm (@exr:cvxf-norm-conjugate).
6. The function $\operatorname{lse}$ of @def:cvxf-log-sum-exp has the conjugate $\sum_i y_i \log y_i$ on the simplex $\Delta_n$, with $0 \log 0 = 0$, and $+\infty$ off it. This is the negative of the entropy of the probability vector $y$.

The definition gives the **Fenchel-Young inequality** at once: for all $x$ and $y$,
$$ f(x) + f^*(y) \ge \langle x, y \rangle . $$ {#eq:cvxf-fenchel-young}
For $f(x) = \frac12 x^2$ it is $\frac12 x^2 + \frac12 y^2 \ge xy$. For $f(x) = \lvert x \rvert^p / p$ with $p > 1$ the conjugate is $\lvert y \rvert^q / q$ with $\frac1p + \frac1q = 1$, and @eq:cvxf-fenchel-young is the inequality of Young, $xy \le \frac{x^p}{p} + \frac{y^q}{q}$ for $x, y \ge 0$, the step in the proof of Hölder's inequality.

::: proposition prop:cvxf-fenchel-young-equality (Equality in Fenchel-Young)
Let $f$ be convex and proper, and let $x \in \operatorname{dom} f$. Then $f(x) + f^*(y) = \langle x, y \rangle$ if and only if $y \in \partial f(x)$.
:::

::: proof
The equality says $\langle y, x \rangle - f(x) \ge \langle y, z \rangle - f(z)$ for all $z$, that is, $f(z) \ge f(x) + \langle y, z - x \rangle$ for all $z$. This is @eq:cvxf-subgradient.
:::

::: lean prop:cvxf-fenchel-young-equality
:::

## The biconjugate

The conjugate of $f^*$ is the *biconjugate* $f^{**}$. By @eq:cvxf-fenchel-young, $\langle x, y \rangle - f^*(y) \le f(x)$ for all $y$, so $f^{**} \le f$. When some affine function lies below $f$, the function $f^{**}$ is the supremum of all such functions. For the double well of @fig:cvxf-conjugate (b) it is the convex envelope, the largest convex function below $f$. On $[-1, 1]$ the well is above $0$, and the horizontal line $0$ is the best affine minorant there. A function is *closed* when its epigraph is a closed set. The theorem of Fenchel and Moreau says that convexity and closedness are exactly what $f^{**} = f$ needs.

::: theorem thm:cvxf-biconjugate (Fenchel-Moreau) {lean="none: Mathlib writes a closed convex function as a supremum of affine maps only when its domain is closed, so the general form needs more work"}
Let $f$ be proper, convex and closed. Then $f^{**} = f$.
:::

::: proof
We know $f^{**} \le f$. Suppose $f^{**}(x_0) < f(x_0)$ for some $x_0$, and choose a number $r$ with $f^{**}(x_0) < r < f(x_0)$. The point $(x_0, r)$ is not in the closed convex set $\operatorname{epi} f$. By @thm:cvxs-separation in $\mathbb{R}^{n+1}$ there are $(a, \alpha)$ and a number $\beta$ with
$$ \langle a, x \rangle + \alpha s \le \beta < \langle a, x_0 \rangle + \alpha r \qquad \text{for all } (x, s) \in \operatorname{epi} f . $$
The left side stays at most $\beta$ as $s$ grows, so $\alpha \le 0$.

If $\alpha < 0$, divide by $-\alpha$ and put $y = -a / \alpha$. Then $\langle y, x \rangle - s \le \beta / (-\alpha) < \langle y, x_0 \rangle - r$ for all $(x, s) \in \operatorname{epi} f$. With $s = f(x)$ this gives $f^*(y) < \langle y, x_0 \rangle - r$, so $f^{**}(x_0) \ge \langle y, x_0 \rangle - f^*(y) > r$. This contradicts the choice of $r$.

If $\alpha = 0$, then $\langle a, x \rangle \le \beta < \langle a, x_0 \rangle$ for all $x \in \operatorname{dom} f$, so $x_0 \notin \operatorname{dom} f$. Since $f^*$ is proper, choose $y_0$ with $f^*(y_0) < \infty$. For $t > 0$ the slope $y_0 + t a$ gives
$$ f^*(y_0 + ta) = \sup_{x} \big( \langle y_0, x \rangle - f(x) + t \langle a, x \rangle \big) \le f^*(y_0) + t \sup_{x \in \operatorname{dom} f} \langle a, x \rangle . $$
So $f^{**}(x_0) \ge \langle y_0 + ta, x_0 \rangle - f^*(y_0) - t \sup_{x \in \operatorname{dom} f} \langle a, x \rangle$. The coefficient of $t$ is at least $\langle a, x_0 \rangle - \beta > 0$, so $f^{**}(x_0) = +\infty$. Again $f^{**}(x_0) \ge r$, a contradiction.

We used that $f^*$ is proper. Since $f$ is proper, $f^* > -\infty$. To find $y_0$ with $f^*(y_0) < \infty$, separate $(x_1, r)$ from $\operatorname{epi} f$ for a point $x_1 \in \operatorname{dom} f$ and $r < f(x_1)$. Here $\alpha = 0$ is impossible, since $x_1 \in \operatorname{dom} f$, and the first case gives $y$ with $f^*(y) < \infty$.
:::

By @prop:cvxf-fenchel-young-equality and the theorem, for $f$ proper, convex and closed,
$$ y \in \partial f(x) \iff x \in \partial f^*(y) . $$ {#eq:cvxf-inverse-subgradient}
The subdifferential of $f^*$ is the inverse of that of $f$. For $f = \frac12 x^{\mathsf T} A x$ with $A$ positive definite, $\nabla f(x) = Ax$ and $\nabla f^*(y) = A^{-1} y$. This exchange also swaps the two constants of @sec:cvxf-strong-smooth. A closed proper convex $f$ is $\mu$-strongly convex, in the sense that $f - \frac{\mu}{2} \lVert x \rVert^2$ is convex, if and only if $f^*$ is differentiable and $\frac{1}{\mu}$-smooth [@rockafellar1998, Proposition 12.60]. Chapter 4 uses the exchange to make the dual of a strongly convex problem smooth.

## The discrete Legendre transform

On a computer, $f$ is known at points $x_1 < \dots < x_n$, and the conjugate is wanted at slopes $s_1 < \dots < s_m$. The direct computation of $\max_i (s_j x_i - f(x_i))$ for each $j$ costs $nm$ operations. Lucet's method [@lucet1997] costs $O(n + m)$. The maximum over $i$ is attained at a vertex of the lower convex hull of the points $(x_i, f(x_i))$, found in one pass by the method of A. Andrew (@sec:cvxs-hulls). As the slope $s_j$ grows, the vertex where the line of slope $s_j$ touches the hull moves to the right. So one pointer walks along the hull while $j$ runs over the slopes.

```go file=examples/C4/convfn/convfn.go region=legendre
// move right while the next edge of the hull is not steeper than s_j
for k+1 < len(h) && f[h[k+1]]-f[h[k]] <= sj*(x[h[k+1]]-x[h[k]]) {
    k++
}
g[j] = sj*x[h[k]] - f[h[k]] // the line of slope s_j through the vertex h_k lies below all the points
```

The function `Conjugate` of the package `convfn` runs this method. Its tests check that the conjugate of the samples of $\frac12 x^2$ on $[-5, 5]$ is $\frac12 s^2$ to within $10^{-12}$, and that the biconjugate of the double well of @fig:cvxf-conjugate (b) is its envelope to within $10^{-13}$.

::: check chk:cvxf-conjugate
Compute the conjugate of $f(x) = \lvert x \rvert$ on $\mathbb{R}$ and of $f(x) = -\log x$ for $x > 0$. Check the Fenchel-Young inequality for the second at $x = 2$, $y = -1$.
:::
