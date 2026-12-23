---
title: The classes $C^k$ and $C^\infty$
---

In N1 a function of one variable is of class $C^k$ when it has $k$ derivatives and the last one is continuous (@def:class-ck). In several variables we count partial derivatives. A partial derivative of order $k$ of $f$ is a function $\partial_{i_k} \cdots \partial_{i_2} \partial_{i_1} f$, where you differentiate by $x_{i_1}$ first, then by $x_{i_2}$, and so on, with indices $i_1, \dots, i_k$ from $1$ to $n$. A function of $n$ variables has $n^k$ such derivatives of order $k$, if they exist.

::: definition def:class-ck-rn (The classes $C^k$ on an open set)
Let $U \subseteq \mathbb{R}^n$ be open and let $k \ge 0$ be an integer. A function $f \colon U \to \mathbb{R}$ is of class $C^k$ on $U$ when all its partial derivatives of order at most $k$ exist and are continuous on $U$. It is of class $C^\infty$, or smooth, when it is of class $C^k$ for each $k$. A map $\mathbf{f} \colon U \to \mathbb{R}^m$ is of class $C^k$ when each of its components is. We write $C^k(U)$ for the set of these functions.
:::

::: lean def:class-ck-rn
:::

For $k = 0$ the class consists of the continuous functions, and for $k = 1$ it is the class of @def:class-c1-rn. Each function of class $C^1$ is differentiable (@thm:c1-implies-differentiable), and a differentiable function is continuous. Applied to the partial derivatives of order $k - 1$, this shows that the classes form a ladder, as in one variable:
$$ C^\infty(U) \subseteq \dots \subseteq C^2(U) \subseteq C^1(U) \subseteq C^0(U) . $$

::: example ex:hder-classes-examples (Examples of the classes)
1. A polynomial in $x_1, \dots, x_n$ is smooth on $\mathbb{R}^n$: each partial derivative of a polynomial is a polynomial.
2. The function $e^x \cos y$ is smooth on $\mathbb{R}^2$, since each partial derivative of it is $\pm e^x \cos y$ or $\pm e^x \sin y$.
3. The function of @ex:hder-peano-counterexample is of class $C^1$ but not of class $C^2$ on $\mathbb{R}^2$, since $f_{xy}$ is not continuous at the origin.
4. The norm $\lVert \mathbf{x} \rVert$ is smooth on $\mathbb{R}^n \setminus \{\mathbf{0}\}$, where it is the square root of a positive polynomial. It is not differentiable at $\mathbf{0}$.
:::

The rules of N1 for sums, products and compositions carry over.

::: proposition prop:hder-ck-rules (Sums, products and compositions)
Let $k \ge 0$ or $k = \infty$, and let $U \subseteq \mathbb{R}^n$ be open.

1. If $f, g \colon U \to \mathbb{R}$ are of class $C^k$, then so are $f + g$ and $fg$, and so is $f/g$ where $g \ne 0$.
2. If $\mathbf{f} \colon U \to \mathbb{R}^m$ is of class $C^k$, $V \subseteq \mathbb{R}^m$ is open with $\mathbf{f}(U) \subseteq V$, and $\mathbf{g} \colon V \to \mathbb{R}^p$ is of class $C^k$, then $\mathbf{g} \circ \mathbf{f}$ is of class $C^k$.
:::

::: proof
We use induction on $k$; the case $k = \infty$ follows from the finite cases. For $k = 0$ the statements are the rules for continuous functions (@prop:top-continuity-rules). Let $k \ge 1$ and suppose the statements hold for $k - 1$.

1. The partial derivatives are $\partial_i(f + g) = \partial_i f + \partial_i g$ and $\partial_i(fg) = (\partial_i f) g + f (\partial_i g)$, by the rules of N1 in the variable $x_i$. The functions on the right are sums and products of functions of class $C^{k-1}$, so they are of class $C^{k-1}$ by the induction hypothesis. So each $\partial_i$ of $f + g$ and $fg$ is of class $C^{k-1}$, which means that $f + g$ and $fg$ are of class $C^k$. For the quotient, $1/g$ is the composition of $g$ with the smooth function $t \mapsto 1/t$ on $t \ne 0$, and part 2 applies.
2. By the chain rule in the classical form (@eq:chain-classical), each component $g_l \circ \mathbf{f}$ has the partial derivatives
$$ \partial_i (g_l \circ \mathbf{f}) = \sum_{q=1}^{m} \big( (\partial_q g_l) \circ \mathbf{f} \big) \, \partial_i f_q . $$
Here $\partial_q g_l$ is of class $C^{k-1}$ on $V$ and $\mathbf{f}$ is of class $C^{k-1}$, so $(\partial_q g_l) \circ \mathbf{f}$ is of class $C^{k-1}$ by the induction hypothesis. The functions $\partial_i f_q$ are of class $C^{k-1}$. By part 1 for $k - 1$ the sum of products is of class $C^{k-1}$. So $g_l \circ \mathbf{f}$ is of class $C^k$.
:::

::: lean prop:hder-ck-rules
:::

For functions of class $C^k$ the order of differentiation does not matter, in any order up to $k$.

::: proposition prop:hder-order-free (The order of the partial derivatives) {lean="none: Mathlib has the symmetry of second derivatives, but not the result for partial derivatives of higher order"}
Let $f$ be of class $C^k$ on an open set $U \subseteq \mathbb{R}^n$, with $k \ge 2$. Then a partial derivative $\partial_{i_m} \cdots \partial_{i_1} f$ of order $m \le k$ depends only on how many times each index $1, \dots, n$ occurs among $i_1, \dots, i_m$, and not on their order.
:::

::: proof
Each order of the indices comes from each other order by a finite number of swaps of two neighbours. So it is enough to show that one swap does not change the derivative. A swap of the indices at the places $p$ and $p + 1$ changes $\partial_{i_{p+1}} \partial_{i_p} g$ into $\partial_{i_p} \partial_{i_{p+1}} g$, where $g = \partial_{i_{p-1}} \cdots \partial_{i_1} f$ is of class $C^{k - p + 1}$ with $k - p + 1 \ge 2$. These agree by @thm:schwarz, since the second partial derivatives of $g$ are continuous. The remaining derivatives $\partial_{i_m} \cdots \partial_{i_{p+2}}$ then act on equal functions.
:::

So a function of class $C^k$ in two variables has at most $m + 1$ different partial derivatives of order $m \le k$: one for each number $j$ of derivatives by $x$, with $m - j$ derivatives by $y$. @sec:hder-multi-index counts them in $n$ variables.

::: check chk:hder-classes
1. Is $f(x, y) = |x| y$ of class $C^1$ on $\mathbb{R}^2$? Is it of class $C^1$ on the half plane $x > 0$?
2. Let $f$ be of class $C^3$ on $\mathbb{R}^2$. List the different partial derivatives of order 3 of $f$.
:::
