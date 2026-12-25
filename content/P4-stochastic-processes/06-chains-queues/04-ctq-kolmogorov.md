---
title: Forward and backward equations
---

For a finite set P3 found $P_t = e^{tQ}$ from the equations $P_t' = Q P_t$ and $P_t' = P_t Q$. On an infinite set the series $e^{tQ}$ may make no sense, because the entries of $Q^2$ can be infinite sums. The two equations survive, but the uniqueness of their solutions depends on explosion.

## The first jump {#sec:ctq-backward}

A family of nonnegative numbers $u_t(x, y)$ is a solution of the **Kolmogorov backward equation** if $u_0(x, y) = \mathbf{1}\{x = y\}$, each $t \mapsto u_t(x, y)$ is differentiable, and
$$ \frac{d}{dt} u_t(x, y) = \sum_{z \in S} q(x, z) \, u_t(z, y) \quad (t \ge 0) , $$ {#eq:ctq-backward}
where the sums converge. The equation looks at the start of the path (@fig:ctq-backward), and the column $y$ is fixed.

::: theorem thm:ctq-backward (Backward equation) {lean="none: the backward equations need the decomposition at the first jump in continuous time, which is not in Lean yet"}
The transition matrices $P_t$ of the minimal chain solve the backward equation @eq:ctq-backward. They are its minimal nonnegative solution: each nonnegative solution $u$ has $u_t(x, y) \ge P_t(x, y)$ for all $t$, $x$ and $y$.
:::

::: proof
Step 1. The chain from $x$ either has no jump up to $t$, or it has the first jump at a time $s \le t$ to a state $z$. After this jump it is a minimal chain from $z$. So
$$ P_t(x, y) = \mathbf{1}\{x = y\} e^{-q(x) t} + \int_0^t e^{-q(x) s} \sum_{z \ne x} q(x, z) P_{t-s}(z, y) \, ds , $$ {#eq:ctq-first-jump}
since the density of the first jump time is $q(x) e^{-q(x) s}$, and $q(x) \Pi(x, z) = q(x, z)$.

Step 2. Substitute $r = t - s$ and multiply by $e^{q(x) t}$:
$$ e^{q(x) t} P_t(x, y) = \mathbf{1}\{x = y\} + \int_0^t e^{q(x) r} \sum_{z \ne x} q(x, z) P_r(z, y) \, dr . $$
Each $P_r(z, y)$ is continuous in $r$ and at most $1$, and $\sum_{z \ne x} q(x, z) < \infty$. So the sum converges uniformly in $r$, and the integrand is continuous. We differentiate both sides, divide by $e^{q(x) t}$, and get @eq:ctq-backward.

Step 3. Let $u$ be a nonnegative solution. Then $f(t) = e^{q(x) t} u_t(x, y)$ has the derivative $f'(t) = e^{q(x) t} \sum_{z \ne x} q(x, z) u_t(z, y) \ge 0$. So $f$ is increasing. By Fatou's lemma for the difference quotients of $f$, $\int_0^t f'(r) \, dr \le f(t) - f(0)$. Undo the substitution of Step 2:
$$ u_t(x, y) \ge \mathbf{1}\{x = y\} e^{-q(x) t} + \int_0^t e^{-q(x) s} \sum_{z \ne x} q(x, z) u_{t-s}(z, y) \, ds . $$ {#eq:ctq-supersolution}

Step 4. Let $p^n_t(x, y) = \mathbb{P}_x(X_t = y, t < J_n)$ be the probability to be in $y$ after fewer than $n$ jumps. Then $p^0 = 0 \le u$. The argument of Step 1 gives @eq:ctq-first-jump with $p^{n+1}$ on the left and $p^n$ on the right. If $p^n \le u$, then @eq:ctq-supersolution gives $p^{n+1} \le u$. So $p^n \le u$ for all $n$. As $n \to \infty$, $p^n_t(x, y)$ increases to $\mathbb{P}_x(X_t = y, t < \zeta) = P_t(x, y)$.
:::

::: figure fig:ctq-backward {fig=p4-ctq-backward width=1.0}
The backward equation as a decomposition by the first jump, with approximate probabilities. In a short time $h$ the chain jumps to a state $z$ or stays in $x$. From there it must reach $y$ in the remaining time $t$.
:::

## The last jump {#sec:ctq-forward}

The forward equation looks at the end of the path. A family of nonnegative numbers $u_t(x, y)$ solves the **Kolmogorov forward equation** if $u_0(x, y) = \mathbf{1}\{x = y\}$, each $t \mapsto u_t(x, y)$ is differentiable, and
$$ \frac{d}{dt} u_t(x, y) = \sum_{z \in S} u_t(x, z) \, q(z, y) \quad (t \ge 0) $$ {#eq:ctq-forward}
with convergent sums. This is an equation for the law of $X_t$ from a fixed start $x$. The rates $q(z, y)$ need not be bounded in $z$, so the proof for the backward equation does not carry over.

Let $y_0, y_1, \ldots, y_n$ be states with $y_{k-1} \ne y_k$. The probability that the chain from $y_0$ makes exactly $n$ jumps up to $t$, along these states, is
$$ a_t(y_0, \ldots, y_n) = \prod_{k=1}^{n} q(y_{k-1}, y_k) \int \exp\Big( -\sum_{k=0}^{n} q(y_k) (t_{k+1} - t_k) \Big) \, dt_1 \cdots dt_n , $$ {#eq:ctq-path-weight}
where the integral is over $0 = t_0 < t_1 < \cdots < t_n < t_{n+1} = t$. Indeed the holding time in $y_{k-1}$ and the jump to $y_k$ give the factor $q(y_{k-1}) e^{-q(y_{k-1}) s} \cdot \Pi(y_{k-1}, y_k)$, and the holding time in $y_n$ exceeds $t - t_n$.

::: proposition prop:ctq-forward (Forward equation) {lean="none: the proof rests on the backward equations, which are not in Lean yet"}
The transition matrices $P_t$ of the minimal chain are also the minimal nonnegative solution of the forward equation @eq:ctq-forward.
:::

::: proof
Step 1. In @eq:ctq-path-weight fix the time $s = t_n$ of the last jump and integrate over the other times. This gives
$$ a_t(y_0, \ldots, y_n) = \int_0^t a_s(y_0, \ldots, y_{n-1}) \, q(y_{n-1}, y_n) \, e^{-q(y_n)(t - s)} \, ds . $$
The sum over all paths from $x$ to $y$, with all numbers of jumps, gives
$$ P_t(x, y) = \mathbf{1}\{x = y\} e^{-q(y) t} + \int_0^t k(s) \, e^{-q(y)(t-s)} \, ds, \quad k(s) = \sum_{z \ne y} P_s(x, z) q(z, y) . $$ {#eq:ctq-last-jump}

Step 2. By @thm:ctq-backward and Step 2 of its proof, $P_t(x, y)$ has a continuous derivative in $t$. So $D(t) = \frac{d}{dt} P_t(x, y) + q(y) P_t(x, y)$ is continuous. By @eq:ctq-last-jump, $e^{q(y) t} P_t(x, y)$ is an integral of $e^{q(y) s} k(s)$, so $k(s) = D(s)$ for almost every $s$. We must prove it for every $s$. By @eq:ctq-continuity, $P_{s+h}(x, z) \ge P_h(x, x) P_s(x, z) \ge e^{-q(x) h} P_s(x, z)$ for all $z$. So $e^{-q(x) h} k(s) \le k(s + h)$ for all $s, h \ge 0$. Let $h \to 0$ through values with $k(s + h) = D(s + h)$. This gives $k(s) \le D(s)$. For $s > 0$ use the inequality from $s - h$ to $s$ in the same way, which gives $D(s) \le k(s)$. For $s = 0$ both sides are $q(x, y)$ if $x \ne y$, and $0$ if $x = y$. So $k = D$, which is @eq:ctq-forward.

Step 3. Let $u$ be a nonnegative solution. As in the proof of @thm:ctq-backward, now with the factor $e^{q(y) t}$, $u$ satisfies @eq:ctq-last-jump with $\ge$ in place of $=$. The probabilities $p^n$ from that proof satisfy $p^0 = 0$ and, by Step 1, @eq:ctq-last-jump with $p^{n+1}$ on the left and $p^n$ in $k$. So $p^n \le u$ for all $n$ by induction, and $P_t \le u_t$.
:::

See also [@norris1997, Theorem 2.8.6].

::: proposition prop:ctq-uniqueness (Uniqueness without explosion) {lean="none: the proof rests on the backward equations, which are not in Lean yet"}
Let $Q$ be non-explosive. Then $(P_t)$ is the only solution of the backward equation, and the only solution of the forward equation, among the families of nonnegative matrices with all row sums at most $1$.
:::

::: proof
Let $u$ be such a solution of one of the equations. Then $u_t(x, y) \ge P_t(x, y)$ for all $y$. By @eq:ctq-row-sum the row $x$ of $P_t$ has the sum $1$, and the row $x$ of $u_t$ has a sum of at most $1$. So equality holds for each $y$.
:::

For a finite set the backward equation is a linear system of ordinary differential equations with the only solution $e^{tQ}$. So @thm:ctq-backward contains $P_t = e^{tQ}$ (@thm:mkv-matrix-exponential). With explosion the uniqueness fails for the backward equation. It then has other solutions, even with all row sums equal to $1$ (@exr:ctq-backward-many, @exr:ctq-feller). The forward equation can still have only one solution. For a pure birth chain it is solved one column after the other.

## Uniformization {#sec:ctq-uniformization}

Suppose that all rates are at most $\theta$. Then we can let one clock of rate $\theta$ ring for all states, and at a ring the chain may also stay where it is.

::: proposition prop:ctq-uniformization (Uniformization) {lean="none: this library has it only for a finite state space"}
Let $0 < \theta < \infty$ and $q(x) \le \theta$ for all $x$. Then $K = I + Q / \theta$ is a stochastic matrix, and
$$ P_t = \sum_{n=0}^{\infty} e^{-\theta t} \frac{(\theta t)^n}{n!} K^n . $$ {#eq:ctq-uniformization}
:::

::: proof
The entries $K(x, x) = 1 - q(x)/\theta$ and $K(x, y) = q(x, y)/\theta$ are nonnegative, and the rows of $K$ have the sum $1$. Let $u_t$ be the right side of @eq:ctq-uniformization. It is nonnegative, with row sums $1$ and $u_0 = I$. The entries of $K^n$ are at most $1$, so we can differentiate the power series term by term:
$$ \frac{d}{dt} u_t = -\theta u_t + \theta \sum_{n=1}^{\infty} e^{-\theta t} \frac{(\theta t)^{n-1}}{(n-1)!} K^n = \theta (K - I) u_t = Q u_t . $$
Bounded rates exclude explosion by @prop:ctq-nonexplosion. So $u_t = P_t$ by @prop:ctq-uniqueness.
:::

The chain in discrete time with the matrix $K$ is the **uniformized chain**. If $N$ is an independent Poisson process of rate $\theta$, then this chain after $N_t$ steps has the law of $X_t$. The formula is also good for computing: the terms are nonnegative, so nothing cancels. If we stop the sum after $n$ terms, the error in each row is at most the probability of $n$ or more rings.

::: example ex:ctq-transient (The first hour of the help desk)
The help desk opens with no caller. In minutes the rates are $\lambda = \frac23$ and $\mu = \frac13$, and $\theta = \lambda + 3 \mu = \frac53$. With $300$ as the largest state, @eq:ctq-uniformization gives the probability that all three agents are busy after $t$ minutes:

| $t$ | $3$ | $6$ | $15$ | $30$ | $60$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{P}_0(X_t \ge 3)$ | $0.1370$ | $0.2668$ | $0.3897$ | $0.4289$ | $0.4419$ |

After an hour the value is near a limit, which Section 6.7 finds to be $\frac49$.
:::

::: check chk:ctq-kolmogorov
1. Write the backward and the forward equation for the Yule process, for the entry $(1, n)$.
2. Sum the forward equation over $y$ and exchange the sums without a proof. What does this give for the row sums of $P_t$, and for which chains is it false?
:::
