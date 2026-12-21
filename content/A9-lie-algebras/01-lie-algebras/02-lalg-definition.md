---
title: The definition
---

This section makes the two rules of Section 1.1 the axioms, describes a Lie algebra by the brackets of a basis, and finds all Lie algebras of dimension $2$.

## Lie algebras

In this volume $k$ is a field. From Chapter 4 on it is $\mathbb{C}$, unless a section says otherwise.

::: definition def:lalg-lie-algebra (Lie algebra)
A **Lie algebra over a field** $k$ is a vector space $L$ over $k$ with a bilinear map $L \times L \to L$, $(x, y) \mapsto [x, y]$, the bracket, such that for all $x, y, z \in L$:

1. $[x, x] = 0$;
2. $[x, [y, z]] + [y, [z, x]] + [z, [x, y]] = 0$.
:::

Rule 2 is the Jacobi identity. We say Lie algebra for short, and its dimension is finite unless we say otherwise. Rule 1 gives anticommutativity: expand $[x + y, x + y] = 0$ to get $[y, x] = -[x, y]$. If the characteristic of $k$ is not $2$, the converse holds, since $[x, x] = -[x, x]$ gives $[x, x] = 0$. With anticommutativity, the Jacobi identity takes the form
$$ [x, [y, z]] = [[x, y], z] + [y, [x, z]] . $$ {#eq:lalg-jacobi-leibniz}
So the map $z \mapsto [x, z]$ obeys a product rule. Section 1.6 calls such maps [[lie-derivation>|derivations]].

::: pitfall
In characteristic $2$, anticommutativity is weaker than rule 1. The product $[x, y] = xy$ on the field $\mathbb{F}_2$ satisfies $[y, x] = -[x, y]$, since $-1 = 1$. But $[1, 1] = 1 \ne 0$, so it is not a Lie algebra. Rule 1 is the axiom in every characteristic.
:::

$\mathbb{R}^3$ with the cross product is a real Lie algebra, by @prop:cross-rules and @eq:lalg-cross-jacobi. The $n \times n$ matrices with $[X, Y] = XY - YX$ form a Lie algebra over every field.

::: definition def:lalg-abelian (Abelian Lie algebra)
A Lie algebra $L$ is an **abelian Lie algebra** if $[x, y] = 0$ for all $x, y \in L$.
:::

Every Lie algebra of dimension $1$ is abelian, since $[ax, bx] = ab[x, x] = 0$.

## Structure constants

::: definition def:lalg-structure-constants (Structure constants)
Let $x_1, \dots, x_n$ be a basis of a Lie algebra $L$. The **structure constants** of $L$ in this basis are the scalars $c_{ij}^{k}$ with
$$ [x_i, x_j] = \sum_{k=1}^{n} c_{ij}^{k} x_k \qquad (1 \le i, j \le n) . $$
:::

By bilinearity the constants fix the bracket. Rule 1 gives $c_{ii}^{k} = 0$ and $c_{ji}^{k} = -c_{ij}^{k}$, and rule 2 is a system of equations of degree $2$ in them. The cross product has $c_{12}^{3} = c_{23}^{1} = c_{31}^{2} = 1$, the negatives for the swapped pairs, and $0$ for the rest.

::: proposition prop:lalg-jacobi-basis (The Jacobi identity on a basis)
Let $L$ be a vector space with basis $x_1, \dots, x_n$, and with a bilinear map $[\,\cdot\,, \cdot\,]$ such that $[x, x] = 0$ for all $x \in L$. If the Jacobi identity holds for $x_i$, $x_j$, $x_k$ whenever $i < j < k$, then it holds for all $x, y, z \in L$, and $L$ is a Lie algebra. In particular, if $n \le 2$, then $L$ is a Lie algebra.
:::

::: proof
Put $J(x, y, z) = [x, [y, z]] + [y, [z, x]] + [z, [x, y]]$. It is trilinear, and $J(x, y, z) = J(y, z, x)$. In $J(x, x, z) = [x, [x, z]] + [x, [z, x]] + [z, [x, x]]$ the first two terms cancel and the third is $0$. By the cycle, $J$ vanishes whenever two letters are equal, so it changes sign when two letters are swapped. Write $x = \sum a_i x_i$, $y = \sum b_j x_j$ and $z = \sum c_k x_k$. Then $J(x, y, z) = \sum_{i, j, k} a_i b_j c_k J(x_i, x_j, x_k)$. Every term is $0$ or $\pm J(x_p, x_q, x_r)$ with $p < q < r$, which is $0$ by hypothesis. If $n \le 2$, there are no such triples.
:::

So dimension $3$ needs one test, and $\mathfrak{sl}_3$, of dimension $8$, needs $\binom{8}{3} = 56$. The program below tests all $8^3 = 512$ ordered triples, which checks the program as well.

::: algorithm alg:lalg-structure-constants (The structure constants of a Lie algebra of matrices)
Input: linearly independent $n \times n$ matrices $B_1, \dots, B_m$ with rational entries. Output: the structure constants $c_{ij}^{k}$ of their span $L$, or the answer that $L$ is not closed under the bracket.

1. Write each $B_k$ as a column of $n^2$ entries, and let $M$ be the $n^2 \times m$ matrix of these columns.
2. For each pair $i, j$, compute $[B_i, B_j] = B_i B_j - B_j B_i$ and write it as a column $b$ of $n^2$ entries.
3. Solve $M c = b$ by row reduction over $\mathbb{Q}$. If there is no solution, report that $L$ is not closed, and stop.
4. Record the solution as $c_{ij}^{1}, \dots, c_{ij}^{m}$.
:::

For $E_{12}$ and $E_{21}$ alone the program stops at step 3, since $[E_{12}, E_{21}] = E_{11} - E_{22}$ is not in their span.

```go file=examples/A9/brackets/brackets.go region=structure-constants
n := len(basis)
t := make(Table, n)
for i := range n {
    t[i] = make([][]*big.Rat, n)
    for j := range n {
        c, err := Coords(basis, Bracket(basis[i], basis[j])) // solve sum_k c_k x_k = [x_i, x_j] over Q
        if err != nil {
            return nil, err
        }
        t[i][j] = c
    }
}
return t, nil
```

::: algorithm alg:lalg-jacobi (The Jacobi identity on all triples of basis vectors)
Input: structure constants $c_{ij}^{k}$ for $1 \le i, j, k \le n$. Output: the number of ordered triples of basis vectors tested, and the number on which the Jacobi identity fails.

1. For each triple $(i, j, k)$, compute $[x_i, [x_j, x_k]]$, $[x_j, [x_k, x_i]]$ and $[x_k, [x_i, x_j]]$ by the rule $[u, v] = \sum_{a, b, l} u_a v_b c_{ab}^{l} x_l$.
2. Add the three vectors, and count the triple as failed if some coordinate of the sum is not $0$.
:::

Take the basis of $\mathfrak{sl}_3$ formed by the six units $E_{ij}$ with $i \ne j$ and the two differences $E_{11} - E_{22}$ and $E_{22} - E_{33}$. Its table passes on all $512$ triples. Now change one constant: put $[E_{12}, E_{21}] = 2(E_{11} - E_{22})$ in place of $E_{11} - E_{22}$, and change $[E_{21}, E_{12}]$ to match. The new table is still anticommutative, but the Jacobi identity fails on $36$ of the $512$ triples.

```go file=examples/A9/brackets/brackets.go region=jacobi
n := len(t)
for i := range n {
    for j := range n {
        for k := range n {
            x, y, z := unitVec(n, i), unitVec(n, j), unitVec(n, k)
            a := bracketVec(t, x, bracketVec(t, y, z)) // [x, [y, z]]
            b := bracketVec(t, y, bracketVec(t, z, x)) // [y, [z, x]]
            c := bracketVec(t, z, bracketVec(t, x, y)) // [z, [x, y]]
            checked++
            for l := range n {
                s := new(big.Rat).Add(a[l], b[l])
                if s.Add(s, c[l]).Sign() != 0 {
                    failed++
                    break
                }
            }
        }
    }
}
return checked, failed
```

## Two sources of Lie algebras

Recall from A6 that an algebra $A$ over $k$ is a ring with a compatible structure of vector space (@def:tnsm-algebra).

::: proposition prop:lalg-associative (Associative algebras are Lie algebras)
Let $A$ be an associative algebra over $k$. Then $A$ with the bracket $[a, b] = ab - ba$ is a Lie algebra over $k$. It is abelian exactly when $A$ is commutative.
:::

::: proof
The bracket is bilinear, and $[a, a] = 0$. The Jacobi identity is the expansion of Section 1.1, which uses only bilinearity and associativity. Last, $[a, b] = 0$ means $ab = ba$.
:::

The main cases are $M_n(k)$ and $\operatorname{End}(V)$. The Weyl algebra $A_1(k)$ of @def:lmod-weyl-algebra gives one of infinite dimension, with $[\partial, X] = 1$ by @eq:lmod-weyl. A subspace closed under $ab - ba$ is a Lie algebra too, even when it is not closed under $ab$, as the matrices of trace $0$ show.

## Dimension two

::: proposition prop:lalg-dim-two (The Lie algebras of dimension 2)
Let $L$ be a Lie algebra of dimension $2$ over $k$. Either $L$ is abelian, or $L$ has a basis $x, y$ with $[x, y] = y$. Two Lie algebras of the second kind are [[lie-algebra-homomorphism>|isomorphic]], and neither is isomorphic to the abelian one.
:::

::: proof
Let $u, v$ be a basis of $L$, and write $[u, v] = \alpha u + \beta v$. Every bracket in $L$ is a multiple of $[u, v]$, so $L$ is abelian if $\alpha = \beta = 0$.

Suppose $\beta \ne 0$. Put $x = \beta^{-1} u$ and $y = \alpha u + \beta v = [u, v]$. The coordinate matrix of $x$, $y$ has determinant $1$, so $x, y$ is a basis, and $[x, y] = \beta^{-1}[u, \alpha u + \beta v] = \beta^{-1} \beta [u, v] = y$.

Suppose $\beta = 0$ and $\alpha \ne 0$. Put $x = -\alpha^{-1} v$ and $y = u$. These form a basis, and $[x, y] = -\alpha^{-1}[v, u] = \alpha^{-1}[u, v] = \alpha^{-1} \alpha u = y$.

If $L$ and $L'$ have bases with $[x, y] = y$ and $[x', y'] = y'$, the linear map with $x \mapsto x'$ and $y \mapsto y'$ keeps all brackets. A linear bijection that keeps brackets takes zero brackets to zero brackets, so it cannot take the abelian algebra to the other.
:::

The algebra with $[x, y] = y$ exists over every field, by @prop:lalg-jacobi-basis, and sits inside the matrices as $x = E_{11}$, $y = E_{12}$. The map $z \mapsto [x, z]$ is the projection onto the line $ky$ along the line $kx$ (@fig:lalg-dim-two).

::: figure fig:lalg-dim-two {fig=a9-lalg-dim-two width=0.85}
The two Lie algebras of dimension $2$, drawn on the plane with basis $x$, $y$. In the abelian algebra (left), the map $z \mapsto [x, z]$ sends every vector to $0$. In the algebra with $[x, y] = y$ (right), it sends each vector $ax + by$ to $by$, the projection onto the line $ky$ along $kx$.
:::

::: check chk:lalg-definition
1. Over a field of characteristic not $2$, show that an anticommutative bracket has $[x, x] = 0$.
2. How many triples must you test to check the Jacobi identity in a Lie algebra of dimension $4$?
3. In the algebra with $[x, y] = y$, compute $[2x + y, x - y]$.
:::
