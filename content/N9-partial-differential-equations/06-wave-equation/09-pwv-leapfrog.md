---
title: The leapfrog scheme
---

## The scheme

We compute the solution of $u_{tt} = c^2 u_{xx}$ on a grid. The letter $h$ is the initial speed in this chapter, so let $\delta > 0$ be the step in space and $\tau > 0$ the step in time. $U_j^k$ is the computed value at $x = j\delta$, $t = k\tau$. Replace both second derivatives by second differences:
$$ \frac{U_j^{k+1} - 2U_j^k + U_j^{k-1}}{\tau^2} = c^2 \, \frac{U_{j+1}^k - 2U_j^k + U_{j-1}^k}{\delta^2} . $$
With the [[courant-number|Courant number]] $\lambda = \frac{c\tau}{\delta}$ this is the *leapfrog scheme*
$$ U_j^{k+1} = 2U_j^k - U_j^{k-1} + \lambda^2 \big( U_{j+1}^k - 2U_j^k + U_{j-1}^k \big) . $$ {#eq:pwv-leapfrog}
The scheme needs two rows to start. The first is $U_j^0 = g(j\delta)$. For the second one Taylor's formula with $u_{tt} = c^2 u_{xx}$ at $t = 0$ gives
$$ U_j^1 = g(j\delta) + \tau h(j\delta) + \frac{\lambda^2}{2} \Big( g\big( (j+1)\delta \big) - 2g(j\delta) + g\big( (j-1)\delta \big) \Big) . $$ {#eq:pwv-leapfrog-start}
For $\lambda = 1$ this row is exact if $h = 0$, and otherwise has an error of the order $\delta^3$ for $h \in C^2$.

::: algorithm alg:pwv-leapfrog (Leapfrog scheme)
Input: the rows $U^0$ and $U^1$ with the indices $0, \dots, N$ and the same end values, the number $\lambda$ and a number $K \ge 1$. Output: the row $U^K$.

1. For $k = 1, \dots, K - 1$ compute $U_j^{k+1}$ from @eq:pwv-leapfrog for $0 < j < N$, and keep the two end values.
2. Return $U^K$.
:::

```go file=examples/N9/wave/wave.go region=leapfrog
// Leapfrog returns the row number steps >= 1 of the leapfrog scheme with
// the Courant number lambda, from the rows 0 and 1. These rows must have
// the same end values, which are kept.
func Leapfrog(u0, u1 []float64, lambda float64, steps int) []float64 {
    old := append([]float64(nil), u0...)
    now := append([]float64(nil), u1...)
    for ; steps > 1; steps-- {
        for j := 1; j < len(now)-1; j++ {
            old[j] = 2*now[j] - old[j]
        }
        for j := 1; j < len(now)-1; j++ {
            old[j] += lambda * lambda * (now[j+1] - 2*now[j] + now[j-1])
        }
        old, now = now, old
    }
    return now
}
```

## Exact at one, unstable above one

For a row $V = (V_j)_{j \in \mathbb{Z}}$ let $\lVert V \rVert = \big( \sum_j |V_j|^2 \big)^{1/2}$. We consider rows with a finite norm. The scheme with the Courant number $\lambda$ is called *stable* if there is a constant $C$ with
$$ \lVert U^k \rVert \le Ck \big( \lVert U^0 \rVert + \lVert U^1 \rVert \big) \qquad \text{for all } k \ge 1 \text{ and all rows } U^0, U^1 . $$ {#eq:pwv-stable}
A factor $k$ must be allowed. The scheme has the solution $U_j^k = k$, like $u = t$, and long waves of finite norm come close to it.

::: proposition prop:pwv-leapfrog (The leapfrog scheme on a line) {lean="none: this library has only one growing solution of the scheme, not the bound for its stability"}
Let $\lambda > 0$. Put $q = 1$ if $\lambda \le 1$, and $q = \big( \lambda + \sqrt{\lambda^2 - 1} \, \big)^2$ if $\lambda > 1$.

1. Let $\lambda = 1$, let $g$ and $h$ be continuous, and let $u$ be given by d'Alembert's formula. If $U_j^0 = g(j\delta)$ and $U_j^1 = u(j\delta, \tau)$ for all $j$, then $U_j^k = u(j\delta, k\tau)$ for all $j \in \mathbb{Z}$ and $k \ge 0$.
2. For all $k \ge 1$ and all rows, $\lVert U^k \rVert \le kq^{k-1} \big( \lVert U^0 \rVert + \lVert U^1 \rVert \big)$. So the scheme is stable for $\lambda \le 1$.
3. Let $\lambda > 1$. The scheme has the solution $U_j^k = (-1)^{j+k} q^k$. For each $q' < q$ there are rows $U^0 \ne 0$ and $U^1$ of finite norm with $\lVert U^k \rVert \ge (q')^k \lVert U^0 \rVert$ for all $k$. So the scheme is not stable, and $q$ is its growth rate.
:::

::: proof
*Part 1.* For $\lambda = 1$ the scheme says $U_j^{k+1} + U_j^{k-1} = U_{j+1}^k + U_{j-1}^k$. The four grid points are the corners of a parallelogram with $\alpha = \beta = \tau$, since $\delta = c\tau$. The function $u$ is a sum $F(x + ct) + G(x - ct)$ and satisfies the parallelogram rule @eq:pwv-parallelogram. So $u(j\delta, k\tau)$ obeys the scheme and has the same first two rows. The claim follows by induction on $k$.

*Part 2.* For a row $V$ let $\hat V(\theta) = \sum_j V_j e^{-ij\theta}$, a function in $L^2(-\pi, \pi)$. By Parseval's identity (@thm:ltwo-parseval-fejer), $\lVert V \rVert^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} |\hat V|^2 \, d\theta$. A shift of the row by one place multiplies $\hat V$ by $e^{\pm i\theta}$, and $e^{i\theta} - 2 + e^{-i\theta} = -4 \sin^2 \frac\theta2$. So the scheme becomes
$$ \hat U^{k+1} = 2p \, \hat U^k - \hat U^{k-1} , \qquad p(\theta) = 1 - 2\lambda^2 \sin^2 \tfrac\theta2 . $$
Let $z_1, z_2$ be the roots of $z^2 - 2pz + 1 = 0$, and let $S_k = \sum_{m=0}^{k-1} z_1^m z_2^{k-1-m}$ with $S_0 = 0$. Then $S_1 = 1$ and $S_{k+1} = 2pS_k - S_{k-1}$, since $z_1 + z_2 = 2p$ and $z_1 z_2 = 1$. By induction
$$ \hat U^k = S_k \hat U^1 - S_{k-1} \hat U^0 \qquad (k \ge 1) . $$ {#eq:pwv-leapfrog-solution}
How large are the roots? If $|p| \le 1$, they are $p \pm i\sqrt{1 - p^2}$, with the absolute value $1$. If $|p| > 1$, then $p < -1$. The larger absolute value is $|p| + \sqrt{p^2 - 1}$. It grows with $|p|$, so it is largest at $\theta = \pi$, where $|p| = 2\lambda^2 - 1$ and
$$ 2\lambda^2 - 1 + \sqrt{(2\lambda^2 - 1)^2 - 1} = 2\lambda^2 - 1 + 2\lambda \sqrt{\lambda^2 - 1} = \big( \lambda + \sqrt{\lambda^2 - 1} \, \big)^2 . $$
For $\lambda \le 1$ we have $-1 \le p \le 1$ for all $\theta$. So $|z_1|, |z_2| \le q$ in all cases. Hence $|S_k| \le kq^{k-1}$ and $|S_{k-1}| \le kq^{k-1}$, and part 2 follows from @eq:pwv-leapfrog-solution and Parseval's identity.

*Part 3.* At $\theta = \pi$ the root of the absolute value $q$ is negative. So $U_j^k = (-1)^j (-q)^k$ solves the scheme, which one also checks directly. Its norm is not finite. For the second claim let $1 < q' < q$, and let $z(\theta)$ be the root of larger absolute value. It is continuous near $\theta = \pi$. So there is an $\varepsilon > 0$ with $|z(\theta)| \ge q'$ for $\pi - \varepsilon \le |\theta| \le \pi$. Let $\hat U^0 = 1$ at these $\theta$ and $0$ elsewhere, and $\hat U^1 = z\hat U^0$. The Fourier coefficients of these functions are rows of finite norm. By the recursion $\hat U^k = z^k \hat U^0$, and Parseval's identity gives the claim.
:::

::: example ex:pwv-courant (A Courant number five percent too large)
For $\lambda = 1.05$ we have $\lambda^2 - 1 = 0.1025$ and $q = (1.05 + 0.32016)^2 = 1.8773$. Rounding errors of the size $10^{-16}$ contain the pattern $(-1)^j$. After $59$ steps the factor $q^k$ is larger than $10^{16}$. In @fig:pwv-leapfrog the data have a stronger part of this kind, and the pattern shows after $18$ steps.
:::

::: figure fig:pwv-leapfrog {fig=n9-pwv-leapfrog width=0.95}
Rows of the leapfrog scheme after $18$ steps for $c = 1$, $\delta = 0.1$, $g(x) = \max(0, 1 - x^2)^3$, $h = 0$ and the start @eq:pwv-leapfrog-start. (a) For $\lambda = 1$ the dots lie on the exact solution. (b) For $\lambda = 1.05$ the values run from $-3.0$ to $3.0$, on another scale. The thin curves are the exact solution at the times $1.8$ and $1.89$.
:::

There is a reason that needs no computation. The value $U_j^k$ uses the data at the grid points with $|x - j\delta| \le k\delta = \frac{ct}{\lambda}$, where $t = k\tau$. The domain of dependence of the exact value has the radius $ct$. For $\lambda > 1$ the scheme does not see all of it. A change of the data that it does not see changes the solution but not the computed value. So the computed values cannot converge to the solution for all data as $\delta \to 0$. Courant, Friedrichs and Lewy found this argument in 1928 [@courant1928].

For $\lambda \le 1$ and smooth solutions the error is of the order $\delta^2$. The errors of the two second differences are $\frac{\tau^2}{12} u_{tttt}$ and $\frac{c^2\delta^2}{12} u_{xxxx}$. They cancel for $\lambda = 1$, since $u_{tttt} = c^4 u_{xxxx}$. @exr:pwv-order measures both facts. On a grid in $\mathbb{R}^n$ with the same step $\delta$ in all directions the condition becomes $\lambda \le \frac{1}{\sqrt n}$.

::: check chk:pwv-leapfrog
1. Let $\lambda = 1$, $h = 0$, and let $g$ be $1$ at one grid point and $0$ at the others. Compute the rows $U^1$, $U^2$ and $U^3$.
2. Compute the growth rate $q$ for $\lambda = 2$.
3. For $\lambda \le 1$, what does @eq:pwv-stable say about the effect of an error of norm $10^{-16}$ in $U^1$ after $1000$ steps?
:::
