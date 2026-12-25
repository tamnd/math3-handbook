---
title: Checking a product
---

A program has multiplied two matrices $A$ and $B$ with $n$ rows and $n$ columns. It says that the product is $C$. How can you check this? You can multiply again. The usual method needs $n^3$ multiplications of numbers, which is $10^9$ for $n = 1000$. The faster methods of D12 are harder to program, and they still need more than $n^2$ multiplications.

In 1979 R. Freivalds gave a test with coins [@freivalds1979]. Toss $n$ coins to get a vector $r$ with entries $0$ and $1$. Compute $Br$, then $A(Br)$, and then $Cr$. Say "yes" if $A(Br) = Cr$, and "no" if not. The test never computes $AB$.

::: proposition prop:bppr-freivalds (Freivalds' test) {lean="none: Mathlib has no model of the cost; the bound for the error is not in Mathlib"}
Let $A$, $B$, $C$ be $n \times n$ matrices of integers, and let $r \in \{0, 1\}^n$ be uniform.

1. If $AB = C$, then $A(Br) = Cr$ for each $r$.
2. If $AB \neq C$, then $\Pr[A(Br) \neq Cr] \geq \frac12$.
3. The test makes at most $3n^2$ multiplications of numbers.
:::

::: proof
Part 1 holds since $A(Br) = (AB)r$. For part 3, each of the three products of a matrix and a vector takes $n^2$ multiplications.

For part 2, let $D = AB - C$ and let $D_{ij} \neq 0$. The entry $i$ of $A(Br) - Cr = Dr$ is
$$ (Dr)_i = D_{ij} r_j + \sum_{l \neq j} D_{il} r_l . $$
Toss the coin $r_j$ last. When the others have fallen, the sum on the right is fixed. The two values of $r_j$ give two different values of $(Dr)_i$, so at most one of them is $0$. Hence $(Dr)_i \neq 0$ with probability at least $\frac12$.
:::

For $n = 1000$ this is three million multiplications in place of $10^9$. Part 2 holds for each wrong $C$, also for one that an opponent has chosen, because the coins fall after $C$ is fixed.

::: example ex:bppr-freivalds (One wrong entry)
Let
$$ A = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1 \end{pmatrix}, \quad B = \begin{pmatrix} 1 & 0 & 2 \\ 3 & 1 & 0 \\ 0 & 4 & 1 \end{pmatrix}, \quad AB = \begin{pmatrix} 7 & 2 & 2 \\ 3 & 13 & 3 \\ 2 & 4 & 5 \end{pmatrix} . $$
Let $C$ be the matrix $AB$ with $5$ in place of the $4$ in the last row. Then $D = AB - C$ has one entry that is not $0$, the entry $-1$ in row $3$ and column $2$. So $Dr = (0, 0, -r_2)$. The test finds the error exactly for the four vectors with $r_2 = 1$ (@fig:bppr-freivalds). The bound $\frac12$ in the proposition cannot be improved.
:::

::: figure fig:bppr-freivalds {fig=d14-bppr-freivalds width=0.95}
The eight vectors $r \in \{0, 1\}^3$ as the corners of a cube. Left, the matrix $C$ of @ex:bppr-freivalds: the four filled corners find the error, the four empty ones do not. Right, a matrix whose errors are $1$ in the row $3$ and the columns $1$ and $2$: here six corners find it.
:::

The second picture shows that more errors do not always help much. With the errors $D_{31} = 1$ and $D_{32} = 1$ the vector $r$ finds them if $r_1 + r_2 \neq 0$. This is true for six of the eight vectors.

Here is the test as a program. The function `Agree` is the test for one vector, and `Freivalds` repeats it.

```go file=examples/D14/random/random.go region=freivalds
// Agree says if A(Br) = Cr. If AB = C, then it is true for each vector r.
func Agree(a, b, c Matrix, r []int64) bool {
    left, right := a.Apply(b.Apply(r)), c.Apply(r)
    for i := range left {
        if left[i] != right[i] {
            return false
        }
    }
    return true
}

// Freivalds makes k tests with random vectors of zeros and ones.
func Freivalds(a, b, c Matrix, k int, rng *rand.Rand) bool {
    r := make([]int64, len(a))
    for range k {
        for j := range r {
            r[j] = rng.Int64N(2)
        }
        if !Agree(a, b, c, r) {
            return false
        }
    }
    return true
}
```

If $C$ is wrong, $k$ independent vectors all miss the error with probability at most $2^{-k}$. For $k = 30$ this is less than $10^{-9}$. For $n = 1000$ these $30$ tests make $90$ million multiplications, still far fewer than $10^9$.

The answer "no" of this test is always right, and "yes" can be wrong. Other tests err on both sides. What does it mean to *decide* a set with a machine that can be wrong? Which errors can be made small by repetition? The next section fixes the model, and with it the classes.

::: check chk:bppr-opening
1. Let $D = AB - C$ have the entry $1$ at each place, with $n = 3$. How many of the eight vectors do not find an error?
2. Why does the proof of part 2 fail if $r$ is a fixed vector and $C$ is chosen later?
3. Let the entries of $r$ be uniform in $\{0, 1, \dots, 9\}$. Which bound do you get in part 2?
:::
