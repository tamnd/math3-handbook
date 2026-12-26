---
title: Data processing
---

A camera takes a picture of a street, a program compresses the picture, and another program counts the cars. No program can add knowledge about the street that was not in the picture. We now state and prove this.

::: definition def:mutu-markov-triple (Markov triple) {lean="none: Mathlib has conditional independence, but this form for three finite variables is new"}
Random variables $X, Y, Z$ with finitely many values form a **Markov triple of random variables**, written $X \to Y \to Z$, if
$$ \mathbb{P}(Z = z \mid X = x, Y = y) = \mathbb{P}(Z = z \mid Y = y) $$ {#eq:mutu-markov}
for all $x, y, z$ with $\mathbb{P}(X = x, Y = y) > 0$.
:::

So $Z$ is made from $Y$, perhaps with new randomness, and it does not look at $X$. Multiply @eq:mutu-markov by $\mathbb{P}(X = x \mid Y = y)$. Then the definition says that $X$ and $Z$ are independent given each value of $Y$ of positive probability. By @def:mutu-conditional,
$$ X \to Y \to Z \quad \text{exactly if} \quad I(X; Z \mid Y) = 0 . $$ {#eq:mutu-markov-information}
This condition is the same for $X$ and $Z$. So $X \to Y \to Z$ exactly if $Z \to Y \to X$. For each function $g$, the triple $X \to Y \to g(Y)$ is Markov.

::: theorem thm:mutu-data-processing (Data processing inequality) {lean="none: Mathlib has the inequality for the divergence, not for the information"}
Let $X \to Y \to Z$ be a Markov triple of variables with finitely many values. The **data processing inequality** is
$$ I(X; Z) \le I(X; Y) . $$ {#eq:mutu-data-processing}
Equality holds exactly if $X \to Z \to Y$ is also a Markov triple.
:::

::: proof
By @eq:mutu-two-expansions,
$$ I(X; Y) + I(X; Z \mid Y) = I(X; Y, Z) = I(X; Z) + I(X; Y \mid Z) . $$
Here $I(X; Z \mid Y) = 0$ by @eq:mutu-markov-information. So $I(X; Y) - I(X; Z) = I(X; Y \mid Z) \ge 0$. The difference is $0$ exactly if $I(X; Y \mid Z) = 0$, and this means $X \to Z \to Y$.
:::

Since $Z \to Y \to X$ is also a Markov triple, $I(X; Z) \le I(Z; Y)$ holds as well. The information between the two ends is at most the information in each of the two links.

::: example ex:mutu-ten-copies (Ten noisy copies)
Let $X_0$ be a fair bit, and let $X_k$ be a copy of $X_{k-1}$ that is wrong with the probability $p$, independently of everything before. The chance $p_k$ that $X_k \ne X_0$ satisfies $p_k = p_{k-1} * p$ with $p_0 = 0$. From the definition of $*$ we get
$$ 1 - 2(a * b) = (1 - 2a)(1 - 2b) . $$ {#eq:mutu-star}
So $1 - 2p_k = (1 - 2p)^k$, and $I(X_0; X_k) = 1 - h(p_k)$ by @eq:mutu-noisy-bit.

For $p = 0.1$ and $k = 10$ this gives $p_{10} = \frac12 (1 - 0.8^{10}) = 0.4463$ and $I(X_0; X_{10}) = 0.0083$. These are the bars of @fig:mutu-processing. They fall in each step, as @thm:mutu-data-processing says. For large $k$ the quotient of two bars that follow each other is near $0.8^2 = 0.64$. @sec:mutu-contraction explains this number.
:::

## Statistics that lose nothing

A function $T = g(X)$ of the data is called a statistic. Suppose that the law of $X$ depends on an unknown $U$. By @thm:mutu-data-processing, $I(U; T) \le I(U; X)$, with equality exactly if $U \to T \to X$. So $T$ loses nothing exactly if the law of the data given $T$ does not depend on $U$. For each law of $U$, all that the data say about $U$ is then in $T$.

::: example ex:mutu-number-of-heads (The number of heads)
A coin has the chance $0.5$ or $0.9$, each with the probability $\frac12$, and this is $U$. We toss it $n$ times. A word with $k$ heads has the probability $u^k (1 - u)^{n - k}$ when $U = u$, so all words with $k$ heads have the same probability. Given the number $T$ of heads, the word is uniform on $\binom nk$ words, for both coins. So $I(U; X^n) = I(U; T)$.

For $n = 3$ a computation gives $I(U; T) = 0.3691$. The question whether all three tosses are heads keeps only $0.2913$ bits, and the question whether at least two are heads keeps $0.2406$ bits. For $n = 20$ the number of heads gives $0.9346$ of the one bit that is hidden in $U$.
:::

## Data processing for the divergence

A channel also brings two laws closer to each other.

::: theorem thm:mutu-divergence-processing (Data processing for the divergence) {lean="none: Mathlib has it for maps as InformationTheory.klDiv_map_le and for kernels as InformationTheory.klDiv_comp_right_le"}
Let $p$ and $q$ be laws on $\mathcal{X}$, and let $W$ be a channel from $\mathcal{X}$ to $\mathcal{Y}$. Then
$$ D(pW \,\Vert\, qW) \le D(p \,\Vert\, q) . $$ {#eq:mutu-divergence-processing}
In particular $d(p(A) \,\Vert\, q(A)) \le D(p \,\Vert\, q)$ for each set $A \subseteq \mathcal{X}$.
:::

::: proof
If $D(p \,\Vert\, q) = \infty$ there is nothing to prove. Let it be finite. Fix $y$, and use @lem:mutu-log-sum for the numbers $p(x) W_x(y)$ and $q(x) W_x(y)$, one pair for each $x$:
$$ (pW)(y) \log \frac{(pW)(y)}{(qW)(y)} \le \sum_{x \in \mathcal{X}} p(x) W_x(y) \log \frac{p(x) W_x(y)}{q(x) W_x(y)} . $$ {#eq:mutu-processing-step}
A term with $W_x(y) = 0$ is $0$. In each other term the factor $W_x(y)$ cancels in the quotient. So the right side is $\sum_x p(x) W_x(y) \log \frac{p(x)}{q(x)}$, where terms with $p(x) = 0$ are $0$. Now add over $y$. Since $\sum_y W_x(y) = 1$, the right sides add up to $D(p \,\Vert\, q)$.

For the last claim let $W$ send $x$ to $1$ if $x \in A$ and to $0$ if not. Then $pW$ and $qW$ are the laws of coins with the chances $p(A)$ and $q(A)$.
:::

::: example ex:mutu-die-groups (A loaded die)
Let $p$ be the die with the probabilities $0.1, 0.1, 0.1, 0.1, 0.1, 0.5$, and let $q$ be the fair die. Then $D(p \,\Vert\, q) = 0.4240$. Suppose that we see only whether the number is even. Then the chances are $0.7$ and $0.5$, and $d(0.7 \,\Vert\, 0.5) = 0.1187$. If we see only whether it is a six, then $d(0.5 \,\Vert\, \frac16) = 0.4240$, and nothing is lost.

This follows from the case of equality in the log sum inequality. Two points $x$ may be put together without loss exactly if they have the same quotient $p(x)/q(x)$, when $q$ is positive. The faces $1$ to $5$ all have the quotient $0.6$.
:::

The last claim of the theorem is the way from a divergence to events. If an event has a large probability under $p$ and a small one under $q$, then the divergence is large. @sec:mutu-pinsker and @sec:mutu-testing build on this.

::: check chk:mutu-data-processing
1. Let $X \to Y \to Z$ and $I(X; Y) = 0.2$, $I(Y; Z) = 0.1$. What can you say about $I(X; Z)$?
2. Let $X_0 \to X_1 \to \cdots$ be a chain with one matrix of transition probabilities and with the laws $p_k$ and $q_k$ after $k$ steps for two different starts. Show that $D(p_k \,\Vert\, q_k)$ never increases in $k$.
3. Give a Markov triple $X \to Y \to Z$ with $Z = g(Y)$, where $g$ is not injective, and with $I(X; Z) = I(X; Y) > 0$.
:::
