---
title: Siegel's lemma
---

A system of $M$ linear equations in $N > M$ unknowns with integer coefficients has an integer solution that is not zero. How large must it be? The formulas of linear algebra give determinants of size $M \times M$ in the coefficients. If $N$ is much larger than $M$, there are far better solutions. To find them we do not solve the system. We count.

## The count

Take the equation $3x - 2y = 0$ and the $49$ pairs with $0 \leq x, y \leq 6$. The value $3x - 2y$ is an integer between $-12$ and $18$, so it takes at most $31$ values. Two pairs must have the same value. Their difference is a solution, and both coordinates of it are at most $6$ in absolute value. @fig:dgsc-siegel shows it. This is the pigeonhole principle: a map from a finite set to a smaller set is not injective.

::: figure fig:dgsc-siegel {fig=t8-dgsc-siegel width=0.9}
Left: the $49$ pairs $(x, y)$ with $0 \leq x, y \leq 6$. Right: the $31$ integers from $-12$ to $18$ that can be values of $3x - 2y$. The open circles, $-11$ and $17$, are not values. The pairs $(0, 0)$ and $(2, 3)$ have the same value, so $(2, 3)$ is a solution.
:::

For $x \in \mathbb{R}^N$ let $\lvert x\rvert_\infty = \max_j\lvert x_j\rvert$.

