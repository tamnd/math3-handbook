---
title: How far does a queue wander
---

One server works at a counter. In each unit of time it serves one customer, if someone waits. During the same time new customers arrive, and their number has a Poisson law. How long is the line after a long time, and does it ever empty again?

Let $X_n$ be the number of customers at the time $n$, and let $A_1, A_2, \ldots$ be the numbers of arrivals, independent with the Poisson law of mean $\rho > 0$. The queue of this chapter is the chain on $\mathbb{N} = \{0, 1, 2, \ldots\}$ with
$$ X_{n+1} = \max(X_n - 1, 0) + A_{n+1} . $$ {#eq:drift-queue}
The mean $\rho$ of the arrivals per unit of time is the load of the server. Queues of this kind led to the criterion of Section 3.6, which bears Foster's name [@foster1953].

@fig:drift-opening shows one path for each of three loads.

::: figure fig:drift-opening {fig=p4-drift-opening width=1.0 panels=3}
One path of the queue @eq:drift-queue from $0$ over $10^4$ steps, for three loads. The vertical scales differ. (a) For $\rho = 0.8$ the line is never longer than $18$. (b) For $\rho = 1$ it reaches $172$. (c) For $\rho = 1.2$ it ends at $1899$.
:::

The path with $\rho = 0.8$ is at $0$ about $20\%$ of the time. The path with $\rho = 1.2$ grows by about $0.2$ in each step. The path with $\rho = 1$ is hard to judge. In this run it is at $0$ for the last time at the step $611$, and it is at $145$ after $10^4$ steps. Does it ever come back? No simulation can answer this.

The chain is irreducible. With the probability $e^{-\rho} > 0$ nobody arrives, and then the line gets shorter by $1$. From $0$ every length has a positive probability in one step. So the chain is transient, null recurrent or positive recurrent (@sec:cmc-positive).

One case follows from the strong law. While $X_n \ge 1$ the line changes by $A_{n+1} - 1$, and at $0$ it changes by $A_{n+1}$. So
$$ X_n \ge X_0 + \sum_{i=1}^{n} (A_i - 1) , $$ {#eq:drift-queue-below}
with equality as long as the line has not been empty before the time $n$. By P3, @prop:slaw-iid-truncation the sum divided by $n$ tends to $\rho - 1$. If $\rho > 1$, then $X_n \to \infty$ almost surely, and the chain is transient.

For $\rho \le 1$ this argument says nothing. The method of Chapter 2 asks for an invariant measure $\lambda$, a solution of
$$ \lambda(y) = \lambda(0) \, e^{-\rho} \frac{\rho^y}{y!} + \sum_{x=1}^{y+1} \lambda(x) \, e^{-\rho} \frac{\rho^{y - x + 1}}{(y - x + 1)!} , \qquad y \ge 0 , $$
and then for its total mass. We can compute $\lambda(1), \lambda(2), \ldots$ in turn, but the sums do not collapse to a simple formula.

We take another way. From a state $x \ge 1$ the mean of the next state is $x - 1 + \rho$. So the function $V(x) = x$ changes on average by $\rho - 1$ in one step. For $\rho < 1$ the line has a constant pull downward, and we expect the time $x/(1 - \rho)$ to empty it. For $\rho = 1$ the pull is $0$. The next sections turn this into proofs, for functions $V$ that we may choose. Sections 3.2 and 3.3 connect functions of the state with martingales, Sections 3.4 and 3.5 decide transience and recurrence, and Section 3.6 returns to the queue.

::: check chk:drift-opening
1. Find the mean of $X_1$ from $X_0 = 0$ and from $X_0 = 7$, for $\rho = 0.8$.
2. Suppose that each customer needs two units of time, and that $A_{n+1}$ is still the number of arrivals in one unit. What is the load of the server?
3. Why does @eq:drift-queue-below not show that the queue with $\rho < 1$ is recurrent?
:::
