---
title: Averages on the cells of a partition
---

On a finite space a conditional expectation is a table of averages. This section computes such tables, extracts the property that defines them, and recalls the general definition from N6.

## A die and two partitions

Roll a fair die, and let $X$ be the number shown, so $\Omega = \{1, \ldots, 6\}$ with the probability $\frac16$ for each outcome. A friend tells you only whether $X$ is odd or even. On the cell $\{1, 3, 5\}$ the average of $X$ is $3$, and on the cell $\{2, 4, 6\}$ it is $4$. Put
$$ Y(\omega) = \begin{cases} 3 , & \omega \text{ odd} , \\ 4 , & \omega \text{ even} . \end{cases} $$
If the friend says instead whether $X \le 2$, the cells are $\{1, 2\}$ and $\{3, 4, 5, 6\}$, and the averages are $1.5$ and $4.5$. In both cases the guess is a random variable that is constant on each cell. It is the best constant on each cell in the mean square sense, since the mean $c$ minimizes $\sum_i (x_i - c)^2$.

Let $\mathcal{G}$ be the σ-algebra of the unions of cells. Then $Y$ is $\mathcal{G}$-measurable, and for each $G \in \mathcal{G}$
$$ \mathbb{E}[X \mathbf{1}_G] = \mathbb{E}[Y \mathbf{1}_G] . $$ {#eq:cexp-defining}
For the cell $G = \{1, 3, 5\}$ both sides are $\frac16 (1 + 3 + 5) = \frac96$, and a union of cells adds the cells. The wrong guess $Y$ fails @eq:cexp-defining for the other partition: for $G = \{1, 2\}$ the left side is $\frac12$ and the right side is $\frac76$.

::: proposition prop:cexp-partition (Conditional expectation on a partition)
Let $B_1, B_2, \ldots$ be a finite or countable partition of $\Omega$ into events with $\mathbb{P}(B_i) > 0$, and let $\mathcal{G}$ be the σ-algebra of all unions of the $B_i$. For integrable $X$ put
$$ Y = \sum_i \frac{\mathbb{E}[X \mathbf{1}_{B_i}]}{\mathbb{P}(B_i)} \, \mathbf{1}_{B_i} . $$
Then $Y$ is $\mathcal{G}$-measurable, integrable, and satisfies @eq:cexp-defining. A $\mathcal{G}$-measurable variable $Y'$ that satisfies @eq:cexp-defining is equal to $Y$ everywhere.
:::

::: proof
A $\mathcal{G}$-measurable variable is constant on each $B_i$, since otherwise $\{Y' \le c\}$ would split some cell for a suitable $c$. So $Y'$ has a value $y_i$ on $B_i$, and @eq:cexp-defining for $G = B_i$ gives $y_i \mathbb{P}(B_i) = \mathbb{E}[X \mathbf{1}_{B_i}]$. This fixes $y_i$, so $Y' = Y$. Conversely, $Y$ satisfies @eq:cexp-defining for each cell, and for a union $G = \bigcup_{i \in I} B_i$ both sides of @eq:cexp-defining are sums over $i \in I$. The sum for $X$ converges absolutely, since $\sum_i \mathbb{E}[\lvert X \rvert \mathbf{1}_{B_i}] = \mathbb{E}\lvert X \rvert$ by monotone convergence, and then so does the sum for $Y$. In particular $\mathbb{E}\lvert Y \rvert \le \sum_i \lvert \mathbb{E}[X \mathbf{1}_{B_i}] \rvert \le \mathbb{E}\lvert X \rvert$.
:::

::: lean prop:cexp-partition
:::

@alg:cexp-partition computes $Y$ on a finite space and measures how far a candidate is from @eq:cexp-defining. With the partition $\{1, 2\}, \{3, 4\}, \{5, 6\}$ the averages are $1.5$, $3.5$ and $5.5$. The coarser partition $\{1, 2\}, \{3, 4, 5, 6\}$ merges two cells, and the average of $3.5$ and $5.5$ is $4.5$, as above. To average in two steps gives the same result as to average at once. This is the tower rule, which the tests of the package check.

::: algorithm alg:cexp-partition (Conditional expectation given a partition) {lean="none: checked by the Go tests"}
```go file=examples/P3/condexp/condexp.go region=partition
// CondExp returns E[X | G] on a finite probability space. The outcome i has
// the probability p[i] and the value x[i], and lies in the cell cell[i] of the
// partition that generates G. The result has one value for each outcome: the
// average of X on its cell, weighted by p. Cells of probability 0 get 0.
func CondExp(p, x []float64, cell []int) []float64 {
    mass := map[int]float64{}
    sum := map[int]float64{}
    for i := range p {
        mass[cell[i]] += p[i]
        sum[cell[i]] += p[i] * x[i]
    }
    out := make([]float64, len(p))
    for i := range p {
        if m := mass[cell[i]]; m > 0 {
            out[i] = sum[cell[i]] / m
        }
    }
    return out
}

// Defect returns the largest value of |E[X 1_C] - E[Y 1_C]| over the cells C
// of the partition. It is 0 exactly when Y satisfies the defining property of
// E[X | G] on the generating sets of G.
func Defect(p, x, y []float64, cell []int) float64 {
    d := map[int]float64{}
    for i := range p {
        d[cell[i]] += p[i] * (x[i] - y[i])
    }
    worst := 0.0
    for _, v := range d {
        worst = math.Max(worst, math.Abs(v))
    }
    return worst
}

// Refines reports whether each cell of fine lies inside one cell of coarse,
// that is, whether the σ-algebra of coarse is contained in that of fine.
func Refines(fine, coarse []int) bool {
    of := map[int]int{}
    for i := range fine {
        if c, ok := of[fine[i]]; ok && c != coarse[i] {
            return false
        }
        of[fine[i]] = coarse[i]
    }
    return true
}
```
:::

In the opening example the cells are the dyadic intervals of length $2^{-k}$, with the probability $2^{-k}$ each. If $F$ is an antiderivative of $X$, the average on $[a, b)$ is $(F(b) - F(a))/(b - a)$. For $k = 1$ the sine has the mean $0$ on each half, and the averages are $\frac14$ and $\frac34$. For $k = 2$ they are $0.4433$, $0.0567$, $0.9433$ and $0.5567$, and @fig:cexp-opening draws the cases $k = 1, 3, 5$.

## The general definition

When $\mathcal{G}$ has no cells, @eq:cexp-defining still makes sense, and N6 takes it as the definition.

Recall (N6, @def:radn-conditional, @thm:radn-conditional-exists, @prop:radn-tower). Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a probability space, let $\mathcal{G} \subseteq \mathcal{F}$ be a σ-algebra, and let $X$ be integrable. A conditional expectation of $X$ given $\mathcal{G}$ is a $\mathcal{G}$-measurable integrable variable $Y$ with @eq:cexp-defining for all $G \in \mathcal{G}$. It exists, and two of them are equal almost surely. We write $Y = \mathbb{E}[X \mid \mathcal{G}]$. If $\mathcal{H} \subseteq \mathcal{G}$, then $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal{G}] \bigm| \mathcal{H}\big] = \mathbb{E}[X \mid \mathcal{H}]$, and if $X$ is $\mathcal{G}$-measurable, then $\mathbb{E}[X \mid \mathcal{G}] = X$.

