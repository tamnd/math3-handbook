---
title: The resolvent kernel
---

In this section $k$ is continuous on $\Delta$, and $M$ is the largest value of $|k|$. For $g \in C[0, T]$ the equation $u = g + Ku$ has exactly one solution in $C[0, T]$. This is @thm:cmap-volterra, whose proof does not change for complex values. Now we want one kernel that gives the solution for every $g$, and uniqueness in $L^1(0, T)$.

Put $u = g + Ku$ into its own right side. This gives $u = g + Kg + K^2 u$, and then $u = g + Kg + K^2 g + K^3 u$. So we need the powers of $K$.

## Iterated kernels

For continuous functions $a$ and $b$ on $\Delta$ let
$$ (a \circ b)(t, s) = \int_s^t a(t, x) \, b(x, s) \, dx . $$ {#eq:volt-composition}

::: lemma lem:volt-composition (Composition of kernels) {lean="none: Mathlib has no composition of kernels on a triangle"}
Let $a, b, c$ be continuous on $\Delta$, and let $A, B$ be the operators with the kernels $a, b$. Then $a \circ b$ is continuous on $\Delta$, $(a \circ b) \circ c = a \circ (b \circ c)$, and $AB$ is the operator with the kernel $a \circ b$ on $L^1(0, T)$. An operator with a continuous kernel maps $L^1(0, T)$ into $C[0, T]$.
:::

::: proof
With $x = s + (t - s) \tau$,
$$ (a \circ b)(t, s) = (t - s) \int_0^1 a \big( t, s + (t - s) \tau \big) \, b \big( s + (t - s) \tau, s \big) \, d\tau . $$
The integrand is continuous on the compact set $\Delta \times [0, 1]$, so it is uniformly continuous, and the integral is a continuous function of $(t, s)$.

For the second claim, both sides at $(t, s)$ are the integral of $a(t, x) b(x, y) c(y, s)$ over the triangle $s \le y \le x \le t$, by Fubini's theorem. In the same way, for $u \in L^1(0, T)$,
$$ (ABu)(t) = \int_0^t a(t, x) \int_0^x b(x, s) u(s) \, ds \, dx = \int_0^t \Big( \int_s^t a(t, x) b(x, s) \, dx \Big) u(s) \, ds , $$
since the absolute value of the integrand is at most a constant times $|u(s)|$ on the bounded triangle $0 \le s \le x \le t$.

For the last claim, let $t' \to t$. The functions $s \mapsto a(t', s) u(s) \mathbf{1}_{\{s < t'\}}$ converge to $a(t, s) u(s) \mathbf{1}_{\{s < t\}}$ for each $s \ne t$, and they are bounded by a constant times $|u|$. So $(Au)(t') \to (Au)(t)$ by dominated convergence.
:::

::: definition def:volt-iterated (Iterated kernels) {lean="none: Mathlib has no name for these kernels"}
The **iterated kernels** of $k$ are $k_1 = k$ and $k_{n+1} = k \circ k_n$ for $n \ge 1$.
:::

By @lem:volt-composition, $k_n$ is the kernel of $K^n$, and $k_{n+1} = k_n \circ k$ as well.

::: theorem thm:volt-resolvent (The resolvent kernel) {lean="none: Mathlib has no Volterra equations"}
Let $k$ be continuous on $\Delta$ with $|k| \le M$.

1. For $(t, s) \in \Delta$ and $n \ge 1$,
$$ |k_n(t, s)| \le \frac{M^n (t - s)^{n-1}}{(n - 1)!} . $$ {#eq:volt-iterated-bound}
The series $r = \sum_{n=1}^\infty k_n$ converges uniformly on $\Delta$, its sum $r$ is continuous, $|r(t, s)| \le M e^{M(t - s)}$, and
$$ r = k + k \circ r = k + r \circ k . $$ {#eq:volt-resolvent}
2. Let $g \in C[0, T]$. The equation $u = g + Ku$ has exactly one solution in $C[0, T]$, and it is
$$ u(t) = g(t) + \int_0^t r(t, s) \, g(s) \, ds . $$ {#eq:volt-solution}
3. Let $g \in L^1(0, T)$. The equation $u = g + Ku$, as an equation in $L^1(0, T)$, has exactly one solution in $L^1(0, T)$. It is given by @eq:volt-solution for almost every $t$.
4. The function $r$ is the only continuous function on $\Delta$ with $r = k + k \circ r$.
:::

::: proof
*Part 1.* The bound holds for $n = 1$. If it holds for $n$, then
$$ |k_{n+1}(t, s)| \le \int_s^t M \cdot \frac{M^n (x - s)^{n-1}}{(n-1)!} \, dx = \frac{M^{n+1} (t - s)^n}{n!} . $$
So $|k_n| \le M^n T^{n-1} / (n-1)!$ on $\Delta$. These numbers have a finite sum, and the series converges uniformly. Its sum is continuous, and the sum of the bounds @eq:volt-iterated-bound is $M e^{M(t-s)}$. By the uniform convergence we may integrate term by term:
$$ k \circ r = \sum_{n=1}^\infty k \circ k_n = \sum_{n=1}^\infty k_{n+1} = r - k , $$
and in the same way $r \circ k = \sum k_n \circ k = r - k$.

*Parts 2 and 3.* Let $R$ be the operator with the kernel $r$. On $L^1(0, T)$ the operators $K$ and $R$ are bounded, since their kernels are bounded. By @lem:volt-composition, @eq:volt-resolvent says $R = K + KR = K + RK$. So
$$ (I - K)(I + R) = I + R - K - KR = I , \qquad (I + R)(I - K) = I + R - K - RK = I $$
on $L^1(0, T)$. Therefore $I - K$ is a bijection of $L^1(0, T)$, and its inverse is $I + R$. This is part 3. If $g$ is continuous, then $u = g + Rg$ is continuous by @lem:volt-composition. Two solutions in $C[0, T]$ are solutions in $L^1(0, T)$, so they are equal almost everywhere, and then everywhere. This is part 2.

*Part 4.* Let $r'$ be continuous with $r' = k + k \circ r'$, and fix $s \in [0, T)$. The function $d(t) = r'(t, s) - r(t, s)$ satisfies $d(t) = \int_s^t k(t, x) d(x) \, dx$ for $s \le t \le T$. This is a Volterra equation with $g = 0$ on $[s, T]$ in place of $[0, T]$, so $d = 0$ by part 2. At the remaining point $(T, T)$ we have $r' = r$ by continuity.
:::

::: definition def:volt-resolvent (Resolvent kernel) {lean="none: Mathlib has no Volterra equations"}
The function $r$ of @thm:volt-resolvent is the **resolvent kernel** of $k$.
:::

The theorem holds for every size of $k$. For an integral over a fixed interval, as in $u(x) - \lambda \int_0^1 k(x, y) u(y) \, dy = g(x)$, this is false. There some numbers $\lambda$ are characteristic values, and Chapter 2 is about them. A Volterra operator with a continuous kernel has none.

## Examples

@fig:volt-iterated shows the case $k = 1$.

::: figure fig:volt-iterated {fig=n24-volt-iterated width=0.72}
The iterated kernels $k_1, k_2, k_3$ for $k = 1$, as functions of $t - s$, and the resolvent kernel $r = e^{t - s}$ (dashed).
:::

::: example ex:volt-resolvents (Three resolvent kernels)
1. *Let $k = \lambda$ be constant.* The integration in part 1 of the proof is now exact: $k_n(t, s) = \lambda^n \frac{(t - s)^{n-1}}{(n-1)!}$. So $r(t, s) = \lambda e^{\lambda(t - s)}$.
2. *Let $k(t, s) = -(t - s)$.* Here $k_n(t, s) = (-1)^n \frac{(t - s)^{2n-1}}{(2n-1)!}$, by induction with $\int_0^y (y - x) \frac{x^{2n-1}}{(2n-1)!} \, dx = \frac{y^{2n+1}}{(2n+1)!}$. So $r(t, s) = -\sin(t - s)$. For $g = 1$ this gives $u(t) = 1 - \int_0^t \sin(t - s) \, ds = \cos t$, the solution of $u'' + u = 0$ with $u(0) = 1$ and $u'(0) = 0$.
3. *Let $k(t, s) = e^{t - s}$.* Since $e^{t - x} e^{x - s} = e^{t-s}$, the exponential comes out of each integral, and $k_n(t, s) = e^{t - s} \frac{(t - s)^{n-1}}{(n-1)!}$. So $r(t, s) = e^{2(t - s)}$. For $g = 1$ the solution is $u(t) = \frac12 (1 + e^{2t})$.
:::

Without a condition like $u \in L^1$, uniqueness is false.

::: pitfall pit:volt-not-integrable (A solution that is not integrable)
Let $k(t, s) = s^{t - s}$ for $0 < s \le t \le 1$, and $k(t, 0) = 0$. This kernel satisfies $0 \le k \le 1$. The function $u(t) = t^{t - 1}$ is positive for $t > 0$, and
$$ \int_0^t s^{t - s} \, s^{s - 1} \, ds = \int_0^t s^{t - 1} \, ds = \frac{t^t}{t} = u(t) \qquad (0 < t \le 1) . $$
So $u = Ku$, and $u \ne 0$. But $u(t)$ behaves like $\frac1t$ near 0, and $u$ is not in $L^1(0, 1)$. There the only solution of $u = Ku$ is 0. The kernel is not continuous at $(0, 0)$, but part 3 is true for each bounded measurable kernel. The proof needs only the bound @eq:volt-iterated-bound and Fubini's theorem.
:::

## A program

A program replaces the integral by a finite sum over the grid points $t_i = i d$ with the step $d = T/m$.

::: algorithm alg:volt-trapezoid (The trapezoid rule for an equation of the second kind)
**Input:** functions $g$ on $[0, T]$ and $k$ on $\Delta$, both continuous, and an integer $m \ge 1$ with $\frac d2 \max |k| < 1$.

**Output:** approximations $u_i$ of $u(t_i)$ for $i = 0, \dots, m$.

1. Let $u_0 = g(0)$.
2. For $i = 1, \dots, m$ let
$$ u_i = \frac{1}{1 - \frac d2 k(t_i, t_i)} \Big( g(t_i) + d \, \Big( \frac12 k(t_i, 0) u_0 + \sum_{j=1}^{i-1} k(t_i, t_j) u_j \Big) \Big) . $$
:::

Step 2 is the trapezoid rule for $\int_0^{t_i} k(t_i, s) u(s) \, ds$, solved for its last unknown $u_i$. So no system of equations must be solved, and the work is about $m^2/2$ values of $k$. The function `Solve` in the Go package `examples/N24/volterra` follows the algorithm line by line.

```go file=examples/N24/volterra/volterra.go region=solve
func Solve(g func(float64) float64, k Kernel, T float64, m int) []float64 {
    d := T / float64(m)
    u := make([]float64, m+1)
    u[0] = g(0)
    for i := 1; i <= m; i++ {
        t := float64(i) * d
        sum := k(t, 0) * u[0] / 2
        for j := 1; j < i; j++ {
            sum += k(t, float64(j)*d) * u[j]
        }
        u[i] = (g(t) + d*sum) / (1 - d*k(t, t)/2)
    }
    return u
}
```

Its last line in the loop is step 2, and `sum` is the inner bracket. For @eq:volt-airy the errors at $t = 1$ are $-1.95 \cdot 10^{-3}$, $-4.89 \cdot 10^{-4}$ and $-1.22 \cdot 10^{-4}$ for $m = 10, 20, 40$. If the step is halved, the error is divided by about 4.

::: check chk:volt-resolvent
1. Let $k(t, s) = b(s)$ with $b$ continuous. Compute $k_2$, and guess $k_n$. What is $r$?
2. Use $r = -\sin(t - s)$ to solve $u(t) = t - \int_0^t (t - s) u(s) \, ds$.
3. In the proof of part 3, where is it used that $k$ is 0 above the diagonal?
:::
