---
title: The quotient space
---

The cosets of $W$ can be added and multiplied by scalars. This section shows that the operations do not depend on the representatives, so that the cosets form a vector space, and it gives a way to compute in it.

## The operations on cosets

Define
$$ (u + W) + (v + W) = (u + v) + W , \qquad c(v + W) = cv + W . $$ {#eq:quo-operations}
The right sides use the representatives $u$ and $v$. A coset has many representatives, so we must check that another choice gives the same result.

::: proposition prop:quo-well-defined (The operations are well defined)
If $u + W = u' + W$ and $v + W = v' + W$, then $(u + v) + W = (u' + v') + W$ and $cu + W = cu' + W$ for each scalar $c$.
:::

::: proof
By @prop:quo-coset-equal, $u - u'$ and $v - v'$ lie in $W$. Then $(u + v) - (u' + v') = (u - u') + (v - v')$ lies in $W$, since $W$ is closed under sums, and $cu - cu' = c(u - u')$ lies in $W$, since $W$ is closed under multiples. By @prop:quo-coset-equal again, the cosets are equal.
:::

::: lean prop:quo-well-defined
:::

@fig:quo-coset-sum shows the proof for a line $W$ in the plane. Two choices of representatives give two different vectors $u + v$ and $u' + v'$, but both lie on the same parallel line.

::: figure fig:quo-coset-sum {fig=a2-quo-coset-sum width=0.8}
Adding the cosets $u + W$ and $v + W$ of the line $W$ spanned by $(1, 1)$. The representatives $u$, $v$ and $u'$, $v'$ give different sums, but $u + v$ and $u' + v'$ lie on the same coset $(u + v) + W$.
:::

::: definition def:quo-quotient-space (Quotient space)
The set of the cosets of $W$ in $V$, with the operations @eq:quo-operations, is the **quotient space** $V/W$, read "$V$ modulo $W$".
:::

::: lean def:quo-quotient-space
:::

The eight rules of a vector space (@def:vector-space) hold in $V/W$ because they hold in $V$: each rule for cosets is the same rule for representatives. The zero of $V/W$ is the coset $0 + W = W$, and the negative of $v + W$ is $-v + W$. Note that $v + W$ is the zero of $V/W$ exactly when $v$ is in $W$.

::: definition def:quo-quotient-map (Quotient map)
The **quotient map** $q \colon V \to V/W$ sends $v$ to $v + W$.
:::

::: lean def:quo-quotient-map
:::

By @eq:quo-operations, $q(u + v) = q(u) + q(v)$ and $q(cv) = c\,q(v)$, so $q$ is linear. It is onto, since each coset $v + W$ is $q(v)$, and its kernel is $W$. It is the quotient map of F1 (@def:quotient-set) for the relation $u - v \in W$, now a linear map.

## A basis of the quotient

