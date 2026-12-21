---
title: The error of a one-step method
---

A numerical method replaces the equation by a rule that moves from one point of a grid to the next. In each step it makes a small error, the local error. The equation then carries this error on to the end of the interval, where it may have grown or shrunk. A discrete form of Grönwall's inequality bounds the global error at the end. This section proves the bound and checks it with a program.

## One-step methods

Let $\mathbf{f}$ be continuous on $[t_0, T] \times \mathbb{R}^n$, let $N$ be the number of steps, $h = (T - t_0)/N$ and $t_k = t_0 + kh$. Euler's method, Heun's method and the classical Runge-Kutta method of @alg:foe-rk4 all have the form
$$ \mathbf{y}_{k+1} = \mathbf{y}_k + h \, \boldsymbol{\Phi}(t_k, \mathbf{y}_k, h) , \qquad k = 0, 1, \dots, N - 1 , $$ {#eq:dep-one-step}
with a function $\boldsymbol{\Phi}$ that the method computes from values of $\mathbf{f}$. For Euler's method $\boldsymbol{\Phi}(t, \mathbf{y}, h) = \mathbf{f}(t, \mathbf{y})$. For Heun's method
$$ \boldsymbol{\Phi}(t, \mathbf{y}, h) = \tfrac12 \big( \mathbf{f}(t, \mathbf{y}) + \mathbf{f}\big(t + h, \mathbf{y} + h \mathbf{f}(t, \mathbf{y})\big) \big) . $$
For the classical Runge-Kutta method $\boldsymbol{\Phi} = \tfrac16(\mathbf{s}_1 + 2\mathbf{s}_2 + 2\mathbf{s}_3 + \mathbf{s}_4)$ with the four slopes of @alg:foe-rk4. The new value depends only on the last one, which is why such methods are called one-step methods.

::: definition def:dep-increment (Increment function)
A function $\boldsymbol{\Phi}$ as in @eq:dep-one-step is the increment function of the method. It satisfies a Lipschitz condition with the constant $\Lambda$ if
$$ \lVert \boldsymbol{\Phi}(t, \mathbf{u}, h) - \boldsymbol{\Phi}(t, \mathbf{v}, h) \rVert \le \Lambda \lVert \mathbf{u} - \mathbf{v} \rVert $$
for all $t \in [t_0, T]$, all $\mathbf{u}, \mathbf{v} \in \mathbb{R}^n$ and all $h \in (0, h_0]$.
:::

::: lean def:dep-increment
:::

When $\mathbf{f}$ satisfies a Lipschitz condition with the constant $L$, the increment function of each of the three methods does too. For Euler's method $\Lambda = L$. For Heun's method the triangle inequality gives
$$ \lVert \boldsymbol{\Phi}(t, \mathbf{u}, h) - \boldsymbol{\Phi}(t, \mathbf{v}, h) \rVert \le \tfrac12 L \lVert \mathbf{u} - \mathbf{v} \rVert + \tfrac12 L \big( \lVert \mathbf{u} - \mathbf{v} \rVert + hL \lVert \mathbf{u} - \mathbf{v} \rVert \big) , $$
so $\Lambda = L(1 + \tfrac12 hL)$. The same count for the four slopes of the Runge-Kutta method gives $\Lambda = L\big(1 + \tfrac12 hL + \tfrac16 h^2L^2 + \tfrac1{24} h^3L^3\big)$ (@exr:dep-rk4-lipschitz). For $hL \le 1$ both are less than $2L$.

## The local error and the order

Let $\mathbf{x}$ be the exact solution on $[t_0, T]$. The local error measures how well one step of the method follows the exact solution, when it starts on it.

::: definition def:dep-order (Local error and order)
The local error of the method at the time $t$ with the step $h$ is
$$ \boldsymbol{\tau}(t, h) = \mathbf{x}(t + h) - \mathbf{x}(t) - h \, \boldsymbol{\Phi}\big(t, \mathbf{x}(t), h\big) . $$ {#eq:dep-local-error}
The method has the order $p$ if for each $\mathbf{f}$ of class $C^p$ there are numbers $C$ and $h_0 > 0$ with $\lVert \boldsymbol{\tau}(t, h) \rVert \le C h^{p+1}$ for all $t \in [t_0, T - h]$ and $h \in (0, h_0]$.
:::

::: lean def:dep-order
:::

The exponent is $p + 1$ and not $p$. A method makes $N = (T - t_0)/h$ steps, and $N$ local errors of the size $h^{p+1}$ add up to a size $h^p$. The theorem below makes this count precise.

The order comes from Taylor's theorem. For Euler's method,
$$ \boldsymbol{\tau}(t, h) = \mathbf{x}(t + h) - \mathbf{x}(t) - h \mathbf{x}'(t) , $$
and the Taylor polynomial of degree $1$ of each coordinate gives $\lVert \boldsymbol{\tau}(t, h) \rVert_\infty \le \tfrac12 h^2 \max \lVert \mathbf{x}'' \rVert_\infty$. So Euler's method has the order $1$. For Heun's method we need two derivatives of the solution. With $\mathbf{f}$ of class $C^2$ the chain rule gives
$$ \mathbf{x}'' = \partial_t \mathbf{f}(t, \mathbf{x}) + D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}) \, \mathbf{f}(t, \mathbf{x}) , $$
and so $\mathbf{x}(t + h) = \mathbf{x} + h \mathbf{f} + \tfrac12 h^2 (\partial_t \mathbf{f} + D_{\mathbf{x}} \mathbf{f} \, \mathbf{f}) + O(h^3)$, with all terms at $(t, \mathbf{x}(t))$. The second slope of Heun's method is
$$ \mathbf{f}\big(t + h, \mathbf{x} + h\mathbf{f}\big) = \mathbf{f} + h \, \partial_t \mathbf{f} + h \, D_{\mathbf{x}} \mathbf{f} \, \mathbf{f} + O(h^2) , $$
so $h \boldsymbol{\Phi} = h \mathbf{f} + \tfrac12 h^2 (\partial_t \mathbf{f} + D_{\mathbf{x}} \mathbf{f} \, \mathbf{f}) + O(h^3)$. The terms up to $h^2$ cancel in @eq:dep-local-error, and Heun's method has the order $2$.

