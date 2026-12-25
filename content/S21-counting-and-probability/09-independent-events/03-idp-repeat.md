---
title: "Repeated trials"
---

Most uses of independence involve more than two events: ten tosses of a coin, four rolls of a die, a hundred parts of a machine. This section extends the definition to many events, and then solves the problem of de Méré.

## Three or more events

For three events it is not enough to test each pair. The next example shows why.

::: example ex:idp-pairwise (Pairs are not enough)
Toss two fair coins. Let $A$ be "the first coin shows heads", $B$ "the second coin shows heads", and $C$ "the two coins show different faces". The four outcomes HH, HT, TH, TT are equally likely, so
$$ \begin{gathered} P(A) = P(B) = P(C) = \tfrac{1}{2}, \\ P(A \cap B) = P(\{\text{HH}\}) = \tfrac{1}{4}, \quad P(A \cap C) = P(\{\text{HT}\}) = \tfrac{1}{4}, \quad P(B \cap C) = P(\{\text{TH}\}) = \tfrac{1}{4}. \end{gathered} $$
So each pair is independent. But $A \cap B \cap C = \emptyset$: if both coins show heads, they do not differ. So $P(A \cap B \cap C) = 0$, not $\frac{1}{8}$. If we know $A$ and $B$, we know that $C$ has not happened.
:::

So for three events we ask for the product rule for each pair and also for all three together. For $n$ events we ask it for every group of two or more.

::: definition def:idp-mutual (Mutually independent events) {lean="none: the school form of ProbabilityTheory.iIndepSet for finitely many events"}
Events $A_1, A_2, \ldots, A_n$ are mutually independent when, for every choice of two or more of them, the probability that all the chosen events happen is the product of their probabilities. For three events $A$, $B$, $C$ this means four equations:
$$ \begin{gathered} P(A \cap B) = P(A) P(B), \quad P(A \cap C) = P(A) P(C), \quad P(B \cap C) = P(B) P(C), \\ P(A \cap B \cap C) = P(A) P(B) P(C). \end{gathered} $$
:::

In this book, "independent" for more than two events always means mutually independent.

## Independent trials

A [[trial]] is one repetition of an experiment: one toss, one roll, one shot. In a good model of repeated rolls, each roll does not care about the others.

::: definition def:idp-trials (Independent trials) {lean="none: a finite product of probability spaces, ProbabilityTheory.iIndepFun of the coordinates"}
A sequence of trials is a sequence of **independent trials** when every list of events $A_1, A_2, \ldots, A_n$, where $A_i$ depends only on trial $i$, is mutually independent. Then
$$ P(A_1 \cap A_2 \cap \cdots \cap A_n) = P(A_1) \cdot P(A_2) \cdots P(A_n). $$
:::

For a finite model this agrees with counting. Four rolls of a die have $6^4 = 1296$ equally likely outcomes (Chapter 7). The outcomes with no six are the sequences of four numbers from 1 to 5, so there are $5^4 = 625$ of them, and $\frac{625}{1296} = \left(\frac{5}{6}\right)^4$. The product rule for trials gives the same answer with less work.

## At least one

The most common question about trials is: what is the probability of at least one success? The direct way must add many cases. The complement is fast.

::: theorem thm:idp-at-least-one (At least one success)
In $n$ independent trials, each with success probability $p$, the probability of at least one success is
$$ 1 - (1 - p)^n. $$
:::

::: proof
The complement of "at least one success" is "no success", that is, failure in every trial. Each failure has probability $1 - p$. By independence, the probability of $n$ failures is $(1 - p)^n$. Subtract it from 1.
:::

::: example ex:idp-de-mere (The problem of de Méré)
One die, four rolls: $p = \frac{1}{6}$, so the probability of at least one six is
$$ 1 - \left(\tfrac{5}{6}\right)^4 = 1 - \tfrac{625}{1296} = \tfrac{671}{1296} \approx 0.518. $$
This agrees with @ex:eql-four-rolls. Two dice, 24 rolls: a double six has probability $p = \frac{1}{36}$, so
$$ 1 - \left(\tfrac{35}{36}\right)^{24} \approx 1 - 0.509 = 0.491. $$
The first bet is good and the second is bad. With 25 rolls of two dice the probability is $1 - \left(\frac{35}{36}\right)^{25} \approx 0.506$, so 25 is the smallest number of rolls that makes the second bet good.
:::

The proportion of de Méré fails because $1 - (1 - p)^n$ is not proportional to $n$. For small $n$ it is close to $np$, but it is never more than $np$, and it never passes 1. @fig:idp-opening shows how the curves bend.

## Trees for trials

A tree shows the outcomes of a few trials. Each level is one trial, and by independence the branch probabilities are the same on every level.

::: example ex:idp-three-shots (Three shots)
A player scores a penalty with probability $p = 0.8$, independently on each shot, and takes three shots (@fig:idp-trials). Write $q = 1 - p = 0.2$. Exactly one goal happens on three paths: GMM, MGM and MMG. Each path has probability $p q^2 = 0.8 \cdot 0.04 = 0.032$. So
$$ P(\text{exactly one goal}) = 3 p q^2 = 0.096. $$
:::

::: figure fig:idp-trials {fig=s21-idp-trials width=0.8}
A tree for three independent shots, with goal G of probability $p$ and miss M of probability $q = 1 - p$. The probability of a path is the product of its branches. The three paths with exactly one goal are marked. Each has probability $p q^2$.
:::

The tree has eight paths. Chapter 12 counts the paths with $k$ successes in $n$ trials with a binomial coefficient.

::: pitfall pit:idp-due (The gambler's fallacy)
A fair coin shows heads five times in a row. Many people feel that tails is now "due". But the trials are independent, so the probability of tails on the next toss is still $\frac{1}{2}$. A [[streak]] does not change the coin. The opposite feeling, that the streak will go on, is wrong for the same reason. Long runs of equal results come more often than people expect: in 100 tosses of a fair coin, the probability of a streak of 5 or more equal faces is about 0.97.
:::

::: check chk:idp-repeat
1. A fair coin is tossed 6 times. Find the probability of at least one head.
2. A die is rolled 3 times. Find the probability that all three rolls are even, and the probability that exactly one roll is a six.
3. Three events are each pairwise independent. Can you say that they are mutually independent?
:::
