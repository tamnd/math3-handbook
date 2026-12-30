---
title: Random bits cannot be compressed
---

A program that reads random bits cannot write a much shorter record of them from which the bits can be rebuilt, except with a small probability. The reason is counting: there are not enough short strings. This section proves this fact and turns it into a method for bounding running times.

Let $\{0, 1\}^*$ be the set of all finite bit strings, the empty string included, and let $|w|$ be the length of a string $w$. A map $E$ is injective if different inputs give different outputs.

::: lemma lem:alll-incompressible (Random strings are incompressible) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Let $N$ and $c$ be integers with $N \ge 0$ and $c \ge 0$. Let $B \subseteq \{0, 1\}^N$, and let $E \colon B \to \{0, 1\}^*$ be injective. If $r$ is uniform on $\{0, 1\}^N$, then

$$
\mathbb{P}\big(r \in B \text{ and } |E(r)| < N - c\big) < 2^{-c}.
$$
:::

::: proof
Put $L = N - c$. If $L \le 0$, no string has a length less than $L$, and the probability is $0$. Now let $L \ge 1$. There are $2^j$ strings of length $j$, so the number of strings of length less than $L$ is

$$
1 + 2 + \dots + 2^{L-1} = 2^L - 1.
$$

Since $E$ is injective, at most $2^L - 1$ elements $r$ of $B$ have $|E(r)| < L$. Each element of $\{0, 1\}^N$ has the probability $2^{-N}$. So the probability is at most $(2^{N-c} - 1)/2^N$, which is less than $2^{-c}$.
:::

The lemma says nothing about one fixed string. It is a statement about the uniform law: few strings have a short code, so a random string rarely has one. In the language of Kolmogorov complexity, a typical string has no description much shorter than itself. F5 Chapter 12 treats this language; we need only the count above.

## The method

Let an algorithm read random bits, and let $T$ be its number of steps. To bound $\mathbb{P}(T \ge t)$ we do three things.

1. Fix $t$ and a number $N_t$ such that the event $T \ge t$ is determined by the first $N_t$ bits. Let $B_t \subseteq \{0, 1\}^{N_t}$ be the set of the first $N_t$ bits of the runs with $T \ge t$.
2. Find a map $E_t$ on $B_t$ that is injective. Usually $E_t(r)$ is what the algorithm wrote during the run, together with its final state, and we show how to rebuild $r$ from them.
3. Show that $|E_t(r)| < N_t - c_t$ for all $r \in B_t$. Then @lem:alll-incompressible gives $\mathbb{P}(T \ge t) < 2^{-c_t}$.

The algorithm reads more bits the longer it runs. If its record grows more slowly than the bits that it reads, then $c_t$ grows with $t$, and long runs are rare. Tao called this an entropy compression argument [@tao2009entropy], and Fortnow wrote it in the language of Kolmogorov complexity [@fortnow2009kolmogorov].

::: example ex:alll-blocks (Waiting for a nonzero block)
An algorithm reads blocks of $3$ bits, and it stops at the first block that is not $000$. Let $T$ be the number of blocks that it reads. The event $T \ge t$ means that the first $t - 1$ blocks are $000$, so $\mathbb{P}(T \ge t) = 8^{-(t-1)}$.

Now use the method with $N_t = 3t$. The set $B_t$ is the set of strings of $3t$ bits whose first $t - 1$ blocks are $000$. Let $E_t(r)$ be the last block of $r$. It is injective on $B_t$, since all other bits of $r$ are $0$. Its length is $3 = 3t - (3t - 4) - 1$, so step 3 holds with $c_t = 3t - 4$. For $t \ge 2$ the lemma gives

$$
\mathbb{P}(T \ge t) < 2^{4 - 3t} = 2 \cdot 8^{-(t-1)}.
$$

The method loses only a factor of $2$ here.
:::

::: check chk:alll-incompressible

1. A map $E$ on $\{0, 1\}^{10}$ is injective. Show that $\mathbb{P}(|E(r)| \le 6) < 1/8$ for uniform $r$.
:::
