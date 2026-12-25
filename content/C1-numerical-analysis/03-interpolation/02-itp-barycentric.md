---
title: The barycentric formula
---

The Lagrange form @eq:itp-lagrange-form needs $n$ products of $n$ factors for each point $x$, so $O(n^2)$ operations, and its terms are large and of both signs. A small change of the same formula needs $O(n)$ operations for each point, lets us add a node cheaply, and is stable in floating point. It rests on one polynomial.

## The node polynomial and the weights

::: definition def:itp-node-polynomial (Node polynomial and barycentric weights)
The **node polynomial** of the nodes $x_0, \dots, x_n$ is
$$ \ell(x) = (x - x_0)(x - x_1) \cdots (x - x_n) . $$
The barycentric weights are the numbers
$$ w_j = \frac{1}{\prod_{k \ne j} (x_j - x_k)} = \frac{1}{\ell'(x_j)} \qquad (j = 0, \dots, n) . $$ {#eq:itp-weights}
:::

::: lean def:itp-node-polynomial
:::

The node polynomial has degree $n + 1$ and vanishes exactly at the nodes. The two forms of $w_j$ agree because $\ell'(x_j)$ is the product of the factors of $\ell$ other than $x - x_j$, taken at $x_j$. Since $\ell(x)/(x - x_j) = \prod_{k \ne j} (x - x_k)$, the Lagrange basis is
$$ \ell_j(x) = \ell(x) \frac{w_j}{x - x_j} \qquad (x \ne x_j) . $$ {#eq:itp-lj-from-ell}

::: example ex:itp-weights (Weights of three nodes)
For the nodes $0, 1, 3$: $w_0 = 1/((0 - 1)(0 - 3)) = 1/3$, $w_1 = 1/((1 - 0)(1 - 3)) = -1/2$ and $w_2 = 1/((3 - 0)(3 - 1)) = 1/6$.
:::

## Two barycentric forms

::: proposition prop:itp-barycentric (Barycentric formula)
Let $p \in \mathcal{P}_n$ interpolate $f_0, \dots, f_n$ at the nodes $x_0, \dots, x_n$. For $x$ not a node,
$$ p(x) = \ell(x) \sum_{j = 0}^{n} \frac{w_j}{x - x_j} f_j \qquad \text{and} \qquad p(x) = \frac{\displaystyle \sum_{j = 0}^{n} \frac{w_j}{x - x_j} f_j}{\displaystyle \sum_{j = 0}^{n} \frac{w_j}{x - x_j}} . $$ {#eq:itp-bary}
:::

::: proof
The first form is @eq:itp-lagrange-form with @eq:itp-lj-from-ell. Apply it to the constant $1$, which is its own interpolant: $1 = \ell(x) \sum_j w_j/(x - x_j)$. Divide the first form by this and $\ell(x)$ cancels.
:::

::: lean prop:itp-barycentric
:::

The first form is the modified Lagrange formula, and the second is the **barycentric formula**, called so because $p(x)$ is a weighted mean of the $f_j$ with weights that add up to 1. In the second form the weights enter as a quotient, so a common factor of all $w_j$ cancels. The weights cost $O(n^2)$ operations once, and then each value of $p$ costs about $5n$ operations. A new node $x_{n + 1}$ costs $O(n)$: divide each $w_j$ by $x_j - x_{n + 1}$ and compute $w_{n + 1}$.

```go file=examples/C1/interp/interp.go region=weights
w := make([]float64, len(x))
for j := range x {
    p := 1.0
    for k := range x {
        if k != j {
            p *= x[j] - x[k]
        }
    }
    w[j] = 1 / p
}
return w
```

```go file=examples/C1/interp/interp.go region=barycentric
num, den := 0.0, 0.0
for j := range x {
    d := t - x[j]
    if d == 0 {
        return f[j] // t is a node
    }
    num += w[j] / d * f[j]
    den += w[j] / d
}
return num / den
```

The test `d == 0` returns the data at a node. Near a node the formula needs no care: the large term $w_j f_j/(x - x_j)$ in the top and $w_j/(x - x_j)$ in the bottom carry the same rounding error, which cancels in the quotient.

::: example ex:itp-bary-eval (The barycentric formula by hand)
Take the nodes $0, 1, 3$ of @ex:itp-weights, the values $1, 3, 1$ and $x = 2$. The quotients $w_j/(x - x_j)$ are $\frac{1}{6}$, $-\frac{1}{2}$ and $-\frac{1}{6}$, with the sum $-\frac{1}{2}$. The top is $\frac{1}{6} - \frac{3}{2} - \frac{1}{6} = -\frac{3}{2}$, so $p(2) = 3$. Indeed $p(x) = 1 + 3x - x^2$.
:::

A non-example: with weights that are not proportional to those of @eq:itp-weights, the second form of @eq:itp-bary still takes the values $f_j$ at the nodes, but it is a rational function and not a polynomial. For the nodes $0, 1, 3$, the weights $1, -1, 1$ and the data $f = 1$ it gives $1$; for the data $f_j = x_j$ it gives $2x^2/(x^2 - 2x + 3)$, not $x$. Berrut and Trefethen [@berrut2004] describe such rational interpolants.

## Equispaced nodes

::: proposition prop:itp-weights-equispaced (Weights for equispaced nodes)
For the nodes $x_j = a + jh$, $j = 0, \dots, n$,
$$ w_j = \frac{(-1)^{n - j}}{h^{n} \, n!} \binom{n}{j} . $$
:::

::: proof
$\prod_{k \ne j} (x_j - x_k) = h^{n} \prod_{k < j} (j - k) \prod_{k > j} (j - k) = h^{n} \, j! \, (-1)^{n - j} (n - j)!$.
:::

::: lean prop:itp-weights-equispaced
:::

The common factor $1/(h^n n!)$ cancels in the second form, so the weights $(-1)^j \binom{n}{j}$ do. Their sizes range from $1$ to about $2^n/\sqrt{n}$. @sec:itp-runge shows that this ratio of sizes is the reason that equispaced nodes go wrong.

## Stability

N. Higham proved that both forms are stable in floating point [@higham2004]. The first form is backward stable: the computed value is the exact interpolant of data $f_j (1 + \delta_j)$ with $\lvert \delta_j \rvert$ at most a small multiple of $n u$. The second form is forward stable: its error is at most of the order $n u \Lambda_n \max_j \lvert f_j \rvert$, where $\Lambda_n$ is the Lebesgue constant of @sec:itp-runge. On Chebyshev points $\Lambda_n$ is small, so the second form is accurate for every degree that is used in practice.

::: pitfall pit:itp-weight-overflow
For large $n$ the weights of @eq:itp-weights can overflow or underflow: for 1000 nodes in $[0, 1]$ each product has 999 factors below 1. Scale the interval to length about 4, or use the closed forms of @prop:itp-weights-equispaced and @sec:itp-runge, where only ratios of weights matter.
:::

::: check chk:itp-barycentric
1. Find $\ell$ and the weights of the nodes $-1, 1$, and write the second form of @eq:itp-bary. Is it the line through the two points?
2. How many operations does one value of the second form cost, and how many does adding a node cost?
3. Why can the second form use the weights $(-1)^j \binom{n}{j}$ in place of those of @prop:itp-weights-equispaced?
:::
