---
title: Weight diagrams
---

## Multiplicities

Let $V$ be a module of finite dimension over $\mathfrak{sl}_2$. For $\lambda \in \mathbb{C}$ let $n_\lambda$ be the multiplicity of $\lambda$ as a root of the characteristic polynomial of $h$ on $V$, with $n_\lambda = 0$ if $\lambda$ is not a root. When $h$ is [[diagonalizable|diagonalizable]] on $V$, $n_\lambda = \dim V_\lambda$. This is the case when $V$ is a direct sum of irreducible modules, by the bases of @thm:sltw-classification. Section 2.7 shows that every $V$ is such a sum, so in the end the two numbers always agree.

::: proposition prop:sltw-symmetric (Weights are integers, symmetric and unimodal) {lean="none: needs the classification of the modules of sl2 of finite dimension, which Mathlib does not have"}
Let $V$ be a module of finite dimension over $\mathfrak{sl}_2(\mathbb{C})$. Then $n_\lambda = 0$ unless $\lambda$ is an integer. For all integers $\lambda$, $n_{-\lambda} = n_\lambda$, and $n_\lambda \ge n_{\lambda + 2}$ if $\lambda \ge -1$.
:::

::: proof
If $V \ne 0$, take a nonzero submodule $V_1$ of the least dimension. It is irreducible. Repeat this in $V/V_1$, and so on. This gives a chain of submodules $0 = V_0 \subset V_1 \subset \dots \subset V_r = V$ with every quotient $V_j/V_{j-1}$ irreducible, so $V_j/V_{j-1} \cong V(m_j)$ for an integer $m_j \ge 0$, by @thm:sltw-classification.

Choose a basis of $V_1$, extend it to a basis of $V_2$, and so on. In this basis $h$ has a block triangular matrix, with the matrix of $h$ on $V_j/V_{j-1}$ as the $j$-th diagonal block. So the characteristic polynomial of $h$ on $V$ is the product of those on the modules $V(m_j)$. The roots for $V(m_j)$ are $m_j, m_j - 2, \dots, -m_j$, each of multiplicity $1$. So
$$ n_\lambda = \#\{ j : \lvert \lambda \rvert \le m_j \text{ and } m_j - \lambda \text{ is even} \} $$ {#eq:sltw-count-strings}
for an integer $\lambda$, and $n_\lambda = 0$ for all other $\lambda$. The right side does not change when $\lambda$ becomes $-\lambda$. If $\lambda \ge -1$, then $\lvert \lambda \rvert \le \lvert \lambda + 2 \rvert$, so each $j$ that counts for $\lambda + 2$ also counts for $\lambda$.
:::

So along the even weights the multiplicities rise up to the weight $0$ and then fall. Along the odd weights they rise up to $-1$, are equal at $-1$ and $1$, and then fall. A finite sequence that rises and then falls, with equal steps allowed, is called unimodal. The two parities do not mix: in $V(4) \oplus V(1)$ the multiplicities for the weights $4, 3, 2, 1, 0$ are $1, 0, 1, 1, 1$.

## Reading the summands

::: definition def:sltw-weight-diagram (Weight diagram)
The [weight diagram]{.idx} of a module $V$ of finite dimension over $\mathfrak{sl}_2$ is the row of integers with $n_\lambda$ dots stacked over each integer $\lambda$.
:::

::: lean def:sltw-weight-diagram
:::

