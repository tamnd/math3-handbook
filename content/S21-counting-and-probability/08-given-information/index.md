---
title: "When one event tells about another: conditional probability"
---

A family has two children. You do not know if they are boys or girls, but the mother tells you: "At least one of them is a girl." What is the probability that both children are girls? Most people answer $\frac{1}{2}$, because the other child is a boy or a girl. The answer is $\frac{1}{3}$.

::: figure fig:cnd-opening {fig=s21-cnd-opening width=0.6}
The four equally likely families of two children, with the older child first. The news "at least one is a girl" removes the family BB. Three families stay, and only one of them, GG, has two girls.
:::

@fig:cnd-opening shows why. With the older child first, the four families BB, BG, GB and GG are equally likely. The news removes only BB. Three families stay, equally likely, and two girls is one of them. The news has changed the sample space, and so it has changed the probability. This chapter shows how to find a probability after we learn that some event has happened.

::: note {for=teachers}
@sec:cnd-restrict starts from counting: when we know that $B$ has happened, $B$ becomes the new sample space. @sec:cnd-definition turns this into the definition $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$, which also works for tables of frequencies and for models whose outcomes are not equally likely. @sec:cnd-product writes the definition as a product and explains the numbers on the branches of a tree diagram. @sec:cnd-total adds the paths of a tree: this is the law of total probability. @sec:cnd-reverse shows that $P(A \mid B)$ and $P(B \mid A)$ are different numbers, and prepares Bayes' rule in Chapter 10. The usual mistake is to read $P(A \mid B)$ as $P(B \mid A)$. Ask students to say each conditional probability in words, with "of those who".
:::

## Goals

After this chapter you can:

1. find a conditional probability by counting in the new sample space, or from a table of frequencies;
2. use the definition $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ and the rules that conditional probabilities obey;
3. find the probability of "$A$ and $B$" with the multiplication rule and a tree diagram, also for draws without replacement;
4. find the probability of an event that can happen in several ways with the law of total probability;
5. tell $P(A \mid B)$ from $P(B \mid A)$, and find one from the other.

## What you need

From Chapter 7 you need the [[sample-space-school|sample space]], [[event-school|events]], the rule $P(A) = \frac{|A|}{|\Omega|}$ for equally likely outcomes, the [[addition-rule-probability|addition rule]] for [[mutually-exclusive-events|mutually exclusive]] events, and the rule of the complement. From S13, Chapter 9, you need the [[tree-diagram|tree diagram]] of an experiment in stages and draws [[without-replacement|without replacement]].
