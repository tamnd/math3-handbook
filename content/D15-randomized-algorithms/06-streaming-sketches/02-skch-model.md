---
title: The model
---

Throughout the chapter we write $[n] = \{1, \dots, n\}$ for the set of possible items.

::: definition def:skch-stream (Stream and frequency vector) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
A stream over $[n]$ is a finite sequence $\sigma = (a_1, \dots, a_N)$ with $a_j \in [n]$. Its length is $N$. The frequency vector of $\sigma$ is $f = (f_1, \dots, f_n)$, where $f_i = |\{j : a_j = i\}|$ is the number of copies of $i$.

More generally, a stream of updates is a sequence of pairs $(a_j, c_j)$ with $a_j \in [n]$ and $c_j \in \mathbb{Z}$. Its frequency vector has $f_i = \sum_{j : a_j = i} c_j$. In the cash register model every $c_j$ is positive. In the turnstile model the $c_j$ may be negative.
:::

A plain stream is the cash register model with every $c_j = 1$. A streaming algorithm reads the items once, in their order, and keeps a state between them. We make "memory" exact as follows. A deterministic streaming algorithm over $[n]$ is given by a set $Q$ of states, a start state $q_0 \in Q$, a step map $\tau \colon Q \times [n] \to Q$ and an output map $\mathrm{out} \colon Q \to \mathbb{R}$. On the stream $(a_1, \dots, a_N)$ it computes $q_j = \tau(q_{j - 1}, a_j)$ for $j = 1, \dots, N$ and outputs $\mathrm{out}(q_N)$. It uses $s$ bits of memory if $|Q| \le 2^s$. The program itself is not counted. A randomized streaming algorithm draws a random seed before the first item, and each map may depend on the seed. This is the **streaming model**.

The machine is the word RAM of D12 Chapter 1 with a fair coin of unit cost. All the randomized algorithms of this chapter are Monte Carlo algorithms: they always stop, and their answer is good with a stated probability.

::: definition def:skch-frequency-moment (Frequency moments) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $f$ be the frequency vector of a stream. For $k \ge 1$ the $k$-th **frequency moment** is $F_k = \sum_{i=1}^{n} f_i^k$. The moment $F_0$ is the number of indices $i$ with $f_i \ne 0$, and $F_\infty = \max_i |f_i|$.
:::

For a plain stream, $F_0$ is the number of distinct items and $F_1 = N$ is the length. We also write $\lVert f \rVert_1 = \sum_i |f_i|$ and $\lVert f \rVert_2 = \sqrt{F_2}$. An estimate $y$ of a number $F > 0$ is within a factor $c \ge 1$ if $F/c \le y \le cF$. It is within $1 \pm \varepsilon$ if $|y - F| \le \varepsilon F$.

A counter that adds $1$ for each item computes $F_1$ exactly in $\lceil \log_2(N + 1) \rceil$ bits. The next proposition shows that $F_0$ is different. Its proof uses the binary entropy $H(\alpha) = -\alpha\log_2\alpha - (1 - \alpha)\log_2(1 - \alpha)$, and $H(1/4) = 0.811278$ to six digits.

::: proposition prop:skch-deterministic-lower (Deterministic algorithms for distinct items) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $n \ge 2$, and let $N = \lfloor n/2 \rfloor$.

1. A deterministic streaming algorithm over $[n]$ that outputs $F_0$ exactly on every stream uses at least $n$ bits.
2. A deterministic streaming algorithm over $[n]$ that outputs $F_0$ within a factor $1.1$ on every nonempty stream uses at least $(1 - H(1/4))N \ge 0.188N$ bits.
:::

::: proof
Two streams that lead to the same state get the same output after every common continuation, since the later states are then equal.

