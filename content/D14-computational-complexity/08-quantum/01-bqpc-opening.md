---
title: Paths that cancel
---

## The fair coin

A machine with one bit tosses a fair coin and writes the result over the bit. From $0$ it goes to $0$ or to $1$ with probability $\frac12$ each, and from $1$ also. After two steps there are four paths from $0$. Two of them end in $0$ and two in $1$. A path has the product of its two numbers as probability, which is $\frac14$. The probability of an end is the sum over its paths. So both ends have the probability $\frac12$, as @fig:bqpc-paths shows on the left.

Probabilities are never negative. If a path to an end has a positive probability, no other path can take it away.

## The quantum coin

Now we change two rules.

1. A step has an *amplitude*, a real number that may be negative. A path has the product of its amplitudes, and an end has the sum over all its paths.
2. If we look at the end, we see it with a probability that is the *square* of its amplitude.

The quantum coin has the amplitude $\frac{1}{\sqrt2}$ for the steps $0 \to 0$, $0 \to 1$ and $1 \to 0$, and $-\frac{1}{\sqrt2}$ for the step $1 \to 1$. After one step from $0$ both ends have the amplitude $\frac{1}{\sqrt2}$, and thus the probability $\frac12$. After one step from $1$ the amplitudes are $\frac{1}{\sqrt2}$ and $-\frac{1}{\sqrt2}$, with the same probabilities. If we look after each step, this coin is a fair coin.

::: example ex:bqpc-two-steps (Two steps of the quantum coin)
Start with $0$ and take two steps without looking. The four paths have the amplitudes
$$ 0 \to 0 \to 0 : \tfrac12 , \qquad 0 \to 1 \to 0 : \tfrac12 , \qquad 0 \to 0 \to 1 : \tfrac12 , \qquad 0 \to 1 \to 1 : -\tfrac12 . $$
The end $0$ has the amplitude $\frac12 + \frac12 = 1$. The end $1$ has $\frac12 - \frac12 = 0$. So we see $0$ with probability $1$. The two paths to $1$ have opposite signs, and they cancel.

If we look after the first step, we see $0$ or $1$ with probability $\frac12$. Then the second step starts from a known bit, and only one path leads to each end. Now we see $1$ at the end with probability $\frac12$.
:::

So a look in the middle changes the result. It is not enough to say that the bit is $0$ or $1$ after the first step and that we do not know which. Both paths take part in the sum.

## What the chapter does with it

A machine with coins accepts with the number of its accepting paths, divided by the number of all paths. A quantum machine can choose the signs such that the paths to wrong answers cancel. This is possible only if the paths meet: they must end in the same word. All algorithms of this chapter arrange such meetings.

How large is the gain? The sums have exponentially many terms, but a machine in polynomial space can add them. In @sec:bqpc-simulation we find a better bound with the class $\mathrm{PP}$. In @sec:bqpc-simon signs find a hidden word that coins do not find. In @sec:bqpc-search we prove that signs do not help enough to search all words of length $n$ in polynomial time.

::: check chk:bqpc-opening
1. Take two steps of the quantum coin, starting with $1$. What are the amplitudes of the two ends?
2. Take three steps of the quantum coin, starting with $0$. How many paths are there, and what is the probability of each end?
3. A coin has the amplitude $\frac{1}{\sqrt2}$ for all four steps. What are the amplitudes after two steps from $0$? Why is this not a sensible coin?
:::
