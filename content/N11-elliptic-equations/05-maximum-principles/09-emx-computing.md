---
title: Computing with a discrete principle
---

## Signs in a matrix

On a computer the function becomes a list of numbers, and the operator becomes a matrix. Has the matrix a maximum principle? The proof of @thm:emx-strong looks at a point where $u$ is largest and at its neighbors. A row of the matrix does the same. So the answer depends on the signs in each row.

Let $I$ be the finite set of interior grid points and $J$ the finite set of boundary points. For a grid function $W \colon I \cup J \to \mathbb{R}$ let
$$ (L_h W)_i = \sum_{j \in I \cup J} m_{ij} W_j \qquad (i \in I) . $$ {#eq:emx-discrete-operator}
A *chain* from $i \in I$ to $J$ is a sequence $i = i_0, i_1, \dots, i_r$ with $i_0, \dots, i_{r-1} \in I$, $i_r \in J$ and $m_{i_s i_{s+1}} \ne 0$ in each step.

::: proposition prop:emx-discrete (Discrete maximum principle)
Suppose that $m_{ij} \le 0$ for $j \ne i$, that $\sum_j m_{ij} \ge 0$ for each $i \in I$, and that there is a chain from each $i \in I$ to $J$.

1. If $L_h W \le 0$ on $I$, then $\max_{I} W \le \max_J W_+$.
2. For all $f \colon I \to \mathbb{R}$ and $g \colon J \to \mathbb{R}$ there is exactly one $W$ with $L_h W = f$ on $I$ and $W = g$ on $J$. If $f \ge 0$ and $g \ge 0$, then $W \ge 0$.
3. Let $Z \ge 0$ be a grid function with $L_h Z \ge 1$ on $I$. Then $\max |W| \le \max_J |g| + \max Z \cdot \max_I |f|$ in part 2.
:::

::: proof
*Part 1.* Let $M$ be the maximum of $W$ on $I \cup J$. If $M \le 0$ or if $M$ is attained on $J$, we are done. Otherwise let $W_i = M > 0$ for some $i \in I$. With $\sigma_i = \sum_j m_{ij} \ge 0$ we have
$$ 0 \ge (L_h W)_i = \sigma_i M + \sum_{j \ne i} |m_{ij}| \, (M - W_j) \ge 0 . $$ {#eq:emx-discrete-contact}
So each term is $0$, and $W_j = M$ for every $j$ with $m_{ij} \ne 0$. We go along a chain from $i$, and $W = M$ at all its points, also at the last one. This point is in $J$. So $M$ is attained on $J$ after all.

*Part 2.* If $f = 0$ and $g = 0$, then part 1 for $W$ and $-W$ gives $W = 0$. So the square linear system for the values on $I$ has only the solution $0$ in the homogeneous case, and it has exactly one solution for all data. If $f \ge 0$ and $g \ge 0$, use part 1 for $-W$.

*Part 3.* Let $V = \max_J |g| + Z \max_I |f|$. A constant $C \ge 0$ satisfies $L_h C \ge 0$. So $L_h V \ge \max_I |f| \ge \pm L_h W$, and $V \ge \pm W$ on $J$. By part 1 $\pm W \le V$.
:::

The last part turns a comparison function into an error estimate. Let $-u'' + cu = f$ on $(0, 1)$ with $c \ge 0$ and $u$ of class $C^4$ on $[0, 1]$. Let $h = \frac1N$, and let $W$ be the solution of the scheme
$$ \frac{-W_{i-1} + 2 W_i - W_{i+1}}{h^2} + c(ih) W_i = f(ih) $$
with the values of $u$ at the ends. By Taylor's formula $u$ satisfies the scheme with an error of at most $\frac{h^2}{12} \max |u''''|$. The function $Z = \frac12 x (1 - x)$ satisfies $L_h Z \ge 1$, and $Z \le \frac18$. So part 3 for the difference gives
$$ \max_i |u(ih) - W_i| \le \frac{h^2}{96} \max |u''''| . $$ {#eq:emx-scheme-error}
No energy and no Sobolev space is used, and the bound holds at each point.

## A strong drift

For $-u'' + bu' + cu$ with $c \ge 0$ take the centered difference $\frac{1}{2h} ( W_{i+1} - W_{i-1} )$ for $u'$. The coefficients beside the diagonal are
$$ m_{i, i-1} = -\frac{1}{h^2} \Big( 1 + \frac{b h}{2} \Big) , \qquad m_{i, i+1} = -\frac{1}{h^2} \Big( 1 - \frac{b h}{2} \Big) . $$ {#eq:emx-scheme}
Both are at most $0$ exactly for $|b| h \le 2$. For a larger step one of them is positive, and @prop:emx-discrete does not apply. A one-sided difference repairs this. For $b > 0$ take $\frac1h ( W_i - W_{i-1} )$, and for $b < 0$ take $\frac1h ( W_{i+1} - W_i )$. This is the *upwind* difference: it looks to the side from which the drift comes. The coefficients are then $-\frac{1}{h^2} (1 + b_+ h)$ and $-\frac{1}{h^2} (1 + b_- h)$, with the right sign for each $h$. The price is an error of the order $h$ in place of $h^2$.

::: algorithm alg:emx-scheme (A scheme with the right signs)
Input: the number $n$ of intervals, the functions $b$ and $c$, and a choice. Output: the three diagonals of the matrix for $-u'' + bu' + cu$ on $(0, 1)$ with $h = \frac1n$. Use the centered difference where $|b| h \le 2$, and the upwind difference elsewhere if it is wanted. `SignsOK` tests the signs in all rows.
:::

```go file=examples/N11/maximum/maximum.go region=scheme
// Tri is a tridiagonal matrix. Row i holds the coefficients of W[i-1], W[i]
// and W[i+1] for the grid points i = 1, ..., n-1. W[0] and W[n] are boundary
// values.
type Tri struct{ Lo, Di, Up []float64 }

// Scheme discretizes -u_xx + b u' + c u on (0, 1) with the step h = 1/n. The
// difference for u' is centered where |b|h <= 2 or upwind is false. Elsewhere
// it is one-sided, against the drift.
func Scheme(n int, b, c func(x float64) float64, upwind bool) Tri {
    h := 1 / float64(n)
    m := Tri{make([]float64, n), make([]float64, n), make([]float64, n)}
    for i := 1; i < n; i++ {
        x := float64(i) * h
        p := b(x) * h
        lo, up := 1+p/2, 1-p/2
        if upwind && math.Abs(p) > 2 {
            lo, up = 1+math.Max(p, 0), 1+math.Max(-p, 0)
        }
        m.Lo[i], m.Up[i] = -lo/(h*h), -up/(h*h)
        m.Di[i] = (lo+up)/(h*h) + c(x)
    }
    return m
}

// SignsOK reports if no coefficient beside the diagonal is positive and no
// row has a negative sum.
func (m Tri) SignsOK() bool {
    for i := 1; i < len(m.Di); i++ {
        if m.Lo[i] > 0 || m.Up[i] > 0 || m.Lo[i]+m.Di[i]+m.Up[i] < -1e-9*m.Di[i] {
            return false
        }
    }
    return true
}
```

::: example ex:emx-drift (The step decides)
Let $-u'' + 40 u' = 0$ on $(0, 1)$ with $u(0) = 0$ and $u(1) = 1$. The solution $u = \frac{e^{40x} - 1}{e^{40} - 1}$ is close to $0$ except in a layer of the width $\frac{1}{40}$ at the right end. For centered differences and $b h \ne 2$ the grid function is
$$ W_i = \frac{r^i - 1}{r^n - 1} , \qquad r = \frac{1 + bh/2}{1 - bh/2} . $$
For $h = \frac1{10}$ we have $bh = 4$ and $r = -3$. The values jump from one side of $0$ to the other: $W_8 = 0.1111$ and $W_9 = -0.3334$ (@fig:emx-discrete). The boundary values are $0$ and $1$, so the maximum principle is broken. For $h = \frac{1}{40}$ we have $bh = 1$ and $r = 3$. Now $W$ increases, and next to the end it is $0.3333$, where $u = e^{-1} = 0.3679$. The upwind difference with $h = \frac1{10}$ gives $W_i = \frac{5^i - 1}{5^{10} - 1}$ with $W_9 = 0.2000$ and $u = 0.0183$. It increases as it should, but the layer is too wide.
:::

::: figure fig:emx-discrete {fig=n11-emx-discrete width=0.95}
The solution of $-u'' + 40u' = 0$ with $u(0) = 0$ and $u(1) = 1$, thin, and the grid function of centered differences, points. (a) $h = \frac1{10}$, so $|b| h = 4 > 2$: the signs change from point to point. (b) $h = \frac1{40}$, so $|b| h = 1 < 2$: the values increase.
:::

## The iteration on a grid

@prop:emx-discrete was the only property of $-\Delta + K$ that the proof of @thm:emx-iteration used to order the iterates. So the same proof works on a grid. Let $\underline W \le \bar W$ be grid functions with the inequalities of a subsolution and a supersolution for $L_h W = f(W)$, where $L_h$ is the scheme for $-u''$. Then the iterates from $\underline W$ increase, the iterates from $\bar W$ decrease, and both converge to solutions of the difference equation. For a list of finitely many numbers the convergence needs no further argument.

::: algorithm alg:emx-monotone (Monotone iteration)
Input: the function $f$, a number $K$ such that $f(s) + Ks$ increases between the smallest and the largest value, a start $u_0$, which is a subsolution or a supersolution, and the number of steps. Output: the iterates of $-u_{k+1}'' + K u_{k+1} = f(u_k) + K u_k$ with the boundary values $0$. Each step solves one linear system with three diagonals.
:::

```go file=examples/N11/maximum/maximum.go region=monotone
// Monotone returns the iterates of -u_xx + K u = f(u_old) + K u_old on the grid
// i/n in (0, 1) with the boundary values 0. It starts from u and does the
// given number of steps.
func Monotone(f func(s float64) float64, K float64, u []float64, steps int) [][]float64 {
    n := len(u) - 1
    zero := func(float64) float64 { return 0 }
    m := Scheme(n, zero, func(float64) float64 { return K }, true)
    out := [][]float64{u}
    for range steps {
        g := make([]float64, n)
        for i := 1; i < n; i++ {
            g[i] = f(u[i]) + K*u[i]
        }
        u = m.Solve(g, 0, 0)
        out = append(out, u)
    }
    return out
}
```

::: example ex:emx-grid (Fish on 200 intervals)
For $-u'' = 20 u (1 - u)$, $K = 20$ and $h = \frac{1}{200}$ the program gives these values in the middle.

| $k$ | 0 | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- | --- |
| from $0.1 \sin \pi x$ | 0.1000 | 0.1279 | 0.1618 | 0.2464 | 0.4369 |
| from $1$ | 1.0000 | 0.7886 | 0.7096 | 0.6367 | 0.5975 |

The limit is between the two values of each column. This is the great advantage of the method: after $k$ steps we know an interval that contains the solution of the difference equation. The convergence is not fast. From above, each step multiplies the error by about $0.67$, and $31$ steps are needed for an error of $10^{-6}$. A larger $K$ is allowed, but it makes each step smaller: with $K = 80$ the number is $107$. With $K = 0$ the start $u_0 = 1$ gives $u_1 = 0$, and the positive solution is lost.
:::

The grid also has its own limit for negative $c$. For $-u'' - \mu u$ on $(0, 1)$ the smallest eigenvalue of the scheme is $\frac{4}{h^2} \sin^2 \frac{\pi h}{2}$, with the eigenvector $\sin (\pi i h)$. The scheme turns positive data into positive grid functions exactly for $\mu$ below this number. For $h = \frac{1}{200}$ it is $9.8694$, and in @ex:emx-threshold it was $\pi^2 = 9.8696$.

::: check chk:emx-computing
1. Write the scheme for $-u''$ on $(0, 1)$ with $h = \frac14$ as a matrix with three rows and five columns. Check the three hypotheses of @prop:emx-discrete.
2. Let $b = 100$. How many intervals does the centered scheme need for the right signs? Is the solution then accurate near the layer?
3. In part 3 of the proposition find a function $Z$ for the scheme with $b = 0$ and $c = 5$.
4. In the plane the scheme with five points has the value $\frac{4}{h^2}$ on the diagonal and $-\frac{1}{h^2}$ for each neighbor. Which points can be left out of $J$ for a square?
:::
