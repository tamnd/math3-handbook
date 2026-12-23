---
title: Computing with brackets
---

The number of words in Dynkin's series grows fast with the degree. A recursion on the degree needs far fewer brackets.

::: proposition prop:gexp-recursion (A recursion for the parts) {lean="none: the statement uses the parts of the Baker, Campbell and Hausdorff series, which this library has not defined yet"}
Let $\kappa(z) = \frac{z}{2} \coth \frac{z}{2} = \sum_{p \ge 0} b_{2p} z^{2p} = 1 + \frac{z^2}{12} - \frac{z^4}{720} + \frac{z^6}{30240} - \cdots$. The curve $Z(s) = (sX) * (sY)$ solves, for small $s$,
$$ Z' = \kappa(\operatorname{ad} Z)(X + Y) + \tfrac{1}{2} [X - Y, Z] , \qquad Z(0) = 0 . $$ {#eq:gexp-ode}
So $Z_1 = X + Y$, and for $n \ge 1$
$$ (n + 1) Z_{n + 1} = \tfrac{1}{2} [X - Y, Z_n] + \sum_{p \ge 1} b_{2p} T_{2p, n} , \qquad T_{j, n} = \sum_{k = 1}^{n} [Z_k, T_{j - 1, n - k}] , $$ {#eq:gexp-recursion}
with $T_{0, 0} = X + Y$ and $T_{0, n} = 0$ for $n \ge 1$. Here $T_{j, n} = 0$ for $n < j$.
:::

::: proof
Let $A = \operatorname{ad} Z(s)$ and $g(s) = \exp Z(s)$. In the proof of @thm:gexp-bch-integral, $\frac{e^A - 1}{A} Z' = X + e^{s \operatorname{ad} X} Y$. Since $e^{-s \operatorname{ad} Y} Y = Y$, the last term is $\operatorname{Ad}(g) Y = e^A Y$. So
$$ Z' = \frac{A}{e^A - 1} X + \frac{A}{1 - e^{-A}} Y = \big( \kappa(A) - \tfrac{1}{2} A \big) X + \big( \kappa(A) + \tfrac{1}{2} A \big) Y , $$
which is @eq:gexp-ode. Put $Z = \sum s^n Z_n$. Then $T_{j, n}$ is the coefficient of $s^n$ in $(\operatorname{ad} Z)^j (X + Y)$, and the coefficient of $s^n$ in @eq:gexp-ode is @eq:gexp-recursion.
:::

::: algorithm alg:gexp-bch (The parts of $X * Y$ by degree)
Input: the bracket of $\mathfrak{g}$, elements $X$ and $Y$, a degree $N$.

1. Compute $b_0, b_2, \dots$ by dividing the series of $\cosh \frac{z}{2}$ by that of $\frac{2}{z} \sinh \frac{z}{2}$.
2. For $n = 1, \dots, N - 1$ compute $T_{j, n}$ for $1 \le j \le n$, and then $Z_{n + 1}$ by @eq:gexp-recursion.

Output: $Z_1, \dots, Z_N$, after about $N^3/6$ brackets. For $C(|X| + |Y|) < \ln 2$ the error of the sum is at most the bound @eq:gexp-remainder.
:::

```go file=examples/G12/bch/bch.go region=parts
// Parts returns Z[1], ..., Z[n], the homogeneous parts of X * Y. T[j][m] is the part of degree m+1 of
// (ad Z)^j (X + Y).
func Parts(br Bracket, x, y Vec, n int) []Vec {
    b, zero := CothCoefficients(n), make(Vec, len(x))
    d, z := Comb(1, x, -1, y), make([]Vec, n+1)
    z[0], z[1] = zero, Comb(1, x, 1, y)
    T := [][]Vec{{z[1]}}
    for m := 1; m < n; m++ {
        T[0] = append(T[0], zero)
        T = append(T, make([]Vec, m))
        next := Comb(0.5, br(d, z[m]), 0, zero)
        for j := 1; j <= m; j++ {
            t := zero
            for k := 1; k <= m-j+1; k++ {
                t = Comb(1, t, 1, br(z[k], T[j-1][m-k]))
            }
            T[j] = append(T[j], t)
            next = Comb(1, next, b[j], t)
        }
        z[m+1] = Comb(1/float64(m+1), next, 0, zero)
    }
    return z
}
```

The bracket is an argument, so the same code works for the cross product and for matrices. The tests compare $Z_2$, $Z_3$ and $Z_4$ with @eq:gexp-low for $200$ pairs of random matrices. For two turns by $90^\circ$ the errors after the degrees $3$, $6$ and $12$ are $0.0599$, $0.0040$ and $0.000020$, although the sum of the angles is far above $\ln 2$.

::: algorithm alg:gexp-dexp (The derivative of exp and its inverse)
Input: the matrix $A$ of $\operatorname{ad} X$ in a basis, and a vector $v$.

1. Choose the least $m \ge 0$ for which $A/2^m$ has the row-sum norm at most $\frac{1}{2}$. Sum the series of $\beta$ and of $e^{-z}$ at $A/2^m$ to the degree $18$.
2. Double $m$ times: $\beta(2B) = \frac{1}{2}(I + e^{-B}) \beta(B)$ and $e^{-2B} = (e^{-B})^2$.
3. Solve $\beta(A) x = v$ by elimination. If a pivot is $0$ up to rounding, report that $\exp$ is not a local diffeomorphism at $X$.

Output: $\beta(A)$, and the velocity $x = X'$ for which $\exp X(t)$ has the left velocity $v$.
:::

The formula for $\beta(2B)$ is the identity $1 - e^{-2z} = (1 + e^{-z})(1 - e^{-z})$. On $100$ random matrices the result agrees with a difference quotient of $e^{X(t)}$ to $10^{-8}$.

## Splitting methods

Let $A, B \in \mathfrak{g}$. Suppose that $\exp(tA)$ and $\exp(tB)$ have closed forms, but $\exp(t(A + B))$ has none. A splitting method takes $n$ steps of length $h = \frac{1}{n}$ and uses one of the products
$$ P_h = \exp(hA) \exp(hB) , \qquad S_h = \exp(\tfrac{h}{2} A) \exp(hB) \exp(\tfrac{h}{2} A) $$ {#eq:gexp-splitting}
in each step. The powers $P_h^n$ tend to $\exp(A + B)$. For matrices this is the [[lie-product-formula|Lie product formula]] (@eq:lgp-lie-product). The next proposition proves it for each Lie group and gives the speed.

::: proposition prop:gexp-splitting (The error of a splitting method) {lean="none: the statement uses the logarithm of a matrix, which Mathlib does not have"}
For $h = \frac{1}{n}$ and $n \to \infty$,
$$ \log P_h^n = A + B + \tfrac{h}{2} [A, B] + O(h^2) , \qquad \log S_h^n = A + B - \tfrac{h^2}{24} [A, [A, B]] - \tfrac{h^2}{12} [B, [A, B]] + O(h^4) , $$
where $\log$ is the vector $n \log P_h$, or $n \log S_h$, whose image under $\exp$ is the power.
:::

::: proof
By @eq:gexp-low, $\log P_h = h(A + B) + \frac{h^2}{2} [A, B] + O(h^3)$. Since $(\exp V)^n = \exp(nV)$, multiply by $n = \frac{1}{h}$. For $S_h$ use @eq:gexp-low twice, first for $\frac{h}{2} A$ and $hB$, and then for the result and $\frac{h}{2} A$. The terms of degree $2$ cancel, and those of degree $3$ give the formula. By @exr:gexp-symmetric there is no term of degree $4$.
:::

So a second method with almost the same cost has an error of order $h^2$ in place of $h$. Take the two turns by $90^\circ$ for $\exp A$ and $\exp B$. After $1$, $2$, $4$, $8$ and $16$ steps the first method misses the rotation $\exp(A + B)$ by the angles $62.35^\circ$, $29.18^\circ$, $14.34^\circ$, $7.14^\circ$ and $3.57^\circ$. The second misses it by $18.63^\circ$, $4.38^\circ$, $1.08^\circ$, $0.27^\circ$ and $0.07^\circ$ (@fig:gexp-splitting).

::: figure fig:gexp-splitting {fig=g12-gexp-splitting width=0.85}
The angle between the result of a splitting method and $\exp(A + B)$, against the number $n$ of steps, with logarithmic scales. The pale lines have the slopes $-1$ and $-2$, which the two errors approach for large $n$.
:::

::: check chk:gexp-computing
1. Find $Z_3$ from @eq:gexp-recursion with $n = 2$. Why is $T_{2, 2} = 0$?
2. What is $\log P_h^n$ if $[A, B] = 0$?
3. The first method has the error $3.57^\circ$ for $n = 16$. How many steps are needed for about $0.5^\circ$, and how many does the second method need?
:::
