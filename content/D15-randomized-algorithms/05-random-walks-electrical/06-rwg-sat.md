---
title: Walks that solve formulas
---

A formula in [[cnf-sat|conjunctive normal form]] over the variables $x_1, \dots, x_n$ is a list of clauses. Each clause is an "or" of literals, and a literal is a variable or its negation. In this section each clause has its literals on different variables. A 2-CNF formula has at most two literals in each clause, and a $k$-CNF formula has at most $k$. The problem 2-SAT asks whether a 2-CNF formula has a satisfying assignment, and $k$-SAT asks the same for $k$-CNF formulas. D12 shows that 3-SAT is NP-complete. Here a walk on the assignments solves 2-SAT in polynomial time and 3-SAT faster than the search of all $2^n$ assignments.

The walk is the same for both problems. It starts at an assignment $a$, and it repeats one move:

1. If $a$ satisfies the formula, stop and return $a$.
2. Choose a clause that is false under $a$. Any rule may choose it, and the rule may look at the past.
3. Choose one literal of this clause uniformly at random, and flip the value of its variable.

Fix a satisfying assignment $a^*$. The clause chosen in step 2 is false under $a$ and true under $a^*$. So one of its literals is on a variable where $a$ and $a^*$ differ, and a flip of this variable brings $a$ one step closer to $a^*$.

::: proposition prop:rwg-two-sat (The walk for 2-SAT) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $F$ be a satisfiable 2-CNF formula over $n$ variables. For every start and every rule in step 2, the mean number of moves of the walk until it stops is at most $n^2$.
:::

::: proof
Let $a_t$ be the assignment after $t$ moves, let $\tau$ be the number of moves until the walk stops, and let $X_t$ be the number of variables on which $a_t$ agrees with $a^*$. Each move changes $X$ by $+1$ or $-1$. If $X_t = n$, then $a_t = a^*$ satisfies $F$, so $\tau \le t$. Let $\mathcal{F}_t$ be the information of the first $t$ moves. Then $\tau$ is a [[stopping-time|stopping time]].

On the event $\tau > t$, the chosen clause has one or two literals, and at least one of them is on a variable where $a_t$ and $a^*$ differ. A uniform literal is such a one with probability at least $\frac{1}{2}$. So $p_t = \mathbb{P}(X_{t+1} = X_t + 1 \mid \mathcal{F}_t) \ge \frac{1}{2}$ on $\{\tau > t\}$, and $p_t = 1$ when $X_t = 0$.

Let $h(k) = n^2 - k^2$ and $Z_t = h(X_{t \wedge \tau}) + t \wedge \tau$. We show that $Z$ is a supermartingale. On $\{\tau \le t\}$ we have $Z_{t+1} = Z_t$. On $\{\tau > t\}$, with $X_t = k$ and $\xi = X_{t+1} - k$,
$$ \mathbb{E}[h(X_{t+1}) \mid \mathcal{F}_t] = n^2 - \mathbb{E}[(k + \xi)^2 \mid \mathcal{F}_t] = n^2 - k^2 - 1 - 2k(2p_t - 1) \le h(k) - 1 , $$
since $\xi^2 = 1$, $\mathbb{E}[\xi \mid \mathcal{F}_t] = 2p_t - 1 \ge 0$ and $k \ge 0$. Adding the $1$ of the time gives $\mathbb{E}[Z_{t+1} \mid \mathcal{F}_t] \le Z_t$.

