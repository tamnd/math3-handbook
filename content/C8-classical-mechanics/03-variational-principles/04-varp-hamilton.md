---
title: Hamilton's principle
---

Let $(Q, L)$ be a Lagrangian system of Chapter 2, with $L$ smooth on $TQ$, or on $TQ \times J$ when it depends on the time. Its motions are the curves that satisfy Lagrange's equations in each chart. We now describe them with no chart [@arnold1989, §13], [@marsdenratiu1999, Chapter 8].

## The action

::: definition def:varp-action (Action functional)
The **action functional** of $(Q, L)$ gives each smooth curve $\gamma \colon [a, b] \to Q$ the number
$$ S(\gamma) = \int_a^b L(\gamma(t), \gamma'(t), t) \, dt , $$ {#eq:varp-action}
its action. A variation of $\gamma$ with fixed ends is a smooth map $(-\varepsilon, \varepsilon) \times [a, b] \to Q$, $(s, t) \mapsto \gamma_s(t)$, with $\gamma_0 = \gamma$, $\gamma_s(a) = \gamma(a)$ and $\gamma_s(b) = \gamma(b)$. The curve $\gamma$ is stationary for $S$ if $S(\gamma_s)$ has the derivative $0$ at $s = 0$ for each of them.
:::

::: lean def:varp-action
:::

For a natural system $L = T - U$. The action is the integral of the kinetic energy minus the potential energy, not of the total energy. The ends and the times $a$, $b$ stay fixed, and the varied curves need not have the energy of $\gamma$.

::: theorem thm:varp-hamilton-principle (Hamilton's principle) {lean="none: the proof joins variations in several charts along one curve on a manifold, which is not done in Lean"}
A smooth curve $\gamma \colon [a, b] \to Q$ is a motion of $(Q, L)$ if and only if it is stationary for the action.
:::

This is **Hamilton's principle**. When one chart contains the whole curve, it is @thm:varp-euler-lagrange. The general proof cuts $[a, b]$ into pieces, and you do it in @exr:varp-hamilton-principle. The statement names no chart. So a curve that satisfies Lagrange's equations in one family of charts satisfies them in every chart. This is a second proof of @thm:lagm-coordinate-free.

## Stationary is not least

For the oscillator $x'' = -x$ the Lagrangian is $L = \frac12 v^2 - \frac12 x^2$. Let $x$ be a motion on $[0, T]$, and let $h$ be $C^1$ with $h(0) = h(T) = 0$. Expand the square and integrate $x'h'$ by parts:
$$ S(x + h) = S(x) + \int_0^T (x'h' - xh) \, dt + \tfrac12 I(h) = S(x) + \tfrac12 I(h) , \qquad I(h) = \int_0^T (h'^2 - h^2) \, dt . $$ {#eq:varp-second-variation}
So the sign of $I$ decides whether the action of $x$ is least.

::: proposition prop:varp-short-minimum (The oscillator for short and long times)
Let $h$ run through the $C^1$ functions on $[0, T]$ with $h(0) = h(T) = 0$.

1. If $T < \pi$, then $I(h) \ge (1 - T^2/\pi^2)\int_0^T h'^2 \, dt$, and $I(h) > 0$ for $h \ne 0$. The motion is the only curve with the least action.
2. If $T = \pi$, then $I(h) \ge 0$, with equality exactly for $h = c\sin t$.
3. If $T > \pi$, then $I$ takes negative and positive values. The motion makes the action neither least nor greatest.
:::

::: lean prop:varp-short-minimum
:::

The proof is @exr:varp-short-minimum. The case $T = \pi$ is special in one more way. All motions with $x(0) = 0$ have $x(\pi) = 0$. So infinitely many motions join $0$ to $0$ in the time $\pi$, and no motion joins $0$ to $1$.

::: example ex:varp-oscillator (The times 1 and 4)
For $T$ not a multiple of $\pi$, the motion from $x(0) = 0$ to $x(T) = 1$ is $x = \sin t/\sin T$. Its action is $\frac12\int_0^T \cos 2t \, dt/\sin^2 T = \frac12\cot T$, that is $0.321046$ for $T = 1$ and $0.431846$ for $T = 4$. Take $h = \sin(\pi t/T)$. Then
$$ I(h) = \frac{T}{2} \Big( \frac{\pi^2}{T^2} - 1 \Big) . $$ {#eq:varp-second-variation-sine}
This is $4.434802$ for $T = 1$ and $-0.766299$ for $T = 4$. So for $T = 4$ the curve $x + h$ has the smaller action $0.431846 - 0.383150 = 0.048696$, as @fig:varp-action-oscillator shows.
:::

::: figure fig:varp-action-oscillator {fig=c8-varp-action-oscillator width=0.7}
The action of $x + sh$ for the oscillator, with $x = \sin t/\sin T$ and $h = \sin(\pi t/T)$. Both graphs have the slope $0$ at $s = 0$. The motion has the least action of the family for $T = 1$ and the greatest for $T = 4$.
:::

::: pitfall pit:varp-least-action (The name least action)
Hamilton's principle is often called the principle of least action. The action of a motion is stationary. It is least for the oscillator when the time is less than $\pi$, and not when the time is more. No theorem says that nature saves action.
:::

## The discrete action

Hamilton's principle also gives a numerical method. Let $L = \frac12 v^2 - U(q)$ on $\mathbb{R}$, and fix the ends $q(0) = q_a$ and $q(T) = q_b$. With $h = T/n$ and values $q_0 = q_a, q_1, \dots, q_n = q_b$, the discrete action is
$$ S_h(q_1, \dots, q_{n-1}) = \sum_{j=0}^{n-1} \Big( \frac{(q_{j+1} - q_j)^2}{2h} - h\,\frac{U(q_j) + U(q_{j+1})}{2} \Big) . $$ {#eq:varp-discrete-action}
It is a function of $n - 1$ numbers, and
$$ \frac{\partial S_h}{\partial q_j} = -\frac{q_{j+1} - 2q_j + q_{j-1}}{h} - h\,U'(q_j) . $$ {#eq:varp-discrete-gradient}
A zero of the gradient solves $(q_{j+1} - 2q_j + q_{j-1})/h^2 = -U'(q_j)$. This is Newton's equation with the second derivative replaced by a difference quotient. The Hessian of $S_h$ is tridiagonal, with $2/h - hU''(q_j)$ on the diagonal and $-1/h$ next to it. Newton's method solves one tridiagonal system in each round, by elimination as in @alg:bvp-tridiagonal.

::: algorithm alg:varp-discrete-action (A stationary point of the discrete action)
1. input: $U'$, $U''$, the ends $q_a$, $q_b$, the time $T > 0$, the number $n \ge 2$ of steps, a tolerance $\varepsilon > 0$
2. set $h = T/n$ and $q_j = q_a + (q_b - q_a)j/n$ for $0 \le j \le n$
3. repeat at most $50$ times:
4. $\quad$ for $j = 1, \dots, n - 1$: set $p_j = 2/h - hU''(q_j)$ and $r_j = (q_{j+1} - 2q_j + q_{j-1})/h + hU'(q_j)$; if $j > 1$, subtract $1/(h^2 p_{j-1})$ from $p_j$ and add $r_{j-1}/(h\,p_{j-1})$ to $r_j$; if $p_j = 0$, stop and report failure
5. $\quad$ set $d_n = 0$; for $j = n - 1, \dots, 1$: set $d_j = (r_j + d_{j+1}/h)/p_j$ and add $d_j$ to $q_j$
6. $\quad$ if $\max_j \lvert d_j \rvert \le \varepsilon$, return $q_0, \dots, q_n$
7. report failure
:::

The numbers $p_j$ are the pivots of the Hessian. If all are positive in the last round, the Hessian is positive definite (@thm:positive-definite-tests), and the point is close to a local minimum of $S_h$. The function `DiscretePath` returns the number of negative pivots with the values. Step 4 is this loop, with the arrays `p` and `r`.

```go file=examples/C8/variational/variational.go region=newton
neg := 0
for j := 1; j < n; j++ {
    p[j] = 2/h - h*d2U(q[j])
    r[j] = (q[j+1]-2*q[j]+q[j-1])/h + h*dU(q[j])
    if j > 1 {
        p[j] -= 1 / (h * h * p[j-1])
        r[j] += r[j-1] / (h * p[j-1])
    }
    if p[j] == 0 {
        return nil, 0, ErrPivot
    }
    if p[j] < 0 {
        neg++
    }
}
```

::: example ex:varp-discrete (The oscillator from 0 to 1)
For $U = \frac12 q^2$, $q_a = 0$ and $q_b = 1$, the largest error against $\sin t/\sin T$ is as follows.

| $T$ | $n$ | Largest error | Negative pivots |
| --- | --- | --- | --- |
| $1$ | $10$ | $6.58 \cdot 10^{-5}$ | $0$ |
| $1$ | $200$ | $1.65 \cdot 10^{-7}$ | $0$ |
| $4$ | $10$ | $3.58 \cdot 10^{-2}$ | $1$ |
| $4$ | $200$ | $9.05 \cdot 10^{-5}$ | $1$ |

With $20$ times as many steps the error falls by about $400$. For $T = 4$ the method finds the motion, which is not a minimum of the action. A method that only looks for smaller values of $S_h$ would not find it. @fig:varp-discrete shows a discrete path of the pendulum.
:::

::: figure fig:varp-discrete {fig=c8-varp-discrete width=0.7}
The pendulum $q'' = -\sin q$ with $q(0) = 0$ and $q(2) = 1$. The dots are the stationary point of the discrete action with $n = 10$, and the curve is the exact motion. The dashed segment is the first guess of step 2.
:::

::: check chk:varp-hamilton
1. A free point of mass $m$ on the line goes from $0$ to $d$ in the time $T$. Find the action of its motion, and show that it is the least one.
2. The oscillator can rest at $x = 0$ for the time $T = 4$. Give a curve with the same ends and a smaller action, and one with a larger action.
3. How does the action change when a constant $c$ is added to $U$? Which curves are now stationary?
:::
