---
title: Newton's method in Banach spaces
---

The proof of the inverse function theorem solves $f(x) = y$ with the fixed derivative $A = Df(a)$. Newton's method uses the derivative at the current point instead. N1 proved that it converges quadratically for real functions (@thm:newton-quadratic). The same proof works in Banach spaces, with the mean value inequality in place of Taylor's formula.

## Quadratic convergence

Let $f \colon U \to Y$ be $C^1$. The Newton step from $x \in U$ with $Df(x)$ invertible is
$$ N(x) = x - Df(x)^{-1} f(x) . $$ {#eq:bder-newton-step}
In practice we do not compute the inverse. We solve the linear equation $Df(x) s = -f(x)$ for the step $s$, and put $N(x) = x + s$.

::: theorem thm:bder-newton (Newton's method converges quadratically)
Let $X$ and $Y$ be Banach spaces, let $U \subseteq X$ be open, let $f \colon U \to Y$ be $C^1$, and let $p \in U$ with $f(p) = 0$ and $Df(p)$ invertible. Let $\beta = \lVert Df(p)^{-1} \rVert$, let $B(p, \rho) \subseteq U$, and let $Df$ be Lipschitz on $B(p, \rho)$ with constant $L > 0$. Let $r = \min(\rho, 1/(4\beta L))$. Then for each $x_0 \in B(p, r)$ the Newton iterates $x_{k+1} = N(x_k)$ are defined, lie in $B(p, r)$ and satisfy
$$ \lVert x_{k+1} - p \rVert \le 2 \beta L \, \lVert x_k - p \rVert^2 \le \tfrac12 \lVert x_k - p \rVert . $$ {#eq:bder-newton-quadratic}
So $x_k \to p$.
:::

::: proof
Let $x \in B(p, r)$. Then $\lVert Df(x) - Df(p) \rVert \le L \lVert x - p \rVert < 1/(4\beta)$. By @prop:bder-inverse-operators, $Df(x)$ is invertible with
$$ \lVert Df(x)^{-1} \rVert \le \frac{\beta}{1 - \frac14} = \frac{4\beta}{3} . $$
Since $f(p) = 0$,
$$ N(x) - p = Df(x)^{-1} \big( Df(x)(x - p) - f(x) + f(p) \big) = Df(x)^{-1} \big( f(p) - f(x) - Df(x)(p - x) \big) . $$
The ball $B(p, r)$ is convex. On the segment from $x$ to $p$ we have $\lVert Df(z) - Df(x) \rVert \le L \lVert x - p \rVert$, so @eq:bder-mean-value with $T = Df(x)$ gives
$$ \lVert f(p) - f(x) - Df(x)(p - x) \rVert \le L \lVert x - p \rVert^2 . $$
Hence $\lVert N(x) - p \rVert \le \frac{4\beta}{3} L \lVert x - p \rVert^2 \le 2\beta L \lVert x - p \rVert^2$. Since $\lVert x - p \rVert < 1/(4\beta L)$, the right side is at most $\frac12 \lVert x - p \rVert$, so $N(x) \in B(p, r)$. Induction on $k$ gives @eq:bder-newton-quadratic.
:::

The bound @eq:bder-newton-quadratic means that the number of correct digits about doubles at each step, once the error is small. Let $e_k = 2\beta L \lVert x_k - p \rVert$. Then $e_{k+1} \le e_k^2$, so $e_k \le e_0^{2^k}$.

The theorem assumes a solution $p$. A theorem of Kantorovich proves that the solution exists, with hypotheses checked at the start $x_0$ only. It also gives the radius of a ball that contains the solution.

::: theorem thm:bder-kantorovich (Kantorovich)
Let $X$ and $Y$ be Banach spaces, let $U \subseteq X$ be open, and let $f \colon U \to Y$ be $C^1$ with $Df$ Lipschitz on $U$ with constant $L$. Let $x_0 \in U$ with $Df(x_0)$ invertible, and let $\beta = \lVert Df(x_0)^{-1} \rVert$ and $\eta = \lVert Df(x_0)^{-1} f(x_0) \rVert$. Let
$$ h = \beta L \eta \le \tfrac12 , \qquad t^* = \frac{1 - \sqrt{1 - 2h}}{\beta L} , $$
and let the closed ball $\bar B(x_0, t^*)$ lie in $U$. Then the Newton iterates from $x_0$ are defined, lie in $\bar B(x_0, t^*)$, and converge to a solution $p$ of $f(p) = 0$ in this ball.
:::

We do not prove the theorem here. The proof compares the iterates with Newton's method for the real quadratic $q(t) = \frac12 \beta L t^2 - t + \eta$, whose smaller root is $t^*$ (@exr:bder-kantorovich). The number $\eta$ is the length of the first Newton step. So a short first step, a small $\beta$ and a small $L$ together give a solution near $x_0$.

## A boundary value problem on a grid

We return to $-u'' = \lambda e^u$ with $u(0) = u(1) = 0$, from @ex:bder-integral-equation. Choose $n$ interior points $x_i = i h$ with $h = 1/(n + 1)$, and replace $u''(x_i)$ by the second difference. With $u_0 = u_{n+1} = 0$ the problem becomes the system $F(u) = 0$ in $\mathbb{R}^n$, where
$$ F_i(u) = \frac{-u_{i-1} + 2 u_i - u_{i+1}}{h^2} - \lambda e^{u_i} \qquad (i = 1, \dots, n) . $$
The derivative $DF(u)$ is the tridiagonal matrix with $2/h^2 - \lambda e^{u_i}$ on the diagonal and $-1/h^2$ next to it. A tridiagonal system can be solved by elimination in about $8n$ operations, without fill.

::: algorithm alg:bder-newton (Newton's method for the discrete problem)
1. given $\lambda$, $n$, a start $u \in \mathbb{R}^n$ and a tolerance $\tau$
2. set $h = 1/(n + 1)$
3. repeat
4. | set $f_i = -F_i(u)$ for $i = 1, \dots, n$
5. | set $b_i = 2/h^2 - \lambda e^{u_i}$ and $a_i = c_i = -1/h^2$ for $i = 1, \dots, n$
6. | solve the tridiagonal system with the diagonals $a$, $b$, $c$ and the right side $f$ for $s$
7. | set $u = u + s$
8. until $\lVert s \rVert_\infty \le \tau$
9. return $u$
:::

The Go program `newtonbvp` follows the algorithm. Steps 4 to 7 are these lines, where `SolveTridiag` is the elimination of step 6.

```go file=examples/N3/newtonbvp/newtonbvp.go region=step
f := Residual(lambda, u)
for i := 0; i < n; i++ {
    a[i] = -1 / (h * h)
    b[i] = 2/(h*h) - lambda*math.Exp(u[i])
    c[i] = -1 / (h * h)
    f[i] = -f[i]
}
s, err := SolveTridiag(a, b, c, f)
if err != nil {
    return res, err
}
for i := range u {
    u[i] += s[i]
}
```

For $\lambda = 1$ and $n = 99$ the program finds two solutions, shown in @fig:bder-newton-bvp. From the start $u = 0$ the step sizes are $0.1395$, $1.045 \cdot 10^{-3}$, $6.02 \cdot 10^{-8}$ and then about $10^{-16}$, and the max norms of $F$ are $1$, $1.02 \cdot 10^{-2}$, $6.28 \cdot 10^{-7}$ and $4.39 \cdot 10^{-13}$. The ratios $1.045 \cdot 10^{-3} / 0.1395^2 = 0.054$ and $6.02 \cdot 10^{-8} / (1.045 \cdot 10^{-3})^2 = 0.055$ are almost equal, as @eq:bder-newton-quadratic predicts. The solution has $u(\tfrac12) = 0.140541$. It differs from the exact solution of the differential equation by $1.42 \cdot 10^{-6}$ at the grid points, an error of the order $h^2$ from the second difference.

::: figure fig:bder-newton-bvp {fig=n3-bder-newton-bvp width=0.95}
The problem $-u'' = e^u$, $u(0) = u(1) = 0$ on $99$ interior points. (a) The two solutions, with maxima $0.1405$ and $4.0915$. (b) Newton's method from $u_0 = 12 x(1 - x)$. The iterates $u_1$ and $u_2$ have the maxima $5.80$ and $4.94$, and the iterates go on to the upper solution, drawn in black.
:::

The upper solution has $u(\tfrac12) = 4.0915$. Newton's method finds it from a start near it: from $12 x(1 - x)$ the maxima of the iterates are $3$, $5.80$, $4.94$, $4.46$, $4.15$, $4.094$ and $4.091$, and nine steps reach the tolerance $10^{-12}$. From $10 x(1 - x)$ the iterates go to the lower solution. The bound of @thm:bder-newton holds near a solution, and it says nothing about the start that leads to each solution.

A simpler method keeps one matrix for all steps, as the proof of the inverse function theorem does. The fixed point iteration $T u_{k+1} = \lambda e^{u_k}$, where $T$ is the matrix of the second difference, is a contraction near the lower solution. @fig:bder-quadratic compares it with Newton's method. Its error falls by the factor $0.1145$ at each step, so it needs about fifteen steps to reach the rounding level, which Newton's method reaches in three. It finds only the lower solution, since it is not a contraction near the upper one.

::: figure fig:bder-quadratic {fig=n3-bder-quadratic width=0.62}
The errors $\max_i |u_k(x_i) - u(x_i)|$ for the lower solution, from $u_0 = 0$, on a log scale. Newton's method (dots) has the errors $0.1405$, $1.0 \cdot 10^{-3}$ and $6.0 \cdot 10^{-8}$, then reaches the rounding level. The fixed point iteration (squares) gains about one digit per step, with the ratio $0.1145$.
:::

::: check chk:bder-newton
1. Write one Newton step for $f(A) = A^2 - C$ on $L(X)$, where the step $S$ solves a linear equation in $S$. What is the equation?
2. In @thm:bder-newton let $\beta = 1$, $L = 2$ and $\lVert x_0 - p \rVert = 0.1$. Bound $\lVert x_3 - p \rVert$.
3. For the discrete problem with $\lambda = 0$, show that one Newton step from any start gives the solution $u = 0$.
:::
