---
title: Designs
---

::: definition def:asm-design (Design)
Let $0 \le t \le k \le v$ and $\lambda \ge 1$ be integers, and let $X$ be a set of $v$ elements, called points. A set of $k$-subsets of $X$, called blocks, is a $t$-$(v, k, \lambda)$ design when each $t$-subset of $X$ lies in exactly $\lambda$ blocks. We also call it a **t-design**.
:::

::: lean def:asm-design
:::

The blocks form a set, so no block is repeated. The letter $b$ denotes the number of blocks. For a code, $X$ is the set of the $n$ positions.

::: definition def:asm-steiner (Steiner system)
A **Steiner system** $S(t, k, v)$ is a $t$-$(v, k, 1)$ design.
:::

::: lean def:asm-steiner
:::

::: example ex:asm-first (First designs)
1. By @prop:asm-fano the seven lines form a $2$-$(7, 3, 1)$ design, a Steiner system $S(2, 3, 7)$.
2. All $k$-subsets of $X$ form a $t$-$(v, k, \lambda)$ design with $\lambda = \binom{v-t}{k-t}$, for each $t \le k$.
3. The lines are not a 3-design: the set 123 lies in one line, and the set 124 lies in none.
:::

## Smaller sets

::: theorem thm:asm-lambda-s (Blocks through a smaller set)
Let a $t$-$(v, k, \lambda)$ design be given, and let $0 \le s \le t$. Each $s$-subset of points lies in exactly
$$ \lambda_s = \lambda \binom{v - s}{t - s} \Big/ \binom{k - s}{t - s} $$ {#eq:asm-lambda-s}
blocks. So the design is also an $s$-$(v, k, \lambda_s)$ design.
:::

::: proof
Let $S$ be a set of $s$ points that lies in $m$ blocks. We count the pairs $(T, B)$ of a $t$-subset $T$ and a block $B$ with $S \subseteq T \subseteq B$ in two ways (@thm:double-counting). There are $\binom{v-s}{t-s}$ sets $T$ that contain $S$, and each lies in $\lambda$ blocks. Each of the $m$ blocks through $S$ contains $\binom{k-s}{t-s}$ sets $T$ with $S \subseteq T$. So
$$ m \binom{k - s}{t - s} = \lambda \binom{v - s}{t - s} . $$ {#eq:asm-double}
Since $s \le t \le k$, the binomial coefficient on the left is not 0. So $m = \lambda_s$, for every $S$.
:::

::: lean thm:asm-lambda-s
:::

In particular $b = \lambda_0$, and each point lies in $\lambda_1 = bk/v$ blocks. The proof does not use that the blocks are different. So the theorem also holds for a list of $k$-subsets with repeated members, and for $\lambda = 0$. We need this in Section 11.4.

::: example ex:asm-octad-numbers (The numbers of S(5, 8, 24))
Suppose that a Steiner system $S(5, 8, 24)$ exists. Then $\lambda_s = \binom{24-s}{5-s} / \binom{8-s}{5-s}$. For $s = 0$ this is $42504/56 = 759$. @fig:asm-lambda shows all six numbers.
:::

::: figure fig:asm-lambda {fig=d5-asm-lambda width=1}
The number $\lambda_s$ of blocks of an $S(5, 8, 24)$ that contain $s$ given points, the filled circles. From one number to the next the factor is $(8 - s)/(24 - s)$.
:::

::: proposition prop:asm-divisibility (Divisibility conditions)
If a $t$-$(v, k, \lambda)$ design exists, then $\binom{k-s}{t-s}$ divides $\lambda \binom{v-s}{t-s}$ for $0 \le s \le t$.
:::

::: proof
By @thm:asm-lambda-s the quotient is $\lambda_s$, which counts blocks, so it is an integer.
:::

::: lean prop:asm-divisibility
:::

For an $S(2, 3, v)$ with $v \ge 3$ the numbers $\lambda_1 = (v - 1)/2$ and $b = v(v - 1)/6$ must be integers. So $v$ is odd. If $v$ had the remainder 5 modulo 6, then 3 would not divide $v(v - 1)$. So $v$ leaves the remainder 1 or 3. T. P. Kirkman proved in 1847 that these conditions are also sufficient [@havlicek2001]. In general they are not, as Section 11.7 shows.

## Blocks that miss points

::: proposition prop:asm-avoid (Blocks with prescribed points)
Let a $t$-$(v, k, \lambda)$ design be given. Let $I$ and $J$ be disjoint sets of $i$ and $j$ points with $i + j \le t$. The number of blocks that contain $I$ and no point of $J$ is
$$ \sum_{m=0}^{j} (-1)^m \binom{j}{m} \lambda_{i+m} . $$ {#eq:asm-avoid}
If $v - k \ge t$, the complements of the blocks form a $t$-design with block size $v - k$.
:::

::: proof
For a subset $A \subseteq J$ with $m$ elements, $\lambda_{i+m}$ blocks contain $I \cup A$. So inclusion and exclusion over the points of $J$ (@thm:inclusion-exclusion) gives the formula.

Now take $i = 0$ and $j = t$. The complement of a block $B$ contains $J$ exactly when $B$ has no point of $J$. So each $t$-subset lies in the same number $\lambda'$ of complements. A complement has at least $t$ points, so it contains some $t$-subset, and $\lambda' \ge 1$.
:::

::: lean prop:asm-avoid
:::

For the seven lines, $\lambda' = 7 - 2 \cdot 3 + 1 = 2$. This explains the words of weight 4: they form a $2$-$(7, 4, 2)$ design. The formula also holds for lists of $k$-subsets with repeated members, since @thm:asm-lambda-s does.

## At least as many blocks as points

Number the points $x_1, \dots, x_v$ and the blocks $B_1, \dots, B_b$. The incidence matrix of the design is the $v \times b$ matrix $M$ with $M_{ij} = 1$ if $x_i \in B_j$, and $M_{ij} = 0$ if not. The entry of $M M^{\mathsf T}$ for two points counts the blocks that contain both of them (@fig:asm-incidence).

::: figure fig:asm-incidence {fig=d5-asm-incidence width=0.95}
The incidence matrix $M$ of the seven lines, with black cells for the entries 1, and the product $M M^{\mathsf T}$. Each point lies in 3 lines, and each two points in one.
:::

::: theorem thm:asm-fisher (Fisher's inequality)
A $2$-$(v, k, \lambda)$ design with $2 \le k < v$ has at least $v$ blocks.
:::

::: proof
By @thm:asm-lambda-s each point lies in $\lambda_1 = \lambda (v - 1)/(k - 1)$ blocks, and $\lambda_1 > \lambda$ because $k < v$. The diagonal entries of $M M^{\mathsf T}$ are $\lambda_1$ and the others are $\lambda$. Let $x \in \mathbb{R}^v$ with $M^{\mathsf T} x = 0$. Then
$$ 0 = x^{\mathsf T} M M^{\mathsf T} x = (\lambda_1 - \lambda) \sum_i x_i^2 + \lambda \Bigl( \sum_i x_i \Bigr)^2 . $$ {#eq:asm-fisher}
Both terms are at least 0 and $\lambda_1 - \lambda > 0$, so $x = 0$. So the linear map $x \mapsto M^{\mathsf T} x$ from $\mathbb{R}^v$ to $\mathbb{R}^b$ has the null space $\{0\}$. By @thm:rank-nullity-maps its rank is $v$, and the rank is at most $b$.
:::

::: lean thm:asm-fisher
:::

**Fisher's inequality** [@fisher1940] fails for $k = v$, since one block with all points is a design. The seven lines have $b = v$, so the bound is sharp.

::: algorithm alg:asm-check-design (Test for a design)
1. input: a set of $k$-subsets of $\{1, \dots, v\}$, and $t \le k$
2. for each $t$-subset $T$: count the blocks that contain $T$
3. if all counts are the same number $\lambda \ge 1$, output $\lambda$; if not, report that the blocks do not form a $t$-design
:::

::: lean alg:asm-check-design
:::

```go file=examples/D5/designs/designs.go region=lambda
lambda = -1
for s := range linear.WordsOfWeight(v, t) { // all t-subsets s
    count := 0
    for _, b := range blocks {
        if s&^b == 0 { // s lies in b
            count++
        }
    }
    if lambda >= 0 && count != lambda {
        return 0, false
    }
    lambda = count
}
return lambda, lambda > 0
```

The test makes $b \binom{v}{t}$ comparisons. For $S(5, 8, 24)$ this is $759 \cdot 42504$, about 32 million.

::: check chk:asm-designs
1. How many blocks does an $S(2, 3, 9)$ have, and how many of them contain a given point?
2. A $2$-$(16, 6, 1)$ design would have $\lambda_1 = 3$ and $b = 8$. Does it exist? Check the hypothesis of the theorem that you use.
3. In an $S(5, 8, 24)$, how many blocks contain a given point and miss another given point?
:::
