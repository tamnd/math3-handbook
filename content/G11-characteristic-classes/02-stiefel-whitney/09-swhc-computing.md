---
title: Computing the classes
---

The classes of this chapter are polynomials with coefficients in $\mathbb{Z}/2$, so a short program computes them. This section computes the classes of $\mathbb{R}P^n$ for $n \leq 16$ and the relations in the cohomology of the Grassmannians $\operatorname{Gr}_2(\mathbb{R}^N)$. The code is the Go package `examples/G11/swclasses`, with tests, and the command `swclasses/cmd/swtable` prints the tables below.

## Projective spaces

A class in $H^*(\mathbb{R}P^n)$ is a list of $n + 1$ bits, the coefficients of $1, a, \dots, a^n$. By @prop:swhc-projective, $w(T\mathbb{R}P^n) = (1 + a)^{n+1}$. A multiplication by $1 + a$ adds each bit to the next one, as in the rows of Pascal's triangle in @fig:swhc-pascal. The dual class $\bar w$ with $w \bar w = 1$ comes degree by degree from $\bar w_0 = 1$ and $\bar w_i = w_1 \bar w_{i-1} + \cdots + w_i \bar w_0$.

```go file=examples/G11/swclasses/swclasses.go region=classes
// Mul returns the product of two classes of RP^n, with n+1 = len(c).
func Mul(c, d []bool) []bool {
    p := make([]bool, len(c))
    for i, x := range c {
        if !x {
            continue
        }
        for j := 0; i+j < len(p) && j < len(d); j++ {
            if d[j] {
                p[i+j] = !p[i+j]
            }
        }
    }
    return p
}

// Power returns (1 + a)^e in the cohomology of RP^n, one row of
// Pascal's triangle modulo 2 at a time.
func Power(n, e int) []bool {
    c := make([]bool, n+1)
    c[0] = true
    for range e {
        for i := n; i >= 1; i-- {
            c[i] = c[i] != c[i-1]
        }
    }
    return c
}

// Tangent returns w(T RP^n) = (1 + a)^(n+1).
func Tangent(n int) []bool { return Power(n, n+1) }

// Inverse returns the class v with w v = 1, degree by degree:
// v_0 = 1 and v_i = w_1 v_(i-1) + ... + w_i v_0. It needs w[0] = true.
func Inverse(w []bool) []bool {
    v := make([]bool, len(w))
    v[0] = true
    for i := 1; i < len(w); i++ {
        for j := 1; j <= i; j++ {
            if w[j] && v[i-j] {
                v[i] = !v[i]
            }
        }
    }
    return v
}

// Top returns the largest i with c[i] set.
func Top(c []bool) int {
    for i := len(c) - 1; i >= 0; i-- {
        if c[i] {
            return i
        }
    }
    return -1
}

// NoImmersion returns the largest N such that the dual class shows that
// RP^n does not immerse in R^N: N = n + d - 1, where d is the top degree of
// the inverse of w(T RP^n).
func NoImmersion(n int) int {
    return n + Top(Inverse(Tangent(n))) - 1
}
```

The table lists the degrees $i$ with $w_i \neq 0$ and with $\bar w_i \neq 0$. The last column is the number $n + d - 1$, where $d$ is the top degree of $\bar w$. By @prop:swhc-dual-classes, $\mathbb{R}P^n$ does not immerse in $\mathbb{R}^{n + d - 1}$.

| $n$ | $w_i \neq 0$ for $i =$ | $\bar w_i \neq 0$ for $i =$ | no immersion in |
|---|---|---|---|
| 1 | 0 | 0 | $\mathbb{R}^{0}$ |
| 2 | 0, 1, 2 | 0, 1 | $\mathbb{R}^{2}$ |
| 3 | 0 | 0 | $\mathbb{R}^{2}$ |
| 4 | 0, 1, 4 | 0, 1, 2, 3 | $\mathbb{R}^{6}$ |
| 5 | 0, 2, 4 | 0, 2 | $\mathbb{R}^{6}$ |
| 6 | 0 to 6 | 0, 1 | $\mathbb{R}^{6}$ |
| 7 | 0 | 0 | $\mathbb{R}^{6}$ |
| 8 | 0, 1, 8 | 0 to 7 | $\mathbb{R}^{14}$ |
| 9 | 0, 2, 8 | 0, 2, 4, 6 | $\mathbb{R}^{14}$ |
| 10 | 0, 1, 2, 3, 8, 9, 10 | 0, 1, 4, 5 | $\mathbb{R}^{14}$ |
| 11 | 0, 4, 8 | 0, 4 | $\mathbb{R}^{14}$ |
| 12 | 0, 1, 4, 5, 8, 9, 12 | 0, 1, 2, 3 | $\mathbb{R}^{14}$ |
| 13 | 0, 2, 4, 6, 8, 10, 12 | 0, 2 | $\mathbb{R}^{14}$ |
| 14 | 0 to 14 | 0, 1 | $\mathbb{R}^{14}$ |
| 15 | 0 | 0 | $\mathbb{R}^{14}$ |
| 16 | 0, 1, 16 | 0 to 15 | $\mathbb{R}^{30}$ |

