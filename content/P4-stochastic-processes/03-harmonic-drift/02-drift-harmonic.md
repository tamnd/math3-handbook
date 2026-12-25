---
title: Harmonic functions of a chain
---

Throughout the chapter $P$ is a transition matrix on a countable set $S$, with the laws $\mathbb{P}_x$ and the hitting times $\tau_A$ of @sec:cmc-hitting. For a function $f$ on $S$ we write $Pf(x) = \sum_y P(x, y) f(y)$, the mean of $f$ after one step from $x$.

::: definition def:drift-harmonic (Harmonic function of a chain)
Let $D \subseteq S$. A function $f : S \to \mathbb{R}$ is harmonic on $D$ if $\sum_y P(x, y) |f(y)| < \infty$ and $Pf(x) = f(x)$ for each $x \in D$. If $D = S$, then $f$ is a **harmonic function of a chain** with the matrix $P$.
:::

::: lean def:drift-harmonic
:::

For the simple random walk on $\mathbb{Z}^d$ the condition says that $f(x)$ is the mean of the values of $f$ at the $2d$ neighbours of $x$. A [[harmonic-function|harmonic function]] on an open set of $\mathbb{R}^d$ is equal to its mean over each small ball in the set, and this explains the name.

P3 showed what such functions do along a path. If $f$ is bounded and harmonic on $S$, then $f(X_n)$ is a martingale (@prop:mkv-chain-martingale). If $f$ is bounded and harmonic off a set $A$, then $f(X_{n \wedge \tau_A})$ is a martingale. If also $\tau_A < \infty$ almost surely, then $f(x) = \mathbb{E}_x[f(X_{\tau_A})]$ (@prop:mkv-harmonic-hitting).

::: example ex:drift-two-ends (A walk between two ends)
A walk on $\{0, \ldots, 20\}$ steps up with the probability $p$ and down with $1 - p$, and it stops at $0$ and $20$. The function $f(x) = \mathbb{P}_x(\tau_{20} < \tau_0)$ is harmonic on $\{1, \ldots, 19\}$, with $f(0) = 0$ and $f(20) = 1$. For $p = \frac12$ this gives $f(x) = x/20$. For $p = 0.6$ and $r = (1 - p)/p = \frac23$ it gives $f(x) = (1 - r^x)/(1 - r^{20})$, by the gambler's ruin of P1. @fig:drift-harmonic shows both.
:::

::: figure fig:drift-harmonic {fig=p4-drift-harmonic width=1.0}
The probability to reach $20$ before $0$ from $x$, for the walk of @ex:drift-two-ends. For $p = \frac12$ each value is the mean of its two neighbours. For $p = 0.6$ the ring lies $0.6$ of the way up the dashed chord from $f(2)$ to $f(4)$, and it has the height $f(3)$.
:::

On an infinite set the equations often have many solutions, and the chain may miss $A$. The right solution is then the smallest one.

## The minimal solution

