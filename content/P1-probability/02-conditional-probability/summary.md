---
title: Summary
---

- For an event $B$ with $\mathbb{P}(B) > 0$, the conditional probability of $A$ given $B$ is $\mathbb{P}(A \mid B) = \mathbb{P}(A \cap B)/\mathbb{P}(B)$ (@def:conditional-probability). As a function of $A$ it is a new probability measure, which lives on $B$ (@thm:conditional-is-probability).
- The multiplication rule writes the probability of an intersection as a product of conditional probabilities (@prop:cp-multiplication-rule). It is the rule of a tree diagram.
- For a finite or countable partition $B_1, B_2, \dots$, the law of total probability gives $\mathbb{P}(A) = \sum_i \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)$ (@thm:total-probability), and Bayes's rule turns $\mathbb{P}(A \mid B_j)$ into $\mathbb{P}(B_j \mid A)$ (@thm:bayes).
- $\mathbb{P}(A \mid B)$ and $\mathbb{P}(B \mid A)$ answer different questions. A test with few errors can still give mostly false alarms when the disease is rare. Counts of 1000 people make this visible.
- Events $A$ and $B$ are independent when $\mathbb{P}(A \cap B) = \mathbb{P}(A) \, \mathbb{P}(B)$ (@def:independent-events-general). A family is mutually independent when the product rule holds for each finite subfamily (@def:mutually-independent). Pairwise independence is weaker (@prop:pairwise-not-mutual).
- Complements of mutually independent events are mutually independent (@prop:cp-independent-complements).
- Infinitely many independent tosses of a coin have a model (@thm:cp-coin-tossing). In it the first head comes after finitely many tosses with probability 1.
- The limit superior of events, $\limsup A_n = \bigcap_m \bigcup_{n \ge m} A_n$, is the event that infinitely many of the $A_n$ happen (@def:limsup-events).
- First lemma of Borel and Cantelli: if $\sum \mathbb{P}(A_n) < \infty$, then $\mathbb{P}(\limsup A_n) = 0$ (@thm:borel-cantelli-first). Second lemma: if the $A_n$ are mutually independent and $\sum \mathbb{P}(A_n) = \infty$, then $\mathbb{P}(\limsup A_n) = 1$ (@thm:borel-cantelli-second).
- The puzzles of the three doors, the two children and the prosecutor have answers only after we write down the model. The way we learn a fact is part of the model.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{P}(A \mid B)$ | the conditional probability of $A$ given $B$ | @sec:cp-conditioning |
| $\limsup_{n \to \infty} A_n$ | the limit superior of the events $A_n$, the event that infinitely many of them happen | @sec:cp-borel-cantelli |
