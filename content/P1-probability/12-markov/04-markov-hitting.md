---
title: Hitting probabilities and first step analysis
---

Where does a chain go, and how long does it take? A gambler wants to know the chance of ruin and the length of the game. These are questions about the first time at which the chain enters a set of states. This section answers them with one idea: look at the first step, and then use the fact that the chain starts again.

::: definition def:hitting-probability (Hitting time and hitting probability)
Let $A$ be a set of states. The hitting time of $A$ is
$$ H_A = \min\{n \ge 0 : X_n \in A\} , $$
with $H_A = \infty$ if the chain never enters $A$. For each state $i$, the **hitting probability** of $A$ from $i$ is $h_i = \mathbb{P}_i(H_A < \infty)$, and the mean hitting time is $k_i = \mathbb{E}_i[H_A]$, a number in $[0, \infty]$.
:::

If $i \in A$, then $H_A = 0$, so $h_i = 1$ and $k_i = 0$. The mean $k_i$ is $\infty$ when $h_i < 1$, since $H_A = \infty$ with positive probability. It can also be $\infty$ when $h_i = 1$.

## The first step equations

::: theorem thm:first-step-analysis (First step analysis)
Let $A$ be a set of states.

1. The hitting probabilities satisfy
$$ h_i = 1 \quad (i \in A) , \qquad h_i = \sum_{j \in S} P(i, j) \, h_j \quad (i \notin A) . $$ {#eq:markov-hit-eq}
Moreover, $(h_i)$ is the minimal nonnegative solution of these equations: each family $(x_i)$ of numbers $x_i \ge 0$ that satisfies @eq:markov-hit-eq has $x_i \ge h_i$ for each $i$.
2. The mean hitting times satisfy
$$ k_i = 0 \quad (i \in A) , \qquad k_i = 1 + \sum_{j \notin A} P(i, j) \, k_j \quad (i \notin A) , $$ {#eq:markov-time-eq}
and $(k_i)$ is the minimal solution with values in $[0, \infty]$.
:::

::: proof
Part 1, the equations. Let $i \notin A$. Then $H_A \ge 1$, and $H_A < \infty$ exactly when the chain $X_1, X_2, \dots$ enters $A$. Split by the value of $X_1$ with the law of total probability (@thm:total-probability). Given $X_1 = j$, the chain after time 1 is the chain started at $j$, by @prop:markov-restart. So
$$ h_i = \sum_j \mathbb{P}_i(X_1 = j) \, \mathbb{P}_i(H_A < \infty \mid X_1 = j) = \sum_j P(i, j) \, h_j . $$
The terms with $P(i, j) = 0$ are 0, and the conditional probabilities are needed only where $P(i, j) > 0$.

Part 1, minimality. Let $(x_i)$ be a nonnegative solution. We show $x_i \ge \mathbb{P}_i(H_A \le n)$ for each $n \ge 0$ and each $i$, by induction on $n$. For $n = 0$, $\mathbb{P}_i(H_A \le 0)$ is 1 for $i \in A$ and 0 else, and $x_i = 1$ on $A$ and $x_i \ge 0$ else. Suppose the claim holds for $n$. For $i \in A$ both sides are 1. For $i \notin A$, the first step argument above gives $\mathbb{P}_i(H_A \le n + 1) = \sum_j P(i, j) \mathbb{P}_j(H_A \le n)$, so
$$ x_i = \sum_j P(i, j) \, x_j \ge \sum_j P(i, j) \, \mathbb{P}_j(H_A \le n) = \mathbb{P}_i(H_A \le n + 1) . $$
The events $\{H_A \le n\}$ increase with $n$, and their union is $\{H_A < \infty\}$. By the continuity of probability (@thm:continuity-of-probability), $\mathbb{P}_i(H_A \le n) \to h_i$, so $x_i \ge h_i$.

Part 2. By the tail formula (@prop:tail-formula), $k_i = \sum_{m \ge 1} \mathbb{P}_i(H_A \ge m)$; this holds also when $H_A$ can be $\infty$, with both sides $\infty$. For $i \notin A$, $\mathbb{P}_i(H_A \ge 1) = 1$, and the first step argument gives $\mathbb{P}_i(H_A \ge m + 1) = \sum_j P(i, j) \mathbb{P}_j(H_A \ge m)$. For $j \in A$ and $m \ge 1$ the last factor is 0, so only the $j \notin A$ count. Add over $m \ge 1$:
$$ k_i = 1 + \sum_{m \ge 1} \sum_{j \notin A} P(i, j) \, \mathbb{P}_j(H_A \ge m) = 1 + \sum_{j \notin A} P(i, j) \, k_j . $$
The order of the sums can change because all terms are nonnegative. For minimality, let $(x_i)$ with values in $[0, \infty]$ satisfy @eq:markov-time-eq. The same induction as in part 1 shows $x_i \ge \sum_{m=1}^{n} \mathbb{P}_i(H_A \ge m)$ for each $n$: for $i \notin A$,
$$ x_i = 1 + \sum_{j \notin A} P(i, j) \, x_j \ge 1 + \sum_{j \notin A} P(i, j) \sum_{m=1}^{n} \mathbb{P}_j(H_A \ge m) = \sum_{m=1}^{n+1} \mathbb{P}_i(H_A \ge m) . $$
Let $n \to \infty$.
:::

This method is **first step analysis**. The minimality matters when the equations have more than one solution. This happens when the chain can avoid $A$ for ever from some states.

::: example ex:markov-hitting (Hitting an absorbing state)
In the chain of @ex:markov-classes, let $A = \{5\}$. The equations @eq:markov-hit-eq are
$$ h_1 = \tfrac12 h_2 + \tfrac12 h_3 , \quad h_2 = \tfrac13 h_1 + \tfrac13 h_2 + \tfrac13 h_5 , \quad h_3 = h_4 , \quad h_4 = \tfrac12 h_3 + \tfrac12 h_4 , \quad h_5 = 1 . $$
The equations for 3 and 4 hold for $h_3 = h_4 = c$ with each $c$ in $[0, 1]$. The minimal solution has $c = 0$, which is correct: from $\{3, 4\}$ the chain never leaves its closed class. With $h_3 = 0$, the first two equations give $h_1 = \frac12 h_2$ and $\frac23 h_2 = \frac13 h_1 + \frac13$. So $h_2 = \frac23$ and $h_1 = \frac13$, as in @fig:classes. The chain started at 1 ends in $\{3, 4\}$ with probability $\frac23$.
:::

::: example ex:markov-hh (Waiting for two heads)
Toss a fair coin until two heads come in a row. How many tosses does this take on average? Let the state be the length of the present run of heads, capped at 2: state 0 after a tail or at the start, 1 after one head, and 2 after two heads in a row. From 0 and from 1 a head moves up one state and a tail moves to 0. Let $A = \{2\}$. By @eq:markov-time-eq,
$$ k_0 = 1 + \tfrac12 k_1 + \tfrac12 k_0 , \qquad k_1 = 1 + \tfrac12 k_0 . $$
The first equation gives $k_0 = 2 + k_1$, and with the second, $k_0 = 3 + \frac12 k_0$. So $k_0 = 6$ tosses. This is the finite solution, and the minimal solution in $[0, \infty]$ is not larger, so it is $6$. For the pattern head then tail the same method gives 4 tosses, in @exr:markov-patterns.
:::

## The gambler's ruin

Take the gambler of Section 1: she has $i$ units, wins each game with probability $p$ and loses it with probability $q = 1 - p$, and stops at 0 or at $N$. Let $r_i$ be the probability of ruin, the hitting probability of $\{0\}$ from $i$, and let $k_i$ be the mean length of the game, the mean hitting time of $\{0, N\}$.

::: proposition prop:gamblers-ruin (Gambler's ruin)
Let $\rho = q / p$. For $0 \le i \le N$,
$$ r_i = \begin{cases} \dfrac{\rho^i - \rho^N}{1 - \rho^N} , & p \ne \frac12 , \\[2ex] 1 - \dfrac{i}{N} , & p = \frac12 , \end{cases} \qquad k_i = \begin{cases} \dfrac{i}{q - p} - \dfrac{N}{q - p} \cdot \dfrac{1 - \rho^i}{1 - \rho^N} , & p \ne \frac12 , \\[2ex] i (N - i) , & p = \frac12 . \end{cases} $$
:::

::: proof
By @thm:first-step-analysis, $r_0 = 1$, $r_N = 0$, and $r_i = p \, r_{i+1} + q \, r_{i-1}$ for $0 < i < N$. This is the [[linear-recurrence|linear recurrence]] $p \, r_{i+1} - r_i + q \, r_{i-1} = 0$ of order 2 (@def:linear-recurrence). Its characteristic polynomial $p x^2 - x + q = (x - 1)(p x - q)$ has the roots 1 and $\rho$. For $p \ne \frac12$ the roots are distinct, and by @thm:distinct-roots-solution, $r_i = a + b \rho^i$. The conditions $a + b = 1$ and $a + b \rho^N = 0$ give $b = \frac{1}{1 - \rho^N}$ and $a = -\frac{\rho^N}{1 - \rho^N}$. For $p = \frac12$ the root 1 is double, and by @thm:repeated-roots-solution, $r_i = a + b i$, so $a = 1$ and $b = -\frac1N$. In both cases the two boundary values fix $a$ and $b$, so the recurrence with the values $r_0 = 1$ and $r_N = 0$ has only one solution. The hitting probabilities are a solution, so they are this one.

For $k_i$, @eq:markov-time-eq with $A = \{0, N\}$ gives $k_0 = k_N = 0$ and $k_i = 1 + p \, k_{i+1} + q \, k_{i-1}$ for $0 < i < N$. This recurrence is inhomogeneous (@thm:inhomogeneous-solution). For $p \ne \frac12$, the sequence $\frac{i}{q - p}$ is one solution: $p \frac{i + 1}{q - p} + q \frac{i - 1}{q - p} + 1 = \frac{i - (q - p)}{q - p} + 1 = \frac{i}{q - p}$. For $p = \frac12$, the sequence $-i^2$ is one solution: $-\frac12 (i + 1)^2 - \frac12 (i - 1)^2 + 1 = -i^2$. Add the general solution of the homogeneous recurrence from the first part and fit the values at 0 and $N$; this gives the formulas. They are finite and nonnegative. The true means $k_i$ are the minimal solution, so they are finite, and then they are a finite solution of the recurrence with the same boundary values. That solution is unique, so the $k_i$ are given by the formulas.
:::

The game ends with probability 1, since $k_i < \infty$. So the probability that the gambler reaches $N$ is $1 - r_i$. In a fair game from $i = 5$ with $N = 10$, she is ruined with probability $\frac12$, and the game lasts $5 \cdot 5 = 25$ games on average. @fig:gamblers-ruin shows how a small bias changes this. With $p = 0.45$, which is close to a fair game, the ruin probability from 5 rises to $0.7317$. Each game costs the gambler $q - p = 0.1$ units on average, and over about 23 games this adds up.

::: figure fig:gamblers-ruin {fig=p1-gamblers-ruin width=1}
The gambler's ruin with the target $N = 10$, for the win probabilities $p = \frac12$, $0.45$ and $0.4$. (a) The ruin probability $r_i$ against the start $i$. From $i = 5$ it is $0.5$, $0.7317$ and $0.8836$. (b) The mean length $k_i$ of the game. From $i = 5$ it is 25, 23.2 and 19.2 games. The points are the formulas of @prop:gamblers-ruin.
:::

The test `TestRuin` of the Go package plays the game $10^5$ times from $i = 5$ with $N = 10$. For $p = \frac12$ the fraction of ruins is $0.4991$ and the mean length is $24.88$. For $p = 0.45$ the fraction is $0.7310$, against the exact $0.7317$, and the mean length is $23.16$, against $23.17$.

Now let the casino be infinitely rich: let $N \to \infty$ with $i$ fixed. The walk on $\{0, 1, 2, \dots\}$ that stops at 0 reaches 0 before $N$ on events that increase with $N$, and their union is the event that it reaches 0 at all, because the walk needs at least $N - i$ steps to reach $N$. By the continuity of probability, the probability of ruin is the limit of $r_i$:
$$ \lim_{N \to \infty} r_i = \begin{cases} 1 , & p \le \frac12 , \\ \rho^i = \left(\frac{q}{p}\right)^i , & p > \frac12 . \end{cases} $$
For $p < \frac12$, $\rho > 1$, and $\frac{\rho^i - \rho^N}{1 - \rho^N} \to 1$. A gambler in a fair game against an infinitely rich opponent is ruined with probability 1, although the game is fair at each step. With $p = 0.6$ and $i = 5$ she survives for ever with probability $1 - (2/3)^5 \approx 0.868$.

::: pitfall pit:markov-hit-not-unique
The first step equations by themselves do not fix the hitting probabilities. In @ex:markov-hitting, each constant $h_3 = h_4 = c$ solves the equations for the closed class $\{3, 4\}$. Another case is the walk on $\{0, 1, 2, \dots\}$ with $p > \frac12$: the constant $h_i = 1$ solves @eq:markov-hit-eq for $A = \{0\}$, and so does $h_i = \rho^i$. The true answer is the minimal nonnegative solution, $\rho^i$. Always check which solution the problem needs.
:::

::: check chk:markov-hitting
1. In the gambler's ruin with $p = \frac12$ and $N = 4$, find $r_1$ and $k_2$ from the first step equations, with no formula.
2. Toss a fair coin until three heads come in a row. Write the first step equations for the mean number of tosses.
3. In the weather chain, find the mean number of days from a cloudy day to the first sunny day.
:::
