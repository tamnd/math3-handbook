---
title: The test of Freivalds
---

Let $R$ be a commutative ring, for example the integers, the rationals or the field $\mathbb{F}_p$ with $p$ elements. Let $A$, $B$ and $C$ be $n \times n$ matrices with entries in $R$. We want to know whether $AB = C$. The model of computation is the word RAM of D12 with a fair coin, or a uniform number in $\{1, \dots, k\}$, at unit cost. In this section an addition, a subtraction, a multiplication or a comparison of two entries costs one step. The school method computes $AB$ with $n^3$ multiplications and $n^2(n - 1)$ additions, and then compares $n^2$ entries. A product of a matrix and a vector costs only $n^2$ multiplications and $n(n - 1)$ additions. The test of Freivalds uses three such products and no product of two matrices.

::: algorithm alg:fing-freivalds (The test of Freivalds)
1. given $n \times n$ matrices $A$, $B$, $C$ over a commutative ring $R$
2. choose $r = (r_1, \dots, r_n)$ in $\{0, 1\}^n$: each $r_j$ is $0$ or $1$ with probability $\frac{1}{2}$, independently
3. compute $x = Br$, then $y = Ax$, then $z = Cr$
4. if $y = z$, return "$AB = C$"; else return "$AB \ne C$"
:::

This is **Freivalds' algorithm** [@freivalds1979]. Line 3 costs $3n^2$ multiplications and $3n(n - 1)$ additions, and line 4 costs $n$ comparisons. So the test takes $O(n^2)$ steps, against $n^3$ multiplications for the product. @fig:fing-freivalds compares the two ways.

::: figure fig:fing-freivalds {fig=d15-fing-freivalds width=0.85}
Two ways to check $AB = C$. Above: the product $AB$ costs $n^3$ multiplications. Below: the test of Freivalds computes $Br$, then $A(Br)$, and also $Cr$, with $n^2$ multiplications each, and compares the two vectors.
:::

::: theorem thm:fing-freivalds (The test of Freivalds) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Let $R$ be a commutative ring, let $A$, $B$, $C$ be $n \times n$ matrices over $R$, and let $r$ be uniform in $\{0, 1\}^n$. If $AB = C$, then $A(Br) = Cr$ for every $r$. If $AB \ne C$, then
$$ \mathbb{P}\bigl(A(Br) = Cr\bigr) \le \frac{1}{2} . $$
:::

::: proof
Let $D = AB - C$. Matrix products are associative and distribute over sums, so $A(Br) - Cr = (AB)r - Cr = Dr$. If $AB = C$, then $D = 0$ and $Dr = 0$ for every $r$.

Now let $AB \ne C$. Then $D$ has an entry $d_{ij} \ne 0$. The coordinate $i$ of $Dr$ is
$$ (Dr)_i = d_{ij} r_j + c , \qquad c = \sum_{k \ne j} d_{ik} r_k . $$
The number $c$ depends only on the coordinates $r_k$ with $k \ne j$. Split the $2^n$ vectors of $\{0, 1\}^n$ into $2^{n-1}$ pairs, where the two vectors of a pair differ only in the coordinate $j$. The two vectors of a pair have the same $c$. Suppose that both had $(Dr)_i = 0$. The vector with $r_j = 0$ gives $c = 0$, and then the vector with $r_j = 1$ gives $d_{ij} = d_{ij} + c = 0$. This contradicts $d_{ij} \ne 0$. So in each pair at most one vector has $Dr = 0$. Hence at most $2^{n-1}$ of the $2^n$ vectors give $Dr = 0$, and each vector has the probability $2^{-n}$.
:::

The proof never divides, so it holds in every commutative ring, also in one with zero divisors such as $\mathbb{Z}/4$. It uses that $r_j$ takes the two values $0$ and $1$. With the values $0$ and $2$ in $\mathbb{Z}/4$ it fails: for $d_{ij} = 2$ both values give $d_{ij} r_j = 0$.

In the words of @def:mcut-monte-carlo, the test is a Monte Carlo algorithm with one-sided error. The answer "$AB \ne C$" is always right, since a vector $r$ with $A(Br) \ne Cr$ proves it. Say "$AB = C$" only if $k$ runs with independent vectors all say so. Then the error probability is at most $2^{-k}$ when $AB \ne C$.

