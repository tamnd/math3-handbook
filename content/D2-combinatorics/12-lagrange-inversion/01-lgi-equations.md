---
title: Equations of the form T = x φ(T)
---

Chapters 7 and 8 found an equation for each class of trees. A plane tree is a root and a sequence of plane trees, so its series satisfies $P = x/(1 - P)$ by @eq:smb-plane-trees. A rooted labelled tree is a root and a set of rooted labelled trees, so its exponential series satisfies $T = x \, e^{T}$ by @thm:lbl-tree-equation. A ternary tree is a root with three places for subtrees, each empty or filled. Counted by the number of nodes, its series satisfies $T = x \, (1 + T)^3$. All three equations have the shape
$$ T = x \, \phi(T) , $$ {#eq:lgi-equation}
where $\phi(w) = \sum_{k \ge 0} \phi_k w^k$ is a formal power series. The coefficient $\phi_k$ is the weight of a node with $k$ children: 1 for the plane trees, $1/k!$ for the labelled trees, and $\binom{3}{k}$ for the ternary trees.

## One solution

The composition $\phi(T)$ makes sense when $T$ has the constant term 0, as D1 showed: then $T^k$ has no terms below $x^k$, and each coefficient of $\sum_k \phi_k T^k$ is a finite sum.

::: theorem thm:lgi-unique-solution (The equation has one solution) {lean="none: this library has only the compositional inverse, not the solution of the equation"}
Let $\phi$ be a formal power series.

1. The equation @eq:lgi-equation has exactly one solution $T$ with $T(0) = 0$. Its coefficient $t_n$ is a polynomial in $\phi_0, \dots, \phi_{n-1}$ with integer coefficients.
2. Let $F$ be a formal power series with $F(0) = 0$ and $f_1 \ne 0$. Then exactly one series $G$ with $G(0) = 0$ satisfies $F(G(x)) = x$. It also satisfies $G(F(x)) = x$.
:::

::: proof
1. Write $T = \sum_{n \ge 1} t_n x^n$. The coefficient of $x^n$ in $x \, \phi(T)$ is the coefficient of $x^{n-1}$ in $\sum_k \phi_k T^k$. The power $T^k$ has no terms below $x^k$, and its coefficient of $x^{n-1}$ is a sum of products $t_{j_1} \cdots t_{j_k}$ with $j_1 + \dots + j_k = n - 1$, so each $j_i \le n - 1$. So the equation reads
$$ t_n = \sum_{k = 0}^{n-1} \phi_k \sum_{j_1 + \dots + j_k = n - 1} t_{j_1} \cdots t_{j_k} , $$
with all $j_i \ge 1$, and the right side involves only $t_1, \dots, t_{n-1}$. So the equation determines $t_1, t_2, \dots$ one after the other, and by induction on $n$ each $t_n$ is a polynomial in $\phi_0, \dots, \phi_{n-1}$ with integer coefficients.

2. Put $\phi(w) = w/F(w) = 1/(f_1 + f_2 w + f_3 w^2 + \dots)$. This is a formal power series, since $f_1 \ne 0$, and $F(w) = w/\phi(w)$. For a series $G$ with $G(0) = 0$, the equation $F(G) = x$ reads $G/\phi(G) = x$, that is, $G = x \, \phi(G)$. By part 1 it has exactly one solution. Its coefficient $g_1 = \phi_0 = 1/f_1$ is not 0, so $G$ has a series $H$ with $G(H(x)) = x$ in the same way. Composition is associative, as for polynomials. So $F = F(G(H)) = (F \circ G)(H) = H$, and $G(F(x)) = G(H(x)) = x$.
:::

The first terms are $t_1 = \phi_0$, $t_2 = \phi_0 \phi_1$ and $t_3 = \phi_0 \phi_1^2 + \phi_0^2 \phi_2$. Each product of coefficients is a tree: $\phi_0 \phi_1^2$ is the path with three nodes, whose nodes have 1, 1 and 0 children, and $\phi_0^2 \phi_2$ is the root with two leaves. In @sec:lgi-plane-trees this reading becomes the second proof of Lagrange's formula. If $\phi_0 = 0$, then the only solution is $T = 0$, since a tree needs a leaf.

::: definition def:lgi-compositional-inverse (Compositional inverse)
Let $F$ be a formal power series with $F(0) = 0$. A formal power series $G$ with $G(0) = 0$ and $F(G(x)) = x$ is a **compositional inverse** of $F$.
:::

::: lean def:lgi-compositional-inverse
:::

By @thm:lgi-unique-solution, a series $F$ with $F(0) = 0$ has a compositional inverse exactly when $f_1 \ne 0$, and the inverse is unique. When $f_1 = 0$, the series $F(G)$ has no term in $x$, so no $G$ works. The proof of part 2 shows that finding the inverse of $F(w) = w/\phi(w)$ and solving $T = x \, \phi(T)$ are the same task. We write $\psi(w) = w/\phi(w)$ from now on, so that $T$ is the compositional inverse of $\psi$.

::: example ex:lgi-inverse-plane-trees (Two inverses)
The plane trees satisfy $P = x/(1 - P)$, that is, $P - P^2 = x$. So $P$ is the compositional inverse of $\psi(w) = w - w^2$, and $\phi(w) = 1/(1 - w)$. The quadratic formula with the sign that gives $P(0) = 0$ yields $P = \bigl(1 - \sqrt{1 - 4x}\bigr)/2$, the series of D1 for the Catalan numbers, $P = x + x^2 + 2x^3 + 5x^4 + \dots$.

The rooted labelled trees satisfy $T e^{-T} = x$. So $T$ is the compositional inverse of $\psi(w) = w \, e^{-w}$. No formula with roots or logarithms gives $T$. Its coefficients come from Lagrange's formula in @sec:lgi-cayley.
:::

## Iteration

The proof of @thm:lgi-unique-solution computes $t_n$ from the earlier coefficients, but each step expands $\phi(T)$ again. A simpler scheme repeats the equation itself. Put $T_0 = 0$ and
$$ T_{j+1} = x \, \phi(T_j) \qquad (j \ge 0) . $$ {#eq:lgi-iteration}

::: proposition prop:lgi-iteration (Iteration) {lean="none: needs the solution `T` of `T = x φ(T)`, which is not stated yet (part 1 of thm:lgi-unique-solution)"}
For each $j \ge 0$, the series $T_j$ and $T$ have the same coefficients of $x^0, x^1, \dots, x^j$.
:::

::: proof
For $j = 0$ both have the constant term 0. Suppose that $T_j - T$ has no terms below $x^{j+1}$. Then $T_j^k - T^k = (T_j - T)(T_j^{k-1} + \dots + T^{k-1})$ has no terms below $x^{j+1}$ either, and nor has $\phi(T_j) - \phi(T)$. Multiplication by $x$ raises each degree by one, so $T_{j+1} - T = x \bigl(\phi(T_j) - \phi(T)\bigr)$ has no terms below $x^{j+2}$.
:::

Each step fixes at least one more coefficient. @fig:lgi-iteration shows the iteration for the plane trees. There $T_1 = x$, $T_2 = x/(1 - x)$ and $T_3 = x(1 - x)/(1 - 2x)$. In this example each step fixes exactly one more coefficient.

::: figure fig:lgi-iteration {fig=d2-lgi-iteration width=0.9}
The coefficients of $x^1, \dots, x^8$ in the iterates $T_1, \dots, T_7$ for $\phi(w) = 1/(1 - w)$, one row for each $T_j$. The coloured entries are equal to the Catalan number $C_{n-1}$ of the solution, which is the last row. The row of $T_j$ agrees with the solution up to $x^j$.
:::

Iteration takes $n$ steps for $n$ coefficients, and each step composes two series. The Go function `Iterate` in `examples/D2/lagrange` does this with the exact series of `examples/D2/series`. Lagrange's formula in the next section gives each coefficient by itself.

::: check chk:lgi-equations
1. Find $t_1, t_2, t_3, t_4$ for $T = x \, (1 + T)^2$ by iteration.
2. Find the compositional inverse of $F(w) = w/(1 + w)$, and check that $G(F(x)) = x$.
3. Which of the series $w + w^2$, $w^2 + w^3$ and $e^w - 1$ have a compositional inverse?
:::
