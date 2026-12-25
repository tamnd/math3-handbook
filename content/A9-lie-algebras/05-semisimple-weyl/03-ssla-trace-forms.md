---
title: Trace forms of faithful modules
---

Chapter 4 used the trace form of the adjoint module. Other modules give trace forms that are often easier to compute, such as $\operatorname{tr}(xy)$ on $\mathfrak{sl}_n$.

## Nondegenerate trace forms

An $L$-module $V$ is called faithful when only $x = 0$ acts as $0$ on $V$. So $x \mapsto x_V$ is an isomorphism from $L$ to a subalgebra of $\mathfrak{gl}(V)$. Recall $\beta_V(x, y) = \operatorname{tr}(x_Vy_V)$ (@def:kill-trace-form).

::: proposition prop:ssla-trace-nondegenerate (Trace forms of faithful modules) {lean="none: needs Cartan's criterion, which Mathlib has only in an auxiliary form"}
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$, and let $V$ be a faithful $L$-module of finite dimension. Then the trace form $\beta_V$ is nondegenerate.
:::

::: proof
Let $S$ be the radical of $\beta_V$, the space of the $x \in L$ with $\beta_V(x, y) = 0$ for all $y \in L$. The form is invariant (@prop:kill-invariant), so $S = L^{\perp}$ is an ideal of $L$ (@prop:kill-perp-ideal). Let $S_V \subseteq \mathfrak{gl}(V)$ be the image of $S$. For all $x, y \in S$ we have $\operatorname{tr}(x_Vy_V) = 0$. So $S_V$ is solvable by Cartan's criterion (@thm:kill-cartan-solvable). Since $V$ is faithful, $S \cong S_V$, and $S$ is a solvable ideal of $L$. Since $\operatorname{Rad} L = 0$, $S = 0$.
:::