We use part 2(a) of the optional stopping theorem (@thm:mart-optional-stopping), in its form for supermartingales, with the stopping time $\tau$. It needs two facts. First, the steps of $Z$ are bounded: $\lvert h(k \pm 1) - h(k)\rvert \le 2n - 1$, so $\lvert Z_{t+1} - Z_t \rvert \le 2n$. Second, $\mathbb{E}\tau < \infty$. Indeed, from any state at a time $t < \tau$, the next $n$ moves all go up with probability at least $2^{-n}$, and then $X$ reaches $n$. So $\mathbb{P}(\tau > t + n \mid \mathcal{F}_t) \le 1 - 2^{-n}$, and $\mathbb{P}(\tau > jn) \le (1 - 2^{-n})^j$ by induction on $j$. Hence $\mathbb{E}\tau = \sum_{t \ge 0}\mathbb{P}(\tau > t) \le n\sum_{j \ge 0}(1 - 2^{-n})^j = n2^n$. Optional stopping gives $\mathbb{E}Z_\tau \le Z_0$, that is, $\mathbb{E}[h(X_\tau)] + \mathbb{E}\tau \le h(X_0)$. Since $h \ge 0$ on $\{0, \dots, n\}$, we get $\mathbb{E}\tau \le n^2 - X_0^2 \le n^2$.
:::

The proof compares the walk with the walk on $\{0, \dots, n\}$ in @fig:rwg-sat, whose hitting times of $n$ are $n^2 - k^2$ by @ex:rwg-path.

::: figure fig:rwg-sat {fig=d15-rwg-sat width=0.85}
The number $X$ of variables on which the walk agrees with a fixed solution, for $n = 5$. From $0$ the walk goes to $1$ surely. From $1, \dots, 4$ it goes up with probability at least $\frac{1}{2}$ and down with probability at most $\frac{1}{2}$. Below each state $k$ is the bound $n^2 - k^2$ on the mean time: $25$, $24$, $21$, $16$, $9$ and $0$.
:::

::: example ex:rwg-two-sat-run (A run)
We planted a random assignment of $n = 30$ variables and drew $120$ clauses of two literals that it satisfies, with the generator `rand.NewPCG(2026, 11)` of Go. In $2000$ runs from the assignment with all variables false, the mean number of moves was $106.79$ and the largest was $597$, both below $n^2 = 900$.
:::

So the walk gives an algorithm with one-sided error for 2-SAT: run it for $2n^2$ moves, and say "unsatisfiable" if it finds no solution. By Markov's inequality, a satisfiable formula is wrongly rejected with probability at most $\frac{1}{2}$. @exr:rwg-two-sat-stop repeats the run to make the error small. Papadimitriou studied this walk [@papadimitriou1991].

For 3-SAT the walk fails: a uniform literal of a false clause with three literals fixes a wrong variable only with probability at least $\frac{1}{3}$. The distance drifts away from $a^*$. Schöning found the remedy [@schoning1999]: start often, from random assignments, and walk only a short time. Here is **Schöning's algorithm** for a $k$-CNF formula $F$ over $n$ variables. One round is:

1. Draw a uniform random assignment $a$ of the $n$ variables.
2. Make at most $3n$ moves of the walk from $a$. If it stops, return its assignment.

The algorithm runs $N$ independent rounds. It reports "unsatisfiable" if no round finds a solution.

