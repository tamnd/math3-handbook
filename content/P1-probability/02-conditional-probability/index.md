---
title: Conditional probability and independence
---

A town screens 1000 people for a disease. Two people in a hundred have it. The test finds the disease in 95 percent of the people who have it, and it gives a false alarm for 5 percent of the people who do not. Your test comes back positive. How likely is it that you have the disease? Many people answer 95 percent. The true answer is about 28 percent.

@fig:cp-natural-frequencies shows why. Of the 1000 people, 20 have the disease, and the test finds 19 of them. Of the 980 healthy people, 5 percent, that is 49, get a false alarm. So 68 people test positive, and only 19 of them are sick. Among the people with a positive test, the share of sick people is $19/68 \approx 0.28$.

::: figure fig:cp-natural-frequencies {fig=p1-bayes-natural-frequencies width=1}
A screening test on 1000 people, as counts. Each square is one person. The 20 sick people are in the accent colour, and the people with a positive test have a dark outline. Of the 68 people who test positive, only 19 are sick.
:::

The number 95 percent answers another question: of the sick people, how many test positive? The two questions look alike, but they divide by different groups. The first divides by the 68 people with a positive test. The second divides by the 20 sick people. A probability that we compute inside a group is a conditional probability, and this chapter is about how to compute with it and how to keep the two questions apart.

The second idea of the chapter is independence. Two events are independent when the knowledge that one of them happened does not change the probability of the other. Tosses of a coin are the model case. With independence we can build a model of infinitely many tosses, and we can ask questions about the whole infinite sequence: does a head ever come, does a run of ten heads come infinitely often? The lemmas of Borel and Cantelli answer such questions. At the end of the chapter we use the tools on three famous puzzles, and we see that each puzzle has an answer only after we write down its model.

## Goals

After this chapter you can:

- compute a conditional probability from its definition, and prove that conditioning on an event gives a new probability measure;
- use the multiplication rule, the law of total probability and Bayes's rule, with a tree or with counts;
- decide whether two events, or a family of events, are independent, and give events that are pairwise independent but not mutually independent;
- model infinitely many independent trials and compute with them;
- state and prove the two lemmas of Borel and Cantelli, and use them to decide whether infinitely many of the events of a sequence occur;
- write an honest model for a puzzle such as the three doors, and find the answer from the model.

## Prerequisites

You need Chapter 1: a probability space $(\Omega, \mathcal{F}, \mathbb{P})$, the axioms, the rules for complements and unions, the union bound and the continuity of probability. D1, Chapter 15 met conditional probability and independence in a finite space; this chapter does not assume it, but its examples help. From N1 you need series of nonnegative terms and their sums (N1, Chapter 4), and the inequality $1 - x \le e^{-x}$, which we prove where we use it.
