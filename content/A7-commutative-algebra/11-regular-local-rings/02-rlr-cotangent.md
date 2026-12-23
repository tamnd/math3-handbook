---
title: The Zariski cotangent space
label: sec:rlr-cotangent
---

## Linear terms without coordinates

Let $(A, \mathfrak{m}, k)$ be a local ring. The quotient $\mathfrak{m}/\mathfrak{m}^2$ is an $A$-module killed by $\mathfrak{m}$, so it is a vector space over $k = A/\mathfrak{m}$. It is the base change $\mathfrak{m} \otimes_A k$ of A6, Chapter 5.

::: definition def:rlr-cotangent (Zariski cotangent space)
The **Zariski cotangent space** of a local ring $(A, \mathfrak{m}, k)$ is the $k$-vector space $\mathfrak{m}/\mathfrak{m}^2$.
:::

::: lean def:rlr-cotangent
:::

An element $f \in \mathfrak{m}$ is a function that vanishes at the point. Its class $\bar f \in \mathfrak{m}/\mathfrak{m}^2$ is its linear term, as @fig:rlr-cotangent shows for the plane. If $g \in A$ has the value $c \in k$ at the point, then $\overline{gf} = c\bar f$. The dual space is the tangent space, which G7 studies.

::: figure fig:rlr-cotangent {fig=a7-rlr-cotangent width=0.62}
The monomials of $k[x, y]$ by exponent. The region marked $\mathfrak{m}^2$ holds the monomials of $\mathfrak{m}^2$, and $1$ is not in $\mathfrak{m}$. Between them lie $x$ and $y$, whose classes form a basis of the layer $\mathfrak{m}/\mathfrak{m}^2$.
:::

::: definition def:rlr-edim (Embedding dimension)
The **embedding dimension** of a Noetherian local ring $(A, \mathfrak{m}, k)$ is $\operatorname{edim} A = \dim_k \mathfrak{m}/\mathfrak{m}^2$.
:::

::: lean def:rlr-edim
:::

::: proposition prop:rlr-dim-edim (Dimension and embedding dimension)
Let $(A, \mathfrak{m}, k)$ be a Noetherian local ring.

1. Elements $x_1, \dots, x_r \in \mathfrak{m}$ generate $\mathfrak{m}$ exactly when their classes span $\mathfrak{m}/\mathfrak{m}^2$. So $\operatorname{edim} A$ is finite, and it is the least number of generators of $\mathfrak{m}$.
2. $\dim A \le \operatorname{edim} A$.
:::

::: proof
1. This is Nakayama's lemma for $M = \mathfrak{m}$ (A6, @prop:jrad-minimal-generators).
2. By part 1, $\mathfrak{m}$ has $\operatorname{edim} A$ generators. This is the bound @eq:hsam-embedding, or Krull's height theorem (@cor:kpit-local-finite).
:::

::: lean prop:rlr-dim-edim
:::

A6 announced the number $\dim_k \mathfrak{m}/\mathfrak{m}^2$ at the end of its chapter on Nakayama's lemma. It counts generators there. Here it also measures how many coordinates a point needs.

## Dividing by one element

::: lemma lem:rlr-cut (The cotangent space of a quotient)
Let $(A, \mathfrak{m}, k)$ be a Noetherian local ring and $I \subseteq \mathfrak{m}$ an ideal. Let $W$ be the image of $I$ in $\mathfrak{m}/\mathfrak{m}^2$. Then $\operatorname{edim} A/I = \operatorname{edim} A - \dim_k W$. If $I = (x)$, this is $\operatorname{edim} A - 1$ for $x \notin \mathfrak{m}^2$ and $\operatorname{edim} A$ for $x \in \mathfrak{m}^2$.
:::

::: proof
The maximal ideal of $A/I$ is $\mathfrak{m}/I$, and its square is $(\mathfrak{m}^2 + I)/I$. So the cotangent space of $A/I$ is $\mathfrak{m}/(\mathfrak{m}^2 + I)$, the quotient of $\mathfrak{m}/\mathfrak{m}^2$ by $W$. If $I = (x)$, then $W$ is spanned by $\bar x$.
:::

