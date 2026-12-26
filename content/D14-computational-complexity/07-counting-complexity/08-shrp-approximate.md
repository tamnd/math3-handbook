---
title: Counting approximately
---

Often we do not need each digit of a count. L. J. Stockmeyer showed that a good approximation is much easier than the exact number [@stockmeyer1983]. An oracle in $\mathrm{NP}$ and random coins are enough.

The idea is to measure a set with random equations. Each equation removes about half of the set. If the set is empty after about $k$ equations, then it had about $2^k$ elements. An oracle in $\mathrm{NP}$ sees if something is left.

## A test with random equations

Let $T \subseteq \{0, 1\}^M$ be a set, and let $k$ independent random equations for $M$ bits be given, as in @sec:shrp-unique. Let $Z_k$ be the number of the words of $T$ that fulfil all of them.

::: lemma lem:shrp-size-test (Is something left?) {lean="none: a variance of a sum of pairwise independent variables, for a family that Mathlib does not have"}
1. If $|T| \leq \frac18 \cdot 2^k$, then $Z_k \geq 1$ with probability at most $\frac18$.
2. If $|T| \geq 8 \cdot 2^k$, then $Z_k \geq 1$ with probability at least $\frac78$.
:::

::: proof
By @lem:shrp-survivor each word of $T$ survives with probability $2^{-k}$, and for two different words these events are independent. So $Z_k$ has the mean $\mu = |T| \, 2^{-k}$. By Markov's inequality (@thm:markov-inequality) $Z_k \geq 1$ has probability at most $\mu$. This is Part 1. The variance of $Z_k$ is the sum of the variances (@prop:indep-variance-pairwise), and each of them is at most $2^{-k}$. So $\operatorname{Var}(Z_k) \leq \mu$. By @thm:chebyshev-inequality
$$ \Pr[Z_k = 0] \leq \Pr[|Z_k - \mu| \geq \mu] \leq \frac{\operatorname{Var}(Z_k)}{\mu^2} \leq \frac{1}{\mu} \leq \frac18 $$
in Part 2.
:::

For sizes between $\frac18 \cdot 2^k$ and $8 \cdot 2^k$ the lemma says nothing. So the test finds $|T|$ up to a constant factor. A trick makes the factor small. If $|T|$ is known up to a factor $c$ and $T = S^\ell$ is the set of all lists of $\ell$ elements of $S$, then $|T| = |S|^\ell$, and $|S|$ is known up to the factor $c^{1/\ell}$.

## Stockmeyer's theorem

