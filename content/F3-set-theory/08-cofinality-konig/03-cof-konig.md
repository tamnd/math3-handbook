---
title: König's theorem
---

Chapter 6 defined the sum and the product of a family of cardinals (@def:crd-family-sum). For a family $(\kappa_i)_{i \in I}$ with $|K_i| = \kappa_i$, the sum $\sum_i \kappa_i$ is the size of the disjoint union $\bigcup_i \{i\} \times K_i$, and the product $\prod_i \kappa_i$ is the size of the product $\prod_i K_i$. König's theorem compares a sum with a product.

::: theorem thm:cof-konig (König's theorem)
Let $(\kappa_i)_{i \in I}$ and $(\lambda_i)_{i \in I}$ be families of cardinals with $\kappa_i < \lambda_i$ for each $i \in I$. Then
$$\sum_{i \in I} \kappa_i < \prod_{i \in I} \lambda_i.$$
:::

::: proof
Take sets $K_i$ and $L_i$ with $|K_i| = \kappa_i$ and $|L_i| = \lambda_i$. Let $S = \bigcup_i \{i\} \times K_i$ and $P = \prod_i L_i$.

First, no function $F : S \to P$ is onto. Let $F : S \to P$. For each $i$, the set $D_i = \{F(i, k)(i) : k \in K_i\} \subseteq L_i$ is an image of $K_i$. So $|D_i| \le \kappa_i < \lambda_i$, and $L_i \setminus D_i$ is not empty. By choice, pick $d(i) \in L_i \setminus D_i$ for each $i$. Then $d \in P$. For each $(i, k) \in S$, $d(i) \ne F(i, k)(i)$, so $d \ne F(i, k)$. So $d$ is not in the range of $F$.

Second, suppose that $g : P \to S$ is an injection. Each $L_i$ is nonempty, so $P$ is nonempty by choice. Then $g$ has a left inverse (@def:left-inverse), a function from $S$ onto $P$. This is false by the first part. So $|P| \le |S|$ is false. By choice, any two cardinals compare (@thm:cho-equivalence), so $|S| < |P|$.
:::

::: lean thm:cof-konig
:::

This is **König's theorem**. The proof is a diagonal argument: the point $d$ differs from $F(i, k)$ in place $i$, as Cantor's set differs from $f(x)$ at $x$. @fig:cof-konig-diagonal shows the argument for a finite family.

::: figure fig:cof-konig-diagonal {fig=f3-cof-konig-diagonal width=0.6}
König's diagonal for $\kappa = (1, 2, 2)$ and $\lambda = (2, 3, 3)$. Each row is the image of an element of the sum, a tuple of the product. The rows of piece $i$ use at most $\kappa_i$ values in column $i$, shaded. The new tuple $d$ takes in column $i$ a value that piece $i$ does not use there, so $d$ differs from each row.
:::

Cantor's theorem is a special case.

::: proposition prop:cof-cantor-special (Cantor's theorem from König's)
For each cardinal $\kappa$, $\kappa < 2^\kappa$.
:::

::: proof
Let $I$ be a set of size $\kappa$, and let $\kappa_i = 1$ and $\lambda_i = 2$ for each $i \in I$. The sum $\sum_{i \in I} 1$ is the size of $I \times \{0\}$, which is $\kappa$. The product $\prod_{i \in I} 2$ is the size of the set of functions from $I$ to $2$, which is $2^\kappa$ (@def:crd-power). König's theorem gives $\kappa < 2^\kappa$.
:::

::: lean prop:cof-cantor-special
:::

This proof uses choice, and Cantor's proof in F1 does not (@cor:card-power-larger). The hypothesis $\kappa_i < \lambda_i$ cannot be weakened to $\kappa_i \le \lambda_i$. For $\kappa = \lambda = (2, 2)$, the sum and the product are both $4$. For $\kappa_n = \lambda_n = 1$ with $n < \omega$, the sum is $\aleph_0$ and the product is $1$.

## Finite families

For a finite family of natural numbers, the proof of König's theorem is a computation. It needs no choice, because each $L_i$ is a set of numbers with a least element.

::: algorithm alg:cof-konig-finite (The diagonal point of a finite family)
Input: natural numbers $\kappa_i < \lambda_i$ for $i < n$, and a map $F$ from the sum to the product: for $j < \kappa_i$, $F(i, j)$ is a tuple whose entry $k$ is below $\lambda_k$. Output: a tuple $d$ of the product outside the range of $F$.

For each $i < n$, mark the values $F(i, j)(i)$ for $j < \kappa_i$, and let $d(i)$ be the least value below $\lambda_i$ that is not marked.
:::

At most $\kappa_i$ values are marked, so $d(i) \le \kappa_i < \lambda_i$.

```go file=examples/F3/cof/cof.go region=konig
// Diagonal takes sizes kappa[i] < lambda[i] and a map f from the disjoint sum of the kappa[i] to the product of
// the lambda[i]: for j < kappa[i], f(i, j) is a tuple whose entry k is below lambda[k]. It returns a tuple of the
// product that f misses: entry i avoids entry i of each of the kappa[i] tuples f(i, j).
func Diagonal(kappa, lambda []int, f func(i, j int) []int) []int {
    d := make([]int, len(kappa))
    for i := range kappa {
        used := make([]bool, lambda[i])
        for j := 0; j < kappa[i]; j++ {
            used[f(i, j)[i]] = true
        }
        v := 0
        for used[v] { // stops below lambda[i], since at most kappa[i] values are used
            v++
        }
        d[i] = v
    }
    return d
}
```

The tests run the algorithm on each map for four small families. For $\kappa = (1, 2)$ and $\lambda = (2, 3)$, the sum has $3$ elements and the product has $6$, so there are $6^3 = 216$ maps. In each case the tuple $d$ is outside the range of the map. The tests also check 2000 random families and maps.

::: check chk:cof-konig
1. Let $\kappa = (1, 1)$ and $\lambda = (2, 2)$, with $F(0, 0) = (0, 1)$ and $F(1, 0) = (0, 0)$. Find the tuple $d$ of @alg:cof-konig-finite.
2. Find the sum and the product for $\kappa = (1, 2, 3)$ and $\lambda = (2, 3, 4)$.
3. Name the three places where the proof of @thm:cof-konig uses choice.
:::
