---
title: Runge-Kutta methods
---

Heun's method reaches order 2 with two values of $f$ per step and no derivatives of $f$. A Runge-Kutta method evaluates $f$ at several points inside the step, the stages, and combines the slopes so that the step agrees with the Taylor polynomial of the solution to a high power of $h$.

## Stages and the tableau

::: definition def:osm-runge-kutta (Runge-Kutta method)
Let $s \ge 1$, and let $A = (a_{ij})$ be an $s \times s$ matrix and $b, c \in \mathbb{R}^{s}$. The **Runge-Kutta method** with $s$ stages and these coefficients makes the step
$$ k_i = f\Big( t_n + c_i h, \; y_n + h \sum_{j = 1}^{s} a_{ij} k_j \Big) \quad (i = 1, \dots, s) , \qquad y_{n + 1} = y_n + h \sum_{i = 1}^{s} b_i k_i . $$ {#eq:osm-runge-kutta}
The method is [explicit]{.idx} if $a_{ij} = 0$ for $j \ge i$, and [implicit]{.idx} otherwise. The point $Y_i = y_n + h \sum_j a_{ij} k_j$ is the [stage value]{.idx} $i$, and $k_i$ is the slope at it.
:::

::: lean def:osm-runge-kutta
:::

In an explicit method $k_1 = f(t_n, y_n)$, and each $k_i$ uses only $k_1, \dots, k_{i - 1}$, so the slopes are computed one after the other. An implicit method needs to solve a system for $k_1, \dots, k_s$; @sec:osm-implicit treats the simplest cases. We always assume $c_i = \sum_j a_{ij}$: the time $t_n + c_i h$ of a stage matches the step from $y_n$ to $Y_i$.

The coefficients are written in a **Butcher tableau**:
$$ \begin{array}{c|ccc} c_1 & a_{11} & \cdots & a_{1s} \\ \vdots & \vdots & & \vdots \\ c_s & a_{s1} & \cdots & a_{ss} \\ \hline & b_1 & \cdots & b_s \end{array} \qquad\qquad \begin{array}{c|cccc} 0 & & & & \\ \frac{1}{2} & \frac{1}{2} & & & \\ \frac{1}{2} & 0 & \frac{1}{2} & & \\ 1 & 0 & 0 & 1 & \\ \hline & \frac{1}{6} & \frac{1}{3} & \frac{1}{3} & \frac{1}{6} \end{array} $$ {#eq:osm-tableau}
For explicit methods the zeros on and above the diagonal are left out. Euler's method is the tableau with $s = 1$, $c_1 = 0$, $a_{11} = 0$, $b_1 = 1$. Heun's method has $c = (0, 1)$, $a_{21} = 1$ and $b = (\frac{1}{2}, \frac{1}{2})$. The [midpoint method]{.idx} has $c = (0, \frac{1}{2})$, $a_{21} = \frac{1}{2}$ and $b = (0, 1)$: it makes a half Euler step and then a full step with the slope at the half step.

The tableau on the right of @eq:osm-tableau is the **classical Runge-Kutta method**, or RK4, of Kutta [@kutta1901]:
$$ \begin{aligned} k_1 &= f(t_n, y_n), & k_2 &= f(t_n + \tfrac{1}{2} h, y_n + \tfrac{1}{2} h k_1), \\ k_3 &= f(t_n + \tfrac{1}{2} h, y_n + \tfrac{1}{2} h k_2), & k_4 &= f(t_n + h, y_n + h k_3), \end{aligned} \qquad y_{n + 1} = y_n + \frac{h}{6} (k_1 + 2 k_2 + 2 k_3 + k_4) . $$ {#eq:osm-rk4}

```go file=examples/C1/ode/ode.go region=rk4
k1 := f(t, y)
k2 := f(t+h/2, axpy(y, h/2, k1))
k3 := f(t+h/2, axpy(y, h/2, k2))
k4 := f(t+h, axpy(y, h, k3))
z := make([]float64, len(y))
for i := range y {
    z[i] = y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])
}
return z
```

For $f$ that does not depend on $y$, the step is $y_n + \frac{h}{6} (g(t_n) + 4 g(t_n + \frac{1}{2} h) + g(t_n + h))$, Simpson's rule for $\int g$. Example: @fig:osm-stages shows one step with $h = 1$ for $y' = t - y^{2}$, $y(0) = 1$. The slopes are $k_1 = -1$; $k_2 = f(\frac{1}{2}, 0.5) = 0.25$; $k_3 = f(\frac{1}{2}, 1.125) = -0.765625$; $k_4 = f(1, 0.234375) = 0.9450684$. Their weighted mean is $-0.1810303$, so $y_1 = 0.8189697$, against $y(1) = 0.8333834$. Even with this large step the error is $0.014$.

::: figure fig:osm-stages {fig=c1-osm-stages width=0.8}
One step of the classical Runge-Kutta method with $h = 1$ for $y' = t - y^{2}$ from $y(0) = 1$, on the direction field. The four stage points with their slopes $k_1, \dots, k_4$ (short segments), and the step from $y_0 = 1$ along the weighted mean $(k_1 + 2 k_2 + 2 k_3 + k_4)/6$ to $y_1 = 0.819$. The solution (accent) reaches $0.833$.
:::

A program for any explicit tableau computes the stage values row by row.

```go file=examples/C1/ode/ode.go region=explicit-rk
s := len(T.B)
k := make([][]float64, s)
for i := 0; i < s; i++ {
    yi := append([]float64(nil), y...) // the stage value Y_i
    for j := 0; j < i; j++ {
        for m := range yi {
            yi[m] += h * T.A[i][j] * k[j][m]
        }
    }
    k[i] = f(t+T.C[i]*h, yi) // the slope k_i = f(t + c_i h, Y_i)
}
z := append([]float64(nil), y...)
for i := 0; i < s; i++ {
    for m := range z {
        z[m] += h * T.B[i] * k[i][m]
    }
}
return z
```

If $f$ is Lipschitz with the constant $L$, the slopes of an explicit method are Lipschitz functions of $y_n$, by induction over $i$. So the increment function $\Phi = \sum_i b_i k_i$ is Lipschitz, with a constant that tends to $L \sum_i \lvert b_i \rvert$ as $h \to 0$, and @thm:osm-convergence applies.

## The order conditions

::: theorem thm:osm-order-conditions (Order conditions) {lean="none: the proof compares Taylor expansions in h of the method and of the solution up to order 4, and it is long"}
Let an explicit Runge-Kutta method satisfy $c_i = \sum_j a_{ij}$ for all $i$. It has order at least 1, 2 or 3 for all $f$ with enough continuous derivatives if and only if the conditions in the first one, two or four rows hold:
$$ \begin{aligned} &\textstyle \sum_i b_i = 1 , \\ &\textstyle \sum_i b_i c_i = \frac{1}{2} , \\ &\textstyle \sum_i b_i c_i^{2} = \frac{1}{3} , \qquad \sum_{i, j} b_i a_{ij} c_j = \frac{1}{6} , \\ &\textstyle \sum_i b_i c_i^{3} = \frac{1}{4} , \quad \sum_{i, j} b_i c_i a_{ij} c_j = \frac{1}{8} , \quad \sum_{i, j} b_i a_{ij} c_j^{2} = \frac{1}{12} , \quad \sum_{i, j, k} b_i a_{ij} a_{jk} c_k = \frac{1}{24} . \end{aligned} $$ {#eq:osm-order-conditions}
It has order at least 4 if and only if all eight conditions hold.
:::

::: proof
We prove the statements up to order 3; the case of order 4 is the same computation one step further [@hairer1993, Section II.2]. With the extra component $t$ of @sec:osm-ivp, and $c_i = \sum_j a_{ij}$, the method gives the same values for the autonomous system as for the original one. So let $y' = f(y)$. Write $f$, $f' = \partial f / \partial y$ and $f''$ (a bilinear map) at $y = y(t_n)$, and start the step from $y_n = y(t_n)$.

*The solution.* From $y' = f(y)$ we get $y'' = f' f$ and $y''' = f''(f, f) + f' f' f$, so
$$ y(t_n + h) = y + h f + \tfrac{1}{2} h^{2} f' f + \tfrac{1}{6} h^{3} \big( f''(f, f) + f' f' f \big) + O(h^{4}) . $$
*The method.* Each slope is $k_j = f + O(h)$, so $Y_i - y = h c_i f + O(h^{2})$, and then $k_j = f + h c_j f' f + O(h^{2})$. Put this into $Y_i - y = h \sum_j a_{ij} k_j$:
$$ Y_i - y = h c_i f + h^{2} \Big( \sum_j a_{ij} c_j \Big) f' f + O(h^{3}) . $$
Taylor's theorem for $f$ at $y$ gives $k_i = f + f'(Y_i - y) + \frac{1}{2} f''(Y_i - y, Y_i - y) + O(h^{3})$, that is,
$$ k_i = f + h c_i f' f + h^{2} \Big( \sum_j a_{ij} c_j \Big) f' f' f + \tfrac{1}{2} h^{2} c_i^{2} f''(f, f) + O(h^{3}) . $$
So $y_{n + 1} = y + h \sum_i b_i k_i$ equals
$$ y + h \Big( \sum_i b_i \Big) f + h^{2} \Big( \sum_i b_i c_i \Big) f' f + h^{3} \Big( \sum_{i, j} b_i a_{ij} c_j \Big) f' f' f + \tfrac{1}{2} h^{3} \Big( \sum_i b_i c_i^{2} \Big) f''(f, f) + O(h^{4}) . $$
If the conditions of the first rows hold, the terms agree with those of $y(t_n + h)$ up to the power $h^{p}$, and $\tau_{n + 1} = O(h^{p + 1})$.

*Necessity.* For $y' = k t^{k - 1}$ the step from $y(t_n)$, with $t_n = 0$, adds $h \sum_i b_i k (c_i h)^{k - 1}$, and the solution adds $h^{k}$. So $\tau_{n + 1} = h^{k} (1 - k \sum_i b_i c_i^{k - 1})$, and order $p \ge k$ forces $\sum_i b_i c_i^{k - 1} = 1/k$. For $y' = y$ the vector of the slopes $k_1, \dots, k_s$ is $(I - hA)^{-1} \mathbf{1} \, y_n$, where $\mathbf{1}$ is the vector of ones, so
$$ y_{n + 1} = \big( 1 + h b^{\mathsf T} \mathbf{1} + h^{2} b^{\mathsf T} A \mathbf{1} + h^{3} b^{\mathsf T} A^{2} \mathbf{1} + \dots \big) y_n , $$
and the solution gives $e^{h} y_n$. With $A \mathbf{1} = c$, order 3 forces $b^{\mathsf T} A c = \sum_{i, j} b_i a_{ij} c_j = \frac{1}{6}$.
:::

The four conditions of order 4 come from the four new terms of $y''''$: $f'''(f, f, f)$, $f''(f' f, f)$, $f' f''(f, f)$ and $f' f' f' f$. Each such term is an [elementary differential]{.idx} and matches a [rooted tree]{.idx}. Butcher found the general rule: the method has order $p$ if and only if one condition holds for each rooted tree with at most $p$ vertices [@butcher1963]. The numbers of conditions for the orders 1 to 8 are $1, 2, 4, 8, 17, 37, 85, 200$. @exr:osm-rooted-trees works out this rule.

Example: Heun's method of order 3 has $c = (0, \frac{1}{3}, \frac{2}{3})$, $a_{21} = \frac{1}{3}$, $a_{32} = \frac{2}{3}$ and $b = (\frac{1}{4}, 0, \frac{3}{4})$. The conditions hold: $\frac{1}{4} + \frac{3}{4} = 1$, $\frac{3}{4} \cdot \frac{2}{3} = \frac{1}{2}$, $\frac{3}{4} \cdot \frac{4}{9} = \frac{1}{3}$ and $b_3 a_{32} c_2 = \frac{3}{4} \cdot \frac{2}{3} \cdot \frac{1}{3} = \frac{1}{6}$.

::: theorem thm:osm-rk4-order (The classical method has order 4) {lean="none: the proof compares Taylor expansions in h of the method and of the solution up to order 4, and it is long"}
The classical Runge-Kutta method @eq:osm-rk4 has order 4.
:::

::: proof
Here $c = (0, \frac{1}{2}, \frac{1}{2}, 1)$ and $b = (\frac{1}{6}, \frac{1}{3}, \frac{1}{3}, \frac{1}{6})$. The vector $A c$ has the entries $(A c)_i = \sum_j a_{ij} c_j$, that is $(0, 0, \frac{1}{4}, \frac{1}{2})$. In the same way $A c^{2} = (0, 0, \frac{1}{8}, \frac{1}{4})$ and $A A c = (0, 0, 0, \frac{1}{4})$. Now check @eq:osm-order-conditions:
$$ \begin{gathered} \textstyle \sum b_i = 1, \quad \sum b_i c_i = \frac{1}{6} + \frac{1}{6} + \frac{1}{6} = \frac{1}{2}, \quad \sum b_i c_i^{2} = \frac{1}{12} + \frac{1}{12} + \frac{1}{6} = \frac{1}{3}, \\ \textstyle b^{\mathsf T} A c = \frac{1}{12} + \frac{1}{12} = \frac{1}{6}, \quad \sum b_i c_i^{3} = \frac{1}{24} + \frac{1}{24} + \frac{1}{6} = \frac{1}{4}, \quad \sum b_i c_i (A c)_i = \frac{1}{24} + \frac{1}{12} = \frac{1}{8}, \\ \textstyle b^{\mathsf T} A c^{2} = \frac{1}{24} + \frac{1}{24} = \frac{1}{12}, \quad b^{\mathsf T} A A c = \frac{1}{24} . \end{gathered} $$
All eight conditions hold, so by @thm:osm-order-conditions the order is at least 4. On $y' = y$ the step multiplies by $1 + h + \frac{1}{2} h^{2} + \frac{1}{6} h^{3} + \frac{1}{24} h^{4}$, which differs from $e^{h}$ in the term $h^{5}$, so the order is exactly 4.
:::

## How many stages

::: proposition prop:osm-butcher-barrier (Butcher barriers) {lean="none: the proof needs Butcher's theory of rooted trees for the order conditions, which Mathlib does not have"}
An explicit Runge-Kutta method with $s$ stages has order at most $s$. For $p \ge 5$, an explicit method of order $p$ needs at least $p + 1$ stages [@butcher1964].
:::

The proof of the first statement is @exr:osm-stage-barrier: on $y' = y$ the step multiplies $y_n$ by a polynomial in $h$ of degree at most $s$. Up to order 4 the order can equal the number of stages, which makes RK4 a good bargain. Order 5 needs 6 stages, and orders 7 and 8 need 9 and 11 stages [@butcher2016].

To check the order of a program, compute the errors $e(h)$ at a fixed time for a sequence of steps $h, h/2, h/4, \dots$. If $e(h) \approx C h^{p}$, then $\log_2 (e(h) / e(h/2)) \approx p$. @fig:osm-order-check does this for six methods on $y' = y \cos t$.

::: figure fig:osm-order-check {fig=c1-osm-order-check width=0.8}
The error at $t = 2$ for $y' = y \cos t$, $y(0) = 1$ against the number of steps $n = 10, 20, \dots, 320$, on logarithmic scales. The methods are Euler's method and the implicit Euler method (order 1), Heun's method and the trapezoidal method (order 2), Heun's method of order 3 and the classical Runge-Kutta method. The measured orders from the last two steps are $1.00$, $1.00$, $2.00$, $2.00$, $2.96$ and $4.00$.
:::

::: pitfall pit:osm-order-smooth
The order is a statement for smooth $f$ and small $h$. If $f$ or one of its first few derivatives jumps inside the interval, for example at a switch in a model, the measured order drops, often to 1 or 2. A program should then stop and restart at the jump.
:::

::: check chk:osm-runge-kutta
1. Write the Butcher tableau of the midpoint method and check the conditions of order 2.
2. Does the tableau with $c = (0, 1)$, $a_{21} = 1$, $b = (1, 0)$ have order 2?
3. Errors $4.1 \cdot 10^{-6}$ and $2.6 \cdot 10^{-7}$ are measured with $h$ and $h/2$. What order do they suggest?
:::
