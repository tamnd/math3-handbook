---
title: Lyapunov exponents
---

In @fig:chao-sensitive the distance of two close orbits of $L$ grows like $2^n$. A small error $h$ at $x$ becomes about $(f^n)'(x) \, h$ after $n$ steps, and by the chain rule @eq:orb-cycle-derivative
$$ \frac1n \log \bigl| (f^n)'(x) \bigr| = \frac1n \sum_{k=0}^{n-1} \log |f'(x_k)| , \qquad x_k = f^k(x) . $$ {#eq:chao-mean-log}
This is the average rate of stretching along the orbit.

::: definition def:chao-lyapunov-exponent (Lyapunov exponent)
Let $f$ be a $C^1$ map of an interval, and let $x$ be a point with $f'(x_k) \ne 0$ for all $k \ge 0$. The **Lyapunov exponent** of $x$ is
$$ \lambda(x) = \lim_{n \to \infty} \frac1n \log \bigl| (f^n)'(x) \bigr| $$
when the limit exists. The upper exponent $\bar\lambda(x)$ is the upper limit, which always exists in $[-\infty, \infty)$.
:::

A periodic orbit of period $p$ has $\lambda(x) = \frac1p \log |(f^p)'(x)|$, since the sum @eq:chao-mean-log repeats every $p$ terms. So the exponent of a cycle is negative when the cycle attracts and positive when it repels. A positive exponent at a typical point is the usual numerical sign of chaos.

::: proposition prop:chao-tent-exponent (Exponents of the tent and logistic maps)
1. If the orbit of $x$ under the tent map $T$ does not meet $\frac12$, then $\lambda(x) = \log 2$.
2. Let $x \in (0, 1)$, and let $x_n = L^n(x)$ for $L(x) = 4x(1-x)$. If no $x_n$ is $0$, then
$$ \bigl| (L^n)'(x) \bigr| = 2^n \, \frac{\sqrt{x_n (1 - x_n)}}{\sqrt{x (1 - x)}} , $$ {#eq:chao-logistic-derivative}
and $\bar\lambda(x) = \log 2$. If the orbit of $x$ is periodic, then $\lambda(x) = \log 2$.
:::

::: proof
1. $T'(y) = \pm 2$ wherever $y \ne \frac12$, so each term of @eq:chao-mean-log is $\log 2$.

2. Let $h(y) = \sin^2(\pi y/2)$, so that $L \circ h = h \circ T$ by @prop:orb-tent-logistic, and so $L^n \circ h = h \circ T^n$. Let $x = h(y)$. Differentiating gives $(L^n)'(x) \, h'(y) = h'(T^n y) \, (T^n)'(y)$, where $|(T^n)'(y)| = 2^n$ by part 1. Here $h'(y) = \pi \sin(\pi y/2) \cos(\pi y/2) = \pi \sqrt{x(1 - x)}$, and in the same way $h'(T^n y) = \pi \sqrt{x_n(1 - x_n)}$. This gives @eq:chao-logistic-derivative. If $x_n = \frac12$ or $x_n = 1$, then a later point of the orbit is $0$. So the orbit avoids these points, and the formula holds for every $n$. Now
$$ \frac1n \log \bigl| (L^n)'(x) \bigr| = \log 2 + \frac{1}{2n} \log \bigl( x_n (1 - x_n) \bigr) - \frac{1}{2n} \log \bigl( x (1 - x) \bigr) , $$
and $x_n(1 - x_n) \le \frac14$, so $\bar\lambda(x) \le \log 2$. The orbit cannot stay near $0$ and $1$ for ever. From near $1$ it goes to near $0$, and near $0$ it grows by a factor at least $3$ at each step, since $L(y) \ge 3y$ for $y \le \frac14$. So $x_n(1 - x_n) \ge \eta > 0$ for infinitely many $n$, and $\bar\lambda(x) = \log 2$. On a cycle $x_n(1 - x_n)$ takes finitely many positive values, so the limit exists.
:::

@fig:chao-lyapunov-logistic shows the exponent of the logistic family under its bifurcation diagram. It is negative on the cascade and in the windows, where the attractor is a cycle. It touches $0$ at each flip, where the multiplier of the cycle passes $-1$. Most of the parameters beyond $\mu_\infty$ give a positive exponent, and $\mu = 4$ gives $\log 2$.

::: figure fig:chao-lyapunov-logistic {fig=n10-chao-lyapunov-logistic panels=1 width=1.0}
Above: the bifurcation diagram of $f_\mu$ for $2.8 \le \mu \le 4$. Below: the Lyapunov exponent $\lambda(\mu)$, the mean of $\log |f_\mu'(x_k)|$ over $4000$ steps of the orbit of $0.3$ after $2000$ steps, at $600$ parameters, cut off at $-2$. It is $0$ at the flips $\mu_1 = 3$ and $\mu_2 = 3.449$, negative in the white windows, and positive on most of the chaotic range.
:::

In $\mathbb{R}^d$ the derivative of $F^n$ at $x$ is a product of matrices, by the chain rule:
$$ DF^n(x) = DF(x_{n-1}) \cdots DF(x_1) \, DF(x_0) . $$ {#eq:chao-product}
A vector $v$ grows at the rate $\lambda(x, v) = \lim \frac1n \log |DF^n(x) v|$. Different directions can have different rates. Oseledets' theorem [@oseledets1968] says that for almost every point of an invariant measure the limits exist and take at most $d$ values $\lambda_1 \ge \cdots \ge \lambda_d$, the Lyapunov exponents. The sum $\lambda_1 + \cdots + \lambda_j$ is the rate at which $j$-dimensional volumes grow. In particular $\lambda_1 + \cdots + \lambda_d$ is the mean of $\log |\det DF|$ along the orbit.

The product @eq:chao-product cannot be formed directly: every column turns towards the fastest direction, and the entries overflow. The QR factorization keeps the directions apart. Start with $Q_0 = I$, and at each step factor $DF(x_k) Q_k = Q_{k+1} R_{k+1}$, with $Q_{k+1}$ orthogonal and $R_{k+1}$ upper triangular with positive diagonal. Then $DF^n(x) = Q_n R_n \cdots R_1$. A product of upper triangular matrices has the product of the diagonals as its diagonal. Its first $j$ columns span the image of the first $j$ coordinate directions, and the $j$-dimensional volume of the image is the product of the first $j$ diagonal entries. So
$$ \lambda_j \approx \frac1n \sum_{k=1}^{n} \log (R_k)_{jj} . $$ {#eq:chao-qr}

::: algorithm alg:chao-lyapunov (Lyapunov exponents by QR steps)
1. input: a map $F$ of $\mathbb{R}^d$ and its Jacobian $DF$, a start $x$, a number $T$ of transient steps and a number $n$ of steps
2. repeat $T$ times: $x \leftarrow F(x)$
3. $Q \leftarrow I$; $S_1, \ldots, S_d \leftarrow 0$
4. repeat $n$ times: $M \leftarrow DF(x) \, Q$; orthonormalize the columns of $M$ by the Gram-Schmidt method, keeping the length $r_j$ of column $j$ after the earlier columns are taken out; $Q \leftarrow$ the result; $S_j \leftarrow S_j + \log r_j$; $x \leftarrow F(x)$
5. return $S_1/n, \ldots, S_d/n$
:::

The function `Lyapunov` of the package `chaos` follows the algorithm.

```go file=examples/N10/chaos/chaos.go region=lyapunov
d := len(x)
for k := 0; k < transient; k++ {
    x = f(x)
}
q := make([][]float64, d) // the columns of Q, start from the identity
for j := range q {
    q[j] = make([]float64, d)
    q[j][j] = 1
}
sum := make([]float64, d)
for k := 0; k < n; k++ {
    J := jac(x)
    for j := range q { // replace each column v by J v
        v := make([]float64, d)
        for i := range v {
            v[i] = dot(J[i], q[j])
        }
        q[j] = v
    }
    for j, r := range qr(q) {
        sum[j] += math.Log(r)
    }
    x = f(x)
}
for j := range sum {
    sum[j] /= float64(n)
}
return sum
```

The tests check it on three maps. The cat map has $DF = A$ everywhere, and the exponents are $\pm \log \frac{3 + \sqrt5}{2} = \pm 0.96242$. The logistic map at $\mu = 4$ gives $0.6931 = \log 2$. The Hénon map $H(x, y) = (1 - a x^2 + y, \, b x)$ with $a = 1.4$ and $b = 0.3$, which @sec:chao-attractors studies, has $\det DH = -b$, so $\lambda_1 + \lambda_2 = \log 0.3$. The computed exponents are $0.4195$ and $-1.6235$.

For a flow, $DF$ is replaced by the derivative of the flow, which solves the variational equation of N4 along the solution. `LyapunovFlow` integrates the system and its variational equation together by the Runge-Kutta method, and it takes a QR step every $\tau$ steps. For the Lorenz system with $h = 0.005$ and the time $4000$ it gives
$$ \lambda_1 = 0.908 , \qquad \lambda_2 = -0.0001 , \qquad \lambda_3 = -14.5745 . $$
Shorter runs or a larger step move $\lambda_1$ between $0.90$ and $0.91$, so only its first two decimals are firm. The middle exponent belongs to the direction of the flow, along which two points of one solution neither approach nor separate, so it is $0$. The sum is $-13.6667$, the divergence $-(\sigma + 1 + \beta) = -\frac{41}{3}$ of the vector field, as Liouville's formula requires. By the first exponent, an error of $10^{-8}$ should reach $1$ after about $\log(10^8)/0.908 = 20$ units of time. In @fig:chao-opening it takes $32$: the exponent is a long average, and the stretching along a short piece of a solution can be far from it.

::: check chk:chao-lyapunov
1. Find the exponent of the fixed point $p_\mu = 1 - 1/\mu$ of $f_\mu$, and the parameters at which it is $0$.
2. What are the Lyapunov exponents of a linear map $x \mapsto Mx$ with $M = \operatorname{diag}(3, \frac12)$?
3. Why does @alg:chao-lyapunov start with a transient?
:::
