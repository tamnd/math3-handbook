---
title: A finite convex function with no subgradient
---

We start with the example at the head of the chapter. It shows that a function in $\Gamma_0(\ell^2)$ can be finite at a point and have no subgradient there.

## The function and the point

Let $f(x) = \sum_{n \ge 1} n x_n^2$ on $\ell^2$, with the value $+\infty$ when the series diverges, as in @eq:lcvf-opening. By @sec:lcvf-opening it is convex and lower semicontinuous, so $f \in \Gamma_0(\ell^2)$, and its conjugate is the bounded quadratic form $f^*(y) = \sum y_n^2 / (4n)$ of @eq:lcvf-opening-conjugate. Let
$$ x_n = n^{-1.4} , \qquad \lVert x \rVert^2 = \sum_n n^{-2.8} < \infty , \qquad f(x) = \sum_n n \cdot n^{-2.8} = \sum_n n^{-1.8} < \infty . $$ {#eq:cvsd-opening-point}
A [[subgradient]] of $f$ at $x$ is a $y \in \ell^2$ with $f(u) \ge f(x) + \langle u - x, y \rangle$ for all $u \in \ell^2$. Here $\langle u, y \rangle = \sum u_n y_n$, by the theorem of Riesz and Fréchet.

## No subgradient

Suppose that $y$ is a subgradient at $x$. Fix $n$, and test with $u = x + t e_n$ for a real $t$. Only the term $n$ of $f$ changes, so
$$ f(u) - f(x) = n \bigl( (x_n + t)^2 - x_n^2 \bigr) = n (2 t x_n + t^2) \ge t y_n . $$
Divide by $t > 0$ and let $t \to 0$: this gives $2 n x_n \ge y_n$. Divide by $t < 0$ and let $t \to 0$: this gives $2 n x_n \le y_n$. So $y_n = 2 n x_n = 2 n^{-0.4}$ for each $n$. But $\sum_n 4 n^{-0.8} = \infty$, so this $y$ is not in $\ell^2$. Hence $f$ has no subgradient at $x$.

The test vectors $e_n$ only see one coordinate at a time. In $\mathbb{R}^n$ they would determine the gradient. Here they determine a sequence, and the sequence is too large for the dual space.

## The gap of Fenchel and Young

For $x \in \operatorname{dom} f$ and $y \in \ell^2$ all three series below converge, and the squares complete term by term:
$$ f(x) + f^*(y) - \langle x, y \rangle = \sum_{n \ge 1} \Bigl( n x_n^2 + \frac{y_n^2}{4n} - x_n y_n \Bigr) = \sum_{n \ge 1} \frac{(y_n - 2 n x_n)^2}{4n} . $$ {#eq:cvsd-opening-gap}
By the [[fenchel-young-inequality|Fenchel-Young inequality]] the left side is never negative. @sec:cvsd-max-formula proves in general that $y$ is a subgradient at $x$ if and only if the gap is $0$. Here this says again that $y_n = 2 n x_n$ for each $n$.

The gap can be small without being $0$. Fix $N$, and cut the candidate after $N$ terms:
$$ y^{(N)}_n = 2 n x_n \ (n \le N) , \quad y^{(N)}_n = 0 \ (n > N) , \qquad z^{(N)}_n = x_n \ (n \le N) , \quad z^{(N)}_n = 0 \ (n > N) . $$
Then $y^{(N)} \in \ell^2$, and @eq:cvsd-opening-gap gives the gap
$$ \varepsilon_N = \sum_{n > N} \frac{(2 n x_n)^2}{4n} = \sum_{n > N} n^{-1.8} \le \int_N^\infty t^{-1.8} \, dt = 1.25 \, N^{-0.8} . $$ {#eq:cvsd-opening-eps}
So $f(u) \ge f(x) + \langle u - x, y^{(N)} \rangle - \varepsilon_N$ for each $u$: the vector $y^{(N)}$ is a subgradient up to the error $\varepsilon_N$. @sec:cvsd-epsilon calls such a vector an $\varepsilon$-subgradient.

The cut point $z^{(N)}$ has a subgradient. The gap at $(z^{(N)}, y)$ is $\sum_n (y_n - 2 n z^{(N)}_n)^2 / (4n)$, and it is $0$ exactly for $y = y^{(N)}$. So $y^{(N)}$ is the only subgradient of $f$ at $z^{(N)}$. And
$$ \lVert z^{(N)} - x \rVert^2 = \sum_{n > N} n^{-2.8} \le \sum_{n > N} n^{-1.8} = \varepsilon_N . $$
So the point $z^{(N)}$ lies within $\sqrt{\varepsilon_N}$ of $x$, and its subgradient is the given $\varepsilon_N$-subgradient. @thm:cvsd-brondsted-rockafellar proves that this always happens in a Banach space.

## The numbers

The function `Opening` of the package sums the tails of $\varepsilon_N$ and of $\lVert z^{(N)} - x \rVert^2$, and adds an estimate for the terms after $n = 2 \cdot 10^6$.

```go file=examples/C17/subdifferential/examples.go region=opening
eps, d2 := 0.0, 0.0
for k := terms; k > n; k-- { // small terms first
    x := math.Pow(float64(k), -1.4)
    eps += float64(k) * x * x // for n > N the term (y_n - 2n x_n)^2/(4n) of the gap is n x_n^2
    d2 += x * x
}
// The terms after n = terms: sum over n > T of n^-s is T^(1-s)/(s-1) - T^-s/2
// up to an error of order T^(-s-1).
t := float64(terms)
eps += math.Pow(t, -0.8)/0.8 - math.Pow(t, -1.8)/2
d2 += math.Pow(t, -1.8)/1.8 - math.Pow(t, -2.8)/2
```

| $N$ | $\varepsilon_N$ | $1.25 N^{-0.8}$ | $\lVert z^{(N)} - x \rVert$ | $\sqrt{\varepsilon_N}$ | $\lVert y^{(N)} \rVert$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $0.8822$ | $1.2500$ | $0.4970$ | $0.9393$ | $2.0000$ |
| $10$ | $0.1904$ | $0.1981$ | $0.0897$ | $0.4364$ | $3.7763$ |
| $100$ | $0.0313$ | $0.0314$ | $0.0118$ | $0.1768$ | $5.7042$ |
| $1000$ | $0.0050$ | $0.0050$ | $0.0015$ | $0.0705$ | $7.8663$ |

The points $z^{(N)}$ tend to $x$, and their subgradients have norms that tend to $\infty$, since $\lVert y^{(N)} \rVert^2 = 4 \sum_{n \le N} n^{-0.8}$.

## What went wrong

The function $f$ is not continuous at $x$. By @sec:lcvf-opening it is continuous at no point of its domain, and its domain has no interior point. @thm:cvsd-max-formula shows that continuity at $x$ gives a subgradient. Without continuity three results remain. The points with subgradients are dense in the domain (@cor:cvsd-dense-domain). The $\varepsilon$-subgradients exist at every point of the domain (@sec:cvsd-epsilon). The pairs $(x, y)$ with $y \in \partial f(x)$ give back a convex function by a formula (@sec:cvsd-cyclic).

::: check chk:cvsd-opening
1. Show that the vector $x$ with $x_n = 1/n$ lies outside $\operatorname{dom} f$.
2. Let $x_n = n^{-2}$. Does $f$ have a subgradient at $x$? Find it, or show that none exists.
3. Use the table to find an $N$ with $\varepsilon_N < 0.05$, and give the distance from $z^{(N)}$ to $x$.
:::
