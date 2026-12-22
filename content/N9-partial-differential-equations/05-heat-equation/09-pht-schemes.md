---
title: Computing the solution
---

## An explicit scheme

For a rod with cold ends there is no simple integral, so we compute on a grid. The problem is
$$ u_t = u_{xx} \ \text{ on } (0, 1) \times (0, T] , \qquad u(0, t) = u(1, t) = 0 , \qquad u(x, 0) = g(x) . $$ {#eq:pht-rod}
Let $h = \frac1N$ with $N \ge 2$ be the step in space and $\tau > 0$ the step in time. As in Chapter 2, $U_j^k$ is the computed value at the point $x = jh$ at the time $t_k = k\tau$. Here $0 \le j \le N$, $U_j^0 = g(jh)$ and $U_0^k = U_N^k = 0$. Replace $u_t$ by a difference quotient to the future and $u_{xx}$ by the second difference at the time $t_k$:
$$ \frac{U_j^{k+1} - U_j^k}{\tau} = \frac{U_{j-1}^k - 2U_j^k + U_{j+1}^k}{h^2} . $$
With the number $\lambda = \frac{\tau}{h^2}$ this is the *explicit scheme*
$$ U_j^{k+1} = \lambda U_{j-1}^k + (1 - 2\lambda) U_j^k + \lambda U_{j+1}^k , \qquad 0 < j < N . $$ {#eq:pht-explicit}
If $\lambda \le \frac12$, the new value is a weighted mean of three old values, with weights $\ge 0$ and the sum $1$. Then it lies between the smallest and the largest of them. This is a maximum principle for the scheme. If $\lambda > \frac12$, the weight $1 - 2\lambda$ is negative, and a hot point makes itself colder than its neighbors.

::: proposition prop:pht-explicit (The explicit scheme)
1. If $\lambda \le \frac12$, then all values satisfy $\min(0, \min_j U_j^0) \le U_j^k \le \max(0, \max_j U_j^0)$.
2. Let $u$ solve @eq:pht-rod, and let $u_t$, $u_{tt}$ and the derivatives of $u$ in $x$ up to the order $4$ be continuous on $[0, 1] \times [0, T]$, with $|u_{tt}| \le M$ and $|u_{xxxx}| \le M$. If $\lambda \le \frac12$, then
$$ \max_j \big| U_j^k - u(jh, t_k) \big| \le t_k M \Big( \frac\tau2 + \frac{h^2}{12} \Big) , \qquad t_k \le T . $$ {#eq:pht-scheme-error}
3. On the whole line, with $j \in \mathbb{Z}$, the scheme with the data $U_j^0 = (-1)^j$ gives $U_j^k = (1 - 4\lambda)^k (-1)^j$. For $\lambda > \frac12$ these values are unbounded as $k \to \infty$.
:::

@exr:pht-explicit asks for the proof. It follows the plan of every proof of this kind: the exact solution satisfies the scheme up to a small error in each step, and the maximum principle says that errors do not grow. So they add up to at most the number of the steps times the error of one step.

Since $u_{tt} = u_{xxxx}$, one bound $M$ serves for both. With $\tau = \lambda h^2$ the error is of the order $h^2$ in the maximum norm, for solutions that are smooth up to the start. Data with a jump need another estimate.

The condition
$$ \tau \le \frac{h^2}{2} $$ {#eq:pht-parabolic-condition}
belongs to one dimension of space. For the same scheme on a grid in $\mathbb{R}^n$ the weight of the middle point is $1 - 2n\lambda$, so the condition is $\tau \le \frac{h^2}{2n}$. It is much harder than the condition $b\tau \le h$ for the transport equation. If $h$ is divided by $10$, then $\tau$ must be divided by $100$. There is a reason. In one step the scheme carries information over one grid length. If $\tau$ were proportional to $h$, the scheme would have a finite speed for all $h$, but the equation has none. Courant, Friedrichs and Lewy treated the heat equation too in their paper of 1928 [@courant1928].

::: example ex:pht-schemes (Nearly the same step)
Take $N = 20$ and the start $1$ for $0.3 \le jh \le 0.7$ and $0$ elsewhere. After $20$ steps with $\lambda = 0.45$ the values lie between $0$ and $0.709$. With $\lambda = 0.55$ they lie between $-1.48$ and $2.73$, and after $40$ steps between $-68.8$ and $70.5$. @fig:pht-schemes shows both.

The fastest growing pattern on this grid is $\sin \frac{(N-1)j\pi}{N}$, which changes its sign at each step in $j$. The scheme multiplies it by $1 - 4\lambda \cos^2 \frac{\pi}{2N} = -1.1865$ in each step, and $1.1865^{20} = 30.6$. So part 3 of the proposition explains the picture.
:::

::: figure fig:pht-schemes {fig=n9-pht-schemes width=0.95}
The explicit scheme @eq:pht-explicit with $N = 20$ after $20$ steps, for the start $1$ on $0.3 \le x \le 0.7$ and $0$ elsewhere (thin line). (a) $\lambda = 0.45$. (b) $\lambda = 0.55$. The two pictures have different vertical scales.
:::

## An implicit scheme

The step in time becomes free if the second difference is taken at the new time $t_{k+1}$:
$$ -\lambda U_{j-1}^{k+1} + (1 + 2\lambda) U_j^{k+1} - \lambda U_{j+1}^{k+1} = U_j^k , \qquad 0 < j < N , $$ {#eq:pht-implicit}
with $U_0^{k+1} = U_N^{k+1} = 0$. This is the *implicit scheme*. Each step now asks for the solution of $N - 1$ linear equations.

::: proposition prop:pht-implicit (The implicit scheme)
For every $\lambda > 0$ the equations @eq:pht-implicit have exactly one solution, and parts 1 and 2 of @prop:pht-explicit hold for the implicit scheme, with the same bound @eq:pht-scheme-error.
:::

::: proof
Let $W_0, \dots, W_N$ be numbers with $W_0 = W_N = 0$ and
$$ -\lambda W_{j-1} + (1 + 2\lambda) W_j - \lambda W_{j+1} = r_j \qquad (0 < j < N) . $$
Let $W_i$ be the largest of the numbers $W_j$. If $0 < i < N$, then $(1 + 2\lambda) W_i = r_i + \lambda W_{i-1} + \lambda W_{i+1} \le r_i + 2\lambda W_i$, so $W_i \le r_i$. Hence
$$ \max_j W_j \le \max(0, \max_j r_j) , \qquad \max_j |W_j| \le \max_j |r_j| , $$ {#eq:pht-implicit-maximum}
where the second bound follows from the first one for $W$ and $-W$. If all $r_j = 0$, then $W = 0$. So the square linear system has only the solution $0$ for the right side $0$, and it has exactly one solution for each right side. The first bound for $W = U^{k+1}$, $r = U^k$, and the same for $-W$, gives part 1 by induction on $k$.

For the error let $u_j^k = u(jh, t_k)$. By Taylor's formula there are numbers $|\varrho_j| \le M \big( \frac\tau2 + \frac{h^2}{12} \big)$ with
$$ \frac{u_j^{k+1} - u_j^k}{\tau} = \frac{u_{j-1}^{k+1} - 2u_j^{k+1} + u_{j+1}^{k+1}}{h^2} + \varrho_j . $$
Indeed, the left side differs from $u_t(jh, t_{k+1})$ by at most $\frac\tau2 M$. The fraction on the right side differs from $u_{xx}(jh, t_{k+1})$ by at most $\frac{h^2}{12} M$ (@prop:hder-five-point has the same estimate). The error $E_j^k = U_j^k - u_j^k$ then satisfies @eq:pht-implicit with $E_j^k - \tau\varrho_j$ on the right side, and by @eq:pht-implicit-maximum
$$ \max_j |E_j^{k+1}| \le \max_j |E_j^k| + \tau M \Big( \frac\tau2 + \frac{h^2}{12} \Big) . $$
Since $E^0 = 0$, induction gives $\max_j |E_j^k| \le k\tau M\big( \frac\tau2 + \frac{h^2}{12} \big)$, and $k\tau = t_k$.
:::

The system @eq:pht-implicit has only three unknowns in each equation, so it is cheap to solve. Go from the left to the right and use each equation to write $U_j^{k+1}$ as $d_j + c_j U_{j+1}^{k+1}$. Then go back from the right, where $U_N^{k+1} = 0$. The work of one step is proportional to $N$, as for the explicit scheme.

::: algorithm alg:pht-schemes (Two schemes for the heat equation)
Input: the values $U_0, \dots, U_N$ at the start, $\lambda = \frac{\tau}{h^2}$ and the count of the steps. Output: the values after these steps. The end values do not change. Do in each step one of these two.

1. Explicit: replace all $U_j$ with $0 < j < N$ at the same time by $\lambda U_{j-1} + (1 - 2\lambda) U_j + \lambda U_{j+1}$.
2. Implicit: put $c_0 = 0$ and $d_0 = U_0$. For $j = 1, \dots, N - 1$ let $p = 1 + 2\lambda - \lambda c_{j-1}$, $c_j = \frac{\lambda}{p}$ and $d_j = \frac{U_j + \lambda d_{j-1}}{p}$. Then for $j = N - 1, \dots, 1$ replace $U_j$ by $d_j + c_j U_{j+1}$.
:::

```go file=examples/N9/heat/heat.go region=explicit
// Explicit does the given number of steps of the explicit scheme with
// lambda = tau/h^2, and keeps the two end values.
func Explicit(u []float64, lambda float64, steps int) []float64 {
    u = append([]float64(nil), u...)
    next := append([]float64(nil), u...)
    for ; steps > 0; steps-- {
        for j := 1; j < len(u)-1; j++ {
            next[j] = lambda*u[j-1] + (1-2*lambda)*u[j] + lambda*u[j+1]
        }
        u, next = next, u
    }
    return u
}
```

```go file=examples/N9/heat/heat.go region=implicit
// Implicit does the same with the implicit scheme. Each step solves the
// linear system by elimination from the left and substitution from the right.
func Implicit(u []float64, lambda float64, steps int) []float64 {
    u = append([]float64(nil), u...)
    n := len(u) - 1
    c := make([]float64, n)
    for ; steps > 0; steps-- {
        for j := 1; j < n; j++ {
            d := 1 + 2*lambda - lambda*c[j-1]
            c[j] = lambda / d
            u[j] = (u[j] + lambda*u[j-1]) / d
        }
        for j := n - 1; j > 0; j-- {
            u[j] += c[j] * u[j+1]
        }
    }
    return u
}
```

## Orders

Test both schemes with $g(x) = \sin \pi x$ and the solution $u = e^{-\pi^2 t} \sin \pi x$ at $t = 0.2$. Here $M = \pi^4$. The numbers are the largest errors over the grid points.

| $N$ | explicit, $\tau = 0.4 h^2$ | implicit, $\tau = 0.4 h^2$ | implicit, $\tau = h$ |
|---|---|---|---|
| $10$ | $3.18 \cdot 10^{-3}$ | $7.64 \cdot 10^{-3}$ | $1.17 \cdot 10^{-1}$ |
| $20$ | $7.91 \cdot 10^{-4}$ | $1.92 \cdot 10^{-3}$ | $6.26 \cdot 10^{-2}$ |
| $40$ | $1.97 \cdot 10^{-4}$ | $4.79 \cdot 10^{-4}$ | $3.25 \cdot 10^{-2}$ |
| $80$ | $4.93 \cdot 10^{-5}$ | $1.20 \cdot 10^{-4}$ | $1.66 \cdot 10^{-2}$ |

With $\tau = 0.4 h^2$ the errors fall by the factor $4$ when $h$ is halved: the order is $2$ in $h$. With $\tau = h$ the implicit scheme needs only $16$ steps for $N = 80$, in place of $3200$. It stays stable, but the error is of the order $\tau$, and it falls by a factor near $2$ only. For $N = 10$ and $\tau = 0.4h^2$ the bound @eq:pht-scheme-error is $5.5 \cdot 10^{-2}$, well above the true errors.

::: example ex:pht-sixth (A lucky step)
For the explicit scheme the two parts of the error have opposite signs. By Taylor's formula the error of one step, divided by $\tau$, is $\frac\tau2 u_{tt} - \frac{h^2}{12} u_{xxxx}$ plus smaller terms, and $u_{tt} = u_{xxxx}$. The two terms cancel if $\tau = \frac{h^2}{6}$. With $\lambda = \frac16$ the program finds the errors $4.99 \cdot 10^{-6}$, $3.10 \cdot 10^{-7}$, $1.93 \cdot 10^{-8}$ and $1.21 \cdot 10^{-9}$ for the same four $N$. The factor is now $16$, so the order is $4$ in $h$.
:::

::: check chk:pht-schemes
1. For which steps $\tau$ is the explicit scheme with $h = 0.01$ covered by @prop:pht-explicit? How many steps does it need up to $t = 1$?
2. Do one explicit step by hand with $N = 4$, $\lambda = \frac12$ and the start $0, 0, 1, 0, 0$. Then do one with $\lambda = 1$.
3. In the proof of @prop:pht-implicit, where is it used that the ends are at $0$?
:::
