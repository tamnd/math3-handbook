---
title: From sets to systems
---

A set $E$ of integers is a sequence of zeros and ones. The shift moves this sequence, and the share of ones in a long interval is an average along an orbit. In the limit the averages become a measure.

::: theorem thm:fmr-correspondence (Furstenberg's correspondence principle)
Let $E \subseteq \mathbb{Z}$. There are a standard invertible system $(X, \mathcal{B}, \mu, T)$ and a set $A \in \mathcal{B}$ with $\mu(A) = d^*(E)$, such that for all $k \ge 1$ and all $n_1, \dots, n_k \in \mathbb{Z}$
$$ d^*\big( E \cap (E - n_1) \cap \dots \cap (E - n_k) \big) \ge \mu\big( A \cap T^{-n_1}A \cap \dots \cap T^{-n_k}A \big) . $$ {#eq:fmr-correspondence}
:::

This is the **Furstenberg correspondence principle**. The set on the left contains $a$ exactly if all the numbers $a, a + n_1, \dots, a + n_k$ are in $E$. So a system in which $A$ has many joint returns gives many patterns in $E$.

::: proof
*The point.* Let $X = \{0, 1\}^{\mathbb{Z}}$. This is a compact metric space, and the shift $(Tx)_n = x_{n+1}$ is a homeomorphism. Let $A = \{ x : x_0 = 1 \}$. The set $A$ is open and closed. Let $\omega \in X$ be the sequence with $\omega_m = 1$ for $m \in E$ and $\omega_m = 0$ for $m \notin E$. For all integers $m$ and $n$
$$ T^m \omega \in T^{-n}A \iff \omega_{m + n} = 1 \iff m + n \in E \iff m \in E - n . $$ {#eq:fmr-dictionary}

*The measure.* By @eq:fmr-banach-density there are intervals $I_i = [M_i, M_i + N_i)$ with $N_i \to \infty$ and $\frac{1}{N_i} \lvert E \cap I_i \rvert \to d^*(E)$. Let
$$ \mu_i = \frac{1}{N_i} \sum_{m \in I_i} \delta_{T^m \omega} . $$
Each $\mu_i$ is a probability measure on $X$. The space $C(X)$ is separable (@cor:sw-separable). So a subsequence of the functionals $f \mapsto \int f \, d\mu_i$ converges at each $f \in C(X)$, by @prop:wtop-sequential. We keep the notation $\mu_i$ for the subsequence. The limit is a positive functional with the value $1$ at the function $1$. By @thm:rmk-riesz it is $f \mapsto \int f \, d\mu$ for a Borel probability measure $\mu$ on $X$.

*Invariance.* For $f \in C(X)$ the sums of $f(T^{m+1}\omega)$ and of $f(T^m \omega)$ over $m \in I_i$ differ in two terms. So $\int f \circ T \, d\mu_i - \int f \, d\mu_i$ is at most $\frac{2}{N_i} \max \lvert f \rvert$ in absolute value. Hence $\int f \circ T \, d\mu = \int f \, d\mu$ for each $f \in C(X)$, and $T$ keeps $\mu$ by the uniqueness in @thm:rmk-riesz. So $(X, \mathcal{B}, \mu, T)$ is a standard invertible system.

*The set.* The indicator function of $W = A \cap T^{-n_1}A \cap \dots \cap T^{-n_k}A$ is continuous, since $A$ is open and closed. By @eq:fmr-dictionary
$$ \mu_i(W) = \frac{1}{N_i} \Big\lvert I_i \cap E \cap (E - n_1) \cap \dots \cap (E - n_k) \Big\rvert . $$
The left side tends to $\mu(W)$. The right side is at most $\frac{s_{N_i}}{N_i}$, where $s_N$ is the largest number of elements that $E \cap (E - n_1) \cap \dots \cap (E - n_k)$ has in an interval of length $N$. This quotient tends to the upper Banach density. So @eq:fmr-correspondence holds. The same formula without the sets $E - n_j$ gives $\mu(A) = \lim \frac{1}{N_i} \lvert I_i \cap E \rvert = d^*(E)$.
:::

In @fig:fmr-correspondence the interval has $24$ places. The theorem takes longer and longer intervals.

::: figure fig:fmr-correspondence {fig=n16-fmr-correspondence width=0.95}
A set $E$ as a point of the shift. Each start $m$ in the interval $I$ with $m \in E$ and $m + 2 \in E$ is a point $T^m \omega$ in $A \cap T^{-2}A$. The share of these starts is the measure of $A \cap T^{-2}A$ for the averaged measure.
:::

::: example ex:fmr-odd-even (The odd numbers and random sets)
For the odd numbers the system has two points of measure $\frac12$, which $T$ exchanges, and $A$ is one of them. The number $\mu(A \cap T^{-n}A)$ is $\frac12$ for even $n$ and $0$ for odd $n$. Now put each integer into $E$ with probability $\frac12$, independently. Almost surely $E$ contains blocks of each length, so $d^*(E) = 1$, and $\mu$ may be the point mass at the sequence of ones. The intervals $[1, N]$ give the Bernoulli shift, with $\mu(A) = \frac12$.
:::

## What we have to prove

Let $k \ge 1$, and let $A$ be a set of positive measure in a system. We say that $A$ *returns along progressions of length $k$* if
$$ \liminf_{N \to \infty} \frac1N \sum_{n=0}^{N-1} \mu\big( A \cap T^{-n}A \cap T^{-2n}A \cap \dots \cap T^{-(k-1)n}A \big) > 0 . $$ {#eq:fmr-positive}
Furstenberg's theorem says that this holds for each system, each $A$ with $\mu(A) > 0$ and each $k$ (@thm:fmr-multiple-recurrence).

Let us see that it is enough. Let $d^*(E) > 0$, and take the system and the set $A$ of @thm:fmr-correspondence. If @eq:fmr-positive holds, then infinitely many terms of the sum are positive, so there is one with $n \ge 1$. By @eq:fmr-correspondence with $n_j = jn$ the set of all $a$ with $a, a + n, \dots, a + (k-1)n \in E$ has a positive upper Banach density. In particular it is not empty, and $E$ contains a progression of $k$ terms.

For $k = 1$ the mean in @eq:fmr-positive is $\mu(A)$. For $k = 2$ the mean ergodic theorem gives the limit $\int \lvert P 1_A \rvert^2 \, d\mu \ge \mu(A)^2$, where $P$ is the projection to the invariant functions. From $k = 3$ on, no theorem on one power of $T$ is enough.

Why do we ask for a positive mean, and not only for one good $n$? The proof builds the system from small pieces, and at each step it needs many good times of the piece before.

::: check chk:fmr-correspondence
1. Let $E$ be the multiples of $5$. Describe the system and $A$, and compute both sides of @eq:fmr-correspondence for $k = 1$ and $n_1 = 1$, $n_1 = 5$.
2. Where does the proof use that $A$ is open and closed?
3. Let $E$ consist of the even positive integers and of the negative integers $m$ with $m \equiv 0$ or $1 \pmod 5$. Compute $d^*(E)$ and both sides of @eq:fmr-correspondence for $n_1 = 1$, with the system of the proof.
:::
