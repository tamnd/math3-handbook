---
title: Two sets of the same size
---

A bijective proof of D1 Chapter 1 shows that two finite sets $A$ and $B$ have the same size by a map $f \colon A \to B$ that is one to one and onto (@prop:cnt-same-size). In practice we give two maps, $f \colon A \to B$ and $g \colon B \to A$, and check that $g(f(a)) = a$ and $f(g(b)) = b$. Then each map is the inverse of the other, and both are bijections. This check is often easier than a direct proof that $f$ is one to one and onto, and it is the habit of this chapter: each bijection comes with its inverse.

## Compositions

A composition of a positive integer $n$ is a sequence $(a_1, \dots, a_k)$ of positive integers with $a_1 + \dots + a_k = n$. The order counts, so $1 + 2$ and $2 + 1$ are two different compositions of 3. The compositions of 3 are $3$, $2 + 1$, $1 + 2$ and $1 + 1 + 1$.

::: example ex:bij-compositions (Bars between dots)
Write $n$ dots in a row. There are $n - 1$ gaps between neighbouring dots. A composition $(a_1, \dots, a_k)$ puts a bar after the first $a_1$ dots, a bar after the next $a_2$ dots, and so on, with no bar after the last part. So it gives a set of $k - 1$ gaps, the gaps at the places $a_1$, $a_1 + a_2$, ..., $a_1 + \dots + a_{k-1}$. Conversely, a set of gaps cuts the row into blocks, and the sizes of the blocks from left to right form a composition. The two maps are inverse to each other. So the compositions of $n$ into $k$ parts number $\binom{n-1}{k-1}$, and the compositions of $n$ number $2^{n-1}$, the number of subsets of the gaps. For $n = 3$ the four subsets of the two gaps give the four compositions above.
:::

The same picture with $k - 1$ bars and $n - k$ dots, where the parts may be empty, gives the stars and bars of D1 Chapter 2 (@thm:stars-and-bars). Compositions with restricted parts lead to other counts, such as the Fibonacci numbers of @exr:bij-ones-twos.

## Maps that are $k$ to 1

A bijection is a map that is 1 to 1. A map $f \colon A \to B$ is $k$ to 1 when each element of $B$ has exactly $k$ preimages, that is, exactly $k$ elements $a$ with $f(a) = b$. Then $\lvert A \rvert = k \lvert B \rvert$. This is the division rule of D1 Chapter 2 (@prop:sel-division-rule), with the classes of $A$ given by the value of $f$. In an olympiad problem the map is the hard part, and the count of the preimages is often a small separate problem.

The lamps of IMO 2008 are a clean example. There are $2n$ lamps, numbered 1 to $2n$, all off at the start. At each step we switch one lamp, from off to on or from on to off. Let $k \ge n$ with $k - n$ even. Let $N$ be the number of sequences of $k$ steps that end with lamps 1 to $n$ on and lamps $n + 1$ to $2n$ off. Let $M$ be the number of such sequences in which no lamp $n + 1$ to $2n$ is ever switched on. A sequence is the list of the switched lamps, step by step, as in @fig:bij-lamps.

::: figure fig:bij-lamps {fig=d11-bij-lamps}
The map of @prop:bij-lamps for $n = 2$ lamps on each side and $k = 4$ steps: a row for each step, a column for each lamp, and a dot at the switched lamp. Left: the sequence $1, 1, 1, 2$ of the kind counted by $M$. Right: the $2^{k-n} = 4$ sequences of the kind counted by $N$ that the map sends to it. Each one moves an even number of the three switches of lamp 1 to lamp 3.
:::

::: proposition prop:bij-lamps (IMO 2008, Problem 5)
With $N$ and $M$ as above, $N = 2^{k-n} M$ [@imo2008].
:::

::: proof
A sequence of the kind counted by $M$ switches only lamps 1 to $n$, since a switch of lamp $n + i$ would turn it on. Lamp $i$ ends on, so it is switched an odd number of times. Let $f$ send a sequence of the kind counted by $N$ to the sequence in which each switch of a lamp $n + i$ becomes a switch of lamp $i$.

The image is of the kind counted by $M$. In the first sequence lamp $i$ is switched an odd number of times and lamp $n + i$ an even number of times, since lamp $i$ ends on and lamp $n + i$ ends off. In the image lamp $i$ is switched as often as the two together, an odd number of times, so it ends on. The lamps $n + 1$ to $2n$ are never switched in the image.

Now count the preimages of a sequence $m$ of the kind counted by $M$. Let lamp $i$ be switched $k_i$ times in $m$, so that each $k_i$ is odd and $k_1 + \dots + k_n = k$. A preimage chooses, for each lamp $i$, a set $T_i$ of the $k_i$ steps that switch lamp $i$. At these steps the preimage switches lamp $n + i$ in its place. The result ends in the right state exactly when lamp $n + i$ is switched an even number of times, that is, when each $T_i$ has even size. Then lamp $i$ is switched $k_i - \lvert T_i \rvert$ times, an odd number. By @prop:cnt-even-odd a set of $k_i \ge 1$ elements has $2^{k_i - 1}$ subsets of even size. So $m$ has
$$ 2^{k_1 - 1} \cdot 2^{k_2 - 1} \cdots 2^{k_n - 1} = 2^{k - n} $$
preimages, a number that does not depend on $m$. So $f$ is $2^{k-n}$ to 1, and $N = 2^{k-n} M$.
:::

The ratio is a power of 2 for every $n$ and $k$, but $M$ itself is a long alternating sum, which @exr:bij-lamps-count finds. This is typical. A many-to-one map can find the ratio of two counts when neither count is easy. A direct approach would have to compute both numbers and divide.

::: check chk:bij-same-size
1. List the compositions of 5 into 3 parts, and give the set of gaps of each.
2. For $n = 1$ and $k = 3$, list the $N = 4$ sequences of the lamps problem and the $M = 1$ sequence, and check @prop:bij-lamps.
3. In @fig:bij-lamps, why must lamp 2 be switched at step 4 in each of the four preimages?
:::
