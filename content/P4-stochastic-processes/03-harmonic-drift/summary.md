---
title: Summary
---

- A queue with one server moves by $X_{n+1} = \max(X_n - 1, 0) + A_{n+1}$. The strong law settles only the load $\rho > 1$ (@eq:drift-queue, @eq:drift-queue-below).
- Hitting probabilities and mean hitting times are the smallest nonnegative solutions of linear systems, and a function that satisfies only the inequalities is an upper bound (@thm:drift-minimal-solution). A truncated system gives a lower bound and an upper bound (@eq:drift-truncation).
- A nonnegative superharmonic function gives a supermartingale along the path, which converges. So an irreducible chain is recurrent if and only if its nonnegative superharmonic functions are constant (@lem:drift-supermartingale, @thm:drift-recurrence-superharmonic). Its bounded harmonic functions are then constant too (@prop:drift-liouville).
- A bounded function, superharmonic off a finite set $F$ and somewhere smaller than on $F$, proves transience. The function $|x|^{-\alpha}$ with $0 < \alpha < d - 2$ does this for the simple random walk in $d \ge 3$ dimensions (@prop:drift-transience-criterion, @prop:drift-zd).
- A function that tends to infinity, with a drift at most $0$ off a finite set, proves recurrence. The walk with up probability $\frac12 + \frac{c}{x}$ far out is recurrent exactly for $c \le \frac14$ (@prop:drift-recurrence-criterion, @prop:drift-birth-death).
- A drift at most $-\varepsilon$ off a finite set $F$ gives $\mathbb{E}_x[\tau_F] \le V(x)/\varepsilon$, and for an irreducible chain positive recurrence. Each positive recurrent chain has such a function (@thm:drift-foster, @prop:drift-foster-converse).
- The queue is positive recurrent for $\rho < 1$, null recurrent for $\rho = 1$ and transient for $\rho > 1$. For $\rho < 1$ it empties from $x$ after $x/(1 - \rho)$ steps on average (@cor:drift-queue).
- The inequality $PV \le V - g + s$ bounds the stationary mean of $g$ by that of $s$, and a geometric drift gives exponential tails and a geometric rate of convergence (@thm:drift-comparison, @eq:drift-exponential-moment, @prop:drift-geometric).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A_n$ | the number of arrivals in the step $n$ | @sec:drift-opening |
| $\rho$ | the load of the queue, the mean number of arrivals in one step | @sec:drift-opening |
| $Pf$ | the mean of $f$ after one step of the chain | @sec:drift-harmonic |
| $c$ | the cost of a step, and in Section 3.5 the size of the push outward | @sec:drift-harmonic |
| $\varphi$ | the cost of the arrival in a set | @sec:drift-harmonic |
| $u$ | the mean total cost, the minimal nonnegative solution | @sec:drift-harmonic |
| $h$ | a hitting probability as a function of the start | @sec:drift-harmonic |
| $r$ | the ratio $(1 - p)/p$ of a walk | @sec:drift-harmonic |
| $h_N$ | the hitting probability on the state space cut at $N$ | @sec:drift-harmonic |
| $V$ | a nonnegative function on the states, superharmonic or with a bound on its drift off a set $F$ | @sec:drift-superharmonic |
| $F$ | a set of states, finite in the criteria, outside which a drift condition holds | @sec:drift-superharmonic |
| $\alpha$ | the exponent of a test function | @sec:drift-transience |
| $e_i$ | the $i$-th unit vector of the lattice | @sec:drift-transience |
| $\varepsilon$ | the least size of a negative drift | @sec:drift-foster |
| $g$ | the function whose stationary mean is bounded | @sec:drift-comparison |
| $s$ | the bounded term of a drift condition | @sec:drift-comparison |
| $\lambda$ | the factor of a geometric drift | @sec:drift-comparison |