::: lemma lem:dgsc-siegel (Siegel's lemma) {lean="none: Mathlib has it for the sup norm as Int.Matrix.exists_ne_zero_int_vec_norm_le"}
Let $1 \leq M < N$, and let $A \geq 1$ be an integer. Let $a_{ij}$ be integers with $\lvert a_{ij}\rvert \leq A$ for $1 \leq i \leq M$ and $1 \leq j \leq N$. Then there is $x \in \mathbb{Z}^N$, $x \neq 0$, with
$$ \sum_{j=1}^Na_{ij}x_j = 0 \quad (1 \leq i \leq M), \qquad \lvert x\rvert_\infty \leq (NA)^{M/(N-M)} . $$ {#eq:dgsc-siegel}
:::

::: proof
Let $X = (NA)^{M/(N-M)}$ and let $B$ be the largest integer with $B \leq X$. As $NA \geq 1$, we have $B \geq 1$. There are $(B+1)^N$ vectors $x \in \mathbb{Z}^N$ with $0 \leq x_j \leq B$.

Fix a row $i$. Let $p_i$ be the sum of its positive coefficients, and let $-n_i$ be the sum of its negative ones. On the box the value of the row lies between $-n_iB$ and $p_iB$. We have $p_i + n_i \leq NA$. So the row takes at most $NAB + 1$ values, and the image of the box has at most $(NAB+1)^M$ elements. Since $NA \geq 1$,
$$ (NAB+1)^M \leq (NA)^M(B+1)^M . $$
Now $B + 1 > X$, so $(B+1)^{N-M} > (NA)^M$. Hence $(NAB+1)^M < (B+1)^N$. Two different vectors of the box have the same image. Their difference $x$ is not zero, it solves the system, and its coordinates have absolute value at most $B$.
:::

This is **Siegel's lemma**. Siegel used it in 1929 [@siegel1929]. Coefficients that are zero are allowed, and a system in which all are zero has $A = 1$.

::: example ex:dgsc-two-equations (Two equations in six unknowns)
Consider the system
$$ \begin{aligned} 3x_1 - 7x_2 + 2x_3 + 9x_4 - 4x_5 + x_6 &= 0 , \\ 5x_1 + x_2 - 8x_3 + 2x_4 + 6x_5 - 3x_6 &= 0 . \end{aligned} $$
Here $M = 2$, $N = 6$ and $A = 9$, so the bound is $54^{2/4} = 7.348\ldots$ The box with $B = 7$ has $8^6 = 262144$ points. The positive and the negative coefficients of the first row have the sums $15$ and $-11$, so its values on the box are among $26 \cdot 7 + 1 = 183$ integers. For the second row the number is $25 \cdot 7 + 1 = 176$. The image has at most $183 \cdot 176 = 32208$ points. So on average about eight vectors share one image.

The lemma promises a solution with $\lvert x\rvert_\infty \leq 7$. The smallest solutions are much smaller: $x = (-1, -1, 0, 0, 1, 0)$ and its negative are the only ones with $\lvert x\rvert_\infty = 1$. We check that $-3 + 7 - 4 = 0$ and $-5 - 1 + 6 = 0$.
:::

The proof gives no fast method, because the box is large. The program in `examples/T8/siegel` works with the lattice of all solutions. It computes a basis, makes the basis vectors short, and then tries all combinations that can be shorter than the best vector so far:

```go file=examples/T8/siegel/dgsc_smallest.go region=search
// Smallest returns a nonzero integer solution x of the system ax = 0 for which
// the largest |x_j| is as small as possible. There must be more unknowns than
// independent equations, and the coefficients must be small.
func Smallest(a [][]int64) []int64 {
    basis := kernel(a)
    shorten(basis)
    width := widths(basis) // x = sum c_i basis[i] has |c_i| <= width[i] max|x_j|
    best := basis[0]
    for _, b := range basis {
        if size(b) < size(best) {
            best = b
        }
    }
    var try func(i int, x []int64)
    try = func(i int, x []int64) {
        if i == len(basis) {
            if s := size(x); s > 0 && s < size(best) {
                best = x
            }
            return
        }
        limit := floor(new(big.Rat).Mul(width[i], big.NewRat(size(best)-1, 1)))
        for c := -limit; c <= limit; c++ {
            try(i+1, addMul(x, c, basis[i]))
        }
    }
    try(0, make([]int64, len(best)))
    return best
}
```

## The exponent

The size of the solution depends on the exponent $M/(N - M)$ more than on $A$. In @fig:dgsc-siegel-table the coefficients are bounded by $9$ in all rows. With one spare unknown the bound grows like $(NA)^M$. With twice as many unknowns as equations the exponent is $1$. This is the case that we use in @sec:dgsc-gelfond. Chapter 7 gives the sharp form of the lemma, with the best possible dependence on the coefficients.

::: figure fig:dgsc-siegel-table {fig=t8-dgsc-siegel-table width=0.85}
The exponent $M/(N - M)$ for five shapes of a system, and the bound $(NA)^{M/(N-M)}$ for $A = 9$.
:::

## Coefficients in a number field

In the proof of Gelfond the coefficients are algebraic integers. We write each of them in an integral basis, and one equation over $K$ becomes $d$ equations over $\mathbb{Z}$.

::: corollary cor:dgsc-siegel-number-field (Siegel's lemma in a number field) {lean="none: Mathlib has a version with another constant, NumberField.house.exists_ne_zero_int_vec_house_le"}
Let $K \subset \mathbb{C}$ be a number field of degree $d$ with an integral basis $\omega_1, \dots, \omega_d$. There is a constant $c_K \geq 1$, which depends only on $K$ and on this basis, with the following property. Let $A \geq 1$ be real, and let $a_{ij} \in \mathcal{O}_K$ with $\operatorname{house}(a_{ij}) \leq A$ for $1 \leq i \leq M$ and $1 \leq j \leq N$. Consider the equations $\sum_ja_{ij}x_j = 0$ for $1 \leq i \leq M$.

1. If $dM < N$, then they have a solution $x \in \mathbb{Z}^N$, $x \neq 0$, with $\lvert x\rvert_\infty \leq (c_KNA)^{dM/(N-dM)}$.
2. If $M < N$, then they have a solution $x \in \mathcal{O}_K^N$, $x \neq 0$, with
$$ \operatorname{house}(x_j) \leq c_K(c_KNA)^{M/(N-M)} \qquad (1 \leq j \leq N) . $$ {#eq:dgsc-siegel-field}
:::

::: proof
*The constant.* Let $S$ be the matrix with the entries $\sigma_k(\omega_l)$. By @prop:nrmd-square, $\det(S)^2$ is the discriminant of $K$, and this is not zero. So $S$ is invertible. Let $c_0 \geq 1$ be a number that is at least the sum of the absolute values in each row of $S^{-1}$. Let $W$ be the largest of the numbers $\operatorname{house}(\omega_l)$. It is at least $1$. We put $c_K = dWc_0$.

Let $y = y_1\omega_1 + \dots + y_d\omega_d$ with $y_l \in \mathbb{Z}$. The vector of the $\sigma_k(y)$ is $S$ times the vector of the $y_l$. So
$$ \lvert y_l\rvert \leq c_0\operatorname{house}(y) \qquad\text{and}\qquad \operatorname{house}(y) \leq dW\max_l\lvert y_l\rvert . $$ {#eq:dgsc-coordinates}

*Part 1.* Write $a_{ij} = \sum_la_{ijl}\omega_l$ with integers $a_{ijl}$. They are at most $c_0A$ in absolute value. For integers $x_j$ the equation $\sum_ja_{ij}x_j = 0$ is equivalent to the $d$ equations $\sum_ja_{ijl}x_j = 0$. Now apply @lem:dgsc-siegel to $dM$ equations in $N$ unknowns, with the largest integer in $c_0A$ for the bound.

*Part 2.* Write $x_j = \sum_kx_{jk}\omega_k$ with integer unknowns $x_{jk}$. The equations are $\sum_{j,k}(a_{ij}\omega_k)x_{jk} = 0$. The coefficients have the house at most $AW$. As before we get $dM$ equations over $\mathbb{Z}$ in $dN$ unknowns, with coefficients of size at most $c_0AW$. @lem:dgsc-siegel gives a solution with
$$ \lvert x_{jk}\rvert \leq (dNc_0AW)^{dM/(dN-dM)} = (c_KNA)^{M/(N-M)} . $$
It is not zero, so some $x_j$ is not zero. By @eq:dgsc-coordinates, $\operatorname{house}(x_j) \leq dW(c_KNA)^{M/(N-M)}$, and $dW \leq c_K$.
:::

In part 2 the degree $d$ is not in the exponent. In part 1 it is, and the unknowns are rational integers.

::: check chk:dgsc-siegel
1. What does @lem:dgsc-siegel give for one equation in three unknowns with $A = 100$?
2. Why does the proof use the box $0 \leq x_j \leq B$ and not $-B \leq x_j \leq B$?
3. Compute $c_K$ from the proof for $K = \mathbb{Q}(\sqrt2)$ with the basis $1, \sqrt2$.
:::