Part 1. For each set $S \subseteq [n]$ let $\sigma_S$ be the stream of the elements of $S$ in increasing order. Suppose that $\sigma_S$ and $\sigma_T$ lead to the same state for some $S \ne T$, and say that $i \in S \setminus T$ (otherwise swap the names). With the empty continuation, the outputs are $|S|$ and $|T|$, so $|S| = |T|$. With the continuation $(i)$, the outputs are $F_0 = |S|$ and $F_0 = |T| + 1$, so $|S| = |T| + 1$. This is a contradiction. So the $2^n$ streams $\sigma_S$ lead to $2^n$ different states, and $2^s \ge |Q| \ge 2^n$.

Part 2. Step 1: a code. Let $d = \lfloor N/4 \rfloor + 1$ and $r = d - 1$. The ball of radius $r$ about a word of $\{0, 1\}^N$ has $V = \sum_{j \le r} \binom{N}{j}$ words in the Hamming distance. Choose words $x^{(1)}, x^{(2)}, \dots$ one by one, each at distance at least $d$ from all words chosen before. This is possible while the chosen balls do not cover $\{0, 1\}^N$. So it gives a set $C$ of words with pairwise distances at least $d$ and $|C| \ge 2^N/V$.

Step 2: the size of the ball. Let $\alpha = 1/4$, so $r \le \alpha N$. For $j \le \alpha N$ we have $\alpha^j(1 - \alpha)^{N - j} = (1 - \alpha)^N (\frac{\alpha}{1 - \alpha})^j \ge \alpha^{\alpha N}(1 - \alpha)^{(1 - \alpha)N}$, since $\frac{\alpha}{1 - \alpha} \le 1$. By the binomial theorem,
$$
\begin{aligned}
    1 &= \sum_{j=0}^{N} \binom{N}{j}\alpha^j(1 - \alpha)^{N - j}
    \ge V\alpha^{\alpha N}(1 - \alpha)^{(1 - \alpha)N} \\
    &= V \cdot 2^{-H(\alpha)N} .
    \end{aligned}
$$
So $V \le 2^{H(1/4)N}$ and $|C| \ge 2^{(1 - H(1/4))N}$.

Step 3: the streams. For $x \in C$ let $S_x = \{2j - 1 + x_j : 1 \le j \le N\}$, a set of $N$ items of $[2N] \subseteq [n]$, and let $\sigma_x$ list $S_x$ in increasing order. For $x \ne y$ in $C$ the sets $S_x$ and $S_y$ differ in the places $j$ with $x_j \ne y_j$. So $|S_x \cup S_y| = N + \mathrm{dist}(x, y) \ge N + d$.

Step 4: the contradiction. Suppose that $\sigma_x$ and $\sigma_y$ lead to the same state for some $x \ne y$. Continue both with $\sigma_x$. The stream $\sigma_x\sigma_x$ has $F_0 = N$, and $\sigma_y\sigma_x$ has $F_0 \ge N + d > \frac{5}{4}N$. The common output $z$ satisfies $z \le 1.1N$ and $z \ge (N + d)/1.1 > 1.136N$. This is impossible, so the words of $C$ lead to different states. Hence $2^s \ge |C|$, and $s \ge (1 - H(1/4))N$, where $1 - H(1/4) = 0.188722$ to six digits.
:::

Both parts are claims about every stream. A randomized algorithm only has to be good with high probability on each fixed stream, and the following sections show that this changes the answer. Alon, Matias and Szegedy proved part 2 in the form "relative error $0.1$" with a family of sets of size $n/4$ [@alonmatiasszegedy1999, Proposition 3.7]. @exr:skch-equality-reduction gives a weaker form of part 1 from the bound for equality in Chapter 4.

::: check chk:skch-model

1. A stream of updates is $(3, 2), (1, 5), (3, -1)$ over $[3]$. Give $f$, $F_0$ and $F_2$. Which model is it?
2. In part 1, why must the stream $\sigma_S$ use the elements of $S$ in a fixed order?
3. For $N = 8$, what are $d$ and $r$, and what is the bound $2^N/V$?
:::
