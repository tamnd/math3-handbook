---
title: The inverse function theorem
---

We can now prove that an invertible Jacobian matrix gives a local inverse. The idea of the proof fits in one line. To solve $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ near $\mathbf{a}$, replace $\mathbf{f}$ by its linear approximation, solve the linear equation, and correct the error. With $A = D\mathbf{f}(\mathbf{a})$, the equation $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ is the same as
$$ \mathbf{x} = \mathbf{x} + A^{-1}\big(\mathbf{y} - \mathbf{f}(\mathbf{x})\big) , $$
since $A^{-1}$ is invertible. So the solutions are the fixed points of the map $\boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{x}) = \mathbf{x} + A^{-1}(\mathbf{y} - \mathbf{f}(\mathbf{x}))$. Its Jacobian matrix is $I - A^{-1} D\mathbf{f}(\mathbf{x})$, which is the zero matrix at $\mathbf{x} = \mathbf{a}$. Near $\mathbf{a}$ it is small, and $\boldsymbol{\varphi}_{\mathbf{y}}$ is a contraction.

## The theorem

::: theorem thm:inverse-function (Inverse function theorem)
Let $U \subseteq \mathbb{R}^n$ be open, let $\mathbf{f} \colon U \to \mathbb{R}^n$ be of class $C^1$, and let $\mathbf{a} \in U$ with $D\mathbf{f}(\mathbf{a})$ invertible. Then there are an open set $V \subseteq U$ with $\mathbf{a} \in V$ and an open set $W$ with $\mathbf{f}(\mathbf{a}) \in W$ such that:

1. the map $\mathbf{f}$ sends $V$ one to one onto $W$;
2. the inverse $\mathbf{g} \colon W \to V$ of $\mathbf{f}$ on $V$ is of class $C^1$, and
$$ D\mathbf{g}(\mathbf{y}) = D\mathbf{f}\big(\mathbf{g}(\mathbf{y})\big)^{-1} \quad \text{for all } \mathbf{y} \in W . $$ {#eq:inv-ift-derivative}

So $\mathbf{f}$ is a local diffeomorphism at $\mathbf{a}$ (@def:local-diffeomorphism).
:::

::: proof
Put $A = D\mathbf{f}(\mathbf{a})$ and $\mathbf{b} = \mathbf{f}(\mathbf{a})$. We prove the theorem in five steps.

*Step 1: a ball where $D\mathbf{f}$ stays close to $A$.* The entries of $D\mathbf{f}(\mathbf{x})$ are the partial derivatives of $\mathbf{f}$, which are continuous. By @prop:operator-norm-bound, $\lVert D\mathbf{f}(\mathbf{x}) - A \rVert$ is at most the square root of the sum of the squared entries of $D\mathbf{f}(\mathbf{x}) - A$, and this tends to $0$ as $\mathbf{x} \to \mathbf{a}$. Since $U$ is open, we can choose $r > 0$ such that the closed ball $\bar B = \bar B(\mathbf{a}, r)$ lies in $U$ and
$$ \lVert A^{-1} \rVert \, \lVert D\mathbf{f}(\mathbf{x}) - A \rVert \le \tfrac12 \quad \text{for all } \mathbf{x} \in \bar B . $$ {#eq:inv-ift-ball}

*Step 2: solving by contraction.* For $\mathbf{y}$ in $\mathbb{R}^n$, let $\boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{x}) = \mathbf{x} + A^{-1}(\mathbf{y} - \mathbf{f}(\mathbf{x}))$ on $U$. Its Jacobian matrix is $I - A^{-1}D\mathbf{f}(\mathbf{x}) = A^{-1}\big(A - D\mathbf{f}(\mathbf{x})\big)$, so by @eq:inv-ift-ball and @prop:rn-operator-norm-rules,
$$ \lVert D\boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{x}) \rVert \le \lVert A^{-1} \rVert \, \lVert A - D\mathbf{f}(\mathbf{x}) \rVert \le \tfrac12 \quad \text{for } \mathbf{x} \in \bar B . $$
The centre moves by $\boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{a}) - \mathbf{a} = A^{-1}(\mathbf{y} - \mathbf{b})$. Let
$$ W = \{ \mathbf{y} \in \mathbb{R}^n : \lVert A^{-1}(\mathbf{y} - \mathbf{b}) \rVert < r/2 \} . $$
The function $\mathbf{y} \mapsto \lVert A^{-1}(\mathbf{y} - \mathbf{b}) \rVert$ is continuous, so $W$ is open (@prop:top-preimages), and $W$ contains $\mathbf{b}$. For $\mathbf{y}$ in $W$, @prop:inv-derivative-contraction with $L = \tfrac12$ applies: the map $\boldsymbol{\varphi}_{\mathbf{y}}$ has exactly one fixed point $\mathbf{x}$ in $\bar B$. So for each $\mathbf{y}$ in $W$ the equation $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ has exactly one solution $\mathbf{x}$ in $\bar B$. This solution lies in the open ball $B(\mathbf{a}, r)$, because
$$ \lVert \mathbf{x} - \mathbf{a} \rVert \le \lVert \boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{x}) - \boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{a}) \rVert + \lVert \boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{a}) - \mathbf{a} \rVert \le \tfrac12 \lVert \mathbf{x} - \mathbf{a} \rVert + \lVert A^{-1}(\mathbf{y} - \mathbf{b}) \rVert , $$
so $\lVert \mathbf{x} - \mathbf{a} \rVert \le 2 \lVert A^{-1}(\mathbf{y} - \mathbf{b}) \rVert < r$.