@fig:sltw-weight-diagram shows an example. Suppose that $V$ is a direct sum of irreducible modules, and let $a_m$ be the number of summands isomorphic to $V(m)$. Then @eq:sltw-count-strings with one $j$ for each summand gives $n_m = a_m + a_{m+2} + a_{m+4} + \dots$ for $m \ge 0$, so
$$ a_m = n_m - n_{m+2} \qquad (m \ge 0) . $$ {#eq:sltw-multiplicity}
In particular the numbers $a_m$ depend only on $V$, not on the way in which it was written as a sum.

::: figure fig:sltw-weight-diagram {fig=a9-sltw-weight-diagram width=0.8}
The weight diagram of a module of dimension $14$. The multiplicities for the weights from $-4$ to $4$ are $1, 0, 3, 1, 4, 1, 3, 0, 1$. The filled dots over $0$ and $1$ are the ones that @cor:sltw-count counts.
:::

::: corollary cor:sltw-count (The number of summands) {lean="none: needs the decomposition of a module of sl2 into irreducible parts, which Mathlib does not have"}
Let the module $V$ of finite dimension over $\mathfrak{sl}_2(\mathbb{C})$ be a direct sum of irreducible modules. The number of summands is $\dim V_0 + \dim V_1$.
:::

::: proof
The weights of $V(m)$ are $m, m - 2, \dots, -m$, each with multiplicity $1$. If $m$ is even, $0$ is a weight of $V(m)$ and $1$ is not. If $m$ is odd, $1$ is a weight and $0$ is not. So each summand adds exactly $1$ to $\dim V_0 + \dim V_1$.
:::

::: example ex:sltw-read-diagram (Cutting a diagram)
For the diagram of @fig:sltw-weight-diagram, $n_4 = 1$, $n_3 = 0$, $n_2 = 3$, $n_1 = 1$ and $n_0 = 4$. The formula @eq:sltw-multiplicity gives
$$ a_4 = 1, \qquad a_3 = 0, \qquad a_2 = 3 - 1 = 2, \qquad a_1 = 1 - 0 = 1, \qquad a_0 = 4 - 3 = 1 . $$
So the summands are $V(4)$, $V(2)$ twice, $V(1)$ and $V(0)$ (@fig:sltw-strings). The dimensions add to $5 + 3 + 3 + 2 + 1 = 14$, and the number of summands is $n_0 + n_1 = 4 + 1 = 5$.
:::

::: figure fig:sltw-strings {fig=a9-sltw-strings width=0.8}
The diagram of @fig:sltw-weight-diagram cut into strings, one row for each summand. There are $1$ string of length $5$, $2$ of length $3$, $1$ of length $2$ and $1$ of length $1$. The module is $V(4) \oplus V(2) \oplus V(2) \oplus V(1) \oplus V(0)$.
:::

We can also take off the longest string first. This finds out when a list of numbers belongs to no module.

::: algorithm alg:sltw-decompose (The summands from the weights)
Input: the multiplicities $n_\lambda$, for integers $\lambda$, only finitely many of them not $0$. Output: the numbers $a_m$ of summands $V(m)$, or the answer that no module has these multiplicities.

1. Let $M$ be the largest $\lvert \lambda \rvert$ with $n_\lambda \ne 0$, or $0$ if there is none.
2. For $m = M, M - 1, \dots, 0$: put $a_m = n_m$. If $a_m < 0$, answer no and stop. Subtract $a_m$ from $n_m, n_{m-2}, \dots, n_{-m}$.
3. If some $n_\lambda$ is still not $0$, answer no. If not, give the numbers $a_m$.
:::

```go file=examples/A9/sl2/decompose.go region=decompose
for m := top; m >= 0; m-- {
    n := left[m] // the number of summands V(m)
    if n < 0 {
        return nil, false
    }
    if n > 0 {
        out[m] = n
    }
    for w := m; w >= -m; w -= 2 {
        left[w] -= n // take off n strings
    }
}
```

The multiplicities of any module are a sum of strings, by @eq:sltw-count-strings. For such an input, when step 2 reaches $m$, the strings with a larger top weight are gone, and what is left at $m$ is the number of strings that start there. After $m = 0$ all strings are gone, and step 3 finds nothing left. So the algorithm does not answer no, and the answer no is correct. If the algorithm ends with numbers $a_m \ge 0$, the input is the diagram of the direct sum of $a_m$ copies of $V(m)$ over all $m$.

::: check chk:sltw-weight-diagrams
1. A direct sum of irreducible modules has the multiplicities $1, 2, 2, 2, 1$ for the weights $4, 2, 0, -2, -4$. Find the summands.
2. Is there a module of finite dimension whose weights are $3, 1, 1, -1, -3$?
3. How many summands does $V(5) \oplus V(4) \oplus V(4)$ have? Check it with @cor:sltw-count.
:::