For the order $4$ the expansion has many more terms. A method with $s$ slopes
$$ \mathbf{s}_i = \mathbf{f}\Big( t + c_i h, \; \mathbf{y} + h \sum_{j < i} a_{ij} \mathbf{s}_j \Big) , \qquad \boldsymbol{\Phi} = \sum_{i = 1}^{s} b_i \mathbf{s}_i $$
is described by the numbers $a_{ij}$, $b_i$ and $c_i$, with $c_i = \sum_j a_{ij}$. Butcher found a way to list the conditions on these numbers for each order, with one condition for each rooted tree. For the order $4$ there are eight trees and eight conditions [@hairer1993, Section II.2].

::: proposition prop:dep-rk4-order (The classical method has order 4)
A method with $c_i = \sum_j a_{ij}$ has the order $4$ when
$$ \begin{aligned} & \textstyle\sum_i b_i = 1 , && \textstyle\sum_i b_i c_i = \frac12 , && \textstyle\sum_i b_i c_i^2 = \frac13 , && \textstyle\sum_{i,j} b_i a_{ij} c_j = \frac16 , \\ & \textstyle\sum_i b_i c_i^3 = \frac14 , && \textstyle\sum_{i,j} b_i c_i a_{ij} c_j = \frac18 , && \textstyle\sum_{i,j} b_i a_{ij} c_j^2 = \frac1{12} , && \textstyle\sum_{i,j,k} b_i a_{ij} a_{jk} c_k = \frac1{24} . \end{aligned} $$
The classical Runge-Kutta method satisfies these conditions, so it has the order $4$.
:::

::: proof
That the eight conditions give the order $4$ is the theorem of Butcher in [@hairer1993, Section II.2], and we do not prove it here. For the classical method $b = (\tfrac16, \tfrac13, \tfrac13, \tfrac16)$, $c = (0, \tfrac12, \tfrac12, 1)$, and the only nonzero $a_{ij}$ are $a_{21} = a_{32} = \tfrac12$ and $a_{43} = 1$. Then $\sum b_i c_i = \tfrac16 + \tfrac16 + \tfrac16 = \tfrac12$, $\sum b_i a_{ij} c_j = b_3 a_{32} c_2 + b_4 a_{43} c_3 = \tfrac16$, and the last sum has the single term $b_4 a_{43} a_{32} c_2 = \tfrac1{24}$. The other five sums are checked in the same way.
:::

The first four conditions are the conditions for the order $3$, and the first two those for the order $2$. For the scalar equation $y' = \lambda y$ the method gives $y_{k+1} = R(h\lambda) y_k$ with $R(z) = 1 + z + \tfrac12 z^2 + \tfrac16 z^3 + \tfrac1{24} z^4$, the Taylor polynomial of $e^z$ of degree $4$. This agrees with the order, but it does not prove it, since a linear equation does not see all the conditions.

## A discrete Grönwall inequality

The error of a method satisfies an inequality from step to step. It is the discrete form of the hypothesis of @cor:dep-gronwall-affine.

