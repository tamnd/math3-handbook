---
title: Forward, backward and mixed stability
---

An algorithm computes $\hat{y}$ in place of $y = f(x)$. C1 measured the result in two ways (@def:flp-forward-backward). The forward error compares $\hat{y}$ with $y$. The backward error is the smallest relative change $\Delta x$ of the data with $f(x + \Delta x) = \hat{y}$. A2 called an algorithm backward stable when this change is at most $c u \lVert x \rVert$ for every $x$, with a constant $c$ that depends on the size of the problem but not on $x$ (@def:nla-backward-stable). @fig:bks-backward-forward draws the two errors.

::: figure fig:bks-backward-forward {fig=c3-bks-backward-forward width=0.9}
The data $x$ and the results $y = f(x)$. The algorithm takes $x$ to $\hat{y}$. When $\hat{y} = f(x + \Delta x)$ for a small $\Delta x$, the algorithm is backward stable, and the forward error $\lVert \hat{y} - y \rVert$ is at most about the condition number times the backward error.
:::

## Three kinds of stability

Backward stability is a strong demand, and some good algorithms do not meet it. The matrix product of @sec:bks-products is one of them, as @prop:bks-outer-product shows. Two weaker notions cover such algorithms.

::: definition def:bks-mixed-stable (Forward stable and mixed stable) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Let an algorithm compute $\hat{y}$ for $y = f(x)$, and let $\kappa_f(x)$ be the relative condition number of $f$ at $x$ (@def:flp-condition-number).
1. The algorithm is **forward stable** if $\lVert \hat{y} - y \rVert \le c \, \kappa_f(x) \, u \lVert y \rVert$ for all $x$.
2. The algorithm is **mixed forward-backward stable** if for all $x$
$$ \hat{y} + \Delta y = f(x + \Delta x) , \qquad \lVert \Delta y \rVert \le c u \lVert \hat{y} \rVert , \quad \lVert \Delta x \rVert \le c u \lVert x \rVert . $$ {#eq:bks-mixed}

Here $c$ depends on the size of the problem but not on $x$.
:::

So a [[forward-stability|forward stable]] algorithm has the forward error that a backward stable one would have, without the backward error. An algorithm that is [[mixed-stability|mixed forward-backward stable]] gives almost the right answer for almost the right data. Backward stability is the case $\Delta y = 0$ of mixed stability, and the next theorem shows that mixed stability implies forward stability. Most algorithms of this volume are backward stable, and the analysis is then a matter of two steps: find the backward error, and multiply it by the condition number.

## From backward error to forward error

C1 proved the rule "forward error ≤ condition number × backward error" for a function of one variable (@thm:flp-forward-backward). Here is the form for data in $\mathbb{R}^n$ and results in $\mathbb{R}^m$, with any norms on the two spaces.

::: theorem thm:bks-forward-from-backward (Forward error from backward error) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Let $f$ map a neighbourhood of $x \ne 0$ in $\mathbb{R}^n$ to $\mathbb{R}^m$, with $f(x) \ne 0$ and two continuous derivatives. Let $J$ be its Jacobian matrix at $x$ and
$$ \kappa = \frac{\lVert J \rVert \, \lVert x \rVert}{\lVert f(x) \rVert} , $$ {#eq:bks-kappa-jacobian}
with the operator norm of $J$. If $\hat{y} + \Delta y = f(x + \Delta x)$ with $\lVert \Delta x \rVert \le \varepsilon \lVert x \rVert$ and $\lVert \Delta y \rVert \le \varepsilon' \lVert y \rVert$, then there is a constant $C$, depending on $f$ and $x$, such that for small enough $\varepsilon$
$$ \frac{\lVert \hat{y} - y \rVert}{\lVert y \rVert} \le \kappa \, \varepsilon + \varepsilon' + C \varepsilon^2 . $$ {#eq:bks-forward-from-backward}
:::

::: proof
By Taylor's theorem with the remainder, there are a ball around $x$ and a constant $K$ such that $\lVert f(x + h) - f(x) - J h \rVert \le K \lVert h \rVert^2$ for $x + h$ in the ball. For small $\varepsilon$ the point $x + \Delta x$ lies in the ball. Then
$$ \lVert \hat{y} - y \rVert \le \lVert f(x + \Delta x) - f(x) \rVert + \lVert \Delta y \rVert \le \lVert J \rVert \, \lVert \Delta x \rVert + K \lVert \Delta x \rVert^2 + \varepsilon' \lVert y \rVert . $$
Insert $\lVert \Delta x \rVert \le \varepsilon \lVert x \rVert$ and divide by $\lVert y \rVert = \lVert f(x) \rVert$. This gives @eq:bks-forward-from-backward with $C = K \lVert x \rVert^2 / \lVert f(x) \rVert$.
:::

The number $\kappa$ of @eq:bks-kappa-jacobian is the relative condition number of $f$ at $x$ for the chosen norms. For $f(b) = A^{-1} b$ it is $\lVert A^{-1} \rVert \, \lVert b \rVert / \lVert A^{-1} b \rVert$, the number of @prop:cond-matvec. For $\Delta y = 0$ the theorem is the rule of thumb of A2 (@eq:nla-rule). With $\Delta y \ne 0$ it shows that a mixed stable algorithm is forward stable with a constant of about $c$, as long as $\kappa \ge 1$.

## The outer product

The outer product $A = x y^{\mathsf T}$ of two vectors needs one multiplication per entry, so $\hat{a}_{ij} = x_i y_j (1 + \delta_{ij})$ with $\lvert \delta_{ij} \rvert \le u$. This is a small error in each entry. Yet the algorithm is not backward stable, for a reason of structure.

::: proposition prop:bks-outer-product (The outer product is not backward stable) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
The computed outer product satisfies $\lvert \hat{A} - x y^{\mathsf T} \rvert \le u \lvert x \rvert \, \lvert y \rvert^{\mathsf T}$, so it is forward stable and mixed stable. In general $\hat{A}$ is not of rank one, and then there are no vectors $\Delta x$ and $\Delta y$ with $\hat{A} = (x + \Delta x)(y + \Delta y)^{\mathsf T}$.
:::

::: proof
The first statement is $\lvert \hat{a}_{ij} - x_i y_j \rvert = \lvert \delta_{ij} \rvert \, \lvert x_i y_j \rvert$. It gives @eq:bks-mixed with $\Delta x = 0$ and $\Delta y$ the matrix $x y^{\mathsf T} - \hat{A}$. For the second, take double precision and $x = y = (1, a)$ with $a = 1 + 2^{-52}$. Then $a^2 = 1 + 2^{-51} + 2^{-104}$, which rounds to $1 + 2^{-51}$. The other three products are exact, so
$$ \hat{A} = \begin{bmatrix} 1 & a \\ a & 1 + 2^{-51} \end{bmatrix} , \qquad \det \hat{A} = 1 + 2^{-51} - a^2 = -2^{-104} \ne 0 . $$
A matrix $(x + \Delta x)(y + \Delta y)^{\mathsf T}$ has rank at most one, and so determinant 0 when it is $2 \times 2$. So $\hat{A}$ is not of this form.
:::

The test `TestOuterProduct` computes this $\hat{A}$ and its determinant $-2^{-104}$ in exact arithmetic. The same argument applies to matrix products: $\hat{C}$ is close to $AB$ entry by entry, but in general $\hat{C} \ne (A + \Delta A)(B + \Delta B)$ with small $\Delta A$ and $\Delta B$ when $AB$ has low rank. So @thm:bks-matmul is a forward bound, and it is as good as the conditioning of the product allows.

::: check chk:bks-stability
1. For $f(x) = x_1 - x_2$ on $\mathbb{R}^2$ with the $\infty$-norm, compute $\kappa$ of @eq:bks-kappa-jacobian at $x = (1, 1 - 10^{-6})$.
2. The computed sum $\operatorname{fl}(x_1 + x_2) = (x_1 + x_2)(1 + \delta)$ is backward stable. Write it as $f(x + \Delta x)$, and bound its forward error with @thm:bks-forward-from-backward.
3. Is the computed $\hat{A}$ in the proof of @prop:bks-outer-product invertible? What does that say about its distance to the rank-one matrices?
:::
