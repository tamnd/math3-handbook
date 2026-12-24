---
title: Computing
---

## Wigner matrices

In @eq:sutw-wigner-formula the terms have both signs, and for large $m$ they are much larger than the sum. For $m = 40$ and $\beta = 90^\circ$ the middle entry is $P_{20}(0) \approx 0.176$, but the largest term of its sum is $\binom{20}{10}^2/2^{20} \approx 32553$. So digits are lost. A recursion in the degree avoids this.

::: proposition prop:sutw-recursion (From degree $m - 1$ to degree $m$) {lean="none: the statement uses the representations V_m of SU(2), which this library has not defined yet"}
For $m \ge 1$ the linear map $W \colon V_m \to V_{m-1} \otimes V_1$ with
$$ Wp_k = \sqrt{\tfrac{m-k}{m}} \; p_k \otimes p_0 + \sqrt{\tfrac km} \; p_{k-1} \otimes p_1 $$ {#eq:sutw-lift}
is a $G$-map that keeps the scalar product. So $D^m(g) = W^*\big( D^{m-1}(g) \otimes g \big)W$.
:::

::: proof
By @eq:sutw-basis $W$ is the map $p \mapsto \frac{1}{\sqrt m}\big( w_1\frac{\partial p}{\partial z_1} + w_2\frac{\partial p}{\partial z_2} \big)$ from the polynomials in $z$ to the polynomials in $z$ and $w$. This is the derivative of $p$ in the direction $w$, so $W$ commutes with the substitution of $g^{-1}z$ and $g^{-1}w$. The vectors $Wp_k$ are orthonormal, because the squares of the two factors have the sum $1$. So $W^*W = 1$, and $W^*(D^{m-1}(g) \otimes g)W = W^*WD^m(g) = D^m(g)$.
:::

::: algorithm alg:sutw-wigner-d (Wigner matrix by recursion)
Input: $m \ge 0$ and $g$ with the entries $a$, $b$ as in @eq:sutw-element. Output: $D^m(g)$.

1. Let $D$ be the $1 \times 1$ matrix $(1)$.
2. For $n = 1, \dots, m$ let $D'$ be the $(n+1) \times (n+1)$ matrix $0$. For each entry $D_{jk}$ put $x = D_{jk}/n$ and add
$$ \begin{aligned} & \sqrt{(n-j)(n-k)}\,ax \text{ to } D'_{j,k} , & & \sqrt{(n-j)(k+1)}\,bx \text{ to } D'_{j,k+1} , \\ & -\sqrt{(j+1)(n-k)}\,\bar bx \text{ to } D'_{j+1,k} , & & \sqrt{(j+1)(k+1)}\,\bar ax \text{ to } D'_{j+1,k+1} . \end{aligned} $$
Then replace $D$ by $D'$.
3. Return $D$.
:::

```go file=examples/G12/su2/wigner.go region=wigner
func Wigner(m int, g Element) [][]complex128 {
    a, b := g.A, g.B
    d := [][]complex128{{1}}
    for n := 1; n <= m; n++ {
        e := make([][]complex128, n+1)
        for j := range e {
            e[j] = make([]complex128, n+1)
        }
        for j, row := range d {
            for k, x := range row {
                x /= complex(float64(n), 0)
                p, q := root(n-j), root(j+1)
                u, v := root(n-k), root(k+1)
                e[j][k] += p * u * a * x
                e[j][k+1] += p * v * b * x
                e[j+1][k] -= q * u * cmplx.Conj(b) * x
                e[j+1][k+1] += q * v * cmplx.Conj(a) * x
            }
        }
        d = e
    }
    return d
}
```

The number of operations is of the order $m^3$. The maps $W$, $W^*$ and $D^{n-1} \mapsto D^{n-1} \otimes g$ do not increase norms. So an error in one step is not amplified by the later steps. For $m = 40$ and the turn by $90^\circ$ the entries of $D^{\mathsf{T}}D - 1$ are below $10^{-14}$, and the finite sum, with factorials from the logarithm of the gamma function, has an error of more than $10^{-10}$.

## Coefficients of a tensor product

Here $a$ and $b$ are degrees. Let $M = a + b - 2r$ with $0 \le r \le \min(a, b)$. The subspace $V_M$ of $V_a \otimes V_b$ has an orthonormal basis $q_0, \dots, q_M$ that $E$ and $F$ move as in @eq:sutw-ladder. By the weights only products $p_i \otimes p_k$ with $i + k = j + r$ occur in $q_j$. The vector $q_0 = \sum_i c_i \, p_i \otimes p_{r-i}$ has $Eq_0 = 0$, and by @eq:sutw-ladder this means
$$ \sqrt{(i+1)(a-i)} \; c_{i+1} = -\sqrt{(r-i)(b-r+i+1)} \; c_i , \qquad 0 \le i < r . $$ {#eq:sutw-highest}
So $q_0$ is unique up to a factor. We choose $c_0 > 0$.

::: algorithm alg:sutw-cg-coefficient (Coefficients by ladder maps)
Input: $a$, $b$, $r$. Output: the coefficients of $q_0, \dots, q_M$.

1. Put $c_0 = 1$, compute $c_1, \dots, c_r$ from @eq:sutw-highest, and divide by the norm. This is $q_0$.
2. For $j = 0, \dots, M - 1$ put $q_{j+1} = Fq_j/\sqrt{(j+1)(M-j)}$, where $F(p_i \otimes p_k) = Fp_i \otimes p_k + p_i \otimes Fp_k$.
:::

```go file=examples/G12/su2/couple.go region=couple
func Couple(a, b, r int) [][]float64 {
    // step is the factor in F p_i = step(m, i) p_{i+1}.
    step := func(m, i int) float64 { return math.Sqrt(float64((i + 1) * (m - i))) }
    m := a + b - 2*r
    c := make([][]float64, m+1)
    for j := range c {
        c[j] = make([]float64, a+1)
    }
    c[0][0] = 1
    norm := 1.0
    for i := range r {
        c[0][i+1] = -c[0][i] * step(b, r-i-1) / step(a, i)
        norm += c[0][i+1] * c[0][i+1]
    }
    for i := range r + 1 {
        c[0][i] /= math.Sqrt(norm)
    }
    for j := range m {
        for i, x := range c[j] {
            k := j + r - i
            if k < 0 || k > b {
                continue
            }
            if i < a {
                c[j+1][i+1] += x * step(a, i) / step(m, j)
            }
            if k < b {
                c[j+1][i] += x * step(b, k) / step(m, j)
            }
        }
    }
    return c
}
```

For $a = b = 1$ this gives $1$ and $\frac{1}{\sqrt2}$ as in @ex:sutw-one-one. For $a = 2$, $b = 1$, $r = 1$ we get $q_0 = \sqrt{\frac23}\,p_0 \otimes p_1 - \frac{1}{\sqrt3}\,p_1 \otimes p_0$. For $a, b \le 6$ the vectors $q_j$ are orthonormal up to $10^{-14}$. A long ladder loses digits: for $a = b = 20$ the error is about $10^{-9}$. @exr:sutw-coefficients has a closed formula.

::: check chk:sutw-computing
1. Do step 2 of @alg:sutw-wigner-d for $n = 1$. What is $D^1(g)$?
2. Find $q_0$ for $a = b = 2$ and $r = 2$.
3. Which test shows that a table of coefficients for $V_a \otimes V_b$ is complete and orthonormal?
:::