::: theorem thm:rwg-schoening (The algorithm of Schöning) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $k \ge 3$ and $n \ge k$, and let $F$ be a satisfiable $k$-CNF formula over $n$ variables. Then one round finds a satisfying assignment with probability at least
$$ q = \frac{1}{(k - 1)^{k-3}(3n + 1)}\Bigl(\frac{k}{2(k - 1)}\Bigr)^n . $$ {#eq:rwg-schoening}
So with $N = \lceil \ln(1/\delta)/q \rceil$ rounds the algorithm errs with probability at most $\delta$. For fixed $k$ it takes the time $O\bigl(n^2\lvert F\rvert\,(2(k - 1)/k)^n\ln(1/\delta)\bigr)$, where $\lvert F\rvert$ is the number of clauses.
:::

::: proof
Fix a solution $a^*$. Let $D_t$ be the number of variables on which the assignment after $t$ moves differs from $a^*$. The first assignment is uniform, so $D_0$ has the law $\operatorname{Bin}(n, \frac{1}{2})$.

We couple the walk with a simpler walk. Let $U_1, U_2, \dots$ be independent and uniform on $(0, 1)$, and independent of the first assignment. At the move $t$, list the $s \le k$ literals of the chosen clause, with the literals on the variables where $a$ and $a^*$ differ first. Flip the $j$-th literal if $(j - 1)/s < U_t \le j/s$. This choice is uniform, so the walk has its law. If $U_t \le 1/k$, then $j = 1$, and the move lowers $D$ by $1$. Let $Y_0 = D_0$, and let $Y_t = Y_{t-1} - 1$ if $U_t \le 1/k$ and $Y_t = Y_{t-1} + 1$ otherwise. By induction, $D_t \le Y_t$ as long as the walk runs. So if $Y$ reaches $0$ within $3n$ moves, then the round succeeds: either it stopped before, or $D$ reaches $0$ and $a = a^*$. The walk $Y$ goes down with probability $\frac{1}{k}$ and up with probability $\frac{k-1}{k}$, and it is independent of $Y_0$.

Let $P_j(s)$ be the probability that $Y$ from $j$ reaches $0$ within $s$ moves. A walk from $j' > j$ must pass $j$ first, so $P_j(s) \ge P_{j'}(s)$. Now let $j' \ge 1$ be a multiple of $k - 2$, let $i = j'/(k - 2)$ and let $s' = ik$. If among the first $s'$ moves of $Y$ from $j'$ exactly $i$ go up and $i(k - 1) = j' + i$ go down, then $Y_{s'} = 0$. So
$$ P_{j'}(s') \ge \binom{ik}{i}\Bigl(\frac{k - 1}{k}\Bigr)^i\Bigl(\frac{1}{k}\Bigr)^{i(k-1)} . $$
The law $\operatorname{Bin}(ik, \frac{1}{k})$ is largest at its mean $i$, and it has $ik + 1$ values. So $\binom{ik}{i}k^{-i}(\frac{k-1}{k})^{i(k-1)} \ge \frac{1}{ik + 1}$. Divide the two expressions:
$$ P_{j'}(s') \ge \frac{1}{s' + 1}\cdot(k - 1)^{i}\,(k - 1)^{-i(k-1)} = \frac{(k - 1)^{-j'}}{s' + 1} . $$
For $1 \le j \le n$ take the least multiple $j'$ of $k - 2$ with $j' \ge j$, so $j' \le j + k - 3$. Then $s' = j'k/(k - 2) \le 3n$. For $k = 3$ this is $s' = 3j$. For $k \ge 4$, $(n + k - 3)k \le 3n(k - 2)$ holds because it reads $k(k - 3) \le 2n(k - 3)$. So
$$ P_j(3n) \ge P_{j'}(s') \ge \frac{(k - 1)^{-(k-3)}(k - 1)^{-j}}{3n + 1} , $$
and this also holds for $j = 0$, where $P_0 = 1$. Average over $D_0$, by the binomial theorem:
$$ \sum_{j=0}^n \binom{n}{j}2^{-n}(k - 1)^{-j} = 2^{-n}\Bigl(1 + \frac{1}{k - 1}\Bigr)^n = \Bigl(\frac{k}{2(k - 1)}\Bigr)^n . $$
This proves @eq:rwg-schoening.

The rounds are independent, so all $N$ rounds fail with probability at most $(1 - q)^N \le e^{-qN} \le \delta$, since $1 - q \le e^{-q}$ and $qN \ge \ln(1/\delta)$. A round makes $3n$ moves, and each move finds a false clause in $O(\lvert F\rvert)$ time for fixed $k$. Also $1/q = (k - 1)^{k-3}(3n + 1)(2(k - 1)/k)^n$, and the factor $(k - 1)^{k-3}$ is a constant.
:::

The bases $2(k - 1)/k$ are $\frac{4}{3}$, $\frac{3}{2}$ and $\frac{8}{5}$ for $k = 3$, $4$ and $5$, as in [@schoning1999], whose polynomial factor is better. The tests compute $P_j(3n)$ exactly for $k = 3, 4, 5$ and $n \le 10$, and check the bound for each $j$.

::: check chk:rwg-sat

1. In the proof of @prop:rwg-two-sat, why is $X_t = n$ enough to stop, even when the walk would find another solution first?
2. Compute $1/q$ from @eq:rwg-schoening for $k = 3$ and $n = 10$.
:::
