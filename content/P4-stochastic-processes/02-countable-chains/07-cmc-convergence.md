---
title: Convergence to equilibrium
---

The ergodic theorem is about averages along one path. The convergence theorem is about the law of $X_n$ at one large time. P1 proved it for finite chains by coupling (@thm:markov-convergence). The same coupling works on a countable set. The new point is that the coupled pair must meet, and on an infinite set this needs positive recurrence.

## The product chain

::: lemma lem:cmc-product-chain (The product chain) {lean="none: the proof needs that the return times of an aperiodic state contain all large times, a long number theory argument that is not in Lean yet"}
Let $P$ be irreducible and aperiodic on $S$, and let
$$ \tilde P\big((x, y), (x', y')\big) = P(x, x') \, P(y, y') $$
on $S \times S$. Then $\tilde P$ is irreducible and aperiodic. If $\pi$ is a stationary law of $P$, then $\pi \otimes \pi$, with $(\pi \otimes \pi)(x, y) = \pi(x) \pi(y)$, is a stationary law of $\tilde P$.
:::

::: proof
Fix $x$, $x'$, $y$ and $y'$. The set $\{n \ge 1 : P^n(x', x') > 0\}$ is closed under addition, and its greatest common divisor is $1$. By @lem:markov-aperiodic-power it contains every $n \ge n_0$, for some $n_0$. Choose $r$ with $P^r(x, x') > 0$. Then $P^{r+n}(x, x') \ge P^r(x, x') P^n(x', x') > 0$ for $n \ge n_0$. So $P^m(x, x') > 0$ for all large $m$, and in the same way $P^m(y, y') > 0$ for all large $m$. Since $\tilde P^m((x, y), (x', y')) = P^m(x, x') P^m(y, y')$, this is positive for all large $m$. So $\tilde P$ is irreducible, and its return times to a state include all large $m$, so it is aperiodic. Finally
$$ \sum_{x, y} \pi(x) \pi(y) P(x, x') P(y, y') = \pi(x') \pi(y') . $$
:::

Under $\tilde P$ the two coordinates are independent chains with the matrix $P$. The lemma fails without aperiodicity. For the walk on a cycle of even length that steps $\pm 1$, two copies that start at an odd distance stay at an odd distance and never meet.

## The convergence theorem

::: theorem thm:cmc-convergence (Convergence to equilibrium) {lean="none: the convergence theorem needs recurrence theory and coupling for chains, which Mathlib does not have"}
Let $P$ be irreducible, aperiodic and positive recurrent, with the stationary law $\pi$. Then for each initial law $\mu$,
$$ d_{TV}(\mu P^n, \pi) \to 0 \quad \text{as } n \to \infty . $$ {#eq:cmc-convergence}
In particular $P^n(x, y) \to \pi(y)$ for all $x, y \in S$.
:::

::: proof
Let $(X_n, Y_n)$ be the chain with the matrix $\tilde P$ of @lem:cmc-product-chain and the initial law $\mu \otimes \pi$. Then $X$ is a chain with the matrix $P$ from $\mu$, and $Y$ is a chain with the matrix $P$ from $\pi$, so $Y_n$ has the law $\pi$ for each $n$. By the lemma, $\tilde P$ is irreducible with a stationary law, so it is positive recurrent by @thm:cmc-positive-recurrence. Let $T$ be the first time $n$ with $X_n = Y_n$. It is at most the hitting time of the state $(b, b)$ for a fixed $b$, which is finite almost surely by @prop:cmc-recurrent-closed. So $T < \infty$ almost surely.

Let $Z_n = X_n$ for $n < T$ and $Z_n = Y_n$ for $n \ge T$. By the strong Markov property of the pair at $T$ (@thm:mkv-strong-markov), the processes $(X_{T+k})_{k \ge 0}$ and $(Y_{T+k})_{k \ge 0}$ are, given $\mathcal{F}_T$, chains with the matrix $P$ from the same state $X_T = Y_T$. So switching from $X$ to $Y$ at the time $T$ does not change the law, and $Z$ is a chain with the matrix $P$ from $\mu$. In particular $Z_n$ has the law $\mu P^n$. Since $Z_n = Y_n$ on $\{T \le n\}$, the coupling inequality (@lem:coupling-inequality) gives
$$ d_{TV}(\mu P^n, \pi) \le \mathbb{P}(Z_n \ne Y_n) \le \mathbb{P}(T > n) \to 0 . $$
With $\mu = \delta_x$, $|P^n(x, y) - \pi(y)| \le d_{TV}(\delta_x P^n, \pi)$.
:::

This is the proof of P1 with one more step: on a finite set the pair meets because the product chain is finite, and here it meets because the product chain is positive recurrent. This kind of coupling is usually credited to Doeblin [@doeblin1938]. @fig:cmc-coupling runs it for the reflected walk. The theorem gives no rate. On a finite set P1 found the rate $C \alpha^n$. On a countable set the rate depends on the tail of $T$, and Chapter 4 of this book studies it.

::: figure fig:cmc-coupling {fig=p4-cmc-coupling width=1.0}
The coupling of the proof for the reflected walk with $p = 0.4$, from numpy seed $4$. The copy $X$ starts at $0$ and the copy $Y$ at $8$. They move independently until they first meet, at the time $T = 33$ in the state $1$. After $T$ the path $Z$ follows $Y$, which here moves with $X$.
:::

For a chain that is not positive recurrent, the transient case of the proof of @thm:cmc-positive-recurrence gives $P^n(x, y) \to 0$. The same limit holds for null recurrent chains. We do not prove it here, and refer to [@norris1997, Theorem 1.8.5]. The proof of @thm:cmc-convergence does not carry over, since the product of two null recurrent chains can be transient (@exr:cmc-product-walks). @prop:cmc-null-fraction gives the weaker statement that the averages of $P^k(x, y)$ over $k < n$ tend to $0$.

::: example ex:cmc-rain-forecast (How far ahead does today's weather matter?)
For the rain chain, P1 found $P^n$ in a closed form for each two-state chain. With $\lambda = 1 - a - b \approx 0.3748$,
$$ P^n(x, 1) = \pi(1) + \lambda^n \big(\mathbf{1}_{\{x = 1\}} - \pi(1)\big) . $$
So the chance of rain three days after a wet day is $P^3(1, 1) \approx 0.2424$, and after a dry day it is $P^3(0, 1) \approx 0.1898$. After seven days these are $0.2011$ and $0.2001$, and their difference is $\lambda^7 \approx 0.00104$. A week ahead, today's weather tells almost nothing beyond the long-run fraction $\pi(1) \approx 0.2003$. Here $d_{TV}(\delta_x P^n, \pi) = |P^n(x, 1) - \pi(1)|$, which decreases as $\lambda^n$.
:::

## Periodic chains

A periodic chain does not converge, but it converges along the multiples of its period. P1 showed that the states of an irreducible chain all have the same period (@prop:markov-period-class).

::: proposition prop:cmc-cyclic (Cyclic classes) {lean="none: the proof rests on the convergence to equilibrium for Markov chains, which is not in Lean yet"}
Let $P$ be irreducible with the period $d$. Then $S$ is the disjoint union of sets $C_0, \ldots, C_{d-1}$ such that $P(y, z) > 0$ only if $y \in C_r$ and $z \in C_{r+1}$ for some $r$, with $C_d = C_0$. If $P$ is positive recurrent with the stationary law $\pi$, then $\pi(C_r) = 1/d$ for each $r$, and for $y \in C_r$ and $z \in C_s$,
$$ P^{nd + j}(y, z) \to d \, \pi(z) \quad \text{as } n \to \infty , $$ {#eq:cmc-cyclic}
where $j \in \{0, \ldots, d - 1\}$ and $j \equiv s - r$ modulo $d$. For the other residues of the time modulo $d$, $P^n(y, z) = 0$.
:::

::: proof
Fix a state $x$, and let $C_r$ be the set of the states $y$ with $P^n(x, y) > 0$ for some $n \equiv r$ modulo $d$. Each $y$ lies in some $C_r$, by irreducibility. Let $P^n(x, y) > 0$ and $P^{n'}(x, y) > 0$, and choose $m$ with $P^m(y, x) > 0$. Then $n + m$ and $n' + m$ are return times to $x$, so $d$ divides both, and $n \equiv n'$ modulo $d$. So the sets $C_r$ are disjoint. If $y \in C_r$ and $P(y, z) > 0$, then $z \in C_{r+1}$. So a path of length $\ell$ from $C_r$ ends in $C_{r + \ell}$, which proves the last claim.

On $C_r$ the matrix $P^d$ is a transition matrix, since $P^d(y, \cdot)$ lives on $C_r$ for $y \in C_r$. It is irreducible on $C_r$, since a path of $P$ from $y \in C_r$ to $z \in C_r$ has a length divisible by $d$. Its return times to $y$ are the return times of $P$ divided by $d$, whose greatest common divisor is $1$. So $P^d$ is aperiodic on $C_r$. For $z \in C_{r+1}$ only the states of $C_r$ lead to $z$ in one step, so summing $\pi(z) = \sum_y \pi(y) P(y, z)$ over $z \in C_{r+1}$ gives $\pi(C_{r+1}) = \pi(C_r)$. So $\pi(C_r) = 1/d$. In the same way $\pi P^d = \pi$ restricts to $C_r$, and $d \, \pi$ is a stationary law of $P^d$ on $C_r$. By @thm:cmc-positive-recurrence and @thm:cmc-convergence, $P^{nd}(w, z) \to d \, \pi(z)$ for $w, z \in C_s$. For $y \in C_r$,
$$ P^{nd + j}(y, z) = \sum_{w \in C_s} P^j(y, w) \, P^{nd}(w, z) \to d \, \pi(z) , $$
by dominated convergence, since $\sum_{w \in C_s} P^j(y, w) = 1$.
:::

We call the sets $C_r$ the cyclic classes of the chain. @fig:cmc-cyclic shows a chain with the period $3$ on $\{0, \ldots, 5\}$, with $C_0 = \{0, 1\}$, $C_1 = \{2, 3\}$ and $C_2 = \{4, 5\}$. Its moves are $P(0, 2) = P(0, 3) = \frac12$, $P(1, 2) = 1$, $P(2, 4) = \frac13$, $P(2, 5) = \frac23$, $P(3, 4) = 1$, $P(4, 0) = P(4, 1) = \frac12$ and $P(5, 0) = 1$. Its stationary law is $\pi = \frac{1}{42}(10, 4, 9, 5, 8, 6)$, so each class has the mass $\frac{14}{42} = \frac13$. The values $P^{3n}(0, 0)$ tend to $3 \pi(0) = \frac57$, and the averages tend to $\pi(0) = \frac{5}{21}$, as @eq:cmc-cesaro says.

::: figure fig:cmc-cyclic {fig=p4-cmc-cyclic width=1.0 panels=2}
A chain with the period $3$. (a) Its graph: each move goes from $C_r$ to $C_{r+1}$, with $C_3 = C_0$. (b) The values $P^n(0, 0)$ for $n \le 36$ (dots) are $0$ unless $3$ divides $n$, and on the multiples of $3$ they tend to $3 \pi(0) = \frac57$ (dashed). Their running means (curve) tend to $\pi(0) = \frac{5}{21}$ (dotted).
:::

::: check chk:cmc-convergence
1. For the rain chain, what is the least $n$ with $|P^n(0, 1) - \pi(1)| < 10^{-3}$?
2. Where does the proof of @thm:cmc-convergence use aperiodicity, and where does it use positive recurrence?
3. For the chain of @fig:cmc-cyclic, find the limits of $P^{3n+1}(0, 4)$ and of $P^{3n+2}(0, 4)$.
:::
