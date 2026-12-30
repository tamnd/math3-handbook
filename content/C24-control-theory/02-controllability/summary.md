---
title: Summary
---

- Two pendulums of different lengths on one cart can be steered together, and two of equal length cannot (@sec:ctrb-opening).
- For each $T > 0$ the states reached from $0$ form the image of the Gramian $W_T$ and of $\mathcal{C}(A, B) = [B, AB, \dots, A^{n-1} B]$ (@thm:ctrb-image). The control $u^*$ of @eq:ctrb-least-control has the least energy $d^{\mathsf T} W_T^{-1} d$ (@thm:ctrb-energy).
- The pair is controllable if and only if $\operatorname{rank} \mathcal{C}(A, B) = n$, and then in each time $T > 0$ (@thm:ctrb-kalman). In discrete time, reaching each state, steering to $0$ and steering in $n$ steps differ (@prop:ctrb-discrete).
- In suitable coordinates the pair splits into a controllable block and a block that the control does not touch (@thm:ctrb-decomposition). The pair is controllable if and only if $[\lambda I - A, B]$ has rank $n$ for each complex $\lambda$ (@thm:ctrb-hautus). Controllability survives feedback, and the controllable pairs are open and dense (@prop:ctrb-generic).
- A controllable pair with one input is similar to exactly one controller form, given by the characteristic polynomial (@thm:ctrb-companion).
- A system that changes with time is controllable on an interval if and only if its Gramian is invertible (@prop:ctrb-interval). The matrices $B_{i+1} = A B_i - B_i'$ give a test at one time, and an exact one for analytic data (@thm:ctrb-silverman). A controllable linearization gives local controllability of a nonlinear system (@cor:ctrb-local).
- With $|u_i| \le 1$, each state goes to $0$ if and only if the pair is controllable and no eigenvalue has a positive real part (@thm:ctrb-bounded).
- The smallest eigenvalue of $W_T$ behaves like $T^{2k+1}$ for small $T$ (@prop:ctrb-short-time). For a stable $A$ the Gramian over $[0, \infty)$ is the only solution of $AW + WA^{\mathsf T} + BB^{\mathsf T} = 0$ (@prop:ctrb-infinite-gramian).