Let $V = B(\mathbf{a}, r) \cap \mathbf{f}^{-1}(W)$, the set of the points $\mathbf{x}$ of the open ball with $\mathbf{f}(\mathbf{x})$ in $W$. The map $\mathbf{f}$ is continuous, so $V$ is open, and $\mathbf{a}$ lies in $V$. Each $\mathbf{y}$ in $W$ is $\mathbf{f}(\mathbf{x})$ for a point $\mathbf{x}$ of $B(\mathbf{a}, r)$, and this point lies in $V$. So $\mathbf{f}$ sends $V$ onto $W$. If $\mathbf{f}(\mathbf{x}) = \mathbf{f}(\mathbf{x}') = \mathbf{y}$ with $\mathbf{x}, \mathbf{x}'$ in $V$, then both points are fixed points of $\boldsymbol{\varphi}_{\mathbf{y}}$ in $\bar B$, so $\mathbf{x} = \mathbf{x}'$. This proves part 1. Let $\mathbf{g} \colon W \to V$ be the inverse.

*Step 3: the inverse is Lipschitz.* For $\mathbf{x}, \mathbf{x}'$ in $\bar B$, the contraction bound for $\boldsymbol{\varphi}_{\mathbf{y}}$ (in which $\mathbf{y}$ cancels) reads
$$ \big\lVert \mathbf{x} - \mathbf{x}' - A^{-1}\big(\mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}')\big) \big\rVert \le \tfrac12 \lVert \mathbf{x} - \mathbf{x}' \rVert . $$
By the triangle inequality, $\lVert \mathbf{x} - \mathbf{x}' \rVert \le \tfrac12 \lVert \mathbf{x} - \mathbf{x}' \rVert + \lVert A^{-1} \rVert \, \lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}') \rVert$, so
$$ \lVert \mathbf{x} - \mathbf{x}' \rVert \le 2 \lVert A^{-1} \rVert \, \lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}') \rVert . $$ {#eq:inv-ift-lipschitz}
With $\mathbf{x} = \mathbf{g}(\mathbf{y})$ and $\mathbf{x}' = \mathbf{g}(\mathbf{y}')$ this is $\lVert \mathbf{g}(\mathbf{y}) - \mathbf{g}(\mathbf{y}') \rVert \le 2\lVert A^{-1} \rVert \, \lVert \mathbf{y} - \mathbf{y}' \rVert$. So $\mathbf{g}$ is continuous.

*Step 4: the inverse is differentiable.* First, $D\mathbf{f}(\mathbf{x})$ is invertible for each $\mathbf{x}$ in $\bar B$. Indeed, if $D\mathbf{f}(\mathbf{x})\mathbf{h} = \mathbf{0}$, then $\mathbf{h} = A^{-1}\big(A - D\mathbf{f}(\mathbf{x})\big)\mathbf{h}$, and @eq:inv-ift-ball gives $\lVert \mathbf{h} \rVert \le \tfrac12 \lVert \mathbf{h} \rVert$, so $\mathbf{h} = \mathbf{0}$. By @thm:invertible-matrix the matrix is invertible.

Now fix $\mathbf{y}$ in $W$, put $\mathbf{x} = \mathbf{g}(\mathbf{y})$ and $M = D\mathbf{f}(\mathbf{x})$. For $\mathbf{k} \ne \mathbf{0}$ with $\mathbf{y} + \mathbf{k}$ in $W$, put $\mathbf{h} = \mathbf{g}(\mathbf{y} + \mathbf{k}) - \mathbf{x}$. Then $\mathbf{h} \ne \mathbf{0}$, since $\mathbf{g}$ is one to one, and $\mathbf{f}(\mathbf{x} + \mathbf{h}) = \mathbf{y} + \mathbf{k}$. Since $\mathbf{f}$ is differentiable at $\mathbf{x}$,
$$ \mathbf{k} = \mathbf{f}(\mathbf{x} + \mathbf{h}) - \mathbf{f}(\mathbf{x}) = M\mathbf{h} + \lVert \mathbf{h} \rVert \, \boldsymbol{\varepsilon}(\mathbf{h}) , $$
where $\boldsymbol{\varepsilon}(\mathbf{h}) \to \mathbf{0}$ as $\mathbf{h} \to \mathbf{0}$ (@def:total-derivative). Multiply by $M^{-1}$:
$$ \mathbf{g}(\mathbf{y} + \mathbf{k}) - \mathbf{g}(\mathbf{y}) - M^{-1}\mathbf{k} = \mathbf{h} - M^{-1}\mathbf{k} = -\lVert \mathbf{h} \rVert \, M^{-1}\boldsymbol{\varepsilon}(\mathbf{h}) . $$
By Step 3, $\lVert \mathbf{h} \rVert \le 2\lVert A^{-1} \rVert \, \lVert \mathbf{k} \rVert$. So
$$ \frac{\lVert \mathbf{g}(\mathbf{y} + \mathbf{k}) - \mathbf{g}(\mathbf{y}) - M^{-1}\mathbf{k} \rVert}{\lVert \mathbf{k} \rVert} \le 2 \lVert A^{-1} \rVert \, \lVert M^{-1} \rVert \, \lVert \boldsymbol{\varepsilon}(\mathbf{h}) \rVert . $$
As $\mathbf{k} \to \mathbf{0}$, also $\mathbf{h} \to \mathbf{0}$ by Step 3, and the right side tends to $0$. So $\mathbf{g}$ is differentiable at $\mathbf{y}$ with $D\mathbf{g}(\mathbf{y}) = M^{-1} = D\mathbf{f}(\mathbf{g}(\mathbf{y}))^{-1}$. This is @eq:inv-ift-derivative.

*Step 5: the inverse is of class $C^1$.* By the formula for the inverse with the adjugate (@prop:adjugate), each entry of $M^{-1}$ is a polynomial in the entries of $M$, divided by $\det M$. The entries of $D\mathbf{f}(\mathbf{g}(\mathbf{y}))$ are continuous functions of $\mathbf{y}$, as compositions of the continuous partial derivatives of $\mathbf{f}$ with the continuous map $\mathbf{g}$. The determinant is not zero on $W$. So the entries of $D\mathbf{g}(\mathbf{y})$, which are the partial derivatives of $\mathbf{g}$, are continuous on $W$, and $\mathbf{g}$ is of class $C^1$ (@def:class-c1-rn).
:::

::: lean thm:inverse-function
:::

The proof gives more than the theorem states. It gives a size for $W$ in terms of the number $r$ of @eq:inv-ift-ball. It also gives a method to compute $\mathbf{g}(\mathbf{y})$: iterate $\boldsymbol{\varphi}_{\mathbf{y}}$ from $\mathbf{a}$, and each step halves the error at least. The method uses the one matrix $A^{-1}$ in all steps. Newton's method in @sec:inv-newton updates the matrix at each step and converges much faster.

The condition that $\mathbf{f}$ is of class $C^1$ is needed. In @exr:inv-not-c1, a function of one variable is differentiable everywhere, with $f'(0) = 1$, and it is not one to one on any interval around $0$. Its derivative is not continuous at $0$, so Step 1 fails.

::: remark rem:inv-ck (Smoother maps have smoother inverses)
If $\mathbf{f}$ is of class $C^k$ for some $k \ge 1$, then the local inverse $\mathbf{g}$ is of class $C^k$ too. For $k = 1$ this is the theorem. Suppose that it holds for $k - 1 \ge 1$, and let $\mathbf{f}$ be of class $C^k$. Then $\mathbf{g}$ is of class $C^{k-1}$. By @eq:inv-ift-derivative, $D\mathbf{g}$ is the composition of three maps. The first is $\mathbf{g}$, of class $C^{k-1}$. The second is the map $\mathbf{x} \mapsto D\mathbf{f}(\mathbf{x})$, whose entries are of class $C^{k-1}$. The third is the inversion $M \mapsto M^{-1}$, whose entries are quotients of polynomials in the entries of $M$, of class $C^\infty$ where $\det M \ne 0$. By @prop:hder-ck-rules the entries of $D\mathbf{g}$ are of class $C^{k-1}$, so $\mathbf{g}$ is of class $C^k$ (@def:class-ck-rn). The same argument works for $k = \infty$.
:::

## The square map in numbers

::: example ex:inv-square-numbers (Square roots near a point)
Take the square map $\mathbf{f}(x, y) = (x^2 - y^2, 2xy)$ of @ex:inv-square-map at $\mathbf{a} = (1, 0.5)$, with $\mathbf{b} = \mathbf{f}(\mathbf{a}) = (0.75, 1)$ and
$$ A = D\mathbf{f}(\mathbf{a}) = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}, \qquad \det A = 5, \qquad A^{-1} = \frac15 \begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix} . $$
By the theorem there is a local inverse $\mathbf{g}$ near $\mathbf{b}$, and $D\mathbf{g}(\mathbf{b}) = A^{-1}$. The linear approximation gives the solution of $\mathbf{f}(\mathbf{x}) = (0.8, 1.1)$ as
$$ \mathbf{g}(0.8, 1.1) \approx \mathbf{a} + A^{-1} \begin{bmatrix} 0.05 \\ 0.1 \end{bmatrix} = (1, 0.5) + (0.04, 0.03) = (1.04, 0.53) . $$
Indeed $\mathbf{f}(1.04, 0.53) = (0.8007, 1.1024)$, and the true solution is $(1.0393, 0.5292)$, the square root of the complex number $0.8 + 1.1i$ with a positive real part.

