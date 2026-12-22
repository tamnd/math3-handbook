---
title: Efficient adversaries
---

## Efficient adversaries {#sec:secd-efficient}

Shannon's theorem breaks every cipher with short keys, but the attack tries all keys. For keys of 128 bits, a machine that tests $10^{18}$ keys each second needs about $1.08 \cdot 10^{13}$ years. An adversary who can do this does not exist. So we bound the time of the adversary, and we ask how the time grows with the length of the key.

From now on each algorithm of a scheme gets a security parameter $\lambda$, a positive integer such as 128. It gets it as the word $1^\lambda$ of $\lambda$ ones, so that its input has the length $\lambda$ at least. A cipher is then a family, with one key law $\mathrm{Gen}(1^\lambda)$ and one message set $\{0, 1\}^{\ell(\lambda)}$ for each $\lambda$. The length $\ell(\lambda)$ is at most a polynomial in $\lambda$. It can be computed in polynomial time, and the three algorithms run in polynomial time.

::: definition def:secd-efficient (Efficient adversary)
An **efficient adversary** is a probabilistic algorithm $\mathcal{A}$ with a polynomial $p$ such that, with the input $1^\lambda$, it stops after at most $p(\lambda)$ steps. This holds for all $\lambda$, all its random choices and all messages that it receives. It is one algorithm for all $\lambda$, and a random bit costs one step.
:::

We use the word efficient for other algorithms in the same sense. Some books give the adversary a table of advice for each $\lambda$, and call it non-uniform [@goldreich2001, Chapter 1]. The proofs of this chapter also work for such adversaries.

The definition measures growth. Take a cipher whose keys have $10 \log_2 \lambda$ bits, rounded up. It has at most $2\lambda^{10}$ keys, and an efficient adversary tries them all. With keys of $\lambda$ bits the same attack takes $2^\lambda$ steps, and no polynomial bounds that.

An efficient adversary can still guess the key, and then it is right with probability $2^{-\lambda}$. So we cannot ask for the advantage 0. We ask for an advantage that no polynomial number of tries makes visible.

