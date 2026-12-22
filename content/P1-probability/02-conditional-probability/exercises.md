---
title: Exercises
---

::: exercise exr:cp-urn-draws {level=1}
An urn holds 4 red balls and 6 blue balls. You draw two balls, one after the other, without replacement.

1. Find the probability that the second ball is red, given that the first ball is red.
2. Find the probability that both balls are red.
3. Find the probability that the second ball is red. Use the law of total probability with the colour of the first ball.
4. Find the probability that the first ball is red, given that the second ball is red. Compare it with your answer to part 1.
:::

::: exercise exr:cp-cards-given {level=1}
You draw two cards from a shuffled deck of 52 cards, which has 4 aces.

1. Find the probability that both cards are aces, given that at least one of them is an ace.
2. Find the probability that both cards are aces, given that the first card is the ace of spades.

Explain in words why the two answers are not equal. Compare with @ex:cp-two-children.
:::

::: exercise exr:cp-dice-sum {level=1}
You roll two fair dice. Find the probability that at least one die shows a 6, given that the sum is 8. Then find the probability that the sum is 8, given that at least one die shows a 6.
:::

::: exercise exr:cp-independent-check {level=1}
Events $A$ and $B$ have $\mathbb{P}(A) = 0.3$, $\mathbb{P}(B) = 0.5$ and $\mathbb{P}(A \cup B) = 0.65$. Are $A$ and $B$ independent? Find $\mathbb{P}(A \mid B^c)$.
:::

::: exercise exr:cp-disjoint-not-independent {level=1}
1. Let $A$ and $B$ be disjoint events with $\mathbb{P}(A) > 0$ and $\mathbb{P}(B) > 0$. Prove that $A$ and $B$ are not independent.
2. Let $A$ be an event with $\mathbb{P}(A) = 0$ or $\mathbb{P}(A) = 1$. Prove that $A$ is independent of each event $B$.
:::

::: exercise exr:cp-test-bayes {level=2}
A rare disease affects 5 people in 1000. A test finds the disease in 98 percent of the people who have it, and it gives a false alarm for 3 percent of the people who do not have it.

1. Find the probability that a person with a positive test has the disease. Draw the tree of @fig:cp-bayes-tree for these numbers.
2. The person takes a second test of the same kind, and it is also positive. Suppose that, given the state of health of the person, the two results are independent. Find the probability that the person has the disease now.
3. Explain why the second answer is the answer of part 1 with the first answer as the new prior.
:::

::: exercise exr:cp-gambler {level=2}
A gambler watches a fair coin. It shows four heads in a row, and he says: "Five heads in a row have probability $1/32$, so the next toss shows a tail with probability $31/32$."

1. In the model of @sec:cp-coin-model, find the probability that the fifth toss is a tail, given that the first four tosses are heads.
2. Find the probability that at least one of the first five tosses is a tail.
3. Explain which question the gambler answered, and which question he asked.
:::

::: exercise exr:cp-alternate {level=2}
Ann and Ben roll a fair die in turn. Ann wins if she rolls a 6, and Ben wins if he rolls a 5 or a 6. The first player who wins ends the game. Rolls are independent.

1. Ann rolls first. Find the probability that Ann wins. Use the method of @ex:cp-taking-turns.
2. Ben rolls first. Find the probability that Ann wins.
3. Prove that the game ends with probability 1.
:::

::: exercise exr:cp-three-cards {level=2}
A hat holds three cards. One card is red on both sides, one card is white on both sides, and one card is red on one side and white on the other. You take a card at random and look at one side, chosen at random. It is red. Find the probability that the other side is also red. Many people answer $1/2$. Explain the error.
:::

::: exercise exr:cp-birthdays {level=2}
There are $n$ people in a room. Their birthdays are independent, and each birthday is one of 365 days, each with probability $1/365$.

1. Use @prop:cp-multiplication-rule to show that the probability that all $n$ birthdays differ is
$$\prod_{k=1}^{n-1} \left(1 - \frac{k}{365}\right).$$
2. Find the smallest $n$ for which two people share a birthday with probability more than $1/2$.
3. Use $1 - x \le e^{-x}$ to show that the product in part 1 is at most $e^{-n(n-1)/730}$.
:::

::: exercise exr:cp-bayes-lean {level=2 lean=true}
In Mathlib, `ProbabilityTheory.cond μ s` is the measure $\mu$ conditioned on the set $s$, and the notation `μ[t | s]` is the conditional probability of $t$ given $s$. Prove Bayes's rule in the form below. The theorem `ProbabilityTheory.cond_eq_inv_mul_cond_mul` does the main work; read its statement first and decide which set is which.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ]
    (A B : Set Ω) (hA : MeasurableSet A) (hB : MeasurableSet B) :
    μ[A | B] = (μ B)⁻¹ * μ[B | A] * μ A := by
  sorry
