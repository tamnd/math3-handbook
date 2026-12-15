---
title: Summary
---

1. The sample space $\Omega$ of an experiment is the set of all its outcomes. An event is a subset of $\Omega$, and it happens when the outcome lies in it.
2. The words "or", "and" and "not" become the union $A \cup B$, the intersection $A \cap B$ and the complement $A^{c}$. The impossible event is $\varnothing$, and the certain event is $\Omega$.
3. When the outcomes are equally likely, $P(A) = \frac{|A|}{|\Omega|}$, and $0 \le P(A) \le 1$.
4. Two events are mutually exclusive when $A \cap B = \varnothing$. Then $P(A \cup B) = P(A) + P(B)$: the addition rule.
5. For all events, $P(A^{c}) = 1 - P(A)$ and $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. If $A \subseteq B$, then $P(A) \le P(B)$.
6. To find a probability by counting, count $\Omega$ and $A$ in the same way, both with order or both without order. Choose the smallest sample space with equally likely outcomes that still answers the question.
7. For "at least one", count the complement. The same card or person must not be counted twice.
8. In a group of 23 people, the probability of a shared birthday is about 0.507, because 23 people make 253 pairs.
9. The outcomes of a natural sample space need not be equally likely: the sums of two dice are not. In a model with weights $p(\omega) \ge 0$ that add up to 1, $P(A)$ is the sum of the weights of the outcomes in $A$, and the same rules hold.

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $\Omega$ | the sample space, the set of all outcomes | @sec:eql-space |
| $\lvert A \rvert$ | the number of outcomes in the event $A$ | @sec:eql-space |
| $P(A)$ | the probability of the event $A$ | @sec:eql-space |
| $A \cup B$ | the event "$A$ or $B$" | @sec:eql-space |
| $A \cap B$ | the event "$A$ and $B$" | @sec:eql-space |
| $A^{c}$ | the complement, the event "not $A$" | @sec:eql-space |
| $\varnothing$ | the empty set, the set with no elements | @sec:eql-space |
