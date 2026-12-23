---
title: Schemes that keep an energy
---

A difference scheme that has an energy of its own cannot let errors grow without control. We look at one scheme for heat and one for waves, both on $(0, 1)$ with the value $0$ at the ends. Let $\delta = \frac1N$ be the step in space, $\tau$ the step in time, and $U_j^k$ the computed value at $x = j\delta$, $t = k\tau$, with $U_0^k = U_N^k = 0$. For rows $V$ and $W$ with $V_0 = V_N = W_0 = W_N = 0$ put
$$ \langle V, W \rangle = \delta \sum_{j=1}^{N-1} V_j W_j , \qquad (AV)_j = V_{j+1} - 2V_j + V_{j-1} , \qquad (DV)_j = V_{j+1} - V_j . $$
Let $\lVert V \rVert = \langle V, V \rangle^{1/2}$. Summation by parts gives, with $\lVert DV \rVert^2 = \delta \sum_{j=0}^{N-1} (DV)_j^2$ and the same sum for the product,
$$ \langle AV, W \rangle = -\langle DV, DW \rangle . $$ {#eq:pne-sum-parts}

## The Crank-Nicolson scheme

Let $\mu = \frac{\tau}{\delta^2}$. The explicit scheme takes the second difference at the old time and the implicit scheme at the new time (@alg:pht-schemes). The **Crank-Nicolson scheme** takes the mean of both [@cranknicolson1947]:
$$ U^{k+1} - U^k = \frac\mu2 \big( A U^{k+1} + A U^k \big) . $$ {#eq:pne-crank}

::: proposition prop:pne-crank (The norm falls for every step) {lean="none: needs the invertibility of the Crank-Nicolson matrix and Taylor bounds for the scheme, a long computation not done here"}
1. For every $\mu > 0$ and every row $U^k$ equation @eq:pne-crank has exactly one solution $U^{k+1}$. It satisfies
$$ \lVert U^{k+1} \rVert^2 = \lVert U^k \rVert^2 - \frac\mu2 \, \lVert D (U^{k+1} + U^k) \rVert^2 , $$ {#eq:pne-crank-energy}
and $\lVert U^{k+1} \rVert < \lVert U^k \rVert$ if $U^k \ne 0$.
2. Let $u$ solve $u_t = u_{xx}$ with $u = 0$ at $x = 0$ and $x = 1$. Let the derivatives of $u$ in $t$ up to the order $3$ and in $x$ up to the order $4$ be continuous on $[0, 1] \times [0, T]$, with $|u_{ttt}|, |u_{xxxx}| \le M$. If $U_j^0 = u(j\delta, 0)$ and $u^k$ is the row of the values $u(j\delta, k\tau)$, then $\lVert U^k - u^k \rVert \le \frac{M}{12} \, k\tau \, (\tau^2 + \delta^2)$ for $k\tau \le T$.
:::

::: proof
*Part 1.* If $V = \frac\mu2 AV$, then $\lVert V \rVert^2 = -\frac\mu2 \lVert DV \rVert^2 \le 0$, so $V = 0$. Hence the square linear system for $U^{k+1}$ has exactly one solution. The product of @eq:pne-crank with $W = U^{k+1} + U^k$ is @eq:pne-crank-energy. If $DW = 0$, then $W = 0$. Then $U^{k+1} = -U^k$, and @eq:pne-crank gives $-2U^k = 0$.

*Part 2.* The error of the trapezoid rule is $\frac{u^{k+1} - u^k}{\tau} = \frac12 (u_t^{k+1} + u_t^k) + \varrho$ with $|\varrho| \le \frac{\tau^2}{12} M$, and $u_t = u_{xx}$ differs from its second difference by at most $\frac{\delta^2}{12} M$. So $e^k = U^k - u^k$ satisfies @eq:pne-crank up to a term $\tau r$ with $|r_j| \le \frac{M}{12} (\tau^2 + \delta^2)$. The product with $e^{k+1} + e^k$ gives
$$ \lVert e^{k+1} \rVert^2 - \lVert e^k \rVert^2 \le \tau \langle r, e^{k+1} + e^k \rangle \le \tau \lVert r \rVert \big( \lVert e^{k+1} \rVert + \lVert e^k \rVert \big) , $$
so $\lVert e^{k+1} \rVert \le \lVert e^k \rVert + \tau \lVert r \rVert$. Since $e^0 = 0$, the claim follows.
:::

Equation @eq:pne-crank says $U^{k+1} - \frac\mu2 A U^{k+1} = U^k + \frac\mu2 A U^k$. So one step is an explicit step and then an implicit step, both with $\frac\mu2$.

::: algorithm alg:pne-crank (Crank-Nicolson scheme)
Input: the row $U^0$, the number $\mu$ and the count of the steps. Output: the row after these steps. In each step do one explicit and then one implicit step of @alg:pht-schemes, both with $\lambda = \frac\mu2$.
:::

```go file=examples/N9/energy/energy.go region=crank
// CrankNicolson does the given number of steps of the Crank-Nicolson scheme
// with mu = tau/delta^2, and keeps the two end values.
func CrankNicolson(u []float64, mu float64, steps int) []float64 {
    for ; steps > 0; steps-- {
        u = heat.Implicit(heat.Explicit(u, mu/2, 1), mu/2, 1)
    }
    return u
}
```

The gain is the order $\tau^2$. For the start $\sin \pi x$, with $\tau = \delta$ and at $t = 0.2$, the largest error is $2.14 \cdot 10^{-2}$, $5.08 \cdot 10^{-3}$, $1.25 \cdot 10^{-3}$, $3.13 \cdot 10^{-4}$ for $N = 10, 20, 40, 80$. Each doubling of $N$ divides it by about $4$. For the implicit scheme it is only about $2$.

The norm is not everything. For $\mu \le 1$ both half steps satisfy the maximum principle (@prop:pht-explicit, @prop:pht-implicit), so the Crank-Nicolson scheme does too. For large $\mu$ it does not, as @fig:pne-crank shows. The reason is in the modes: the row $\sin(m\pi j\delta)$ gets the factor $\frac{1 - 2\mu s}{1 + 2\mu s}$ with $s = \sin^2 \frac{m\pi\delta}{2}$. For $s$ near $1$ and large $\mu$ it is close to $-1$. A rough part of the start changes its sign in each step and dies slowly.

::: figure fig:pne-crank {fig=n9-pne-crank width=0.95}
Two steps with $N = 20$ and $\mu = 10$, for the start $1$ at the three grid points $0.45$, $0.5$, $0.55$ and $0$ elsewhere. (a) The explicit scheme gives values from $-280$ to $281$. (b) The Crank-Nicolson scheme gives values from $-0.12$ to $0.42$. Its norm falls from $0.387$ to $0.180$, but negative values appear. The thin line is the exact solution at $t = 0.05$ for the start $1$ on $0.425 < x < 0.575$ and $0$ elsewhere.
:::

## The energy of leapfrog

For $u_{tt} = c^2 u_{xx}$ the leapfrog scheme @eq:pwv-leapfrog reads $U^{k+1} - 2U^k + U^{k-1} = \lambda^2 A U^k$ with the Courant number $\lambda = \frac{c\tau}{\delta}$. Its energy belongs to two rows at a time:
$$ E^{k+1/2} = \frac12 \Big\lVert \frac{U^{k+1} - U^k}{\tau} \Big\rVert^2 + \frac{c^2}{2\delta^2} \, \langle D U^{k+1} , D U^k \rangle . $$ {#eq:pne-leapfrog-energy}

::: proposition prop:pne-leapfrog (Leapfrog keeps an energy) {lean="none: needs the summation by parts for the leapfrog scheme with the boundary values, a long computation not done here"}
1. For each $\lambda > 0$ the energy $E^{k+1/2}$ of a solution of the leapfrog scheme does not depend on $k$.
2. With the mean $M^k = \frac12 (U^{k+1} + U^k)$
$$ E^{k+1/2} \ge \frac{1 - \lambda^2}{2} \Big\lVert \frac{U^{k+1} - U^k}{\tau} \Big\rVert^2 + \frac{c^2}{2\delta^2} \lVert D M^k \rVert^2 . $$ {#eq:pne-leapfrog-positive}
So for $\lambda < 1$ the energy is positive, unless $U^k = U^{k+1} = 0$, and $\max_j |M_j^k| \le \frac{\sqrt{2E}}{c}$ for all $k$, with the constant value $E$ of the energy.
:::

::: proof
*Part 1.* Take the product of the scheme with $U^{k+1} - U^{k-1} = (U^{k+1} - U^k) + (U^k - U^{k-1})$ and divide by $2\tau^2$. By @eq:pne-sum-parts and $\frac{\lambda^2}{\tau^2} = \frac{c^2}{\delta^2}$ we get
$$ \frac{\lVert U^{k+1} - U^k \rVert^2 - \lVert U^k - U^{k-1} \rVert^2}{2\tau^2} = -\frac{c^2}{2\delta^2} \, \langle DU^k, DU^{k+1} - DU^{k-1} \rangle , $$
and this is $E^{k+1/2} = E^{k-1/2}$.

*Part 2.* Let $V = U^{k+1} - U^k$. Then $DU^{k+1}$ and $DU^k$ are $DM^k \pm \frac12 DV$, so their product is $\lVert DM^k \rVert^2 - \frac14 \lVert DV \rVert^2$. From $(V_{j+1} - V_j)^2 \le 2V_{j+1}^2 + 2V_j^2$ we get $\lVert DV \rVert^2 \le 4 \lVert V \rVert^2$. This gives @eq:pne-leapfrog-positive. If the right side is $0$, then $V = 0$ and $M^k = 0$. Finally, by the Cauchy-Schwarz inequality $|M_j^k| \le \sum_i |(DM^k)_i| \le \frac1\delta \lVert DM^k \rVert \le \frac{\sqrt{2E}}{c}$.
:::

This is more than @prop:pwv-leapfrog says. There the bound @eq:pwv-stable grows like $k$. Here, between fixed ends and with $\lambda < 1$, the means of two rows stay bounded for all time.

::: algorithm alg:pne-energy (Energy of leapfrog)
Input: the rows $U^k$ and $U^{k+1}$ and the numbers $c$, $\delta$, $\tau$. Output: the energy $E^{k+1/2}$. Add $\big( \frac{U_j^{k+1} - U_j^k}{\tau} \big)^2 + \frac{c^2}{\delta^2} (DU^{k+1})_j (DU^k)_j$ for $j = 0, \dots, N - 1$, and multiply the sum by $\frac\delta2$.
:::

```go file=examples/N9/energy/energy.go region=energy
// Energy returns the discrete energy of two rows of the leapfrog scheme.
func Energy(old, now []float64, c, delta, tau float64) float64 {
    sum := 0.0
    for j := 0; j < len(now)-1; j++ {
        v := (now[j] - old[j]) / tau
        sum += v*v + c*c/(delta*delta)*(now[j+1]-now[j])*(old[j+1]-old[j])
    }
    return delta / 2 * sum
}
```

For the plucked string with $N = 100$, $\lambda = 0.9$ and the start @eq:pwv-leapfrog-start the energy is $2.637867$ in $10^5$ steps, and it changes by less than $10^{-12}$. The string itself has the energy $\frac83 = 2.667$. If this number moves in your program, there is a mistake in the code.

::: check chk:pne-schemes
1. Show that $\lVert D U^k \rVert$ also does not grow in the Crank-Nicolson scheme. Multiply @eq:pne-crank by $U^{k+1} - U^k$.
2. For $\mu = 10$ and $N = 20$ compute the factor of the mode $m = 19$.
3. For $N = 2$ the leapfrog scheme has one unknown $U_1^k$. For which $\lambda$ is its energy positive for all rows that are not zero?
:::
