---
title: One-step methods
---

[[euler-method|Euler's method]] (@def:euler-method) follows the slope at the current point: $y_{n + 1} = y_n + h f(t_n, y_n)$. Heun's method (@alg:heun-method) first makes an Euler step and then steps with the mean of two slopes. Both compute $y_{n + 1}$ from $t_n$, $y_n$ and $h$ only. This is the common form of all methods in this chapter.

## The general form

::: definition def:osm-one-step (One-step method)
Let $h > 0$ and $t_n = t_0 + nh$. A **one-step method** for @eq:osm-ivp computes $y_1, y_2, \dots$ from $y_0$ by
$$ y_{n + 1} = y_n + h \, \Phi(t_n, y_n; h) , $$ {#eq:osm-one-step}
with an [increment function]{.idx} $\Phi : [t_0, T] \times \mathbb{R}^{n} \times (0, h_0] \to \mathbb{R}^{n}$ that is built from $f$. The value $y_n$ is the approximation to $y(t_n)$.
:::

For Euler's method $\Phi(t, y; h) = f(t, y)$. For Heun's method
$$ \Phi(t, y; h) = \tfrac{1}{2} \big( f(t, y) + f(t + h, y + h f(t, y)) \big) . $$
The program makes steps with any such method. It computes $t_n$ as $t_0 + nh$ and not as a running sum, so that rounding errors in $t$ do not pile up.

```go file=examples/C1/ode/ode.go region=solve
t := t0 + float64(k)*h // t_k = t_0 + k h, not a running sum
ys = append(ys, step(f, t, ys[k], h))
```

```go file=examples/C1/ode/ode.go region=euler
return axpy(y, h, f(t, y)) // y_{n+1} = y_n + h f(t_n, y_n)
```

The same code solves a system in $\mathbb{R}^{n}$: $y$ is a slice, and $f$ returns a new slice.

## Local and global error

The error of a method has two parts, as N1 saw for Euler's method. Each step makes a new error, because the step does not follow the solution exactly. And each step carries the earlier errors on, because it starts from $y_n$ and not from $y(t_n)$. The first part is measured by putting the solution into the method.

::: definition def:osm-local-error (Local truncation error)
Let $y$ be the solution of @eq:osm-ivp. The **local truncation error** of the method @eq:osm-one-step at step $n + 1$ is
$$ \tau_{n + 1} = y(t_{n + 1}) - y(t_n) - h \, \Phi(t_n, y(t_n); h) . $$ {#eq:osm-local-error}
The **global error** at step $n$ is $e_n = y(t_n) - y_n$.
:::

So $\tau_{n + 1}$ is the error of one step that starts on the solution. Some books divide it by $h$; we do not. For Euler's method Taylor's theorem gives $\tau_{n + 1} = \frac{1}{2} h^{2} y''(\xi)$ in the scalar case, as in the proof of @prop:euler-method-error. For a system the same holds for each component, with its own point $\xi$, so $\lvert \tau_{n + 1} \rvert \le \frac{1}{2} h^{2} \max \lvert y'' \rvert$ in the max norm.

@fig:osm-local-global shows how the two parts combine for Euler's method on $y' = y$ with four steps of $h = 0.25$. Through each point $(t_n, y_n)$ runs a solution of the equation, $y_n e^{t - t_n}$. The step from $y_n$ misses this solution by the local error $y_n (e^{h} - 1 - h)$. The solution through the new point then carries this jump to $t = 1$, and the jump grows by $e^{1 - t_{n + 1}}$ on the way. The four carried jumps are $0.072$, $0.070$, $0.068$ and $0.066$, and their sum is the global error $e - 1.25^{4} = 0.277$.

::: figure fig:osm-local-global {fig=c1-osm-local-global width=0.8}
Euler's method for $y' = y$, $y(0) = 1$ with $h = 0.25$. Through each Euler point runs the solution of the equation from that point (grey). At $t_{n + 1}$ the Euler point lies below it by the local error, and the grey curve carries this jump to $t = 1$. The global error $e - y_4 = 0.277$ is the sum of the four carried jumps.
:::

::: definition def:osm-consistent (Consistent method)
The method @eq:osm-one-step is a **consistent method** for @eq:osm-ivp if $\Phi(t, y; 0) = f(t, y)$ for all $t$ and $y$, where $\Phi(t, y; 0)$ is the limit of $\Phi(t, y; h)$ as $h \to 0$.
:::

::: definition def:osm-order (Order of a method)
The method @eq:osm-one-step has order $p \ge 1$ if for every $f$ with enough continuous derivatives there are $C$ and $h_0 > 0$ with
$$ \lvert \tau_{n + 1} \rvert \le C h^{p + 1} \quad \text{for all } 0 < h \le h_0 \text{ and all } n \text{ with } t_{n + 1} \le T . $$ {#eq:osm-order}
:::

The largest such $p$ is the **order of the method**. The local error has the power $p + 1$, one more than the order. The reason is that about $(T - t_0)/h$ local errors add up to the global error, and the global error will be of size $h^{p}$. Euler's method has order 1, and Heun's method has order 2.

::: proposition prop:osm-consistent-order-one (Consistency and order one)
Let the solution $y$ of @eq:osm-ivp have a bounded second derivative on $[t_0, T]$, and let $\lvert \Phi(t, z; h) - \Phi(t, z; 0) \rvert \le M h$ for all $t$, $z$ and $h$. If the method is consistent, it has order at least 1. Conversely, if $\tau_{n + 1} / h \to 0$ as $h \to 0$ for every solution of every start value, uniformly in $n$, then the method is consistent.
:::

::: proof
By Taylor's theorem for each component, $y(t + h) = y(t) + h f(t, y(t)) + r$ with $\lvert r \rvert \le \frac{1}{2} K h^{2}$, where $K$ bounds $\lvert y'' \rvert$. So
$$ \tau_{n + 1} = h \big( f(t_n, y(t_n)) - \Phi(t_n, y(t_n); 0) \big) + h \big( \Phi(t_n, y(t_n); 0) - \Phi(t_n, y(t_n); h) \big) + r . $$
If the method is consistent, the first term is zero, and $\lvert \tau_{n + 1} \rvert \le (M + \frac{1}{2} K) h^{2}$. Conversely, the last two terms divided by $h$ tend to 0. If $\tau_{n + 1} / h \to 0$, the first term divided by $h$ tends to 0 too. Take any $(t, z)$ and the solution with $y(t) = z$, started at $t$. Then the first term at $n = 0$ is $h (f(t, z) - \Phi(t, z; 0))$, so $f(t, z) = \Phi(t, z; 0)$.
:::

## Convergence

The global error obeys a recursion. Subtract @eq:osm-one-step from @eq:osm-local-error:
$$ e_{n + 1} = e_n + h \big( \Phi(t_n, y(t_n); h) - \Phi(t_n, y_n; h) \big) + \tau_{n + 1} . $$ {#eq:osm-error-recursion}
If $\Phi$ is Lipschitz in $y$ with the constant $\Lambda$, then $\lvert e_{n + 1} \rvert \le (1 + h \Lambda) \lvert e_n \rvert + \lvert \tau_{n + 1} \rvert$. The next lemma solves this inequality.

::: lemma lem:osm-discrete-gronwall (Discrete Gronwall lemma)
Let $a_0, a_1, \dots$ be numbers $\ge 0$, and let $h, \Lambda > 0$ and $\delta \ge 0$ with $a_{n + 1} \le (1 + h \Lambda) a_n + \delta$ for all $n$. Then
$$ a_n \le e^{n h \Lambda} a_0 + \frac{\delta}{h \Lambda} \big( e^{n h \Lambda} - 1 \big) . $$ {#eq:osm-gronwall}
:::

::: proof
By induction on $n$, $a_n \le (1 + h \Lambda)^{n} a_0 + \delta \sum_{j = 0}^{n - 1} (1 + h \Lambda)^{j}$. The geometric sum is $((1 + h \Lambda)^{n} - 1) / (h \Lambda)$, and $1 + h \Lambda \le e^{h \Lambda}$.
:::

This is the **discrete Gronwall lemma**, the counterpart of Grönwall's inequality (@thm:gronwall) for sequences. The factor $e^{n h \Lambda} = e^{\Lambda (t_n - t_0)}$ is the same as in @eq:osm-growth.

::: theorem thm:osm-convergence (Convergence of one-step methods)
Let the method @eq:osm-one-step have order $p$, with $\lvert \tau_{n + 1} \rvert \le C h^{p + 1}$ for $0 < h \le h_0$. Let $\Phi$ be Lipschitz in $y$: $\lvert \Phi(t, y; h) - \Phi(t, z; h) \rvert \le \Lambda \lvert y - z \rvert$ for all $t \in [t_0, T]$, $y, z \in \mathbb{R}^{n}$ and $0 < h \le h_0$. Then for $t_n \le T$
$$ \lvert y(t_n) - y_n \rvert \le e^{\Lambda (t_n - t_0)} \lvert y(t_0) - y_0 \rvert + \frac{C h^{p}}{\Lambda} \big( e^{\Lambda (t_n - t_0)} - 1 \big) . $$ {#eq:osm-convergence}
:::

::: proof
Take norms in @eq:osm-error-recursion and use the Lipschitz condition: $\lvert e_{n + 1} \rvert \le (1 + h \Lambda) \lvert e_n \rvert + C h^{p + 1}$. @lem:osm-discrete-gronwall with $\delta = C h^{p + 1}$ gives @eq:osm-convergence, since $\delta / (h \Lambda) = C h^{p} / \Lambda$ and $n h = t_n - t_0$.
:::

A method is a **convergent method** if $\max_{t_n \le T} \lvert y(t_n) - y_n \rvert \to 0$ as $h \to 0$ and $y_0 \to y(t_0)$, for every $f$ with enough continuous derivatives. By @thm:osm-convergence a consistent method with a Lipschitz increment function converges, and the global error of a method of order $p$ is $O(h^{p})$. For Euler's method $\Phi = f$, so $\Lambda = L$, and with $C = \frac{1}{2} K$ the theorem gives the bound @eq:ode-euler-bound of N1. For Heun's method $\Phi$ is Lipschitz with $\Lambda = L (1 + \frac{1}{2} h L)$ (@exr:osm-heun-tableau).

The bound is often far too large. @fig:osm-gronwall compares it with the true error of Euler's method for $y' = y \cos t$, $y(0) = 1$, whose solution is $e^{\sin t}$. Here $L = 1$ and $\lvert y'' \rvert \le e$. The error stays below $0.05$ and is $0.01$ at $t = 10$, while the bound grows like $e^{t}$ to $300$. The bound assumes that each difference grows like $e^{L t}$. Here differences between solutions grow and shrink in turn, because $\cos t$ changes its sign.

::: figure fig:osm-gronwall {fig=c1-osm-gronwall width=0.8}
Euler's method with $h = 0.01$ for $y' = y \cos t$, $y(0) = 1$. The true error $\lvert y(t_n) - y_n \rvert$ (accent) and the bound $(K h / 2L)(e^{L t_n} - 1)$ of @thm:osm-convergence with $K = e$ and $L = 1$ (black), on a logarithmic scale. The error stays below $0.05$, and the bound reaches $300$ at $t = 10$.
:::

The theorem is still the right tool. It shows that the order of the local error decides the order of the global error, and it needs no special property of $f$. For a problem whose solutions draw together, such as $y' = -50 y$, the factor $e^{L t}$ is a gross overestimate, and Chapter 12 gives better bounds.

## Rounding errors

In floating point arithmetic each step adds a rounding error of a few units of the [[unit-roundoff|unit roundoff]] $u$ times $\lvert y_n \rvert$. These errors are carried on like local truncation errors. So the bound @eq:osm-convergence holds with $C h^{p + 1}$ replaced by $C h^{p + 1} + c u$, and the error at $T$ is of size
$$ \frac{e^{\Lambda (T - t_0)} - 1}{\Lambda} \Big( C h^{p} + \frac{c u}{h} \Big) . $$ {#eq:osm-rounding}
The first term falls with $h$, and the second term grows. Their sum is smallest near $h = (c u / (p C))^{1/(p + 1)}$. For a method of high order and double precision this step is small, about $10^{-3}$ for the classical Runge-Kutta method on a smooth problem, and at that step the error is already near $10^{-14}$. So rounding matters little in double precision, unless the step is tiny for another reason.

@fig:osm-rounding confirms this. In double precision the error of the classical Runge-Kutta method for $y' = y \cos t$ falls with the slope 4 to $10^{-14}$ at $h = 10^{-3}$, and then stays below $5 \cdot 10^{-14}$ down to $h = 10^{-6}$. The rounding errors of a million steps partly cancel, and their sum is far smaller than $10^{6} u = 10^{-10}$. In single precision, with $u = 6 \cdot 10^{-8}$, the error stops falling near $10^{-7}$ at $h \approx 10^{-2}$, and it grows to about $10^{-3}$ at $h = 10^{-6}$. There each step adds an increment of size $10^{-6}$ to a value of size 1, and the increment keeps only about one digit of its own.

::: figure fig:osm-rounding {fig=c1-osm-rounding width=0.8}
The error at $t = 1$ of the classical Runge-Kutta method for $y' = y \cos t$, $y(0) = 1$, against the step $h$ from $10^{-1}$ to $10^{-6}$, in double precision (accent) and in single precision (black). The double precision error falls with the slope 4 to about $10^{-14}$ and stays there. The single precision error is smallest, about $5 \cdot 10^{-8}$, near $h = 10^{-2}$, and grows for smaller steps.
:::

::: pitfall pit:osm-tiny-steps
A smaller step does not always give a smaller error. Below the step where the two terms of @eq:osm-rounding meet, more steps only add rounding errors and cost. In single precision, or with a method of low order and a long time interval, this step is not small. A method of higher order reaches the same accuracy with fewer steps and so with less rounding.
:::

::: check chk:osm-one-step
1. Show that the midpoint method $y_{n + 1} = y_n + h f(t_n + \frac{1}{2} h, y_n + \frac{1}{2} h f(t_n, y_n))$ is consistent.
2. A method of order 3 has the error $10^{-4}$ at $T$ with $h = 0.1$. Estimate the error with $h = 0.05$.
3. The numbers $a_n \ge 0$ satisfy $a_{n + 1} \le 1.01 a_n + 10^{-6}$ and $a_0 = 0$. Bound $a_{100}$.
:::