::: theorem thm:shrp-stockmeyer (Stockmeyer) {lean="none: Mathlib has no class of counting functions and no machines with an oracle in NP"}
Let $f \in \mathrm{\#P}$, and let $p \geq 1$ be a polynomial. There is a probabilistic machine in polynomial time with an oracle in $\mathrm{NP}$ that computes for each $x$ of length $n$ a rational number $F$ with
$$ \left( 1 - \frac{1}{p(n)} \right) f(x) \leq F \leq \left( 1 + \frac{1}{p(n)} \right) f(x) $$ {#eq:shrp-stockmeyer}
with probability at least $1 - 2^{-n}$.
:::

::: proof
Let $m = q(n) \geq 1$ be the length of the certificates, let $B \in \mathrm{P}$ be the set for $f$, and let $S = \{y \in \{0, 1\}^m : \langle x, y \rangle \in B\}$. So $f(x) = |S|$. Write $p$ for $p(n)$.

*Zero.* The machine asks if $S$ is empty. If it is, the machine answers $F = 0$, and this is exact. From now on $|S| \geq 1$.

*The tests.* Let $\ell = 12 p$, $M = m \ell$ and $T = S^\ell \subseteq \{0, 1\}^M$. For each $k \in \{1, \dots, M + 3\}$ the machine makes $t = 4 (M + 3 + n)$ independent tests. In a test it draws $k$ random equations for $M$ bits, and it asks if some word of $T$ fulfils them. This is a question to a set in $\mathrm{NP}$, since a certificate is the word itself. The question contains $x$, $1^{\ell}$ and the equations, which are $k (M + 1)$ bits.

*The votes.* We call $k$ *low* if $|T| \geq 8 \cdot 2^k$, and *high* if $|T| \leq \frac18 \cdot 2^k$. For a low $k$ a test says "no" with probability at most $\frac18$, and for a high $k$ it says "yes" with probability at most $\frac18$. By @thm:hoeffding at least half of the $t$ tests are wrong with probability at most
$$ \exp \left( - \frac{2 (\frac38 t)^2}{t} \right) = \exp \left( - \frac{9 t}{32} \right) = \exp \left( - \frac98 (M + 3 + n) \right) . $$
There are $M + 3$ values of $k$, and $M + 3 \leq \exp(M + 3)$. So with probability at least $1 - 2^{-n}$ the majority is right for all low and all high $k$ at the same time. We assume this from now on.

*The first "no".* Let $k^*$ be the least $k$ without a majority for "yes". It exists: $k = M + 3$ is high, since $|T| \leq 2^M$. The number $k^*$ is not low, so $|T| < 8 \cdot 2^{k^*}$. If $k^* \geq 2$, then $k^* - 1$ is not high, so $|T| > \frac{1}{16} \cdot 2^{k^*}$. For $k^* = 1$ this is true because $|T| \geq 1$.

*The root.* Let $R = 2^{k^* / \ell}$. We take roots of order $\ell$ in the two bounds and get
$$ 2^{-3/\ell} \, |S| < R < 2^{4/\ell} \, |S| . $$ {#eq:shrp-root}
Since $2^t \leq 1 + t$ for $0 \leq t \leq 1$, the right factor is at most $1 + \frac{1}{3p}$. And $2^{-3/\ell} = 2^{-1/(4p)} \geq 1 - \frac{1}{4p}$, since $2^{-t} \geq 1 - t$ for $t \geq 0$.

*Rounding.* Let $j$ be the least number with $2^j \geq 2p$, and let $F$ be the least multiple of $2^{-j}$ with $F^\ell \geq 2^{k^*}$. A binary search with integers of polynomial length finds it. Since $R \geq 1$, we have $R \leq F \leq R + \frac{1}{2p} \leq (1 + \frac{1}{2p}) R$. So
$$ F \leq \left( 1 + \frac{1}{2p} \right) \left( 1 + \frac{1}{3p} \right) |S| \leq \left( 1 + \frac{1}{p} \right) |S| , \qquad F \geq \left( 1 - \frac{1}{4p} \right) |S| . $$
:::

::: example ex:shrp-stockmeyer (A set with 1000 elements)
Let $|S| = 1000$. For $\ell = 1$ the values $k \leq 6$ are low, because $8 \cdot 2^6 = 512$, and the values $k \geq 13$ are high, because $\frac18 \cdot 2^{13} = 1024$. So $k^*$ lies between $7$ and $13$, and $R$ between $128$ and $8192$.

For $\ell = 120$ we have $\log |T| \approx 1195.9$. The values $k \leq 1192$ are low and the values $k \geq 1199$ are high. So $1193 \leq k^* \leq 1199$, and $R$ lies between $983$ and $1019$. This is within $2$ percent of $|S|$.
:::

## The third level

Do we need the coins? They choose equations. A quantifier can choose them too, and a second quantifier can check them.

::: theorem thm:shrp-third-level (Approximation without coins) {lean="none: Mathlib has no polynomial hierarchy"}
Let $f \in \mathrm{\#P}$, and let $p \geq 1$ be a polynomial. A deterministic machine in polynomial time with an oracle in $\Sigma_2^p$ computes a number $F$ with @eq:shrp-stockmeyer for each $x$.
:::

::: proof
Let $T \subseteq \{0, 1\}^M$ with $M \geq 1$ and $|T| \geq 1$. For a list $h$ of $k$ equations let $h(y)$ be the word of the $k$ bits $a \cdot y + b$. We say that $h$ *isolates* $y \in T$ if $h(z) \neq h(y)$ for all $z \in T$ with $z \neq y$. Let $I(k)$ be the statement: there are lists $h_1, \dots, h_M$ such that each $y \in T$ is isolated by one of them.

*Small sets.* If $|T| \leq 2^{k-1}$, then $I(k)$ is true. For two different words $h(y) = h(z)$ has probability $2^{-k}$. So a random $h$ does not isolate $y$ with probability less than $2^{k-1} \cdot 2^{-k} = \frac12$, and $M$ independent lists all fail for $y$ with probability less than $2^{-M}$. There are at most $2^M$ words in $T$. So with positive probability no word is left without a list.

*Large sets.* If $I(k)$ is true, then $|T| \leq M \cdot 2^k$. The words that $h_i$ isolates have different values $h_i(y)$, so there are at most $2^k$ of them.

*The level.* The statement $I(k)$ says: there are $h_1, \dots, h_M$ such that for all $y, z_1, \dots, z_M$ there is an $i$ for which the following is false: $y, z_i \in T$, $z_i \neq y$ and $h_i(z_i) = h_i(y)$. A machine tries the $M$ numbers $i$. So for $T = S^\ell$ as before these are questions to one set in $\Sigma_2^p$.

*The value.* The machine first asks if $S$ is empty. Then it finds the least $k^* \geq 0$ for which $I(k^*)$ is true. It is at most $M + 1$, and
$$ \tfrac14 \cdot 2^{k^*} < |T| \leq M \cdot 2^{k^*} . $$
The left bound holds for $k^* \geq 1$ since $I(k^* - 1)$ is false, and for $k^* = 0$ since $|T| \geq 1$. Take $\ell = 16 m p^2$ and $u = mp$. Then $\frac{1}{\ell} \log M = \frac{4 + 2 \log u}{16 m p^2} \leq \frac{4u}{16 m p^2} = \frac{1}{4p}$, and $\frac{2}{\ell} \leq \frac{1}{8p}$. So $R = 2^{k^*/\ell}$ fulfils $2^{-1/(4p)} |S| \leq R < 2^{1/(8p)} |S|$. The rest is the last step of the proof before.
:::

@fig:shrp-scale compares the two ways to count. An approximation up to the factor $1 \pm 1/p(n)$ needs a machine for $\Delta_3^p = \mathrm{P}^{\Sigma_2^p}$. The exact number decides all sets of all levels.

::: figure fig:shrp-scale {fig=d14-shrp-scale width=0.95}
Classes from left to right, each contained in the next. A machine with the power of $\Delta_3^p$ counts approximately. Exact counts are the oracle of $\mathrm{P}^{\mathrm{\#P}}$, which contains the whole hierarchy.
:::

The last inclusion in the figure holds since $\mathrm{P}^{\mathrm{\#P}} = \mathrm{P}^{\mathrm{PP}}$ (@exr:shrp-pp-oracle) and $\mathrm{PP} \subseteq \mathrm{PSPACE}$ (@prop:bppr-pp).

::: pitfall pit:shrp-differences (Differences lose the approximation)
Two good approximations do not give a good approximation of the difference. The number $4^{3m} s$ of @thm:shrp-valiant is a permanent with negative entries, so it is a difference of two counts. For the matrix of a formula with $s = 0$ both counts are equal, and only the exact values show it. So @thm:shrp-stockmeyer says nothing about permanents with negative entries.
:::

::: check chk:shrp-approximate
1. Why does the machine ask if $S$ is empty before all other steps? Which step of the proof uses $|S| \geq 1$?
2. Let $p = 1$, $m = 5$ and $n = 10$. What are $\ell$, $M$ and $t$, and for how many values of $k$ does the machine make tests?
3. Let $|T| \leq 2^{k-1}$. A random list $h$ isolates more than half of $T$ on average. Why does the proof of @thm:shrp-third-level take $M$ lists?
:::