::: definition def:secd-negligible (Negligible function)
A function $\nu$ from the positive integers to $[0, \infty)$ is **negligible** if for each positive integer $c$ there is a $\lambda_0$ with
$$ \nu(\lambda) \le \lambda^{-c} \quad \text{for all } \lambda \ge \lambda_0 . $$ {#eq:secd-negligible}
:::

The function $2^{-\lambda}$ is negligible, and so is $2^{-\sqrt\lambda}$. The function $\lambda^{-10}$ is not: the condition fails for $c = 11$. In @fig:secd-negligible, $2^{-n}$ falls below $n^{-10}$ for good at $n = 59$, but $2^{-\sqrt n}$ only at $n = 20520$. Negligible is a statement about large $\lambda$, and it says nothing about $\lambda = 128$.

::: figure fig:secd-negligible {fig=c9-secd-negligible width=0.86}
The functions $2^{-n}$, $2^{-\sqrt n}$ and $n^{-10}$, with logarithmic scales on both axes. The first two are negligible and pass under $n^{-10}$ at the marked places. The third is not negligible.
:::

::: proposition prop:secd-negligible-rules (Rules for negligible functions)
Let $\nu$ and $\nu'$ be negligible, and let $p$ be a polynomial with $p(\lambda) \ge 0$ for all $\lambda \ge 1$.

1. $\nu + \nu'$ is negligible, and so is each function $\mu$ with $0 \le \mu \le \nu$.
2. $p\,\nu$ is negligible.
3. Let $\mu_1, \mu_2, \ldots$ be functions with $0 \le \mu_i(\lambda) \le \nu(\lambda)$ for all $i$ and all $\lambda$, with one $\nu$ for all $i$. Then $\sum_{i \le p(\lambda)} \mu_i(\lambda)$ is negligible in $\lambda$.
:::

The proofs are @exr:secd-negligible-rules. The rules fit efficient adversaries. Polynomially many tries, each with a negligible chance, succeed with negligible probability by the union bound.

::: pitfall pit:secd-common-bound (One bound for all terms)
Rule 3 needs the common bound $\nu$. Let $\mu_i(\lambda) = 1$ if $\lambda = i$, and $0$ otherwise. Each $\mu_i$ is negligible, since it is 0 from $i + 1$ on. But $\sum_{i \le \lambda} \mu_i(\lambda) = 1$ for each $\lambda$. A hybrid argument with $p(\lambda)$ steps therefore needs one adversary for all steps. The random index in @cor:secd-many-samples gives it.
:::

::: definition def:secd-one-secure (Security for one message)
A cipher is secure for one message if for each efficient adversary $\mathcal{A}$ the advantage $\mathrm{Adv}(\mathcal{A})$ in the one-message game of @def:secd-one-message, as a function of $\lambda$, is negligible. In the game all algorithms get $1^\lambda$, and $\mathcal{A}$ chooses $m_0, m_1 \in \{0, 1\}^{\ell(\lambda)}$.
:::

A perfectly secret cipher is secure for one message by @prop:secd-perfect-game. From an assumption, Chapters 2 and 3 build ciphers that are secure for one message with $\ell(\lambda)$ far above $\lambda$. The same weakening applies to two laws.

::: definition def:secd-indistinguishable (Computational indistinguishability)
Let $X = (X_\lambda)$ and $Y = (Y_\lambda)$ be families of random variables, where $X_\lambda$ and $Y_\lambda$ are words of at most polynomial length in $\lambda$. They are **computationally indistinguishable** if for each efficient distinguisher $\mathcal{D}$ the function
$$ \lvert \Pr[\mathcal{D}(1^\lambda, X_\lambda) = 1] - \Pr[\mathcal{D}(1^\lambda, Y_\lambda) = 1] \rvert $$ {#eq:secd-indistinguishable}
is negligible. The distinguisher sees one word, from one of the two families.
:::

::: proposition prop:secd-indist-equivalence (Rules for indistinguishable families)
1. Computational indistinguishability is an equivalence relation on families of random words of at most polynomial length.
2. If $X$ and $Y$ are computationally indistinguishable and $f$ is an efficient algorithm, then so are $f(1^\lambda, X_\lambda)$ and $f(1^\lambda, Y_\lambda)$.
3. If $\Delta(X_\lambda, Y_\lambda)$ is negligible, then $X$ and $Y$ are computationally indistinguishable.
:::

The proof is @exr:secd-indist-equivalence, and it names each bound. Rule 1 allows a chain of fixed length. For a chain that grows with $\lambda$, use @cor:secd-many-samples: if $X$ and $Y$ can be sampled by efficient algorithms, then $p(\lambda)$ independent copies of $X$ and of $Y$ are again indistinguishable. The converse of rule 3 is false if pseudorandom generators exist, as Chapter 2 shows.

Practice has a fixed key length, and there a statement about large $\lambda$ does not help. A concrete statement names numbers. A scheme has 128-bit security if each attack of cost $t$ has advantage at most about $t/2^{128}$, where $t$ counts steps such as one test of a key. An attack with $2^{40}$ steps then has advantage at most about $2^{-88}$. We state each proof so that both forms can be read from it: with exact times and advantages, and then with the words efficient and negligible.

::: check chk:secd-efficient
1. An algorithm runs in time $\lambda^{\log_2 \lambda}$. Is it efficient? Is $1/\lambda^{\log_2 \lambda}$ negligible?
2. An adversary has advantage $\lambda^{-5}$ when $\lambda$ is a power of 2, and $0$ otherwise. Is the advantage negligible?
3. Explain why the message set $\{0, 1\}^{\ell(\lambda)}$ must have $\ell$ at most a polynomial.
:::
