---
title: Independent trials
---

A gambler watches a roulette wheel give red ten times in a row and bets on black, because "black is due". Our model of the wheel says that the spins are independent. Then the ten reds change nothing, and black has the same probability as at the first spin. To make this precise we need a model in which there are infinitely many spins, all independent. Chapter 1 met such a model for coin tossing. This section says what independence means in it and computes with it.

## The model {#sec:cp-coin-model}

Fix a number $p$ with $0 < p < 1$, the probability of a head. An outcome is an infinite sequence $\omega = (\omega_1, \omega_2, \dots)$ of zeros and ones, where $\omega_n = 1$ means a head at toss $n$. So $\Omega = \{0, 1\}^{\mathbb{N}_{\ge 1}}$, the set of all such sequences. For a finite word $a_1 a_2 \dots a_n$ of zeros and ones, the set
$$[a_1 \dots a_n] = \{\omega \in \Omega : \omega_1 = a_1, \dots, \omega_n = a_n\}$$
holds the outcomes that start with this word. The first $n$ tosses give the word, and the rest is free. If the tosses are independent, the probability of this set must be
$$\mathbb{P}([a_1 \dots a_n]) = p^{k} (1 - p)^{n - k}, \quad \text{where } k = a_1 + \dots + a_n \text{ is the number of heads.}$$

::: theorem thm:cp-coin-tossing (The model of infinite coin tossing)
Let $\mathcal{F}$ be the smallest $\sigma$-algebra on $\Omega = \{0, 1\}^{\mathbb{N}_{\ge 1}}$ that contains all the sets $[a_1 \dots a_n]$. There is exactly one probability measure $\mathbb{P}$ on $(\Omega, \mathcal{F})$ with $\mathbb{P}([a_1 \dots a_n]) = p^k (1 - p)^{n - k}$ for every finite word. In this space the events $H_n = \{\omega : \omega_n = 1\}$, for $n = 1, 2, \dots$, are mutually independent, and $\mathbb{P}(H_n) = p$.
:::

::: lean thm:cp-coin-tossing
:::

The existence and uniqueness of $\mathbb{P}$ is the same kind of statement as the existence of the uniform probability on $[0, 1]$ in Chapter 1, and it is proved in N6 in the same way. We prove the second part from the first.

::: proof
We take the existence and uniqueness of $\mathbb{P}$ from N6. The event $H_n$ is the disjoint union of the $2^{n-1}$ sets $[a_1 \dots a_{n-1} 1]$. The set with $k$ heads among $a_1, \dots, a_{n-1}$ has probability $p^{k+1} (1-p)^{n-1-k}$, and there are $\binom{n-1}{k}$ such words, so by the binomial theorem
$$\mathbb{P}(H_n) = p \sum_{k=0}^{n-1} \binom{n-1}{k} p^k (1-p)^{n-1-k} = p \, (p + 1 - p)^{n-1} = p.$$
Now let $n_1 < n_2 < \dots < n_m$ be finitely many tosses. The event $H_{n_1} \cap \dots \cap H_{n_m}$ fixes $m$ places of the first $n_m$ letters to 1 and leaves the other $n_m - m$ places free. Sum the probabilities of the words of length $n_m$ in it, in the same way: each free place contributes a factor $p + (1 - p) = 1$, and each fixed place a factor $p$. So $\mathbb{P}(H_{n_1} \cap \dots \cap H_{n_m}) = p^m = \mathbb{P}(H_{n_1}) \cdots \mathbb{P}(H_{n_m})$.
:::

By @prop:cp-independent-complements the tails $T_n = H_n^c$, and any mix of heads and tails at distinct tosses, are mutually independent too. So in this model the gambler is wrong: for any word $a_1 \dots a_{10}$,
$$\mathbb{P}(H_{11} \mid [a_1 \dots a_{10}]) = \frac{p^{k+1} (1-p)^{10-k}}{p^k (1-p)^{10-k}} = p.$$
The past tosses do not change the next one.

## Waiting for the first head {#sec:cp-first-head}

Let $W_n$ be "the first head comes at toss $n$", that is $T_1 \cap \dots \cap T_{n-1} \cap H_n$. By independence,
$$\mathbb{P}(W_n) = (1 - p)^{n-1} p.$$
The events $W_1, W_2, \dots$ are disjoint, and by the geometric series $\sum_{n \ge 1} (1-p)^{n-1} p = p/(1 - (1 - p)) = 1$. So with probability 1 a head comes at some toss. We can also see this from the other side. The event "no head ever" is the intersection of the shrinking events $T_1 \cap \dots \cap T_n$, which have probability $(1 - p)^n$. By the continuity of probability from above (Chapter 1),
$$\mathbb{P}(\text{no head ever}) = \lim_{n \to \infty} (1 - p)^n = 0.$$

::: example ex:cp-taking-turns (Taking turns)
Ann and Ben take turns to toss a coin with $\mathbb{P}(\text{head}) = p$. Ann tosses first, and the first person to toss a head wins. Ann wins when the first head comes at an odd toss, so
$$\mathbb{P}(\text{Ann wins}) = \sum_{j=0}^{\infty} \mathbb{P}(W_{2j+1}) = \sum_{j=0}^{\infty} (1-p)^{2j} p = \frac{p}{1 - (1 - p)^2} = \frac{1}{2 - p}.$$
For a fair coin Ann wins with probability $2/3$. To go first is a large advantage. As $p$ falls toward $0$, the game lasts longer, Ann's chance of winning falls toward $1/2$, and the advantage of going first goes to 0.
:::

## Other trials {#sec:cp-other-trials}

Nothing in the model needs two outcomes. Take a die rolled again and again, letters typed at random, or patients in a trial, each with the same chance of recovery. Each of these is a sequence of independent trials, built in the same way on the set of infinite sequences of outcomes. We use such models from here on, with the existence taken from N6.

::: example ex:cp-first-double-six (The first double six)
Throw two dice again and again. A double six has probability $1/36$ at each throw, independently. The probability that no double six comes in the first $n$ throws is $(35/36)^n$. This is below $1/2$ for the first time when $n = 25$: $(35/36)^{24} \approx 0.509$ and $(35/36)^{25} \approx 0.494$. So 25 throws give a better than even chance of a double six. This question, asked by a gambler of Pascal's time, helped to start the theory of probability.
:::

::: pitfall
"Black is due" is the gambler's fallacy. In a model of independent trials the past does not change the future. Suppose that a real wheel gives red far more often than half the time. Then the right conclusion is that the model may be wrong, for example that the wheel is biased. In that case red is more likely, not less.
:::

::: check chk:cp-trials
1. A fair coin is tossed. Find the probability that the first head comes at toss 4.
2. A fair die is rolled until the first six. Find the probability that more than 6 rolls are needed.
3. In @ex:cp-taking-turns with a fair die instead of a coin (the first six wins), find the probability that the first player wins.
:::