Let $A \subseteq S$. Each step before the time $\tau_A$ costs $c(X_k)$, and the arrival in $A$ costs $\varphi(X_{\tau_A})$. The mean total cost is
$$ u(x) = \mathbb{E}_x\Big[ \sum_{k < \tau_A} c(X_k) + \varphi(X_{\tau_A}) \mathbf{1}_{\{\tau_A < \infty\}} \Big] \in [0, \infty] . $$ {#eq:drift-cost}

::: theorem thm:drift-minimal-solution (The minimal nonnegative solution) {lean="none: this library has the minimal solution, but not its value as a mean cost"}
Let $A \subseteq S$, and let $c : S \setminus A \to [0, \infty)$ and $\varphi : A \to [0, \infty)$. The function $u$ of @eq:drift-cost satisfies
$$ u = \varphi \ \text{on } A , \qquad u = c + Pu \ \text{on } S \setminus A . $$ {#eq:drift-system}
If $w : S \to [0, \infty]$ satisfies $w \ge \varphi$ on $A$ and $w \ge c + Pw$ on $S \setminus A$, then $w \ge u$ on $S$.
:::

::: proof
Plan: cut the cost off at the time $n$, and compare step by step.

For $x \in A$ we have $\tau_A = 0$ and $u(x) = \varphi(x)$. Let $x \notin A$. Under $\mathbb{P}_x$ the cost is $c(x)$ plus the cost of the path from the time $1$ on. By the Markov property at the time $1$, the mean of the second part is $\sum_y P(x, y) u(y) = Pu(x)$. This proves @eq:drift-system.

Let $u_n(x)$ be the mean cost before the time $n$,
$$ u_n(x) = \mathbb{E}_x\Big[ \sum_{k < \min(\tau_A, n)} c(X_k) + \varphi(X_{\tau_A}) \mathbf{1}_{\{\tau_A < n\}} \Big] . $$
Then $u_0 = 0$. The same step as above gives $u_{n+1} = \varphi$ on $A$ and $u_{n+1} = c + Pu_n$ off $A$. Now $w \ge 0 = u_0$. If $w \ge u_n$, then $w \ge \varphi = u_{n+1}$ on $A$ and $w \ge c + Pw \ge c + Pu_n = u_{n+1}$ off $A$. So $w \ge u_n$ for each $n$, by induction. As $n \to \infty$ the costs increase to the full cost, so $u_n \uparrow u$ by monotone convergence, and $w \ge u$.
:::

So $u$ is the **minimal nonnegative solution** of the system @eq:drift-system, among all solutions with values in $[0, \infty]$. Two cases come back again and again. With $c = 0$ and $\varphi = 1$ the function $u$ is the hitting probability $h(x) = \mathbb{P}_x(\tau_A < \infty)$. With $c = 1$ and $\varphi = 0$ it is the mean hitting time $\mathbb{E}_x[\tau_A]$. P1 proved these two cases for solutions of the system (@thm:first-step-analysis). We shall need the last sentence of the theorem, where $w$ satisfies only the inequalities.

::: example ex:drift-walk-minimal (The walk on the natural numbers)
A walk on $\mathbb{N}$ steps up with the probability $p$ and down with $q = 1 - p$. We ask for $h(x) = \mathbb{P}_x(\tau_0 < \infty)$. The system is $h(0) = 1$ and $h(x) = p h(x + 1) + q h(x - 1)$ for $x \ge 1$. With $r = q/p \ne 1$ its solutions are $h(x) = 1 - B + B r^x$ for the real numbers $B$.

If $p > \frac12$, then $r < 1$. The solution is nonnegative exactly when $B \le 1$, and $B = 1$ gives the smallest one: $h(x) = r^x$ (@fig:drift-minimal). For $p = 0.6$ the walk from $5$ ever hits $0$ with the probability $(\frac23)^5 \approx 0.1317$. If $p < \frac12$, then $r > 1$, and the solution is nonnegative only for $B \ge 0$. The smallest one is $h = 1$. For $p = \frac12$ the solutions are $1 + Bx$, and again $h = 1$.

The system does not use what the walk does at $0$. So the walk that stays at $0$ for ever and the reflected walk @eq:cmc-reflected-walk have the same $h$. The reflected walk with $p = 0.6$ returns to $0$ with the probability $q + p h(1) = 0.4 + 0.6 \cdot \frac23 = 0.8$.
:::

::: figure fig:drift-minimal {fig=p4-drift-minimal width=1.0}
Four solutions $1 - B + B(\frac23)^x$ of the system for hitting $0$, for the walk with $p = 0.6$. The hitting probability is the one with $B = 1$, the smallest solution that is nowhere negative. The dashed solution with $B = 1.3$ is smaller, but it falls below $0$.
:::

## Computing the minimal solution

Let the chain move on $\mathbb{N}$ by steps of $1$, up with the probability $p_x$ and down with $1 - p_x$ from each $x \ge 1$, with $0 < p_x < 1$. We cut the system at a state $N$ and solve for $h_N(x) = \mathbb{P}_x(\tau_0 < \tau_N)$, with $h_N(0) = 1$ and $h_N(N) = 0$. This is a finite system with a unique solution. The chain leaves $\{1, \ldots, N - 1\}$ almost surely, so for $x \le N$ the strong Markov property at $\tau_N$ gives
$$ h(x) = h_N(x) + \big(1 - h_N(x)\big) h(N) . $$
Let $\psi \ge 0$ satisfy $\psi(0) \ge 1$ and $P\psi \le \psi$ on $\{1, 2, \ldots\}$. By @thm:drift-minimal-solution, $h(N) \le \psi(N)$. So
$$ h_N(x) \le h(x) \le h_N(x) + \big(1 - h_N(x)\big) \psi(N) . $$ {#eq:drift-truncation}

::: algorithm alg:drift-hitting (Hitting probabilities on a truncated state space)
```go file=examples/P4/drift/drift.go region=hitting
// HitZero returns h[x] = P_x(tau_0 < tau_N) for x = 0, ..., N, for a chain on {0, 1, 2, ...} that steps from x >= 1
// up with the probability up(x) and down with the probability 1 - up(x), 0 < up(x) < 1. It solves h[0] = 1, h[N] = 0,
// and h[x] = up(x) h[x+1] + (1 - up(x)) h[x-1] by elimination: h[x] = a[x] h[x+1] + b[x], with a[0] = 0 and b[0] = 1.
// The probability to hit 0 from x lies between h[x] and h[x] + (1 - h[x]) psi(N), for each function psi >= 0 with
// psi(0) >= 1 that satisfies up(x) psi(x+1) + (1 - up(x)) psi(x-1) <= psi(x) at each x >= 1.
func HitZero(up func(x int) float64, N int) []float64 {
    a, b := make([]float64, N+1), make([]float64, N+1)
    b[0] = 1
    for x := 1; x < N; x++ {
        p, q := up(x), 1-up(x)
        a[x] = p / (1 - q*a[x-1])
        b[x] = q * b[x-1] / (1 - q*a[x-1])
    }
    h := make([]float64, N+1)
    for x := N - 1; x >= 0; x-- {
        h[x] = a[x]*h[x+1] + b[x]
    }
    return h
}
```
:::

::: lean alg:drift-hitting
:::

For the walk with $p = 0.6$ the function $\psi(x) = 0.8^x$ is allowed, since $0.6 \cdot 0.8 + 0.4 / 0.8 = 0.98 \le 1$. With $N = 20$, `HitZero` and @eq:drift-truncation place $h(5)$ between $0.13142$ and $0.14145$. With $N = 60$ the two bounds differ by less than $1.4 \cdot 10^{-6}$.

::: pitfall pit:drift-boundary (The boundary value at the cut)
Suppose that we set $h_N(N) = 1$ in place of $0$. Then the cut system has the solution $h_N = 1$ for each $N$, and a larger $N$ does not repair it. The program would compute the probability to hit $0$ or $N$. The minimal solution is the limit from the value $0$ at the cut.
:::

::: check chk:drift-harmonic
1. For the simple random walk on $\mathbb{Z}^2$, is $f(x) = x_1 x_2$ harmonic? Is $f(x) = x_1^2$?
2. In @ex:drift-walk-minimal let $p = 0.75$. Find $h(2)$, and the probability that the reflected walk returns to $0$.
3. Which cost functions $c$ and $\varphi$ give the mean number of visits to a state $y \notin A$ before $\tau_A$?
:::
