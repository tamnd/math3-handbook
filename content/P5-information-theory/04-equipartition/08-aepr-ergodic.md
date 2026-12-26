---
title: Ergodic sources
---

We have the equipartition property for independent letters and for irreducible chains. Does each stationary source have it? No. The source that chooses one fair bit $B$ and repeats it for ever is stationary with the rate $0$, and there the exponent does tend to $0$. But a small change breaks the theorem.

::: example ex:aepr-mixture (A mixture of two coins)
Somebody chooses one of two coins with equal chances and then tosses this one coin for ever. The first coin shows $1$ with the chance $0.1$, the second one with the chance $0.5$. We see the tosses and not the choice. A word $x^n$ with $k$ ones has the probability
$$ p(x^n) = \tfrac12 \cdot 0.1^k \, 0.9^{n - k} + \tfrac12 \cdot 2^{-n} . $$ {#eq:aepr-mixture}
It depends only on $k$ and $n$. So for each word $w$ of $n$ bits we have $\mathbb{P}(X_2^{n+1} = w) = p(0w) + p(1w) = p(w0) + p(w1) = p(w)$, and the source is stationary. Each toss shows a $1$ with the chance $\frac12 (0.1 + 0.5) = 0.3$.

If the first coin was chosen, then $\frac kn \to 0.1$ with probability one. If the second coin was chosen, then $\frac kn \to 0.5$. So the part of the ones tends to $0.1$ or to $0.5$, each with the probability $\frac12$, and never to $0.3$.

*The exponent.* The first term in @eq:aepr-mixture has the exponent $\frac kn \log 10 + (1 - \frac kn) \log \frac{10}9$ for each letter, apart from the factor $\frac12$. The second term has the exponent $1$. The larger term decides, and the sum is at most twice the larger term. So $\frac1n \log \frac1{p(x^n)}$ and the smaller of the two exponents differ by at most $\frac1n$. If $\frac kn \to 0.1$, the first exponent tends to $h(0.1) = 0.469$, which is less than $1$. If $\frac kn \to 0.5$, it tends to $1.737$, which is more than $1$. Hence, with probability one,
$$ \frac1n \log \frac1{p(X^n)} \to \begin{cases} 0.469 & \text{if the first coin was chosen,} \\ 1 & \text{if the second coin was chosen,} \end{cases} $$ {#eq:aepr-two-limits}
and each limit has the probability $\frac12$.

*The rate.* Let $B$ be the choice. Then $H(X^n \mid B) = \frac12 n h(0.1) + \frac12 n$. The chain rule gives $H(X^n \mid B) \le H(X^n) \le H(X^n \mid B) + H(B)$, and $H(B) = 1$. Divide by $n$. The rate is $\overline H = \frac12 (0.469 + 1) = 0.734$. No single sequence has this exponent.
:::

@fig:aepr-mixture shows some paths. They split into two groups, and no path runs to the entropy rate.

::: figure fig:aepr-mixture {fig=p5-aepr-mixture width=1.0}
Sixteen sequences from the mixture of the coins $0.1$ and $0.5$. Each line shows $\frac1n \log \frac1{p(X^n)}$. The paths with the first coin tend to $0.469$, and those with the second coin tend to $1$ and look like one line. The dashed line is the entropy rate $0.734$.
:::

For storage this source is bad news. An error below $\frac12$ needs about $n$ bits for $n$ letters, since the list must serve the fair coin too. The rate $0.734$ is the right number only for the mean length of a code, which Chapter 5 studies.

What went wrong? A long sequence of the mixture does not show the law of the source. It shows the law of one of its two parts. For a source that does not split in this way the frequencies in one long sequence tend to the probabilities.

::: definition def:aepr-ergodic (Ergodic source) {lean="none: Mathlib has Ergodic for a map such as the shift, not this form with frequencies"}
Let $X_1, X_2, \ldots$ be a stationary source with the finite alphabet $\mathcal{X}$. It is an **ergodic source** if for each $k \ge 1$ and each word $w \in \mathcal{X}^k$, with probability one,
$$ \frac1n \bigl\lvert \{ i : 1 \le i \le n, \ X_i^{i+k-1} = w \} \bigr\rvert \to \mathbb{P}(X^k = w) \qquad (n \to \infty) . $$ {#eq:aepr-ergodic}
:::

Here $k$ is fixed while $n$ grows, and the places where $w$ occurs may overlap. In $0111$ the word $11$ occurs twice. The mixture is not ergodic: already for $k = 1$ and $w = 1$ the frequency tends to $0.1$ or $0.5$ and not to $0.3$.

::: proposition prop:aepr-chains-ergodic (Independent letters and chains) {lean="none: not in Mathlib"}
Independent letters with one law on $\mathcal{X}$ are an ergodic source. So is each stationary irreducible Markov chain on $\mathcal{X}$.
:::

::: proof
Independent letters with the law $p$ are a chain with $P(x, y) = p(y)$. With probability one they stay in the support of $p$, and there each $P(x, y)$ is positive, so the chain is irreducible on the support. A word with a letter outside the support has the probability $0$, and with probability one it never occurs. So it is enough to treat a stationary irreducible chain with the stationary law $\pi$.

Fix $k \ge 1$, and let $\mathcal{W}$ be the set of the words $w \in \mathcal{X}^k$ with $P(w_1, w_2) \cdots P(w_{k-1}, w_k) > 0$. For $k = 1$ this is $\mathcal{X}$. By @thm:stationary-exists-unique all $\pi(x)$ are positive, so $\mathcal{W}$ is the set of the words with $\mathbb{P}(X^k = w) > 0$. All other words have the probability $0$ at each place, and with probability one they never occur.

The blocks $W_i = X_i^{i+k-1}$ form a chain on $\mathcal{W}$, as the pairs did in the proof of @thm:aepr-markov-aep. From $w$ it goes to $w_2 \ldots w_k z$ with the chance $P(w_k, z)$. It is irreducible: to go from $w$ to $w'$, take a path of $X$ from $w_k$ to $w'_1$, without a step if they are equal, and then add the letters $w'_2, \ldots, w'_k$. After the last letter the block is $w'$. The chain $(X_i)$ is stationary, so all blocks have the same law $\pi_k(w) = \mathbb{P}(X^k = w)$. This is a stationary law of the chain of blocks. By @thm:markov-ergodic, with the function that is $1$ at $w$ and $0$ elsewhere, the frequency of $w$ tends to $\pi_k(w)$ with probability one.
:::

A chain with a period can be ergodic in this sense. The chain that goes from $0$ to $1$ and back surely, with a fair start, is one. A stationary chain that can never leave either of two separate groups of states is not ergodic, if both groups have a positive probability. It is a mixture like @ex:aepr-mixture.

## The general theorem

For ergodic sources the equipartition property holds without any other condition. This is the most general form that we need, and we state it without proof.

::: theorem thm:aepr-smb (Shannon, McMillan and Breiman) {lean="none: not in Mathlib"}
Let $X_1, X_2, \ldots$ be an ergodic source with a finite alphabet and the entropy rate $\overline H$. Then $\frac1n \log \frac1{p(X^n)} \to \overline H$ with probability one.
:::

The idea is close to what we have done. For a fixed $k$ compare $p(x^n)$ with the probability of $x^n$ under a chain that remembers the last $k$ letters. For this chain the exponent is a sum over blocks of $k + 1$ letters. By @eq:aepr-ergodic it tends to $H(X_{k+1} \mid X^k)$, and this is close to $\overline H$ for large $k$. The hard part is to control what the two probabilities have to do with each other for almost every path. The volume N16 on ergodic theory proves the theorem.

Books on ergodic theory define "ergodic" in another way: each event that does not change under the shift of the sequence has the probability $0$ or $1$. For stationary sources with a finite alphabet the two definitions agree. We state this without proof too. In this book we use only @eq:aepr-ergodic, and no proof rests on @thm:aepr-smb.

## Printed English

Is English a stationary ergodic source? It is certainly not one in the exact sense. But the entropy rate of a stationary model of English is a useful number, and Shannon estimated it in 1951 [@shannon1951]. He used an alphabet of $27$ signs, the letters and the space.

First he used printed tables of frequencies. The uniform law on $27$ signs has $4.76$ bits. The frequencies of single letters gave $4.03$ bits. With one letter before it the next sign had $3.32$ bits, and with two letters before it $3.1$ bits. These are the numbers $H(X_n \mid X^{n-1})$ for $n = 1, 2, 3$. Tables for longer blocks were not available.

Then he let a person guess. The person saw the text up to some place and guessed the next sign again and again until the guess was right. The numbers of guesses contain the same information as the text for somebody with the same habits. From the frequencies of $1, 2, 3, \ldots$ guesses Shannon computed bounds for the entropy of the next sign. When $100$ signs were known, the bounds were $0.6$ and $1.3$ bits. He wrote that the rate of ordinary literary English is of the order of one bit for each letter.

So a text of one million signs, which takes $4.76$ million bits as a list of free signs, contains about one million bits. Chapter 6 shows how a program comes near such a number without any knowledge of the language.

::: check chk:aepr-ergodic
1. The source of @ex:aepr-two-extremes repeats one fair bit for ever. Is it ergodic? Does $\frac1n \log \frac1{p(X^n)}$ converge to the entropy rate?
2. Let $X_1$ be uniform on $\{0, 1\}$ and $X_{i+1} = 1 - X_i$. Check @eq:aepr-ergodic for $w = 0$ and for $w = 01$.
3. What are the two limits and their chances for a mixture that takes the coin $0.1$ with the chance $\frac14$ and the coin $0.9$ with the chance $\frac34$?
:::
