---
title: Computing
---

A table of $2^{nm}$ numbers stands for a function on the cube $[0, 2^m)^n$ that is constant on the unit cubes and $0$ outside. We number the unit cubes so that each dyadic cube is a run of consecutive numbers. On the line this is the usual order. In the plane the bits of the number come in turn from $x_1$ and $x_2$: the four children of a square are its four quarters, one after the other. So one program works for all $n$, with $B = 2^n$ children of each cube. Prefix sums give the mean over a run in one step.

::: algorithm alg:hcz-decomposition (Calderón-Zygmund decomposition of a table)
1. input: numbers $a_0, \dots, a_{N-1}$ with $N = B^m$, and $\alpha > 0$
2. while the mean of $|a_0|, \dots, |a_{N-1}|$ is above $\alpha$, add $(B - 1) N$ zeros to the table and replace $N$ by $BN$
3. let $g = a$, and start with the cube of all $N$ numbers
4. for a cube: if the mean of $|a_j|$ over it is above $\alpha$, then it is a stopping cube, and we set $g_j$ to the mean of $a$ over it for each $j$ in it. Else do step 4 for each of its children, if it has more than one number
5. return $g$ and the stopping cubes; $b = a - g$
:::

Step 2 is needed because a stopping cube can be larger than the cube of the table. After it no larger dyadic cube has a mean above $\alpha$. Step 4 goes from large cubes to small ones, so it finds the largest cubes. The number of steps is at most a constant times the last $N$.

```go file=examples/N13/singular/singular.go region=decompose
F, S := sums(a)
for F[len(a)] > alpha*float64(len(a)) {
    a = append(a[:len(a):len(a)], make([]float64, (kids-1)*len(a))...)
    F, S = sums(a)
}
g = append(g, a...)
var cut func(lo, size int)
cut = func(lo, size int) {
    hi, n := lo+size, float64(size)
    if F[hi]-F[lo] > alpha*n {
        for j := lo; j < hi; j++ {
            g[j] = (S[hi] - S[lo]) / n
        }
        stop = append(stop, Run{lo, size})
    } else if size > 1 {
        for q := lo; q < hi; q += size / kids {
            cut(q, size/kids)
        }
    }
}
cut(0, len(a))
```

For the second derivatives we work on the torus with functions of period $1$ in $x_1$ and $x_2$. There $R_j$ multiplies the coefficient $\hat f(k)$ by $-i k_j / |k|$ for $k \ne 0$ and by $0$ for $k = 0$. If $f = \Delta u$, then $f$ has mean $0$, and $\partial_i \partial_j u = -R_i R_j f$ as in @eq:hcz-second-derivatives.

::: algorithm alg:hcz-riesz (Riesz transform on a torus)
1. input: the values $f(\frac pN, \frac qN)$ for $0 \le p, q < N$, with $N = 2^m$, and $j \in \{1, 2\}$
2. compute the discrete Fourier transform $F(k)$ for $k_1, k_2 \in \{-\frac N2, \dots, \frac N2 - 1\}$
3. replace $F(k)$ by $-i \frac{k_j}{|k|} F(k)$ for $k \ne 0$, and $F(0)$ by $0$
4. return the inverse transform
:::

```go file=examples/N13/singular/singular.go region=riesz
return Multiply(f, n, func(k1, k2 float64) complex128 {
    if k1 == 0 && k2 == 0 {
        return 0
    }
    k := [2]float64{k1, k2}
    return complex(0, -k[j-1]/math.Hypot(k1, k2))
})
```

With the fast transform this takes $O(N^2 \log N)$ steps. It is exact for trigonometric polynomials with frequencies below $\frac N2$. For $f$ with mean $0$ the tests confirm $R_1^2 f + R_2^2 f = -f$ to $12$ digits. @exr:hcz-compute uses the program to compare the norms of $\partial_1 \partial_2 u$ and $\Delta u$ in $L^p$.

::: check chk:hcz-computing
1. Apply @alg:hcz-decomposition to the table $3, -1, 0, 0$ on the line with $\alpha = \frac32$.
2. Which cubes does it find for the table $1$ with $N = 1$, $B = 4$ and $\alpha = \frac18$?
3. Which function on the torus is $R_1 f$ for $f(x) = \cos 2\pi (3 x_1 + 4 x_2)$?
:::
