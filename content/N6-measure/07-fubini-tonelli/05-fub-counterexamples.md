---
title: When the order matters
---

Each condition of the two theorems is needed. This section gives three examples where the two iterated integrals differ. In the first two, $f$ has both signs and is not integrable. In the third, $f \ge 0$ but one measure is not σ-finite.

## A double series

Let $a_{mn} = 1$ when $m = n$, $a_{mn} = -1$ when $m = n + 1$, and $a_{mn} = 0$ otherwise, for $m, n \ge 1$, as in @fig:fub-double-series.

::: figure fig:fub-double-series {fig=n6-fub-double-series width=0.55}
The corner $m, n \le 5$ of the array $a_{mn}$: $1$ on the diagonal, $-1$ in the place below it, $0$ elsewhere. The row sums at the right are $1, 0, 0, 0, 0$. The column sums at the bottom are all $0$; column $5$ also holds the $-1$ in row $6$.
:::

::: proposition prop:fub-double-series
For this array,
$$ \sum_{m=1}^{\infty} \sum_{n=1}^{\infty} a_{mn} = 1, \qquad \sum_{n=1}^{\infty} \sum_{m=1}^{\infty} a_{mn} = 0 . $$
:::

::: proof
Row $1$ holds only $a_{11} = 1$. Row $m \ge 2$ holds $a_{m, m-1} = -1$ and $a_{mm} = 1$, with the sum $0$. So the row sums add up to $1$. Column $n$ holds $a_{nn} = 1$ and $a_{n+1, n} = -1$, with the sum $0$.
:::

This is an integral against counting measure on $\mathbb{N} \times \mathbb{N}$, which is σ-finite. Tonelli's theorem does not apply, since the terms have both signs. Fubini's theorem does not apply, since $\sum_{m, n} |a_{mn}| = \infty$.

::: algorithm alg:fub-double-series (Sums of a double array by rows and by columns)
1. given an array $a$, a number $M$ of rows and columns and a cut-off $K$
2. for $i = 1, \dots, M$
3. | set $r_i = \sum_{j \le K} a_{ij}$, the sum of row $i$, and $c_i = \sum_{j \le K} a_{ji}$, the sum of column $i$
4. return $\sum_{i \le M} r_i$ and $\sum_{i \le M} c_i$
:::

The Go package computes in exact fractions:

```go file=examples/N6/fubini/fubini.go region=series
byRows, byCols = new(big.Rat), new(big.Rat)
for i := 1; i <= M; i++ {
    row, col := new(big.Rat), new(big.Rat)
    for j := 1; j <= K; j++ {
        row.Add(row, a(i, j)) // row i, column j
        col.Add(col, a(j, i)) // row j, column i
    }
    byRows.Add(byRows, row)
    byCols.Add(byCols, col)
}
return byRows, byCols
```

With $K = M + 1$ each row and each column is complete, and the results are $1$ and $0$ for every $M$. With $K = M$ both sums are over the same square, and both are $1$: a finite sum can be taken in any order. The difference comes from the mass that runs off to infinity along the diagonal, as in Chapter 6.

## A function on the unit square

::: proposition prop:fub-bad-function
Let $f(x, y) = \dfrac{x^2 - y^2}{(x^2 + y^2)^2}$ on $(0, 1]^2$. Then
$$ \int_0^1 \Big( \int_0^1 f(x, y) \, dy \Big) dx = \frac{\pi}{4}, \qquad \int_0^1 \Big( \int_0^1 f(x, y) \, dx \Big) dy = -\frac{\pi}{4} , $$
and $\int |f| \, dm_2 = \infty$.
:::

::: proof
For fixed $x > 0$, $\frac{\partial}{\partial y} \frac{y}{x^2 + y^2} = f(x, y)$, so $\int_0^1 f(x, y) \, dy = \frac{1}{1 + x^2}$, and its integral over $x$ is $\arctan 1 = \frac{\pi}{4}$. Since $f(y, x) = -f(x, y)$, the other order gives $-\frac{\pi}{4}$. On the set where $0 < y < \frac{x}{2}$ we have $x^2 - y^2 \ge \frac34 x^2$ and $x^2 + y^2 \le \frac54 x^2$, so $f \ge \frac{12}{25 x^2}$. Tonelli's theorem then gives
$$ \int |f| \ge \int_0^1 \frac{x}{2} \cdot \frac{12}{25 x^2} \, dx = \frac{6}{25} \int_0^1 \frac{dx}{x} = \infty . $$
:::

@fig:fub-bad-function shows why. Near the origin $|f|$ is large: for $y$ near $0$, $f(x, y)$ is near $\frac{1}{x^2}$, and for $x$ near $0$ it is near $-\frac{1}{y^2}$. It is positive below the diagonal and negative above it. The two orders cancel these parts in different ways.

::: figure fig:fub-bad-function {fig=n6-fub-bad-function width=0.95}
Left: the level curves $f = c$ for $c = \pm 1, \pm 2, \pm 4, \pm 8$ on the unit square, with $f > 0$ below the diagonal and $f < 0$ above it. Right: the inner integrals $\int_0^1 f(x, y) \, dy = \frac{1}{1 + x^2}$ and $\int_0^1 f(x, y) \, dx = -\frac{1}{1 + y^2}$, with the areas $\frac{\pi}{4}$ and $-\frac{\pi}{4}$.
:::

## A measure that is not σ-finite

Let $X = Y = [0, 1]$ with the Borel sets. Put counting measure $\mu$ on $X$ and Lebesgue measure $m$ on $Y$. The diagonal $D = \{(x, x)\}$ is closed, so it is in the product σ-algebra by @prop:fub-borel-plane. Each section is one point, as in @fig:fub-diagonal. So $m(D_x) = 0$ and $\mu(D^y) = 1$, and
$$ \int_X m(D_x) \, d\mu(x) = 0, \qquad \int_Y \mu(D^y) \, dm(y) = 1 . $$
Tonelli's theorem fails for $f = \mathbf{1}_D \ge 0$. The condition that fails is σ-finiteness: $[0, 1]$ is not a countable union of finite sets.

::: figure fig:fub-diagonal {fig=n6-fub-diagonal width=0.8}
The diagonal of the unit square. Left: the vertical line through $x$ meets it in one point of the $y$ axis, which has Lebesgue measure $0$. Right: the horizontal line through $y$ meets it in one point of the $x$ axis, which has counting measure $1$.
:::

A fourth example is deeper. Sierpiński built, under the continuum hypothesis, a set $E \subseteq [0, 1]^2$ whose vertical sections are all countable and whose horizontal sections all have countable complements [@sierpinski1920]. With Lebesgue measure on both factors, the two iterated integrals of $\mathbf{1}_E$ are $0$ and $1$. Here both measures are finite, and every section is measurable. So $E$ is not Lebesgue measurable in the plane, by @thm:fub-complete.

::: check chk:fub-counterexamples
1. Change the array to $b_{mn} = 1$ when $m = n$, $b_{mn} = -1$ when $n = m + 1$. Find both iterated sums.
2. In @prop:fub-bad-function, check that $\frac{\partial}{\partial y} \frac{y}{x^2 + y^2} = f(x, y)$.
3. For the diagonal, which of $\int_X m(D_x) \, d\mu$ and $\int_Y \mu(D^y) \, dm$ would you call the area of $D$?
:::
