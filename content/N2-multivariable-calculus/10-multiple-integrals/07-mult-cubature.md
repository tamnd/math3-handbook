---
title: Computing multiple integrals
---

Fubini's theorem turns a double integral into two integrals in one variable, but the inner integral often has no formula, and the region may be awkward. Then we compute. A rule that approximates a multiple integral by a weighted sum of values of $f$ is a **cubature rule**, as a rule in one variable is a quadrature rule. This section gives two kinds: product rules, which use a grid, and the Monte Carlo method, which uses random points.

## Product rules

Take a rule on $[0, 1]$ with nodes $t_1, \dots, t_m$ and weights $w_1, \dots, w_m$, so that $\int_0^1 g \approx \sum_j w_j g(t_j)$. The composite midpoint rule with $k$ panels has $t_j = (j - \frac12)/k$ and $w_j = 1/k$. The composite Simpson rule of N1 (@def:simpson-rule) with an even number $k$ of panels has $t_j = j/k$ for $j = 0, \dots, k$ and the weights $1, 4, 2, 4, \dots, 2, 4, 1$ times $1/(3k)$. Apply the rule in each variable, one after the other, as Fubini's theorem allows. On the unit square,
$$ \iint_{[0,1]^2} f \, dA = \int_0^1 \Big( \int_0^1 f(x, y) \, dy \Big) dx \approx \sum_{i=1}^m w_i \sum_{j=1}^m w_j f(t_i, t_j) . $$
On a box with the corners $\mathbf{a}$ and $\mathbf{b}$ we first map $[0, 1]^n$ onto the box.

::: algorithm alg:cubature (Product rule on a box)
1. given $f$ on the box $Q = [a_1, b_1] \times \dots \times [a_n, b_n]$, and a rule on $[0, 1]$ with nodes $t_1, \dots, t_m$ and weights $w_1, \dots, w_m$
2. set $s = 0$
3. for each list of indices $(j_1, \dots, j_n)$ with $1 \le j_i \le m$
4. | set $x_i = a_i + t_{j_i} (b_i - a_i)$ for $i = 1, \dots, n$
5. | add $w_{j_1} \cdots w_{j_n} f(\mathbf{x})$ to $s$
6. return $v(Q) \, s$
:::

The product midpoint rule is a Riemann sum with the centres of the sub-boxes as points, so it converges to the integral of each continuous function by @eq:mult-riemann-sum-error. For smooth functions it is much better than a Riemann sum with arbitrary points.

::: proposition prop:mult-midpoint-error (The error of the midpoint rule) {lean="none: the statement uses partitions of a box, which this library has not defined yet"}
Let $f$ be of class $C^2$ on an open set that contains the box $Q$, and suppose that its Hessian (@def:hessian) satisfies $|\mathbf{v} \cdot H_f(\mathbf{x}) \mathbf{v}| \le M \lVert \mathbf{v} \rVert^2$ for all $\mathbf{x}$ in $Q$ and all $\mathbf{v}$. Let $P$ be a partition of $Q$ into sub-boxes of diameter at most $d$, with the centres $\mathbf{c}_R$. Then
$$ \Big| \int_Q f - \sum_R f(\mathbf{c}_R) \, v(R) \Big| \le \frac{M d^2}{8} \, v(Q) . $$
:::

::: proof
Fix a sub-box $R$ with the centre $\mathbf{c}$, and a point $\mathbf{x}$ of $R$. Let $\varphi(t) = f(\mathbf{c} + t(\mathbf{x} - \mathbf{c}))$. By the chain rule (@thm:chain-rule-rn), applied twice, $\varphi'(0) = \nabla f(\mathbf{c}) \cdot (\mathbf{x} - \mathbf{c})$ and $\varphi''(t) = (\mathbf{x} - \mathbf{c}) \cdot H_f(\mathbf{c} + t(\mathbf{x} - \mathbf{c})) (\mathbf{x} - \mathbf{c})$. Taylor's theorem in one variable (@thm:taylor-lagrange) gives
$$ f(\mathbf{x}) = f(\mathbf{c}) + \nabla f(\mathbf{c}) \cdot (\mathbf{x} - \mathbf{c}) + r(\mathbf{x}) , \qquad |r(\mathbf{x})| \le \tfrac12 M \lVert \mathbf{x} - \mathbf{c} \rVert^2 \le \tfrac18 M d^2 , $$
since $\lVert \mathbf{x} - \mathbf{c} \rVert \le d/2$. The box $R$ is symmetric about $\mathbf{c}$, so $\int_R (x_i - c_i) \, d\mathbf{x} = 0$ for each $i$, and the linear term has integral 0. Hence $|\int_R f - f(\mathbf{c}) v(R)| \le \frac18 M d^2 v(R)$. Add over $R$ and use part 5 of @thm:mult-integral-properties.
:::

Cut each side of the unit cube $[0, 1]^n$ into $k$ pieces. Then $d = \sqrt{n}/k$, and the rule uses $N = k^n$ points, so its error is at most $\frac{nM}{8} N^{-2/n}$. In the plane this is $N^{-1}$, but in dimension 10 it is $N^{-1/5}$: to halve the error we need 32 times as many points. A product Simpson rule has an error of order $k^{-4} = N^{-4/n}$ for functions of class $C^4$, and it meets the same wall in high dimension. This is the curse of dimension.

The function `Product` of `examples/N2/cubature` follows @alg:cubature. It steps through the lists of indices like the digits of a counter.

