---
title: Foster's criterion
---

The queue with $\rho = 1$ and the queue with $\rho < 1$ are both recurrent. In the first the drift of $x$ is $0$, and in the second it is a negative constant. A constant pull toward a finite set gives a finite mean time to reach it, and so a stationary law.

::: theorem thm:drift-foster (Foster's criterion) {lean="none: this library has the bound for the minimal solution, but not the positive recurrence"}
Let $F \subseteq S$ be finite and nonempty, let $V : S \to [0, \infty)$ and $\varepsilon > 0$, and suppose that
$$ PV(x) \le V(x) - \varepsilon \quad (x \notin F) , \qquad PV(x) < \infty \quad (x \in F) . $$ {#eq:drift-foster}
Then $\mathbb{E}_x[\tau_F] \le V(x) / \varepsilon$ for each $x \in S$. If $P$ is irreducible, then it is positive recurrent.
:::

::: proof
Plan: @thm:drift-minimal-solution bounds the time to reach $F$; then we watch the chain at its visits to $F$, a finite set.

Step 1: the bound. The function $w = V/\varepsilon$ satisfies $w \ge 0$ on $F$ and $w \ge 1 + Pw$ off $F$. By @thm:drift-minimal-solution with $c = 1$ and $\varphi = 0$, $w(x) \ge \mathbb{E}_x[\tau_F]$. This step does not use irreducibility.

Step 2: the return to $F$. Let $\sigma_0 = 0$, and let $\sigma_{j+1}$ be the first time after $\sigma_j$ at which the chain is in $F$. For $x \in F$ the Markov property at the time $1$ gives
$$ \mathbb{E}_x[\sigma_1] = 1 + \sum_y P(x, y) \, \mathbb{E}_y[\tau_F] \le 1 + \frac{PV(x)}{\varepsilon} \le B , \qquad B = 1 + \frac1\varepsilon \max_F PV < \infty . $$
So from a start in $F$ all $\sigma_j$ are finite almost surely.

Step 3: the return to one state. Now let $P$ be irreducible, and start in $F$. By the strong Markov property $Y_j = X_{\sigma_j}$ is a Markov chain on the finite set $F$. It is irreducible: for $x, y \in F$ the chain $X$ has a path of positive probability from $x$ to $y$, and the states of this path in $F$ are a path of $Y$. Fix $a \in F$, and let $\kappa = \inf\{j \ge 1 : Y_j = a\}$. A finite irreducible chain has finite mean return times (@thm:stationary-exists-unique), so $\mathbb{E}_a[\kappa] < \infty$.

The return time to $a$ is $\tau_a^+ = \sigma_\kappa = \sum_{j \ge 0} (\sigma_{j+1} - \sigma_j) \mathbf{1}_{\{\kappa > j\}}$. The event $\{\kappa > j\}$ is known at the time $\sigma_j$. By the strong Markov property at $\sigma_j$ and Step 2,
$$ \mathbb{E}_a[\tau_a^+] = \sum_{j=0}^{\infty} \mathbb{E}_a\big[ \mathbf{1}_{\{\kappa > j\}} \, \mathbb{E}_{Y_j}[\sigma_1] \big] \le B \sum_{j=0}^{\infty} \mathbb{P}_a(\kappa > j) = B \, \mathbb{E}_a[\kappa] < \infty . $$ {#eq:drift-foster-return}
So $a$ is positive recurrent, and by @thm:cmc-positive-recurrence every state is.
:::

This theorem is the **Foster-Lyapunov criterion**, and @eq:drift-foster is its drift condition. Only Step 3 needs irreducibility. A walk on $\{0, \ldots, 20\}$ that stops at both ends satisfies @eq:drift-foster with $F = \{0, 20\}$ and $V(x) = \mathbb{E}_x[\tau_F]$, and it has two recurrent classes. @exr:drift-reducible treats this case.

## The queue

::: corollary cor:drift-queue (The queue is stable exactly below the load one) {lean="none: the proof needs the positive recurrence part of the Foster criterion, which is not in Lean yet"}
The queue @eq:drift-queue is positive recurrent for $\rho < 1$, null recurrent for $\rho = 1$ and transient for $\rho > 1$. For $\rho < 1$,
$$ \mathbb{E}_x[\tau_0] = \frac{x}{1 - \rho} \ (x \ge 0) , \qquad m_0 = \frac{1}{1 - \rho} , \qquad \pi(0) = 1 - \rho . $$ {#eq:drift-queue-empty}
:::

::: proof
Let $\rho < 1$. By @eq:drift-queue-x the function $V(x) = x$ satisfies @eq:drift-foster with $F = \{0\}$ and $\varepsilon = 1 - \rho$, and $PV(0) = \rho$. So the queue is positive recurrent, and $\mathbb{E}_x[\tau_0] \le x/(1 - \rho) < \infty$. Under $\mathbb{P}_x$ we have $X_{\tau_0} = 0 = x + \sum_{i \le \tau_0} (A_i - 1)$, since the line goes down by at most $1$ in a step and is not empty before $\tau_0$. Wald's identity (@thm:mart-wald) gives $-x = (\rho - 1) \, \mathbb{E}_x[\tau_0]$, the first formula. Then $m_0 = 1 + \mathbb{E}[A_1]/(1 - \rho) = 1/(1 - \rho)$ by the Markov property at the time $1$, and $\pi(0) = 1/m_0$ by @eq:cmc-kac.

Let $\rho = 1$. The queue is recurrent by @ex:drift-recurrent-walks. If it were positive recurrent, then $m_0 = 1 + \sum_y P(0, y) \, \mathbb{E}_y[\tau_0]$ would be finite. As the queue leaves $0$, there is a $y \ge 1$ with $P(0, y) > 0$, and $\mathbb{E}_y[\tau_0]$ would be finite. Wald's identity would give $-y = 0 \cdot \mathbb{E}_y[\tau_0]$, which is false. For $\rho > 1$ the queue is transient by @eq:drift-queue-below.
:::

The proof uses only the mean of $A_1$ and the irreducibility, not the Poisson law. For $V(x) = x$ the bound of @thm:drift-foster is an equality, since the line cannot jump over $0$. In @fig:drift-foster we also see a second choice, $V(x) = x^2$. It needs a larger set $F$, and it gives more information, as Section 3.7 shows.

::: figure fig:drift-foster {fig=p4-drift-foster width=1.0 panels=2}
The drift of two functions for the queue with $\rho = 0.8$. (a) For $V(x) = x$ it is $\rho - 1 = -0.2$ at each $x \ge 1$, and $F = \{0\}$ is shaded. (b) For $V(x) = x^2$ it is $0.84 - 0.4 x$ at $x \ge 1$, which is at most $-1$ outside the shaded set $F = \{0, \ldots, 4\}$.
:::

::: example ex:drift-simulated-empty (The time to empty, simulated)
The Go function `MeanTimeToEmpty` runs the queue from $x$ until it is empty. For $\rho = 0.5$ from $x = 10$ the exact mean is $20$, and $10^5$ runs with seed $1$ give $19.994$ with the standard error $0.020$. For $\rho = 0.8$ from $10$ the exact mean is $50$, and $10^5$ runs with seed $2$ give $50.13$ with the standard error $0.10$. @fig:drift-bound compares the two for more values.
:::

::: figure fig:drift-bound {fig=p4-drift-bound width=1.0}
The mean time to empty the queue from $x$ customers. The lines are the exact values $x/(1 - \rho)$, and each dot is the mean of $2000$ runs from numpy seed $13$. Close to the load one the time grows fast: from $\rho = 0.8$ to $\rho = 0.9$ it doubles.
:::

The function $V$ need not tend to infinity in @thm:drift-foster. In the chain of @exr:cmc-dry-counter, which counts the dry days since the last wet day, each dry day is followed by a wet day with the probability $a = 269/2148$. Let $V(0) = 0$ and $V(k) = 1/a$ for $k \ge 1$. Then $PV(k) = (1 - a)/a = V(k) - 1$ for $k \ge 1$. So the mean time to the next wet day is at most $1/a \approx 7.985$ days from each $k \ge 1$, and it is in fact equal to $1/a$.

::: pitfall pit:drift-finite-on-f (The condition on F)
Let a chain on $\mathbb{N}$ go from $x \ge 1$ to $x - 1$, and from $0$ to $k \ge 1$ with the probability $b_k > 0$. The function $V(x) = x$ has the drift $-1$ off $F = \{0\}$. But if $\sum_k k b_k = \infty$, then $PV(0) = \infty$, and @eq:drift-foster fails at $0$. In this case $m_0 = 1 + \sum_k k b_k = \infty$. The chain is null recurrent, although it comes down from each state in a finite mean time.
:::

## The converse

::: proposition prop:drift-foster-converse (A drift function always exists) {lean="none: the proof rests on recurrence theory for chains, which is not in Lean yet"}
Let $P$ be irreducible and positive recurrent, and let $F \subseteq S$ be finite and nonempty. Then $V(x) = \mathbb{E}_x[\tau_F]$ is finite, and it satisfies @eq:drift-foster with $\varepsilon = 1$, with equality off $F$.
:::

::: proof
Fix $a \in F$ and $x \ne a$. A shortest path of positive probability from $a$ to $x$ does not come back to $a$, so $\delta = \mathbb{P}_a(\tau_x < \tau_a^+) > 0$. After $\tau_x$ the chain still needs the time to reach $a$. By the strong Markov property $m_a \ge \delta \, \mathbb{E}_x[\tau_a]$, so $\mathbb{E}_x[\tau_F] \le \mathbb{E}_x[\tau_a] < \infty$. By @eq:drift-system with $c = 1$ and $\varphi = 0$ we have $V = 1 + PV$ off $F$. For $x \in F$ the time of the first return to $F$ has the mean $1 + PV(x)$, and this return is not later than the return to $x$. So $PV(x) \le m_x - 1 < \infty$.
:::

So an irreducible chain is positive recurrent if and only if some $V$ satisfies @eq:drift-foster. The proposition is of little help to find $V$, since $\mathbb{E}_x[\tau_F]$ is what we do not know. In practice we try simple functions such as $x$, $x^2$, $\log x$ or $z^x$.

::: check chk:drift-foster
1. For the reflected walk with $p < \frac12$, use $V(x) = x$ to bound $\mathbb{E}_x[\tau_0]$.
2. For which $c$ does $V(x) = x^2$ prove that the walk of @prop:drift-birth-death is positive recurrent?
3. A queue has $\rho = 0.95$. How long does a line of $50$ customers take to empty, on average?
:::
