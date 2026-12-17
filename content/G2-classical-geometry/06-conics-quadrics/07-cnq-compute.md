---
title: Conics by computer
---

The package examples/G2/conic computes with conics whose coefficients are fractions, in the exact arithmetic of Go's `math/big`. A conic is stored by the coefficients of $x^2$, $xy$, $y^2$, $x$, $y$ and $1$, so the program halves the coefficients of $xy$, $x$ and $y$ to get the matrix $\hat A$ of @def:cnq-conic-matrix. Exact fractions matter here: the type changes when a determinant passes through $0$, and a rounding error can push a degenerate conic to either side.

## The type of a conic

By @thm:cnq-affine-classification the type of a conic is given by two signatures. The program finds a signature by symmetric elimination: it makes the matrix diagonal by row operations, each followed by the same operation on the columns, so each new matrix is congruent to the last one. If some diagonal entry $a_{pp}$ of the rows not yet used is not $0$, it subtracts multiples of row and column $p$ from the others to clear row and column $p$, and counts the sign of $a_{pp}$. If all these diagonal entries are $0$ but some $a_{ij} \ne 0$, it first adds row and column $j$ to row and column $i$. The new diagonal entry is $a_{ii} + 2 a_{ij} + a_{jj} = 2 a_{ij} \ne 0$. When all the entries left are $0$, the count is done.

::: algorithm alg:cnq-classify (Affine type of a conic)
1. form $A$ and $\hat A$; if $A = 0$, stop: $q$ is not a conic
2. compute the signatures $(n_+, n_-)$ of $A$ and $(\hat n_+, \hat n_-)$ of $\hat A$
3. if $n_- > n_+$, or $n_- = n_+$ and $\hat n_- > \hat n_+$, swap $n_+$ with $n_-$ and $\hat n_+$ with $\hat n_-$; this replaces $q$ by $-q$
4. return the type with this signature pair in the table of @thm:cnq-affine-classification
:::


The function `Classify` of the package does these steps, with the table of the theorem as a map from signature pairs to types. The tests check the nine normal forms, the same forms moved by two affine maps, and the conic $xy - 1$, whose matrix has only zeros on the diagonal.

## The conic through five points

By the proof of @thm:cnq-five-points, the conic through $P_1, \dots, P_5$ is a nonzero solution of five linear equations in six unknowns. The program brings the $5 \times 6$ matrix with the rows $(x_i^2, x_i y_i, y_i^2, x_i, y_i, 1)$ to reduced row echelon form. If it has five pivots, exactly one column $f$ has no pivot. Setting the unknown of column $f$ to $1$ fixes the others.

::: algorithm alg:cnq-five-points (Conic through five points)
1. form the $5 \times 6$ matrix with the rows $(x_i^2, \ x_i y_i, \ y_i^2, \ x_i, \ y_i, \ 1)$
2. bring it to reduced row echelon form; if it has fewer than five pivots, stop: the points lie on more than one conic
3. let $f$ be the column without a pivot; set $c_f \gets 1$, and $c_k \gets -m_{r f}$ for the pivot column $k$ of each row $r$
4. return $c_1 x^2 + c_2 xy + c_3 y^2 + c_4 x + c_5 y + c_6$
:::

```go file=examples/G2/conic/conic.go region=fivepoints
// FivePoints returns the conic through five points. It fails when the
// conditions do not fix the conic up to a factor, that is when four of the
// points lie on a line.
func FivePoints(p [5]Point) (Conic, error) {
    m := make([][]*big.Rat, 5)
    for i, v := range p {
        m[i] = []*big.Rat{mul(v.X, v.X), mul(v.X, v.Y), mul(v.Y, v.Y), v.X, v.Y, R(1, 1)}
    }
    pivots := reduce(m)
    if len(pivots) < 5 {
        return Conic{}, errors.New("the five points lie on more than one conic")
    }
    free := 5
    for k, col := range pivots {
        if col != k {
            free = k
            break
        }
    }
    // The null vector has the entry 1 at the free column and -m[r][free]
    // at the pivot column of row r.
    c := make([]*big.Rat, 6)
    for k := range c {
        c[k] = R(0, 1)
    }
    c[free] = R(1, 1)
    for r, col := range pivots {
        c[col] = new(big.Rat).Neg(m[r][free])
    }
    return Conic{c[0], c[1], c[2], c[3], c[4], c[5]}, nil
}
```

By @thm:cnq-five-points and the remark after it, for five different points the null space has the dimension $1$ exactly when no four of them lie on a line. The function `reduce` is Gauss-Jordan elimination with exact pivots. On the points of @ex:cnq-five-points it returns the conic $11 x^2 + 10 xy + 11 y^2 - 35 x - 35 y$ times $1/11$, and `Classify` calls it an ellipse.

## A line and a conic

On the line $P + t v$ the conic is $q(P + t v) = \alpha t^2 + 2 \beta t + \gamma$, with $\alpha = \hat v^{\mathsf T} \hat A \hat v$, $\beta = \hat P^{\mathsf T} \hat A \hat v$ and $\gamma = q(P)$, where $\hat v = (v_1, v_2, 0)$. This is @eq:cnq-restrict for a point $P$ that need not lie on the conic. If $\alpha \ne 0$, the line meets the conic in two, one or no points as $\beta^2 - \alpha \gamma$ is positive, zero or negative. If $\alpha = 0$, the direction $v$ is an asymptotic direction of the conic, and the line meets it once if $\beta \ne 0$. It meets the conic nowhere if $\beta = 0 \ne \gamma$, and lies in it if $\alpha = \beta = \gamma = 0$.


The function `Meets` returns this count, or $-1$ for a line in the conic. A line parallel to the axis of a parabola, or to an asymptote of a hyperbola, has $\alpha = 0$. A line with $\beta^2 = \alpha \gamma$ is a tangent line, by @def:cnq-tangent. @exr:cnq-compute-five runs the programs on random points.

::: check chk:cnq-compute
1. Run the signature count by hand on $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, the matrix $A$ of $xy - 1$.
2. Which type does @alg:cnq-classify return for $q = -x^2 - y^2 + 1$?
3. Find $\alpha$, $\beta$, $\gamma$ for the parabola $x^2 - y$ and the line through $(0, 1)$ with the direction $(1, 0)$. How many points do they share?
:::