```go file=examples/N2/cubature/cubature.go region=product
n, m := len(a), len(t)
vol := 1.0
for i := range n {
    vol *= b[i] - a[i]
}
j := make([]int, n) // the index of the node in each coordinate
x := make([]float64, n)
s := 0.0
for {
    wt := 1.0
    for i := range n {
        x[i] = a[i] + t[j[i]]*(b[i]-a[i])
        wt *= w[j[i]]
    }
    s += wt * f(x)
    i := 0 // step to the next index, like a counter with n digits
    for i < n && j[i] == m-1 {
        j[i] = 0
        i++
    }
    if i == n {
        return vol * s
    }
    j[i]++
}
```

For $\iint_{[0,1]^2} e^{x+y} \, dA = (e - 1)^2$ the test prints $k$, then the number of points and the error of the midpoint rule, then the number of points and the error of the Simpson rule:

```text
k=2      4  -6.1e-02     9  2.0e-03
k=4     16  -1.5e-02    25  1.3e-04
k=8     64  -3.8e-03    81  8.0e-06
k=16   256  -9.6e-04   289  5.0e-07
k=32  1024  -2.4e-04  1089  3.1e-08
```

Each line divides the midpoint error by 4 and the Simpson error by 16, as the orders $k^{-2}$ and $k^{-4}$ predict.

## The Monte Carlo method

P1 estimates an integral in one variable by the mean of the function at random points (@alg:monte-carlo). The same idea works on a box in any dimension. Let $\mathbf{X}$ be a point chosen uniformly at random in $Q$, so that the probability that it falls in a sub-box $R$ is $v(R)/v(Q)$. Then the expected value of $f(\mathbf{X})$ is the average value $\frac{1}{v(Q)} \int_Q f$ of $f$ on $Q$. Draw $N$ independent such points. By the weak law of large numbers (@thm:weak-law), $v(Q)$ times the mean of the $N$ values tends to $\int_Q f$. Its standard deviation is $v(Q) \, \sigma / \sqrt{N}$, where $\sigma^2$ is the variance (@def:variance) of $f(\mathbf{X})$. We estimate $\sigma$ from the same values.

::: algorithm alg:monte-carlo-integral (Monte Carlo integration on a box)
1. given $f$ on a box $Q$ and a number $N \ge 2$ of points
2. set $\bar y = 0$ and $q = 0$
3. for $k = 1, \dots, N$
4. | draw $\mathbf{x}$ uniformly in $Q$: each coordinate $x_i = a_i + u_i (b_i - a_i)$ with $u_i$ uniform in $[0, 1]$
5. | set $y = f(\mathbf{x})$, $\delta = y - \bar y$, $\bar y = \bar y + \delta / k$ and $q = q + \delta (y - \bar y)$
6. set $s = \sqrt{q / (N - 1)}$
7. return the estimate $v(Q) \, \bar y$ and the standard error $v(Q) \, s / \sqrt{N}$
:::

Step 5 updates the mean and the sum $q$ of the squared deviations one value at a time, with no large sums. The error is about $N^{-1/2}$ in each dimension. This is slow in the plane, where the midpoint rule gives $N^{-1}$, but it beats each product rule in high dimension. The Go function follows the algorithm.

```go file=examples/N2/cubature/cubature.go region=montecarlo
n := len(a)
vol := 1.0
for i := range n {
    vol *= b[i] - a[i]
}
x := make([]float64, n)
mean, m2 := 0.0, 0.0 // the mean of the values so far, and N-1 times their variance
for k := 1; k <= N; k++ {
    for i := range n {
        x[i] = a[i] + r.Float64()*(b[i]-a[i])
    }
    y := f(x)
    d := y - mean
    mean += d / float64(k)
    m2 += d * (y - mean)
}
s := math.Sqrt(m2 / float64(N-1)) // the sample standard deviation
return vol * mean, vol * s / math.Sqrt(float64(N))
```

The test computes the area $\pi$ of the unit disc as the integral of the function that is 1 on the disc and 0 elsewhere, over $[-1, 1]^2$. For $N = k^2$ points it prints $N$, the midpoint value and its error, then the Monte Carlo estimate, its standard error and its error:

```text
N=100      3.20000  +0.05841  2.92000  0.17848  -0.22159
N=900      3.18222  +0.04063  3.13333  0.05496  -0.00826
N=10000    3.14400  +0.00241  3.11520  0.01660  -0.02639
N=90000    3.14169  +0.00010  3.15160  0.00545  +0.01001
N=1000000  3.14182  +0.00023  3.13829  0.00164  -0.00330
```

The Monte Carlo errors stay within about two standard errors, and the standard error falls by $\sqrt{10}$ when $N$ grows by 10, as $N^{-1/2}$ predicts. The midpoint rule does better here, but its errors fall irregularly. The function jumps on the circle, so @prop:mult-midpoint-error does not apply, and the error comes from the small squares that the circle cuts.

::: check chk:mult-cubature
1. Apply the product midpoint rule with $k = 1$ and with $k = 2$ to $\iint_{[0,1]^2} (x^2 + y^2) \, dA$, and compare with the exact value $\frac23$.
2. In dimension 20, how many points does the product midpoint rule with $k = 2$ use? How many points does Monte Carlo need for a standard error of $0.01$ when $\sigma = 1$ and $v(Q) = 1$?
:::