How large is $W$ in the proof? The matrix $A$ is $\sqrt5$ times a rotation, so $\lVert A\mathbf{h} \rVert = \sqrt5 \lVert \mathbf{h} \rVert$ and $\lVert A^{-1} \rVert = 1/\sqrt5$. With $(s, t) = \mathbf{x} - \mathbf{a}$, the matrix $D\mathbf{f}(\mathbf{x}) - A$ is $\begin{bmatrix} 2s & -2t \\ 2t & 2s \end{bmatrix}$, which is $2\lVert (s, t) \rVert$ times a rotation. So @eq:inv-ift-ball asks for $2\lVert \mathbf{x} - \mathbf{a} \rVert/\sqrt5 \le \tfrac12$, and $r = \sqrt5/4 \approx 0.559$ works. Then $W$ is the set of the $\mathbf{y}$ with $\lVert \mathbf{y} - \mathbf{b} \rVert/\sqrt5 < r/2$, which is the disc of radius $5/8$ around $\mathbf{b}$. The radius $r$ is half of the distance $\lVert \mathbf{a} \rVert \approx 1.118$ from $\mathbf{a}$ to the origin, where $\det D\mathbf{f} = 0$.
:::

::: check chk:inv-inverse
1. Show that $\mathbf{f}(x, y) = (x + y^2, \ y + x^2)$ has a local inverse $\mathbf{g}$ near $\mathbf{f}(0, 0) = (0, 0)$, and find $D\mathbf{g}(0, 0)$. Use it to estimate the solution of $\mathbf{f}(x, y) = (0.01, 0.02)$ near the origin.
2. In Step 2 of the proof, why do we need the solution $\mathbf{x}$ to lie in the open ball $B(\mathbf{a}, r)$, and not only in the closed ball?
:::
