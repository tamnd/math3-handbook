---
title: The channel coding theorem
---

We now prove that each rate below the capacity is achievable. The codes come from coin tosses, and the decoder looks for a jointly typical pair.

The method has a name. In **random coding** we draw all letters of all codewords at random, compute the mean of the error over all codes, and conclude that at least one code is not worse than this mean. The code is drawn once, before the first message. The sender and the receiver both have the finished table. Nothing is random in the code that we use at the end.

@fig:ccth-codebook shows a table of random words and one received word.

::: figure fig:ccth-codebook {fig=p5-ccth-codebook width=1.0}
A random code for the noise 0.1, with 8 messages and words of 20 fair bits. The word of message 5 was sent. The bits and the noise come from the generator PCG64 of NumPy with the seed 5. The numbers on the right say at how many places each word differs from the received word. The sent word is the closest one.
:::

::: proposition prop:ccth-random-code (A random code with the typical decoder) {lean="none: not in Mathlib"}
Let $W$ be a discrete memoryless channel and $p$ a law on $\mathcal{X}$. Let $(X, Y)$ have the joint law $p(x) W(y \mid x)$, and let $V_X, V_Y, V_{XY}$ be the varentropies of $X$, $Y$ and $(X, Y)$. For all $n, M \ge 1$ and $\varepsilon > 0$ there is an $(n, M)$ code with an average error of at most
$$ \frac{V_X + V_Y + V_{XY}}{n \varepsilon^2} + (M - 1) \, 2^{-n (I(p, W) - 3 \varepsilon)} . $$ {#eq:ccth-random-code}
:::

::: proof
*The codes.* Draw $M$ words $X^n(1), \ldots, X^n(M)$ with $n$ letters each. All $nM$ letters are independent with the law $p$. There are $|\mathcal{X}|^{nM}$ possible tables, and each has its probability, so a mean over all tables is a finite sum. Words in a table can repeat.

*The decoder.* It knows the table. It answers $m$ if $m$ is the only message for which $x^n(m)$ and $y^n$ are jointly typical. If no message fits, or more than one, it answers 0.

*The mean error.* Suppose that the message $m$ is sent, and let $Y^n$ be the output. Then $(X^n(m), Y^n)$ consists of $n$ independent pairs with the law $p(x) W(y \mid x)$. An error needs one of two events.

- The pair $(X^n(m), Y^n)$ is not jointly typical. By part 1 of @thm:ccth-joint-aep the chance is at most the first term of @eq:ccth-random-code.
- For some $m' \ne m$ the pair $(X^n(m'), Y^n)$ is jointly typical. The word $X^n(m')$ is independent of $X^n(m)$, and $Y^n$ depends only on $X^n(m)$ and the noise. So $X^n(m')$ and $Y^n$ are independent, with the laws $p(x^n)$ and $q(y^n)$. By part 3 of @thm:ccth-joint-aep the chance for one $m'$ is at most $2^{-n (I(p, W) - 3 \varepsilon)}$. There are $M - 1$ such messages.

By the union bound the mean over all tables of the error $\lambda_m$ is at most the sum @eq:ccth-random-code. This holds for each $m$, so it holds for the average over $m$ too.

*One good code.* The mean over all tables of the average error is at most the sum. So at least one table has an average error of at most the sum.
:::

The last step is easy to misread. It does not say that a table from coin tosses is good for sure. But by @thm:markov-inequality at most one tenth of all tables, counted with their probabilities, have an error of more than ten times the mean. So a bad draw is rare.

## From the average to the maximum

A code with a small average error can have a few bad messages. We throw them out. This step is called the **expurgation of a code**.

Let the average error of an $(n, M)$ code be $a$. Fewer than $\frac M2$ messages have $\lambda_m > 2a$. Indeed, $\frac M2$ or more of them would give an average above $a$. So more than $\frac M2$ messages have $\lambda_m \le 2a$. Keep $\lceil \frac M2 \rceil$ of them with their codewords. The decoder works as before and answers 0 if the old answer was a message that is gone. The errors of the messages that stay do not change. So there is an $(n, \lceil \frac M2 \rceil)$ code with a maximal error of at most $2a$. The loss is one bit of $\log M$, and this is nothing for the rate when $n$ is large.

::: theorem thm:ccth-coding (Channel coding theorem) {lean="none: not in Mathlib"}
Let $W$ be a discrete memoryless channel with the capacity $C$. Each rate $R$ with $0 \le R < C$ is achievable: for each $n \ge 1$ there is an $(n, M_n)$ code with $M_n \ge 2^{nR}$ such that the maximal errors of these codes go to 0 for $n \to \infty$.
:::