::: example ex:ssla-trace-forms (Faithful or not, semisimple or not)
1. The module $V(m)$ of $\mathfrak{sl}_2$ is faithful for $m \ge 1$: the kernel of the action is an ideal, $h$ does not act as $0$, and $\mathfrak{sl}_2$ is simple (@thm:lalg-sl2-simple). For $m = 0$ the form is $0$.
2. On $V(m)$, $ef v_i = (i + 1)(m - i)v_i$ and $h^2v_i = (m - 2i)^2v_i$. The sums over $i$ are
$$ \beta_{V(m)}(e, f) = \frac{m(m + 1)(m + 2)}{6}, \qquad \beta_{V(m)}(h, h) = \frac{m(m + 1)(m + 2)}{3} . $$ {#eq:ssla-trace-vm}
For the pairs $(e, e)$, $(f, f)$, $(e, h)$ and $(h, f)$ the product shifts the eigenvalue of $h$, so its trace is $0$. So $\beta_{V(m)}$ is $\tfrac16m(m + 1)(m + 2)$ times the form $\operatorname{tr}(xy)$ of $\mathbb{C}^2$. For $m = 2$ the factor is $4$, as in $\kappa = 4\operatorname{tr}(xy)$.
3. The module $\mathbb{C}^2$ of $\mathfrak{b}_2$ is faithful. But $\operatorname{tr}(E_{12}y) = y_{21} = 0$ for all $y \in \mathfrak{b}_2$. So the form is degenerate, and $\mathfrak{b}_2$ is not semisimple.
:::

## Dual bases

Let $\beta$ be a nondegenerate symmetric bilinear form on $L$, and let $x_1, \dots, x_d$ be a basis of $L$. The map $y \mapsto \beta(\,\cdot\,, y)$ is an isomorphism from $L$ to $L^*$. So there are unique $y_1, \dots, y_d \in L$ with
$$ \beta(x_i, y_j) = \delta_{ij} . $$ {#eq:ssla-dual}
We call $y_1, \dots, y_d$ the dual basis of $x_1, \dots, x_d$ under $\beta$. The isomorphism carries it to the [[dual-basis|dual basis]] of A2 (@def:dual-basis). Every $z \in L$ has the coordinates
$$ z = \sum_j \beta(z, y_j)x_j = \sum_j \beta(z, x_j)y_j . $$ {#eq:ssla-coordinates}
To check the second equation, take $\beta(\,\cdot\,, x_i)$ of both sides. The first is checked with $y_i$.

::: algorithm alg:ssla-dual-basis (The dual basis under a form)
Input: the matrix $G$ with the entries $\beta(x_i, x_j)$ of a symmetric form over $\mathbb{Q}$. Output: a matrix $Q$ with $y_i = \sum_j Q_{ij}x_j$, or the answer that $\beta$ is degenerate.

1. For each $i$, solve the linear system $Gq = u_i$, where $u_i$ is the $i$-th unit vector.
2. If a system has no solution, $\beta$ is degenerate. Stop.
3. Return the matrix $Q$ whose $i$-th row is the solution $q$ for $i$.
:::

The $k$-th entry of $Gq$ is $\beta(x_k, \sum_j q_jx_j)$, so step 1 is @eq:ssla-dual. The matrix $Q$ is $G^{-1}$, which is symmetric.

::: example ex:ssla-dual-sl2 (Dual bases in $\mathfrak{sl}_2$)
Under $\operatorname{tr}(xy)$ on $\mathbb{C}^2$, the nonzero values on the basis are $\operatorname{tr}(ef) = 1$ and $\operatorname{tr}(h^2) = 2$. So the dual basis of $e, h, f$ is $f, \tfrac12h, e$ (@fig:ssla-dual-bases). Under $\kappa = 4\operatorname{tr}(xy)$ the dual basis is $\tfrac14f, \tfrac18h, \tfrac14e$: when the form grows by a factor, the dual basis shrinks by it.
:::

::: figure fig:ssla-dual-bases {fig=a9-ssla-dual-bases width=0.75}
The basis $e, h, f$ of $\mathfrak{sl}_2$ on the left and its dual basis under the trace form of $\mathbb{C}^2$ on the right. The three lines join the pairs with the value $1$. The other six values are $0$.
:::

::: example ex:ssla-dual-sl3 (Dual bases in $\mathfrak{sl}_3$)
Take the basis $E_{ij}$ with $i \neq j$, $H_1 = E_{11} - E_{22}$ and $H_2 = E_{22} - E_{33}$ of $\mathfrak{sl}_3$, with the form $\operatorname{tr}(xy)$. Since $\operatorname{tr}(E_{ij}E_{kl})$ is $1$ for $(k, l) = (j, i)$ and $0$ otherwise, the dual vector of $E_{ij}$ is $E_{ji}$. On $H_1, H_2$ the matrix of the form is
$$ \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix} \quad \text{with the inverse} \quad \frac13\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} . $$
So the dual vectors of $H_1$ and $H_2$ are $\tfrac13(2H_1 + H_2) = \tfrac13\operatorname{diag}(2, -1, -1)$ and $\tfrac13(H_1 + 2H_2) = \tfrac13\operatorname{diag}(1, 1, -2)$.
:::

## The action on the two bases

For an invariant form, the matrices of $\operatorname{ad} x$ in the two bases are closely related.

::: lemma lem:ssla-dual-action (The adjoint map in dual bases) {lean="none: a computation in dual bases for the Casimir element, which Mathlib does not have"}
Let $L$ be a Lie algebra over a field $k$ with a nondegenerate symmetric invariant bilinear form $\beta$. Let $x_1, \dots, x_d$ be a basis with the dual basis $y_1, \dots, y_d$. Let $x \in L$ and $[x, x_i] = \sum_j a_{ij}x_j$. Then $[x, y_i] = -\sum_j a_{ji}y_j$.
:::

::: proof
By @eq:ssla-coordinates the coefficient of $y_j$ in $[x, y_i]$ is $\beta([x, y_i], x_j) = \beta(x_j, [x, y_i])$. The form is invariant, $\beta([u, v], w) = \beta(u, [v, w])$. So
$$ \beta(x_j, [x, y_i]) = \beta([x_j, x], y_i) = -\beta([x, x_j], y_i) = -\sum_l a_{jl}\,\beta(x_l, y_i) = -a_{ji} . $$
:::

For $x = h$ in $\mathfrak{sl}_2$, the numbers $a_{ii}$ are $2, 0, -2$ in the basis $e, h, f$. On the dual basis $f, \tfrac12h, e$ the element $h$ has the eigenvalues $-2, 0, 2$, as the lemma says.

::: check chk:ssla-trace-forms
1. Find the dual basis of $e + f$, $e - f$, $h$ in $\mathfrak{sl}_2$ under $\operatorname{tr}(xy)$.
2. Let $V$ be a faithful $L$-module. Is $V \oplus V$ faithful? How are the two trace forms related?
3. In $\mathfrak{so}_3$ with the basis $e_1, e_2, e_3$ and the action on $\mathbb{C}^3$ by $v \mapsto e_i \times v$, $\operatorname{tr}(e_ie_j) = -2\delta_{ij}$. Find the dual basis.
:::