The rows agree with the earlier sections. The class $w$ is $1$ for $n = 1, 3, 7, 15$, as @prop:swhc-parallelizable says. For $n = 5$ and $n = 9$ the rows are those of @ex:swhc-small-rp and @ex:swhc-rp9. For $n = 2^r$ the last column is $\mathbb{R}^{2n-2}$, as in @prop:swhc-immersion.

The last column shows a pattern. Let $2^s$ be the least power of $2$ with $2^s > n$. Then the column is $\mathbb{R}^{2^s - 2}$, and the tests check this for each $n \leq 200$. @exr:swhc-immersion proves it for all $n$. So the dual classes give the same bound for all $n$ from $2^{s-1}$ to $2^s - 1$, and this bound is weakest directly below a power of $2$.

## Grassmannians of planes

Let $N \geq 2$. By part 2 of @thm:clsp-schubert, $\operatorname{Gr}_2(\mathbb{R}^N)$ is a finite CW complex, so it is a base. The tautological bundle $\gamma$ is a subbundle of the trivial bundle $\varepsilon^N$ with the standard metric. By part 3 of @prop:clsp-metric its complement $\gamma^\perp$ is a bundle of rank $N - 2$ with $\gamma \oplus \gamma^\perp \cong \varepsilon^N$. So $w(\gamma) \, w(\gamma^\perp) = 1$ by @thm:swhc-axioms. Write $w_1, w_2$ for the classes of $\gamma$ and $v_j$ for those of $\gamma^\perp$. Then
$$ v_0 = 1 , \qquad v_j = w_1 v_{j-1} + w_2 v_{j-2} \quad (j \geq 1) , $$ {#eq:swhc-dual-recursion}
with $v_{-1} = 0$. The rank of $\gamma^\perp$ is $N - 2$, so $v_j = 0$ for $j > N - 2$.

By @eq:swhc-dual-recursion the relations $v_{N-1} = v_N = 0$ imply $v_j = 0$ for all $j \geq N - 1$. The map $w_i \mapsto w_i(\gamma)$ therefore gives a homomorphism of rings
$$ (\mathbb{Z}/2)[w_1, w_2] / (v_{N-1}, v_N) \to H^*(\operatorname{Gr}_2(\mathbb{R}^N)) . $$ {#eq:swhc-gr2-map}
For example, $v_3 = w_1^3$, so $w_1^3 = 0$ in $H^*(\operatorname{Gr}_2(\mathbb{R}^4))$. The second listing computes the dimension of the left side in each degree. A polynomial of degree $d$ in $w_1, w_2$ is a list of $\lfloor d/2 \rfloor + 1$ bits, and the ideal in degree $d$ is spanned by the multiples of $v_{N-1}$ and $v_N$ by monomials. Gaussian elimination over $\mathbb{Z}/2$ gives its dimension.

```go file=examples/G11/swclasses/grass.go region=grassmann
// DualClasses returns the classes v_0, ..., v_m of the inverse of
// 1 + w1 + w2, by v_j = w1 v_(j-1) + w2 v_(j-2).
func DualClasses(m int) []Hom {
    v := []Hom{{true}}
    for j := 1; j <= m; j++ {
        h := make(Hom, j/2+1)
        copy(h, v[j-1]) // w1 v_(j-1) keeps the power of w2
        if j >= 2 {
            for k, x := range v[j-2] { // w2 v_(j-2) raises it by one
                if x {
                    h[k+1] = !h[k+1]
                }
            }
        }
        v = append(v, h)
    }
    return v
}

// QuotientDims returns, for d = 0, ..., 2N, the dimension over Z/2 of the
// degree d part of Z/2[w1, w2] / (v_(N-1), v_N).
func QuotientDims(N int) []int {
    v := DualClasses(N)
    dims := make([]int, 2*N+1)
    for d := range dims {
        var rows []Hom
        for _, r := range []int{N - 1, N} {
            for j := 0; 2*j <= d-r; j++ { // the monomial w1^(d-r-2j) w2^j
                h := make(Hom, d/2+1)
                for k, x := range v[r] {
                    if x {
                        h[k+j] = true
                    }
                }
                rows = append(rows, h)
            }
        }
        dims[d] = d/2 + 1 - rank(rows)
    }
    return dims
}

// CellDims returns, for d = 0, ..., 2N, the number of cells of dimension d
// of Gr_2(R^N), from the Schubert symbols of Chapter 1.
func CellDims(N int) []int {
    dims := make([]int, 2*N+1)
    copy(dims, schubert.CellCounts(2, N))
    return dims
}
```

The right side has at most as many dimensions in degree $d$ as $\operatorname{Gr}_2(\mathbb{R}^N)$ has cells of dimension $d$, by @prop:coh-cellular. For $N \leq 14$ the program finds that the left side has exactly these dimensions. For $N = 4$ the dimensions are $1, 1, 2, 1, 1$, and for $N = 6$ they are $1, 1, 2, 2, 3, 2, 2, 1, 1$. This suggests that @eq:swhc-gr2-map is an isomorphism. This chapter does not prove that for all $N$. @exr:swhc-gr24 proves it for $N = 4$.

::: check chk:swhc-computing

1. For which $n \leq 16$ does the table rule out an immersion of $\mathbb{R}P^n$ in $\mathbb{R}^{n+1}$?
2. Compute $v_5$ and $v_6$ by @eq:swhc-dual-recursion.
3. Why does the second listing need only the two relations $v_{N-1}$ and $v_N$?
:::
