---
title: Computing
---

For finitely many data points McShane's formula is a program already. Kirszbraun's theorem gives a small problem on balls for each new point.

## The two extensions

::: algorithm alg:lipf-mcshane (The largest and the smallest extension)
Input: points $a_1, \dots, a_k$, real values $f_1, \dots, f_k$, a number $L$ at least as large as the constant of the data, and a point $x$. Output: $F^+(x)$ and $F^-(x)$.

1. Start with $p = \infty$ and $q = -\infty$.
2. For $i = 1, \dots, k$ replace $p$ by the smaller one of $p$ and $f_i + L|x - a_i|$, and $q$ by the larger one of $q$ and $f_i - L|x - a_i|$.
3. Return $p$ and $q$.
:::

```go file=examples/N20/lipschitz/lipschitz.go region=mcshane
// Constant is the smallest Lipschitz constant of the values f at the points a.
func Constant(a [][]float64, f []float64) float64 {
    c := 0.0
    for i := range a {
        for j := range i {
            c = math.Max(c, math.Abs(f[i]-f[j])/Dist(a[i], a[j]))
        }
    }
    return c
}

// Extend returns the values at x of the largest and of the smallest extension
// with the constant l.
func Extend(a [][]float64, f []float64, l float64, x []float64) (hi, lo float64) {
    hi, lo = math.Inf(1), math.Inf(-1)
    for i := range a {
        d := l * Dist(x, a[i])
        hi = math.Min(hi, f[i]+d)
        lo = math.Max(lo, f[i]-d)
    }
    return hi, lo
}
```

If the data come from a function $F$ with the constant $L$, then $F(x)$ lies between the two numbers. The mean $\frac12 (F^+(x) + F^-(x))$ has an error of at most $\frac12 (F^+(x) - F^-(x))$. No other value has a better bound, because $F$ can be equal to each of the two extensions. For the data of @ex:lipf-three-points and $x = 2$ the program returns $1$ and $0$, so the best guess is $\frac12$.

The constant of the data is only a lower bound for the constant of $F$. If you use a number $L$ that is too small, $F$ can leave the region between the extensions.

## One step of Kirszbraun's theorem

Let the data be $x_i \mapsto y_i$ with the constant $L$, and let $x$ be a new point. The proof of @lem:lipf-balls looks for the point $y$ with the smallest value of a maximum.

::: algorithm alg:lipf-ball-step (The value at one new point)
Input: points $y_1, \dots, y_k$ of the plane and the radii $r_i = L|x - x_i| > 0$. Output: the point $p$ with the smallest value $\lambda$ of $M(p) = \max_i \frac{|p - y_i|}{r_i}$.

1. For fixed $s$ let $m(s)$ be the minimum of $M(s, t)$ over $t$. Find it by cutting off a third of an interval in each round.
2. Find the minimum of $m$ over $s$ in the same way.
:::

The method is correct because $M$ is a maximum of convex functions, so $M$ and $m$ are convex. If $g(c) \le g(d)$ for a convex function $g$ and $c < d$, then $g$ has a minimum to the left of $d$.

```go file=examples/N20/lipschitz/lipschitz.go region=ball
// BallStep finds the point p of the plane with the smallest value lambda of
// the largest quotient |p - y[i]| / r[i], for radii r[i] > 0.
func BallStep(y [][]float64, r []float64) (p []float64, lambda float64) {
    size := 0.0
    for i := range y {
        size = math.Max(size, math.Hypot(y[i][0], y[i][1]))
    }
    value := func(p []float64) float64 {
        m := 0.0
        for i := range y {
            m = math.Max(m, Dist(p, y[i])/r[i])
        }
        return m
    }
    best := func(s float64) float64 {
        return shrink(-size, size, func(t float64) float64 { return value([]float64{s, t}) })
    }
    s := shrink(-size, size, func(s float64) float64 { return value([]float64{s, best(s)}) })
    p = []float64{s, best(s)}
    return p, value(p)
}

// shrink finds a minimum of a convex function g on [a, b]. Each round cuts off
// a third of the interval.
func shrink(a, b float64, g func(float64) float64) float64 {
    for range 90 {
        c, d := a+(b-a)/3, b-(b-a)/3
        if g(c) <= g(d) {
            b = d
        } else {
            a = c
        }
    }
    return (a + b) / 2
}
```

By @lem:lipf-balls the result satisfies $\lambda \le 1$. For @ex:lipf-triangle the program returns $p = (0.75, \, 0.4)$ and $\lambda = 0.85$, up to rounding errors. You can add many points one after the other. The constant stays the same up to the errors of the steps.

In @ex:lipf-bowl the extreme values of $\frac{|v|^2 + (p \cdot v)^2}{|v|^2 + (c \cdot v)^2}$ over $v \ne 0$ are the two roots of a quadratic equation, $\det \big( I + p p^{\mathsf T} - s \, (I + c c^{\mathsf T}) \big) = 0$. The program computes them for a grid of points $p$ in each cell that contains the corners. This is enough. For a fixed $v$ the largest value of $(p \cdot v)^2$ is at a corner. The smallest is at a corner or is $0$, and if $p \cdot v = 0$ the factor is at most $\sqrt{1 + |p - c|^2} \le 1.061$.

::: check chk:lipf-computing
1. What are $F^+$ and $F^-$ for one data point?
2. The data have the constant $2$, and you run @alg:lipf-mcshane with $L = 1$. What goes wrong at the data points?
3. What do you learn from the data if @alg:lipf-ball-step returns $\lambda > 1$?
:::