::: proposition prop:dep-discrete-gronwall (Grönwall's inequality for sequences)
Let $e_0, e_1, \dots$ be numbers with $e_{k+1} \le (1 + a) e_k + b$ for all $k$, where $a > 0$ and $b \ge 0$. Then
$$ e_k \le e^{ka} e_0 + \frac{b}{a} \big( e^{ka} - 1 \big) \qquad \text{when } e_0 \ge 0 . $$ {#eq:dep-discrete-gronwall}
:::

::: proof
By induction on $k$,
$$ e_k \le (1 + a)^k e_0 + b \big( 1 + (1 + a) + \dots + (1 + a)^{k-1} \big) = (1 + a)^k e_0 + \frac{b}{a} \big( (1 + a)^k - 1 \big) . $$
Indeed, the step from $k$ to $k + 1$ multiplies this bound by $1 + a$ and adds $b$, which gives the bound for $k + 1$. Since $1 + a \le e^a$, $(1 + a)^k \le e^{ka}$, and the right side grows when $(1 + a)^k$ does.
:::

::: lean prop:dep-discrete-gronwall
:::

The bound has the same shape as @eq:dep-gronwall-affine, with $ka$ in place of $L(t - a)$. The continuous version follows from the discrete one by a limit, and the discrete one is the tool for methods.

## The global error

::: theorem thm:dep-global-error (The global error of a one-step method)
Let the method @eq:dep-one-step have an increment function with the Lipschitz constant $\Lambda$ and a local error with $\lVert \boldsymbol{\tau}(t, h) \rVert \le C h^{p+1}$ along the solution $\mathbf{x}$. Then for $h \le h_0$ and all $k \le N$
$$ \lVert \mathbf{y}_k - \mathbf{x}(t_k) \rVert \le e^{\Lambda(t_k - t_0)} \lVert \mathbf{y}_0 - \mathbf{x}(t_0) \rVert + \frac{C h^p}{\Lambda} \big( e^{\Lambda (t_k - t_0)} - 1 \big) . $$ {#eq:dep-global-error}
:::

::: proof
Let $e_k = \lVert \mathbf{y}_k - \mathbf{x}(t_k) \rVert$. By @eq:dep-local-error, $\mathbf{x}(t_{k+1}) = \mathbf{x}(t_k) + h \boldsymbol{\Phi}(t_k, \mathbf{x}(t_k), h) + \boldsymbol{\tau}(t_k, h)$. Subtract this from @eq:dep-one-step:
$$ \mathbf{y}_{k+1} - \mathbf{x}(t_{k+1}) = \mathbf{y}_k - \mathbf{x}(t_k) + h \big( \boldsymbol{\Phi}(t_k, \mathbf{y}_k, h) - \boldsymbol{\Phi}(t_k, \mathbf{x}(t_k), h) \big) - \boldsymbol{\tau}(t_k, h) . $$
So $e_{k+1} \le (1 + h\Lambda) e_k + C h^{p+1}$. @prop:dep-discrete-gronwall with $a = h\Lambda$ and $b = Ch^{p+1}$ gives @eq:dep-global-error, since $b/a = Ch^p/\Lambda$ and $ka = \Lambda(t_k - t_0)$.
:::

::: lean thm:dep-global-error
:::

With an exact start, a method of order $p$ has a global error of at most a constant times $h^p$ on a fixed interval. Halving the step divides the error by about $2^p$. The constant contains the factor $e^{\Lambda (T - t_0)}$, as in @thm:dep-continuous, and on a long interval it may be huge. The theorem says nothing about the step that makes the error small. It says how the error falls when the step falls.

The global Lipschitz condition is too strong for most equations, but the proof of @lem:dep-near removes it. Take a compact tube of radius $r$ about the graph of $\mathbf{x}$ and a constant $\Lambda$ for $\boldsymbol{\Phi}$ on it. While the points $\mathbf{y}_k$ stay in the tube the proof gives @eq:dep-global-error, and for small $h$ this bound is less than $r$, so by induction all points stay in the tube.

@fig:dep-local-global shows the proof for Euler's method on $y' = y$, with a step so large that the errors can be seen. Through each point $(t_k, y_k)$ runs an exact solution. The local error of the next step is the gap between this solution and $y_{k+1}$. The equation carries each gap to the end, along the exact solutions, and multiplies it by $e^{T - t_{k+1}}$. At the end the carried gaps lie side by side, and they add up to the global error. Hairer, Nørsett and Wanner call this picture Lady Windermere's fan [@hairer1993].

::: figure fig:dep-local-global {fig=n4-dep-local-global width=0.55}
Euler's method with $h = 0.5$ for $y' = y$, $y(0) = 1$ on $[0, 2]$ gives $y_k = 1.5^k$ (dots). The dashed curves are the exact solutions through the points $(t_k, y_k)$. Each short coloured segment is the local error of one step. The equation carries it to $t = 2$, where it becomes the gap between two neighbouring dashed curves. The four gaps add up to the global error $e^2 - 1.5^4 \approx 2.33$.
:::

## Measuring the order

A program can measure the order without the exact solution. Let $\mathbf{y}^{(n)}$ be the value at $T$ after $n$ steps. If the error behaves like $\mathbf{C} h^p$ for a constant vector $\mathbf{C}$, then $\mathbf{y}^{(n)} - \mathbf{y}^{(2n)} \approx \mathbf{C} h^p (1 - 2^{-p})$ and $\mathbf{y}^{(2n)} - \mathbf{y}^{(4n)} \approx \mathbf{C} (h/2)^p (1 - 2^{-p})$. The ratio of the two differences is about $2^p$.

::: algorithm alg:dep-order (Measuring the order)
1. input: a one-step method, the field $\mathbf{f}$, the interval $[t_0, T]$, the value $\mathbf{y}_0$ and a number $n$
2. for $m = n, 2n, 4n$: run the method with $m$ steps and keep the end value $\mathbf{y}^{(m)}$
3. set $d_1 = \lVert \mathbf{y}^{(n)} - \mathbf{y}^{(2n)} \rVert_\infty$ and $d_2 = \lVert \mathbf{y}^{(2n)} - \mathbf{y}^{(4n)} \rVert_\infty$
4. return $\log_2 (d_1 / d_2)$
:::

The function `Order` of the package `rk` is the algorithm. It uses `Solve` from Chapter 1 for step 2.

```go file=examples/N4/rk/adaptive.go region=order
end := func(k int) []float64 {
    _, ys := Solve(m, f, t0, t1, y0, k)
    return ys[k]
}
y1, y2, y4 := end(n), end(2*n), end(4*n)
d1, d2 := 0.0, 0.0
for i := range y1 {
    d1 = math.Max(d1, math.Abs(y1[i]-y2[i]))
    d2 = math.Max(d2, math.Abs(y2[i]-y4[i]))
}
return math.Log2(d1 / d2)
```

For the spring $x' = v$, $v' = -x$ on $[0, 2]$ with $(x, v)(0) = (1, 0)$ the program gives these numbers. The fourth method is the method of order $5$ inside the solver of @sec:dep-step-control.

| $n$ | Euler | Heun | Runge-Kutta | order 5 |
| --- | --- | --- | --- | --- |
| 10 | 1.134 | 2.039 | 4.038 | 5.058 |
| 20 | 1.078 | 2.024 | 4.024 | 5.043 |
| 40 | 1.041 | 2.013 | 4.013 | 5.025 |
| 80 | 1.021 | 2.007 | 4.007 | 5.019 |

The measured orders tend to $1$, $2$, $4$ and $5$ as $n$ grows. For small $n$ the next term of the error, of the size $h^{p+1}$, still matters. A measured order that does not settle near an integer is a sign of an error in the program, or of a field that is not smooth enough.

@fig:dep-order compares the three methods of Chapter 1 by their cost. The work of a method is the number of evaluations of $\mathbf{f}$: one per step for Euler's method, two for Heun's method and four for the Runge-Kutta method. In logarithmic scales the error against the work is a line of slope $-p$. For the pendulum on $[0, 10]$, the Runge-Kutta method with $1600$ evaluations is more accurate than Euler's method with $6400$ evaluations, by a factor of more than $10^5$. A method of high order costs more per step but less for a given accuracy, as long as the solution is smooth.

::: figure fig:dep-order {fig=n4-dep-order width=0.8}
The error at $t = 10$ for the pendulum $x' = v$, $v' = -\sin x$, $(x, v)(0) = (1, 0)$, against the number of evaluations of the field, both on logarithmic scales. The runs use $n = 100, 200, \dots, 6400$ steps. The lines of Euler's method, Heun's method and the Runge-Kutta method have the slopes $-1$, $-2$ and $-4$.
:::

::: check chk:dep-one-step
1. A method has the local error $Ch^3$. What is its order, and how does its global error change when $h$ is divided by $10$?
2. For Euler's method on $y' = -2y$, $y(0) = 1$, on $[0, 1]$ we may take $\Lambda = 2$, and $|y''| \le 4$ gives $C = 2$. Bound the global error at $t = 1$.
3. Why can a program measure the order of a method without knowing the exact solution?
:::
