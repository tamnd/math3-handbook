---
title: The Casimir element
---

We multiply each vector of a basis by its dual vector and add the products. The result is one operator on each module.

## The definition

::: definition def:ssla-casimir (Casimir element)
Let $L$ be a Lie algebra of finite dimension over a field $k$, with a nondegenerate symmetric invariant bilinear form $\beta$. Let $x_1, \dots, x_d$ be a basis of $L$, and $y_1, \dots, y_d$ its dual basis under $\beta$. On an $L$-module $W$, the **Casimir element** of $\beta$ is the operator
$$ c_\beta = \sum_{i=1}^{d} (x_i)_W(y_i)_W . $$
For a semisimple $L$ over $\mathbb{C}$ and a faithful module $V$, we write $c_V$ for the Casimir element of the trace form $\beta_V$.
:::

::: lean def:ssla-casimir
:::

The operator does not depend on the basis. Let $x'_i = \sum_j P_{ij}x_j$ be another basis, with the dual basis $y'_i = \sum_l R_{il}y_l$. Then $\delta_{ij} = \beta(x'_i, y'_j) = \sum_l P_{il}R_{jl}$, so $PR^T = I$, and then $P^TR = I$. So
$$ \sum_i x'_iy'_i = \sum_{j,l}\left(\sum_i P_{ij}R_{il}\right)x_jy_l = \sum_j x_jy_j . $$
It does depend on the form: for $t \neq 0$ the dual basis under $t\beta$ is $t^{-1}y_i$, so $c_{t\beta} = t^{-1}c_\beta$. The products $x_iy_i$ are products of operators on $W$. They are not brackets, and $c_\beta$ is in general not the action of an element of $L$.

::: algorithm alg:ssla-casimir (The matrix of the Casimir element)
Input: the matrices $X_1, \dots, X_d$ of a basis of $L$ on a module $W$, and the matrix $Q$ of @alg:ssla-dual-basis. Output: the matrix of $c_\beta$ on $W$.

1. Start with $C = 0$.
2. For each $i$, compute $Y = \sum_j Q_{ij}X_j$ and add $X_iY$ to $C$.
3. Return $C$.
:::

```go file=examples/A9/casimir/casimir.go region=casimir
c := algebras.Zero(n, n)
for i := range w {
    y := algebras.Zero(n, n) // the matrix of y_i on w
    for j := range w {
        scaledAdd(y, w[j], q[i][j])
    }
    c = algebras.Add(c, algebras.Mul(w[i], y), 1)
}
return c
```

## It commutes with the action

::: proposition prop:ssla-casimir-commutes (The Casimir element commutes with $L$) {lean="none: Mathlib has no Casimir element of a module of a semisimple Lie algebra"}
Let $L$ and $\beta$ be as in @def:ssla-casimir, over a field $k$. Then $x_Wc_\beta = c_\beta x_W$ for every $L$-module $W$ and every $x \in L$.
:::

::: proof
For operators, $[a, bc] = abc - bca = [a, b]c + b[a, c]$. Let $[x, x_i] = \sum_j a_{ij}x_j$. By @lem:ssla-dual-action, $[x, y_i] = -\sum_j a_{ji}y_j$. We write $x$ for $x_W$. Then
$$ [x, c_\beta] = \sum_i [x, x_i]y_i + \sum_i x_i[x, y_i] = \sum_{i,j} a_{ij}x_jy_i - \sum_{i,j} a_{ji}x_iy_j . $$
When we exchange the names $i$ and $j$ in the second sum, it becomes the first. So the difference is $0$.
:::

So $c_\beta$ is a homomorphism of $L$-modules from $W$ to $W$. Its kernel, its image and its eigenspaces are submodules.

::: proposition prop:ssla-casimir-scalar (The scalar of the Casimir element) {lean="none: Mathlib has no Casimir element of a module of a semisimple Lie algebra"}
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$, and let $V$ be a faithful $L$-module of finite dimension.

1. The trace of $c_V$ on $V$ is $\dim L$.
2. If $V$ is irreducible, then $c_V$ acts on $V$ as the number $\dim L/\dim V$.
:::

::: proof
1. The trace is $\sum_i \operatorname{tr}(x_iy_i) = \sum_i \beta_V(x_i, y_i) = \dim L$.
2. Let $\lambda$ be an eigenvalue of $c_V$. Its eigenspace is a submodule and is not $0$, so it is $V$. So $c_V = \lambda \operatorname{id}$, and $\lambda \dim V = \dim L$ by part 1.
:::

