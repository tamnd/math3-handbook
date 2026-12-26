---
title: Bijections between partitions
---

Two classes of partitions with the same generating function have the same number of members of each size. A computation with series proves this, but it gives no map from one class to the other. A bijection gives more. It explains the equality, it often keeps track of other statistics, and a program can run it. This section gives three bijections: conjugation, a map of Glaisher for each $k \ge 2$, and a map of Sylvester for odd and distinct parts.

## Conjugation

Conjugation is the first bijection between partitions. It reflects the Ferrers diagram in its diagonal, and it exchanges the number of parts with the largest part (@thm:conjugate-partition). We used it in @prop:ptid-at-most-k-parts, and the Durfee square of @def:ptid-durfee-square is symmetric under it. A partition with $\lambda' = \lambda$ is self-conjugate (@ex:ptn-self-conjugate). The Durfee square splits a self-conjugate partition into the square and two pieces that are conjugates of each other, and @exr:ptid-self-conjugate counts these partitions in two ways.

## Glaisher's bijection for each k

@thm:odd-equals-distinct says that a number has as many partitions into odd parts as into distinct parts. Its proof compared two products, and Glaisher's map of D1 Chapter 7 gave a bijection (@fig:gf-glaisher). Both have a form for each $k \ge 2$. A part is divisible by $k$ or not, and it occurs fewer than $k$ times or not. For $k = 2$ the partitions with no even part are the partitions into odd parts, and the partitions with no part twice are those into distinct parts.

