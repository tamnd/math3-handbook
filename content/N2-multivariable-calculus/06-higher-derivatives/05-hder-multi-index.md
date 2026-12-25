---
title: Taylor's formula of higher order
---

For orders above two the sums over the indices $i_1, \dots, i_m$ grow long. By @prop:hder-order-free the order of the indices does not matter for a function of class $C^m$; only the number of times each index occurs does. Multi-indices record these numbers.

::: definition def:multi-index (Multi-indices)
A **multi-index** of length $n$ is a list $\alpha = (\alpha_1, \dots, \alpha_n)$ of integers $\alpha_i \ge 0$. Its order is $|\alpha| = \alpha_1 + \dots + \alpha_n$, and its factorial is $\alpha! = \alpha_1! \cdots \alpha_n!$. For $\mathbf{h} \in \mathbb{R}^n$ we write $\mathbf{h}^\alpha = h_1^{\alpha_1} \cdots h_n^{\alpha_n}$. For a function $f$ of class $C^{|\alpha|}$ we write
$$ \partial^\alpha f = \partial_1^{\alpha_1} \cdots \partial_n^{\alpha_n} f , $$
the partial derivative with $\alpha_i$ derivatives by $x_i$ for each $i$, in any order.
:::

::: lean def:multi-index
:::

For example, in two variables the multi-index $\alpha = (1, 2)$ has the order $3$ and the factorial $1! \, 2! = 2$, and $\mathbf{h}^\alpha = h k^2$ and $\partial^\alpha f = f_{xyy}$ for $\mathbf{h} = (h, k)$. The multi-index $(0, 0)$ gives $\partial^{(0,0)} f = f$. @fig:hder-multi-index-grid shows the multi-indices of order at most 3 in two variables.

::: figure fig:hder-multi-index-grid {fig=n2-multi-index-grid width=0.55}
The multi-indices $\alpha = (\alpha_1, \alpha_2)$ of order at most 3 in two variables, as points of a grid. Each point carries its monomial $x^{\alpha_1} y^{\alpha_2}$. The points of order $m$ lie on the line $\alpha_1 + \alpha_2 = m$, and there are $m + 1$ of them.
:::