::: proof
*The numbers.* Choose $R'$ with $R < R' < C$ and $\varepsilon > 0$ with $3 \varepsilon < C - R'$. Let $p$ be a best input law, which exists by @thm:cpty-exists, so $I(p, W) = C$. Let $M = \lceil 2^{nR'} \rceil$. Then $M - 1 \le 2^{nR'}$.

*The average error.* @prop:ccth-random-code gives an $(n, M)$ code with an average error of at most
$$ a_n = \frac{V_X + V_Y + V_{XY}}{n \varepsilon^2} + 2^{-n (C - 3 \varepsilon - R')} . $$ {#eq:ccth-average}
Both terms go to 0 for $n \to \infty$, since $C - 3 \varepsilon - R' > 0$ and the varentropies do not depend on $n$.

*The better half.* Expurgation gives a code with $\lceil \frac M2 \rceil$ messages and a maximal error of at most $2 a_n$. It has at least $\frac12 2^{nR'} = 2^{nR' - 1}$ messages. This is at least $2^{nR}$ as soon as $n (R' - R) \ge 1$.

*Small $n$.* For the finitely many $n < \frac1{R' - R}$ take any code with $\lceil 2^{nR} \rceil$ messages. Its error does not matter for the limit.
:::

::: corollary cor:ccth-capacity (Capacity is the limit of the achievable rates) {lean="none: not in Mathlib"}
Let $W$ be a discrete memoryless channel with the capacity $C$. Each rate $R < C$ is achievable, and no rate $R > C$ is achievable. So $C$ is the supremum of the achievable rates.
:::

::: proof
The first half is @thm:ccth-coding, and the second half is @thm:cnvs-weak-converse. If $C = 0$, the first half says nothing, but $R = 0$ is achievable: a code with one message makes no error.
:::

This is the main result of the book. The number $C$ was defined in Chapter 7 as a maximum of mutual information, with no code in sight. Now it has a meaning for engineers. Below $C$ the errors can be made as small as we like. Above $C$ they go to 1, by @thm:cnvs-strong-converse. The two halves use different tools, and they meet at the same number.

The rate $R = C$ itself is a border case. A channel without noise that sends one bit for each use has $C = 1$, and all $2^n$ words arrive without an error. So there the rate $C$ is achievable. For the noise 0.1 it is not, as @sec:ccth-one-shot explains.

::: pitfall pit:ccth-order (Which comes first, the code or the message)
The theorem fixes a rate $R < C$ and lets $n$ grow. It does not say that a given $n$ is enough. It also does not say that long words are good by themselves: a code of 1000 copies of one bit is long and has the rate 0.001. Long words allow a good code. They do not force it.
:::

## How far is the proof from practice?

Let us put numbers into @eq:ccth-random-code for the noise 0.1, the rate 0.5 and the error 0.01. Here $V_X = V_Y = 0$, $V_{XY} = 0.904$ and $C - R = 0.031$. We need $3 \varepsilon < 0.031$, so the first term forces $n$ to be more than $\frac{0.904}{0.01 \cdot 0.0103^2}$. The best choice of $\varepsilon$ needs $n$ to be about 850,000. This is a weakness of Chebyshev's inequality and of the crude typical decoder. In @sec:ccth-one-shot a sharper bound shows that $n = 5300$ is enough.

The second problem is the table.

::: example ex:ccth-table (The size of the table)
For $n = 1000$ and $R = 0.5$ the table has $2^{500}$ rows with 1000 bits each, about $3.3 \cdot 10^{153}$ bits. No memory can hold it, and no decoder can compare the output with every row. For $n = 100$ the table still has $100 \cdot 2^{50}$ bits, which is about 14 million gigabytes.
:::

So the theorem is a promise and not a construction. It says where to look and when to stop looking. The search for codes that keep the promise with little work took decades, and @sec:ccth-polar shows one of the answers.

::: check chk:ccth-coding
1. Where does the proof use that the words $X^n(m)$ and $X^n(m')$ are independent? Does it need that three words are independent?
2. A code has $M = 7$ messages and the average error 0.05. How many messages does expurgation keep, and what does it promise?
3. In the proof replace a best law by the law $p$ with $I(p, W) = 0.3$, while $C = 0.5$. Which rates does the proof reach?
4. The decoder of the proof answers 0 when two messages fit. Would it be better to pick one of them?
:::