::: proposition prop:ptid-k-regular (Parts not divisible by k)
Let $k \ge 2$. Then
$$ \prod_{j \ge 1} \frac{1 - q^{kj}}{1 - q^j} = \prod_{k \nmid j} \frac{1}{1 - q^j} . $$ {#eq:ptid-k-regular}
So for each $n$, the partitions of $n$ in which no part occurs $k$ or more times are as many as the partitions of $n$ with no part divisible by $k$.
:::

::: proof
The numerator $(q^k; q^k)_\infty$ is the product of the factors $1 - q^m$ over the multiples $m$ of $k$. They cancel the factors of $(q; q)_\infty$ with $k \mid j$, and the factors with $k \nmid j$ remain. On the left, each factor is $(1 - q^{kj})/(1 - q^j) = 1 + q^j + \dots + q^{(k-1)j}$, which lets the part $j$ occur $0, 1, \dots, k - 1$ times. On the right, the parts are the numbers not divisible by $k$, with no bound on their number.
:::

::: lean prop:ptid-k-regular
:::

Glaisher's map writes the number of copies of a part in base $k$. Each positive integer $b$ is $a k^i$ for exactly one $a$ with $k \nmid a$ and one $i \ge 0$: divide $b$ by $k$ as long as the quotient is an integer. Each number $c \ge 0$ has exactly one expansion $c = c_0 + c_1 k + c_2 k^2 + \dots$ with digits $0 \le c_i < k$.

::: theorem thm:ptid-glaisher (Glaisher's bijection) {lean="none: Mathlib has the count, already tied as prop:ptid-k-regular. The map `G_k`, with base-`k` digits of the multiplicities, is long"}
Let $k \ge 2$. Let $\lambda$ be a partition of $n$ with no part divisible by $k$, and let the part $a$ occur $c = c_0 + c_1 k + c_2 k^2 + \dots$ times, with digits $0 \le c_i < k$. Replace these $c$ parts by $c_i$ parts $a k^i$ for each $i$. This gives a bijection $G_k$ from the partitions of $n$ with no part divisible by $k$ to the partitions of $n$ in which no part occurs $k$ or more times.
:::

::: proof
The sum of the parts does not change, since $\sum_i c_i \, a k^i = a c$. A part $b$ of the image determines $a$ and $i$ with $b = a k^i$ and $k \nmid a$. So $b$ occurs exactly $c_i$ times in the image, and $c_i < k$. For the inverse, replace each part $b = a k^i$ of a partition $\mu$ with $k \nmid a$ by $k^i$ parts $a$. If the part $a k^i$ occurs $c_i < k$ times in $\mu$, then $a$ occurs $c = \sum_i c_i k^i$ times in the result, and the digits of $c$ in base $k$ are the $c_i$. So the two maps undo each other.
:::

@fig:ptid-glaisher shows $G_2$ on the partition $5 + 5 + 3 + 3 + 3 + 1 + 1 + 1 + 1 + 1 + 1$ of 25. The part 5 occurs $2 = 2^1$ times, the part 3 occurs $3 = 2^0 + 2^1$ times and the part 1 occurs $6 = 2^1 + 2^2$ times. The image is $10 + 6 + 4 + 3 + 2$.

::: figure fig:ptid-glaisher {fig=d2-ptid-glaisher width=0.9}
Glaisher's map $G_2$ on $5 + 5 + 3 + 3 + 3 + 1 + 1 + 1 + 1 + 1 + 1$, a partition of 25 into odd parts. Equal parts are merged in groups whose sizes are the powers of 2 in their number. Each part of the image $10 + 6 + 4 + 3 + 2$ is drawn as the pieces it came from, coloured by the odd part.
:::

The function `Glaisher` of `examples/D2/partitions` counts the copies of each part and writes the counts in base $k$:

```go file=examples/D2/partitions/partitions.go region=glaisher
mult := map[int]int{}
for _, a := range lam {
    mult[a]++
}
var out []int
for a, c := range mult {
    for b := a; c > 0; b, c = b*k, c/k {
        for range c % k {
            out = append(out, b)
        }
    }
}
```

The tests run $G_k$ and its inverse on all the partitions of $n \le 30$ with no part divisible by $k$, for $k = 2, 3, 4$. They check that each image has no part $k$ times, that the inverse gives the partition back, and that the two classes have the same size.

## Sylvester's bijection

Glaisher's map loses the shape of the partition: the image of $1 + 1 + \dots + 1$ with $2^j$ parts is the single part $2^j$. J. J. Sylvester found a second bijection from odd parts to distinct parts, which keeps more information [@sylvester1882]. We describe it with the drawing of @fig:ptid-sylvester. Draw each odd part $2m + 1$ as a row of cells centred on one column, with $m$ cells on each side of the centre.

::: figure fig:ptid-sylvester {fig=d2-ptid-sylvester width=0.9}
Sylvester's map on $7 + 5 + 5 + 3 + 1 + 1$, a partition of 22 into odd parts. Each part is a row centred on one column. The cells are cut into angles, each coloured: an angle is a column from one row down, together with the cells of that row on one side of it. The angles have $9, 6, 4, 2, 1$ cells, and $9 + 6 + 4 + 2 + 1$ is the image.
:::

The cells are cut into angles that alternate between the two sides of the centre. The first angle is the centre column together with the right half of the top row. The second angle is the column to the left of the centre, from the second row down, together with the left half of the top row. What remains of the rows $2, 3, \dots$ is again a centred drawing of odd parts. Each such row has lost two cells, the one in the centre column and the one to its left, and a row with one cell has gone. Repeat with the rest.

In numbers, let $\lambda = (\lambda_1, \dots, \lambda_\ell)$ have odd parts, let $\lambda_1 = 2m_1 + 1$, and let $\ell_3$ be the number of parts that are at least 3. The first angle has $d_1 = \ell + m_1$ cells. If $\lambda_1 = 1$, there is no second angle and the map stops. Otherwise the second angle has $d_2 = (\ell_3 - 1) + m_1$ cells, and the rest is the partition
$$ \lambda^- = (\lambda_2 - 2, \lambda_3 - 2, \dots, \lambda_{\ell_3} - 2) $$ {#eq:ptid-sylvester-rest}
into odd parts. The map $S$ sends $\lambda$ to $d_1, d_2$ followed by $S(\lambda^-)$. For $7 + 5 + 5 + 3 + 1 + 1$ the first two angles have $6 + 3 = 9$ and $3 + 3 = 6$ cells, and the rest is $3 + 3 + 1$. That gives $4$ and $2$, the rest is $1$, and that gives $1$. So $S(\lambda) = 9 + 6 + 4 + 2 + 1$.

Call a run of a partition into distinct parts a maximal block of consecutive integers among its parts. The image $9 + 6 + 4 + 2 + 1$ has the four runs $9$, $6$, $4$ and $2 + 1$, and the partition $7 + 5 + 5 + 3 + 1 + 1$ has four different parts $7, 5, 3, 1$. This is no accident.

::: theorem thm:ptid-sylvester (Sylvester's bijection) {lean="none: this library has only the equality of the two counts, not the bijection of Sylvester"}
The map $S$ is a bijection from the partitions of $n$ into odd parts to the partitions of $n$ into distinct parts. The number of different parts of $\lambda$ equals the number of runs of $S(\lambda)$.
:::

::: proof
Each cell lies in exactly one angle, so $S(\lambda)$ is a partition of $n$. We show that its parts decrease strictly. First, $d_1 - d_2 = \ell - \ell_3 + 1 \ge 1$. If $\lambda^-$ is empty, then $d_2 = m_1 \ge 1$ is the last part. Otherwise $\lambda^-$ has $\ell_3 - 1$ parts and the largest part $\lambda_2 - 2 = 2(m_2 - 1) + 1$, with $\lambda_2 = 2m_2 + 1$. So its first angle has $d_3 = (\ell_3 - 1) + (m_2 - 1)$ cells, and $d_2 - d_3 = m_1 - m_2 + 1 \ge 1$. By induction on $n$, the parts of $S(\lambda^-)$ decrease strictly, and so do the parts of $S(\lambda)$.

Next, $S$ is injective. If $S(\lambda)$ has one part $d_1$, then $\lambda = 1 + \dots + 1$ with $d_1$ parts. Otherwise $(d_3, d_4, \dots) = S(\lambda^-)$ determines $\lambda^-$, by induction. Then $m_1 = d_2 - (\ell_3 - 1)$, where $\ell_3 - 1$ is the number of parts of $\lambda^-$, and $\lambda$ has $d_1 - d_2 - 1 = \ell - \ell_3$ parts equal to 1. These numbers determine $\lambda$. By @thm:odd-equals-distinct, the two classes are finite sets of the same size, so the injective map $S$ is a bijection.

For the runs, note that $d_1 - d_2 - 1$ is the number of parts 1 of $\lambda$, and $d_2 - d_3 - 1 = m_1 - m_2 = (\lambda_1 - \lambda_2)/2$. So there is a gap after $d_1$ exactly when 1 is a part, and a gap after $d_2$ exactly when $\lambda_1 > \lambda_2$. The number of runs is 1 plus the number of gaps. By induction, the number of runs of $S(\lambda^-)$ is the number of different parts of $\lambda^-$, and $\lambda^-$ has the different parts of $\lambda_2, \dots, \lambda_{\ell_3}$ less 2. Adding the two gaps counts the part 1 and the part $\lambda_1$ when it differs from $\lambda_2$. The cases with $\ell_3 \le 1$ have at most two parts in the image and follow in the same way.
:::

The proof of injectivity used the count of @thm:odd-equals-distinct to get a bijection. @exr:ptid-sylvester-bijection builds the inverse map directly, so the theorem gives a second proof of that count. The function `Sylvester` follows the recursive description:

```go file=examples/D2/partitions/partitions.go region=sylvester
var out []int
for len(lam) > 0 {
    m := (lam[0] - 1) / 2 // the right half of the top row
    l3 := 0               // the number of parts >= 3
    for l3 < len(lam) && lam[l3] >= 3 {
        l3++
    }
    out = append(out, len(lam)+m)
    if m == 0 {
        break
    }
    out = append(out, l3+m-1)
    rest := make([]int, 0, l3)
    for _, a := range lam[1:l3] {
        rest = append(rest, a-2)
    }
    lam = rest
}
```

The tests apply `Sylvester` and its inverse to all the partitions of $n \le 40$ into odd parts. They check that the image has distinct parts, that the round trip gives the partition back, and that the runs match the different parts.

::: check chk:ptid-bijections
1. Apply $G_2$ to $3 + 3 + 3 + 3 + 1$, and $G_3$ to $2 + 2 + 2 + 2$.
2. Apply Sylvester's map to $3 + 3 + 3$, and count the runs of the image.
3. Which partition into odd parts does Sylvester's map send to $5 + 4 + 3$?
:::