The number of multi-indices of order $m$ in $n$ variables is the number of ways to write $m$ as an ordered sum of $n$ integers $\ge 0$, which is $\binom{m + n - 1}{n - 1}$. In two variables this is $m + 1$, as in the figure. The multinomial theorem reads, in this notation,
$$ (h_1 + \dots + h_n)^m = \sum_{|\alpha| = m} \frac{m!}{\alpha!} \, \mathbf{h}^\alpha . $$ {#eq:hder-multinomial}
The coefficient $m!/\alpha!$ counts the lists $(i_1, \dots, i_m)$ of indices in which each $i$ occurs $\alpha_i$ times. There are $m!$ orders of $m$ places, and the $\alpha_i!$ orders of the places that hold $i$ give the same list.

::: lemma lem:hder-derivatives-along-segment (Derivatives along a segment) {lean="none: the statement uses multi-indices and the partial derivatives for them, which this library has not defined yet"}
Let $f$ be of class $C^m$ on an open set $U \subseteq \mathbb{R}^n$, and let $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ on an open interval of values $t$ with $\mathbf{a} + t\mathbf{h} \in U$. Then
$$ \frac{\varphi^{(m)}(t)}{m!} = \sum_{|\alpha| = m} \frac{\partial^\alpha f(\mathbf{a} + t\mathbf{h})}{\alpha!} \, \mathbf{h}^\alpha . $$ {#eq:hder-phi-m}
:::

::: proof
We show by induction on $j \le m$ that
$$ \varphi^{(j)}(t) = \sum_{i_1, \dots, i_j = 1}^{n} h_{i_1} \cdots h_{i_j} \, \partial_{i_j} \cdots \partial_{i_1} f(\mathbf{a} + t\mathbf{h}) . $$
For $j = 0$ this is the definition of $\varphi$. If it holds for $j < m$, each term is a constant times a function $g(\mathbf{a} + t\mathbf{h})$ with $g$ of class $C^1$. By @eq:chain-along-curve its derivative is $\sum_{i} h_{i} \, \partial_{i} g(\mathbf{a} + t\mathbf{h})$, which gives the formula for $j + 1$. For $j = m$, group the lists $(i_1, \dots, i_m)$ by the multi-index $\alpha$ that counts their indices. By @prop:hder-order-free all lists of one group give the same derivative $\partial^\alpha f$ and the same product $\mathbf{h}^\alpha$, and by the count above a group has $m!/\alpha!$ lists. Divide by $m!$.
:::

With the lemma the theorem of N1 carries over to all orders, in the same way as in @sec:hder-taylor.

::: theorem thm:taylor-higher-order-rn (Taylor's formula of order $k$) {lean="none: the statement uses multi-indices and the partial derivatives for them, which this library has not defined yet"}
Let $U \subseteq \mathbb{R}^n$ be open, let $k \ge 1$, and let $[\mathbf{a}, \mathbf{a} + \mathbf{h}] \subseteq U$.

1. If $f$ is of class $C^{k+1}$ on $U$, there is a point $\mathbf{c}$ on the segment $[\mathbf{a}, \mathbf{a} + \mathbf{h}]$ with
$$ f(\mathbf{a} + \mathbf{h}) = \sum_{|\alpha| \le k} \frac{\partial^\alpha f(\mathbf{a})}{\alpha!} \, \mathbf{h}^\alpha + \sum_{|\alpha| = k + 1} \frac{\partial^\alpha f(\mathbf{c})}{\alpha!} \, \mathbf{h}^\alpha . $$ {#eq:hder-taylor-k-lagrange}
2. If $f$ is of class $C^k$ on $U$, then as $\mathbf{h} \to \mathbf{0}$
$$ f(\mathbf{a} + \mathbf{h}) = \sum_{|\alpha| \le k} \frac{\partial^\alpha f(\mathbf{a})}{\alpha!} \, \mathbf{h}^\alpha + o(\lVert \mathbf{h} \rVert^k) . $$ {#eq:hder-taylor-k-peano}
:::

::: proof
1. The function $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ is $k + 1$ times differentiable on an open interval that contains $[0, 1]$. By @thm:taylor-lagrange there is a $\tau \in (0, 1)$ with
$$ \varphi(1) = \sum_{m=0}^{k} \frac{\varphi^{(m)}(0)}{m!} + \frac{\varphi^{(k+1)}(\tau)}{(k+1)!} . $$
Replace each term by @eq:hder-phi-m, and let $\mathbf{c} = \mathbf{a} + \tau\mathbf{h}$.
2. Take a ball $B(\mathbf{a}, r) \subseteq U$ and $\lVert \mathbf{h} \rVert < r$. Part 1 with $k - 1$ in place of $k$ (for $k = 1$ this is the mean value theorem, @prop:chain-mvt-scalar) gives a point $\mathbf{c}$ on the segment with
$$ f(\mathbf{a} + \mathbf{h}) = \sum_{|\alpha| \le k} \frac{\partial^\alpha f(\mathbf{a})}{\alpha!} \, \mathbf{h}^\alpha + \sum_{|\alpha| = k} \frac{\partial^\alpha f(\mathbf{c}) - \partial^\alpha f(\mathbf{a})}{\alpha!} \, \mathbf{h}^\alpha . $$
Each coordinate satisfies $|h_i| \le \lVert \mathbf{h} \rVert$, so $|\mathbf{h}^\alpha| \le \lVert \mathbf{h} \rVert^k$ for $|\alpha| = k$. Since $\alpha! \ge 1$, the last sum is at most $\lVert \mathbf{h} \rVert^k$ times $\sum_{|\alpha| = k} |\partial^\alpha f(\mathbf{c}) - \partial^\alpha f(\mathbf{a})|$, and this sum of finitely many terms tends to 0 as $\mathbf{h} \to \mathbf{0}$, by the continuity of the derivatives of order $k$ at $\mathbf{a}$.
:::

For $k = 2$ the sum over $|\alpha| = 2$ is $\tfrac12 \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \mathbf{h}$, and the theorem gives back @thm:taylor-second-order-rn with one more order of smoothness in part 1. In two variables the terms of order $m$ are
$$ \sum_{j=0}^{m} \frac{1}{j! \, (m - j)!} \, \frac{\partial^m f}{\partial x^j \, \partial y^{m-j}}(\mathbf{a}) \, h^j k^{m-j} = \frac{1}{m!} \sum_{j=0}^{m} \binom{m}{j} \frac{\partial^m f}{\partial x^j \, \partial y^{m-j}}(\mathbf{a}) \, h^j k^{m-j} , $$
with the binomial coefficients of N1.

::: example ex:hder-taylor-three (A Taylor polynomial of order three)
Let $f(x, y) = e^x \cos y$ at the origin. The derivatives of order 3 are $f_{xxx} = e^x \cos y$, $f_{xxy} = -e^x \sin y$, $f_{xyy} = -e^x \cos y$ and $f_{yyy} = e^x \sin y$, with the values $1, 0, -1, 0$ at the origin. The multi-indices $(3, 0)$ and $(1, 2)$ have the factorials $6$ and $2$. So the terms of order 3 are $x^3/6 - xy^2/2$, and
$$ T_3(x, y) = 1 + x + \tfrac12 (x^2 - y^2) + \tfrac16 (x^3 - 3xy^2) . $$
At $(0.1, 0.2)$ this gives $1.0831667$, against the value $1.0831411$ of $f$. The error has dropped from $0.0019$ for $T_2$ to $0.000026$.
:::

::: check chk:hder-multi-index
1. List the multi-indices of order 2 in three variables, with their factorials. How many are there?
2. In the Taylor polynomial of order 4 of a function of two variables, what is the coefficient of $h^2 k^2$?
:::