A probability is finite, so the condition of σ-finiteness in N6 always holds here. Each $Y$ with these properties is a version of $\mathbb{E}[X \mid \mathcal{G}]$. Statements about conditional expectations hold almost surely, and we often omit the words "almost surely".

The σ-algebra $\mathcal{G}$ is the information. An event $G$ is in $\mathcal{G}$ when you know, from the information, whether $G$ has occurred. The variable $\mathbb{E}[X \mid \mathcal{G}]$ is a guess that uses only this information, and @eq:cexp-defining says that it is right on average on each event you can observe.

For a random element $Z$, put $\mathbb{E}[X \mid Z] = \mathbb{E}[X \mid \sigma(Z)]$, with $\sigma(Z)$ as in @def:pspace-generated. By the Doob-Dynkin lemma (@thm:pspace-doob-dynkin), a $\sigma(Z)$-measurable variable is $g(Z)$ for a measurable $g$, and the events of $\sigma(Z)$ are the events $\{Z \in B\}$. So for a real $Z$ the definition is the definition of P1 (@def:ce-general), and $g(z)$ is a version of $\mathbb{E}[X \mid Z = z]$. P1 computed it with sums and with densities. Only the information counts: $\mathbb{E}[X \mid Z] = \mathbb{E}[X \mid 2Z + 1]$, since $Z$ and $2Z + 1$ generate the same σ-algebra.

::: check chk:cexp-partition
1. For the die, find $\mathbb{E}[X^2 \mid \mathcal{G}]$ for the partition $\{1, 3, 5\}, \{2, 4, 6\}$.
2. In the opening example, find $\mathbb{E}[\omega \mid \mathcal{G}_k]$, where $\mathcal{G}_k$ is the σ-algebra of the dyadic intervals of length $2^{-k}$.
3. Let $Z$ be the number of heads in two tosses of a fair coin, and $X$ the first toss. Find $\mathbb{E}[X \mid Z]$.
:::