::: lean lem:rlr-cut
:::

## Reading it from equations

Let $P = k[x_1, \dots, x_n]$ for a field $k$. The linear part of a polynomial $f$ with $f(0) = 0$ is the sum of its terms of degree $1$. It is a vector in the space $\langle x_1, \dots, x_n \rangle$ of linear forms.

::: lemma lem:rlr-linear (Linear parts)
Let $I = (f_1, \dots, f_m)$ be an ideal of $P$ with $f_i(0) = 0$ for all $i$. Let $A$ be the localization of $P/I$ at the maximal ideal $(x_1, \dots, x_n)$. Then
$$ \operatorname{edim} A = n - r , $$ {#eq:rlr-linear}
where $r$ is the dimension of the span of the linear parts of $f_1, \dots, f_m$.
:::

::: proof
Put $\mathfrak{n} = (x_1, \dots, x_n)$. The module $\mathfrak{n}/(\mathfrak{n}^2 + I)$ is killed by $\mathfrak{n}$, so the elements of $P \setminus \mathfrak{n}$ act on it as units. Localization does not change it, and it is the cotangent space of $A$. Taking the linear part is a surjective map from $\mathfrak{n}$ to the $n$-dimensional space of linear forms, with kernel $\mathfrak{n}^2$. The linear part of $\sum_i g_i f_i$ is $\sum_i g_i(0)$ times the linear part of $f_i$, because $f_i(0) = 0$. So the image of $I$ is the span of the linear parts of the $f_i$, and the quotient has dimension $n - r$.
:::

::: lean lem:rlr-linear
:::

::: example ex:rlr-edim (Four local rings at the origin)
- The line $y = 0$ in the plane has $r = 1$ and $\operatorname{edim} = 1$.
- The node $y^2 = x^2 + x^3$ and the cusp $y^2 = x^3$ have no linear part. So $r = 0$ and $\operatorname{edim} = 2$, while the dimension is $1$.
- The cone $xz = y^2$ in $k^3$ has $r = 0$ and $\operatorname{edim} = 3$, and its dimension is $2$.
- The twisted cubic, cut out by $y - x^2$ and $z - x^3$, has the linear parts $y$ and $z$. So $\operatorname{edim} = 3 - 2 = 1$.

The dimensions of the hypersurfaces come from @prop:hsam-plane-curve.
:::

The rank of a matrix does the work here, so a computer can do it with exact fractions. The program stores integer coefficients, so clear denominators first.

::: algorithm alg:rlr-edim (Embedding dimension at the origin)
Input: polynomials $f_1, \dots, f_m$ over $\mathbb{Q}$ in $n$ variables that vanish at the origin. Output: $\operatorname{edim}$ of the local ring of $\mathbb{Q}[x_1, \dots, x_n]/(f_1, \dots, f_m)$ at the origin.

```go file=examples/A7/regular/regular.go region=edim
m := make([][]*big.Rat, len(fs))
for i, f := range fs {
    m[i] = make([]*big.Rat, n)
    for j := range m[i] {
        m[i][j] = new(big.Rat)
    }
    for _, t := range f {
        if degree, j := linear(t); degree == 1 {
            m[i][j].Add(m[i][j], big.NewRat(t.C, 1)) // the term t is C * x_j
        }
    }
}
return n - Rank(m)
```
:::

The tests in `examples/A7/regular` find $2$ for the node and the cusp, $3$ for the cone and $1$ for the twisted cubic.

::: check chk:rlr-cotangent
1. Find a basis of $\mathfrak{m}/\mathfrak{m}^2$ for $\mathbb{Z}_{(p)}$, and the coordinate of the class of $p(p + 1)$ in it.
2. What is the embedding dimension of the local ring of $k[x, y]/(x + y^2, xy)$ at the origin?
3. Which local rings have embedding dimension $0$ among the Noetherian ones?
:::