::: example ex:fing-freivalds-three (One wrong entry)
Let
$$ A = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1 \end{pmatrix} ,
    \quad B = \begin{pmatrix} 1 & 0 & 2 \\ 3 & 1 & 0 \\
    0 & 2 & 1 \end{pmatrix} ,
    \quad AB = \begin{pmatrix} 7 & 2 & 2 \\ 3 & 7 & 3 \\
    2 & 2 & 5 \end{pmatrix} . $$
Let $C$ be equal to $AB$ except at the entry $(2, 3)$, where $C$ has $4$ instead of $3$. The table lists all eight vectors $r$, written as rows.

| $r$ | $Br$ | $A(Br)$ | $Cr$ | answer |
| --- | --- | --- | --- | --- |
| $(0, 0, 0)$ | $(0, 0, 0)$ | $(0, 0, 0)$ | $(0, 0, 0)$ | $AB = C$ |
| $(0, 0, 1)$ | $(2, 0, 1)$ | $(2, 3, 5)$ | $(2, 4, 5)$ | $AB \ne C$ |
| $(0, 1, 0)$ | $(0, 1, 2)$ | $(2, 7, 2)$ | $(2, 7, 2)$ | $AB = C$ |
| $(0, 1, 1)$ | $(2, 1, 3)$ | $(4, 10, 7)$ | $(4, 11, 7)$ | $AB \ne C$ |
| $(1, 0, 0)$ | $(1, 3, 0)$ | $(7, 3, 2)$ | $(7, 3, 2)$ | $AB = C$ |
| $(1, 0, 1)$ | $(3, 3, 1)$ | $(9, 6, 7)$ | $(9, 7, 7)$ | $AB \ne C$ |
| $(1, 1, 0)$ | $(1, 4, 2)$ | $(9, 10, 4)$ | $(9, 10, 4)$ | $AB = C$ |
| $(1, 1, 1)$ | $(3, 4, 3)$ | $(11, 13, 9)$ | $(11, 14, 9)$ | $AB \ne C$ |

Here $D = AB - C$ has the single nonzero entry $d_{23} = -1$, so $Dr = 0$ exactly when $r_3 = 0$. The test finds the error for the four vectors with $r_3 = 1$, so it errs with probability exactly $\frac{1}{2}$. The bound of @thm:fing-freivalds is reached.
:::

The program `TestFreivaldsAllTwoByTwo` of the Go package runs the test on all $16^3 = 4096$ triples of $2 \times 2$ matrices with entries in $\{0, 1\}$, over the integers. For $207$ triples $AB = C$, and all four vectors pass. Of the other $3889$ triples, $1612$ pass with exactly two of the four vectors and $2277$ with exactly one, the vector $r = 0$. No triple with $AB \ne C$ passes more often, as @thm:fing-freivalds says.

```go file=examples/D15/fingerprint/fingerprint.go region=freivalds
// Freivalds returns true when A(Br) = Cr. It uses three products of a matrix and a vector, so about 3n^2
// multiplications, and it never multiplies two matrices.
func Freivalds(a, b, c Mat, r []int64) bool {
    abr := MatVec(a, MatVec(b, r))
    cr := MatVec(c, r)
    for i := range abr {
        if abr[i] != cr[i] {
            return false
        }
    }
    return true
}
```

The same test checks other claims about products. To check a claimed inverse $B$ of $A$, compare $A(Br)$ with $r$. This is the test with $C = I$, and it costs two products of a matrix and a vector.

::: pitfall pit:fing-freivalds-fixed (A fixed vector)
A test with one fixed vector, say $r = (1, 1, \dots, 1)$, is not a good test. It only checks that the row sums of $AB$ and $C$ agree. For $C = AB + D$ with $D = \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix}$ it says "$AB = C$" always. The bound of @thm:fing-freivalds holds for each input because $r$ is chosen after the input, at random. No input is bad for many vectors.
:::

::: check chk:fing-freivalds

1. Why does the vector $r = 0$ always pass the test?
2. How many independent runs make the error probability at most $10^{-6}$?
3. Count the steps of line 3 for $n = 1000$, and compare them with the $10^9$ multiplications of the school method.
:::
