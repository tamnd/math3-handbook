---
title: Aperiodicity, convergence, and what comes next
---

The ergodic theorem of Section 6.7 is about averages along a path. Doeblin's theorem in Section 6.8 is about the law of $X_n$ itself. The two kinds of convergence are different, and a chain that moves in a cycle shows the difference.

## A chain on two intervals

Let $E = [0, 1] \cup [2, 3]$ with its Borel sets. From a point of $[0, 1]$ the chain jumps to a uniform point of $[2, 3]$, and from a point of $[2, 3]$ to a uniform point of $[0, 1]$. Let $\pi$ be half the uniform law on each interval, so that $\pi$ has the density $\frac12$ on $E$. Each step moves the mass $\frac12$ of $\pi$ on one interval to the uniform law on the other, so $\pi P = \pi$.

The law of $X_n$ does not converge. From $x \in [0, 1]$, $P^n(x, \cdot)$ is the uniform law on $[2, 3]$ for odd $n$ and on $[0, 1]$ for even $n \ge 2$. So $d_{TV}(P^n(x, \cdot), \pi) = \frac12$ for every $n$. The averages still converge. From $x \in [0, 1]$, the states $X_2, X_4, \ldots$ are i.i.d. uniform on $[0, 1]$, and $X_1, X_3, \ldots$ are i.i.d. uniform on $[2, 3]$. For $f \in L^1(\pi)$ the strong law, used on each half of the path, gives
$$ \frac{1}{n} \sum_{k=0}^{n-1} f(X_k) \to \frac12 \int_0^1 f(y) \, dy + \frac12 \int_2^3 f(y) \, dy = \pi(f) \quad \text{almost surely.} $$
The chain also satisfies the hypotheses of Section 6.6 with $C = [0, 1]$: $P(x, \cdot)$ is the uniform law on $[2, 3]$ for every $x \in C$, and the return time to $C$ is $2$. No power $P^m$ satisfies Doeblin's condition, since $P^m(x, \cdot)$ and $P^m(x', \cdot)$ live on different intervals when $x \in [0, 1]$ and $x' \in [2, 3]$. @fig:gssc-periodic shows a path and its running mean.

::: figure fig:gssc-periodic {fig=c13-gssc-periodic width=0.95}
(a) The first 30 steps of the chain on $[0, 1] \cup [2, 3]$ from $X_0 = 0.5$; the path jumps between the two shaded bands at every step. (b) The running mean of $X_k$ over 2000 steps against $\log_{10} n$, with the limit $\pi(f) = \frac32$ for $f(x) = x$.
:::

## Aperiodicity

::: definition def:gssc-aperiodic (Aperiodic chain) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Let $P$ have an invariant probability $\pi$. The kernel $P$ is *periodic* if there are $d \ge 2$ and disjoint sets $E_1, \ldots, E_d \in \mathcal{E}$ with $\pi(E_1) > 0$, $P(x, E_{i+1}) = 1$ for $x \in E_i$ and $i < d$, and $P(x, E_1) = 1$ for $x \in E_d$. Otherwise $P$ is *aperiodic*.
:::

This is the definition of Roberts and Rosenthal [@robertsrosenthal2004, Section 3.2]. The chain on two intervals is periodic with $d = 2$. A kernel that satisfies Doeblin's condition with $m = 1$ is aperiodic: if $P(x, E_2) = 1$ for $x \in E_1$, then $\varepsilon \nu(E_2^c) \le P(x, E_2^c) = 0$, so $\nu(E_2) = 1$. Invariance gives $\pi(E_{i+1}) \ge \pi(E_i)$, so $E_d$ is not empty, and the same argument for $E_d$ gives $\nu(E_1) = 1$. This is impossible for disjoint sets. For general chains we state the convergence theorem without proof.

::: theorem thm:gssc-orey (Convergence of the laws) {lean="none: stated without proof; Mathlib has no recurrence theory for kernels"}
Let the σ-algebra $\mathcal{E}$ be countably generated. Let $P$ be Harris recurrent and aperiodic, with an invariant probability $\pi$. Then $d_{TV}(P^n(x, \cdot), \pi) \to 0$ as $n \to \infty$, for every $x \in E$.
:::

Roberts and Rosenthal prove the limit for $\pi$-almost every $x$ for a φ-irreducible aperiodic chain [@robertsrosenthal2004, Theorem 4], and they note that Harris recurrence gives it for every $x$. In the book of Meyn and Tweedie it is part of the aperiodic ergodic theorem [@meyntweedie1993, Theorem 13.0.1], with the period of Meyn and Tweedie. Roberts and Rosenthal note that their definition of aperiodicity suffices for φ-irreducible chains with an invariant law, and refer to [@meyntweedie1993, Theorem 5.4.4]. The proof again uses a coupling of two copies, but now they meet only at a random time with no bound on its tail. Under the hypotheses of Section 6.6, the chain is Harris recurrent with an invariant probability, so the theorem applies when the chain is aperiodic.

## What comes next

Chapter 7 turns the question around. There $\pi$ is given, for instance as a density known up to a constant, and we build a kernel $P$ with $\pi P = \pi$ that is easy to simulate: the Metropolis algorithm and the Gibbs sampler. Reversibility gives the invariance at once. A density bounded below gives small sets, and then the ergodic theorem of this chapter says that the averages of the simulated path estimate $\pi(f)$. Chapter 8 asks how fast. Drift functions, as in Section 6.7, and couplings, as in Section 6.8, give rates for the law of $X_n$ and a central limit theorem for the averages.

::: check chk:gssc-next

1. For the chain on two intervals, compute $\frac12 \bigl( P^n(x, \cdot) + P^{n+1}(x, \cdot) \bigr)$. Does it converge?
2. Show that the AR(1) chain with $\rho = 0.9$ is aperiodic. (Hint: $P(x, \cdot)$ has a positive density.)
:::