```

Compare the statement with @thm:bayes for the partition $A, A^c$. Which part of @thm:bayes does the Lean statement not contain?
:::

::: lean exr:cp-bayes-lean
:::

::: exercise exr:cp-secretary-sim {level=2 compute=true}
A manager interviews $n$ candidates for one job, in a random order with all $n!$ orders equally likely. After each interview she must accept or reject the candidate at once, and she sees only how the candidate ranks among those seen so far. She uses this rule: reject the first $r$ candidates, then accept the first candidate who is better than each earlier candidate.

1. Write a program that simulates the rule for $n = 100$ and a given $r$, and estimates the probability that she accepts the best candidate. Use at least $10^5$ random orders.
2. Run it for $r = 10, 20, \dots, 90$. Which $r$ gives the highest estimate?
3. Compare your estimates with the exact formula of @exr:cp-secretary.
:::

::: exercise exr:cp-blocks {level=3}
Let $E_1, E_2, \dots$ be mutually independent events. Let $I_1, I_2, \dots$ be finite sets of indices, pairwise disjoint, and put $F_k = \bigcap_{i \in I_k} E_i$.

1. Prove that the events $F_1, F_2, \dots$ are mutually independent.
2. Use part 1 to complete the argument of @ex:cp-monkey. Take for $E_i$ the event "keystroke $i$ is the letter that MATH needs at its place in its block". Keystroke $i$ is at the place $i - 4(k - 1)$ of block $k$.
3. Show that part 1 can fail when two of the sets $I_k$ meet.
:::

::: exercise exr:cp-runs {level=3}
Toss a fair coin forever, as in @sec:cp-coin-model.

1. Prove that with probability 1 a run of 10 heads in a row occurs infinitely often. Use @exr:cp-blocks and the second lemma of Borel and Cantelli.
2. Let $B_n$ be the event that tosses $2^n + 1$ to $2^n + n$ are all heads. Prove that with probability 1 only finitely many of the events $B_n$ occur.
3. Let $C_n$ be the event that tosses $n^2 + 1$ to $n^2 + \lfloor \log_2 n \rfloor$ are all heads, for $n \ge 2$. Do infinitely many of the events $C_n$ occur, with probability 1?
:::

::: exercise exr:cp-triple-product {level=3}
Mutual independence of $A, B, C$ asks for four product rules. This exercise shows that the rule for all three events does not imply the rules for pairs.

1. Let $\Omega = \{1, 2, \dots, 8\}$ with the uniform probability. Find events $A, B, C$, each of probability $1/2$, with $\mathbb{P}(A \cap B \cap C) = \mathbb{P}(A) \, \mathbb{P}(B) \, \mathbb{P}(C)$, but with $A$ and $B$ not independent.
2. Prove that $n$ events $A_1, \dots, A_n$ are mutually independent if and only if the product rule holds for each family $B_1, \dots, B_n$ in which each $B_i$ is $A_i$ or $A_i^c$.
:::

::: exercise exr:cp-conditional-independence {level=3}
A bag holds two coins. The first coin shows heads with probability $p$, the second with probability $q$. You take a coin at random and toss it twice. Given the coin, the two tosses are independent. Let $H_1$ and $H_2$ be "the first toss shows a head" and "the second toss shows a head".

1. Find $\mathbb{P}(H_1)$, $\mathbb{P}(H_2)$ and $\mathbb{P}(H_1 \cap H_2)$.
2. Prove that $\mathbb{P}(H_1 \cap H_2) \ge \mathbb{P}(H_1) \, \mathbb{P}(H_2)$, with equality only when $p = q$.
3. For $p = 1/2$ and $q = 9/10$, find $\mathbb{P}(H_2 \mid H_1)$. Explain in words why a head on the first toss makes a head on the second toss more likely.
:::

::: exercise exr:cp-limsup-bounds {level=3}
For a sequence of events $A_1, A_2, \dots$, the limit inferior is the event
$$\liminf_{n \to \infty} A_n = \bigcup_{n=1}^{\infty} \bigcap_{k=n}^{\infty} A_k.$$

1. Show that $\liminf A_n$ is the event "all but finitely many of the $A_n$ occur", and that its complement is $\limsup A_n^c$.
2. Prove that
$$\mathbb{P}\Big(\liminf_{n \to \infty} A_n\Big) \le \liminf_{n \to \infty} \mathbb{P}(A_n) \le \limsup_{n \to \infty} \mathbb{P}(A_n) \le \mathbb{P}\Big(\limsup_{n \to \infty} A_n\Big).$$
3. Give an example in which all three inequalities are strict.
:::

::: exercise exr:cp-secretary {level=4 source=ferguson1989}
This is the secretary problem of @exr:cp-secretary-sim, solved exactly. Number the candidates $1, \dots, n$ in the order of the interviews, and let $r$ be the number of candidates that the manager rejects at the start.

1. For $1 \le r < n$, show that the rule accepts the best candidate exactly when the best candidate is candidate $i$ for some $i > r$, and the best among candidates $1, \dots, i - 1$ is among the first $r$.
2. Deduce that the rule wins with probability
$$P_n(r) = \frac{r}{n} \sum_{i=r+1}^{n} \frac{1}{i - 1}.$$
3. Show that the best $r$ for $n = 4$ is $r = 1$, with $P_4(1) = 11/24$.
4. Let $n \to \infty$ with $r/n \to x$, where $0 < x < 1$. Show that $P_n(r) \to -x \ln x$. Find the $x$ that maximizes this limit, and show that the maximum is $1/e$.
5. Prove that no other rule does better than the best rule of this form. This part is harder. Show that a candidate at place $i$ who is best so far is the best overall with probability $i/n$. Then compare this with the chance of winning by waiting.
:::

## Talk about it

- A doctor tells a patient: "The test is 95 percent accurate, so you have the disease with probability 95 percent." Explain to the patient, with counts as in @fig:cp-natural-frequencies, what the doctor confused.
- Is independence a fact about the world or a property of a model? Discuss two events from daily life that people often treat as independent, and say whether they are.
- In @sec:cp-two-children the answer depends on how you learned the fact. Find another puzzle where the way you get the information changes the answer.
- The second lemma of Borel and Cantelli says that a monkey types any book, with probability 1. Why does this result say nothing useful about real monkeys or real books?
- A court hears that a DNA match has probability one in a million for an innocent person. What other number does the court need, and why?