The proof of part 2 uses the idea of [[schur-lemma|Schur's lemma]], and it needs an eigenvalue in $\mathbb{C}$. For any nondegenerate invariant $\beta$, the same argument shows that $c_\beta$ acts on each irreducible module as a number.

## Values for $\mathfrak{sl}_2$ and $\mathfrak{sl}_3$

::: example ex:ssla-casimir-sl2 (The Casimir element of $\mathfrak{sl}_2$)
Take the form $\operatorname{tr}(xy)$ of $\mathbb{C}^2$. By @ex:ssla-dual-sl2 its Casimir element is
$$ c = ef + \tfrac12h^2 + fe, $$
the operator of @prop:sltw-c-central. On $V(m)$ it is a number (@prop:sltw-c-scalar). We find the number on $v_0$ again: $efv_0 = mv_0$, $\tfrac12h^2v_0 = \tfrac12m^2v_0$ and $fev_0 = 0$. So
$$ c = \tfrac12m(m + 2) \quad \text{on } V(m) . $$
On $V(1)$ this is $\tfrac32 = \dim L/\dim V$. The Killing form is $4\operatorname{tr}(xy)$, so its Casimir element is $\tfrac14c$, with the value $\tfrac18m(m + 2)$ on $V(m)$. On the adjoint module $V(2)$ it is $1$, as @prop:ssla-casimir-scalar says, since $\dim L = \dim V$ there.

With the form of $V(m)$ itself, $c_{V(m)} = 3/(m + 1)$. This agrees with @eq:ssla-trace-vm: we have $\tfrac12m(m + 2)$ divided by $\tfrac16m(m + 1)(m + 2)$.
:::

The numbers $\tfrac12m(m + 2)$ are different for different $m \ge 0$ (@fig:ssla-casimir-values). So one operator tells the irreducible modules of $\mathfrak{sl}_2$ apart.

::: figure fig:ssla-casimir-values {fig=a9-ssla-casimir-values width=0.85}
The value of the Casimir element of $\mathfrak{sl}_2$ on $V(m)$ for $m = 0, \dots, 6$. The upper dots are the values $\tfrac12m(m + 2)$ for the trace form of $\mathbb{C}^2$. The lower dots are the values $\tfrac18m(m + 2)$ for the Killing form. The value on $V(2)$ is $4$ for the first form and $1$ for the second.
:::

::: example ex:ssla-casimir-sl3 (The Casimir element of $\mathfrak{sl}_3$)
Take $\operatorname{tr}(xy)$ on $\mathbb{C}^3$ and the dual bases of @ex:ssla-dual-sl3. On $\mathbb{C}^3$,
$$ c = \sum_{i \neq j} E_{ij}E_{ji} + \tfrac13H_1(2H_1 + H_2) + \tfrac13H_2(H_1 + 2H_2) . $$
The first sum is $2I$, since each $E_{ii}$ comes from two $j$. The next two terms are $\tfrac13\operatorname{diag}(2, 1, 0)$ and $\tfrac13\operatorname{diag}(0, 1, 2)$, with the sum $\tfrac23I$. So $c = \tfrac83I$, which is $\dim L/\dim V = 8/3$.

On the adjoint module, the Casimir element of $\kappa$ is $1$ by @prop:ssla-casimir-scalar. Since $\kappa = 6\operatorname{tr}(xy)$ (@prop:kill-sl-n), the Casimir element of $\operatorname{tr}(xy)$ is $6$ there.
:::

::: example ex:ssla-casimir-tensor (Tensor products of $\mathfrak{sl}_3$)
Let $V = \mathbb{C}^3$ with the standard basis $e_1, e_2, e_3$, and keep the form $\operatorname{tr}(xy)$. The matrix of $c$ on $V \otimes V$ has the eigenvalue $\tfrac{20}{3}$ six times and $\tfrac83$ three times. The eigenspaces are submodules. They are the symmetric and the skew tensors, since $c = \tfrac{14}{3} + 2\tau$ with $\tau(v \otimes w) = w \otimes v$. On $V \otimes V^*$ the eigenvalues are $6$, eight times, and $0$ once. The eigenspaces are the submodules $\mathfrak{sl}_3$ and $\mathbb{C}\operatorname{id}$ of $\mathfrak{gl}(V) \cong V \otimes V^*$. The package `examples/A9/casimir` computes these numbers.
:::

So the Casimir element separates irreducible submodules on which it has different values. The next section uses this.

::: check chk:ssla-casimir
1. For which $V(m)$ is the Casimir element of the Killing form of $\mathfrak{sl}_2$ equal to $3$?
2. Let $W$ be a trivial $L$-module. What is $c_\beta$ on $W$?
3. Compute $ef + \tfrac12h^2 + fe$ on $v_m \in V(m)$ without the proposition, and compare.
:::