::: theorem thm:quo-dimension (The dimension of a quotient)
Let $(w_j)_{j \in J}$ be a basis of $W$, and extend it to a basis $(w_j)_{j \in J} \cup (v_k)_{k \in K}$ of $V$. Then the cosets $(v_k + W)_{k \in K}$ form a basis of $V/W$. In particular, if $V$ is finite-dimensional,
$$ \dim V/W = \dim V - \dim W . $$ {#eq:quo-dimension}
:::

::: proof
The extension exists by @thm:fld-basis-exists. The cosets span: each $v$ is $\sum a_j w_j + \sum b_k v_k$, and $q$ is linear and zero on each $w_j$, so $v + W = \sum b_k (v_k + W)$. They are independent: if $\sum b_k (v_k + W) = 0$, then $\sum b_k v_k$ lies in $W$, so it equals some $\sum a_j w_j$. Then $\sum b_k v_k - \sum a_j w_j = 0$ is a combination of the basis of $V$, and all $b_k$ are 0. Different $k$ give different cosets, since $v_k - v_l$ is not in $W$ for $k \neq l$.
:::

::: lean thm:quo-dimension
:::

For a plane $W$ in $\mathbb{R}^3$, extend a basis $w_1$, $w_2$ of $W$ by one vector $v_1$ off the plane. Then $\mathbb{R}^3/W$ is a line with the basis $v_1 + W$, and each parallel plane is $t v_1 + W$ for exactly one $t$.

## Computing in F^n / W

To compute in $F^n/W$ we need one name for each coset. Let $W$ be the row space of a matrix, and bring the matrix to its reduced row echelon form (@alg:fld-rref). Its nonzero rows $r_1, \dots, r_k$ form a basis of $W$, the row $r_i$ has the entry 1 in its pivot column $p_i$, and the other rows are 0 in that column. Subtracting $v_{p_i} r_i$ from $v$ makes the entry $p_i$ zero and keeps the other pivot entries as they are.

::: algorithm alg:quo-normal-form (Normal form modulo a subspace)
1. bring a spanning list of $W$ to reduced row echelon form, with nonzero rows $r_1, \dots, r_k$ and pivot columns $p_1, \dots, p_k$
2. set $u = v$
3. for $i = 1, \dots, k$
4. | replace $u$ by $u - u_{p_i} r_i$
5. return $u$, the normal form of $v$
:::

```go file=examples/A2/quotient/quotient.go region=normal
for i, col := range w.Pivots {
    if f.IsZero(u[col]) {
        continue
    }
    c := f.Neg(u[col]) // subtract u[col] times basis row i
    for j := range u {
        u[j] = f.Add(u[j], f.Mul(c, w.Basis[i][j]))
    }
}
```

::: proposition prop:quo-normal-form (The normal form) {lean="none: the normal form uses the pivot columns of a basis of W in reduced row echelon form, which Mathlib does not have"}
The normal form of $v$ lies in $v + W$ and is zero in each pivot column. Two vectors $u$ and $v$ lie in the same coset exactly when their normal forms are equal.
:::

::: proof
The algorithm subtracts vectors of $W$, so the result lies in $v + W$. If $u$ and $v$ are in the same coset, their normal forms $n_u$ and $n_v$ are too, and $n_u - n_v$ is a vector $\sum c_i r_i$ of $W$ that is zero in each pivot column. Its entry in column $p_i$ is $c_i$, so all $c_i$ are 0 and $n_u = n_v$. Conversely, equal normal forms give $u + W = n_u + W = n_v + W = v + W$.
:::

The nonpivot entries of the normal form are the coordinates of $v + W$ in the basis of the cosets $e_j + W$, $j$ not a pivot column. This is the basis of @thm:quo-dimension for the extension of $r_1, \dots, r_k$ by these $e_j$. The cost is $O(nk)$ operations for each vector once the echelon form is known.

::: example ex:quo-normal-form-f5 (Cosets of a line over the field with five elements)
In $\mathbb{F}_5^2$ let $W$ be the span of $(1, 2)$, with the pivot in column 1. The normal form of $(x, y)$ is $(x, y) - x(1, 2) = (0, y - 2x)$. The vectors $(1, 4)$ and $(3, 3)$ have the normal forms $(0, 4 - 2) = (0, 2)$ and $(0, 3 - 6) = (0, 2)$, so they lie in one coset. Indeed their difference $(-2, 1) = (3, 1)$ is $3 \cdot (1, 2)$ in $\mathbb{F}_5$. The 25 vectors of the plane fall into 5 cosets of 5 vectors each, one for each value of $y - 2x$, as @fig:quo-normal-form shows. The quotient $\mathbb{F}_5^2 / W$ has $5 = 5^{2 - 1}$ elements, as @thm:quo-dimension predicts.
:::

::: figure fig:quo-normal-form {fig=a2-quo-normal-form width=0.7}
The 25 vectors of $\mathbb{F}_5^2$, coloured by their coset modulo the line $W$ spanned by $(1, 2)$. The black points form $W$. Each coset meets the column $x = 0$ in exactly one vector, its normal form (ringed).
:::

::: check chk:quo-quotient-space
1. In $\mathbb{R}^3$ let $W$ be the span of $(1, 1, 1)$. Find the normal form of $(2, 3, 5)$ and the dimension of $\mathbb{R}^3/W$.
2. Why is the coset $v + W$ the zero of $V/W$ when $v$ lies in $W$?
:::
