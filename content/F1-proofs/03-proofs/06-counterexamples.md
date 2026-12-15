---
title: Counterexamples
---

A friend says: "Every odd number is prime." You answer: "What about 9?" Your answer settles the matter. The number 9 is odd, and $9 = 3 \cdot 3$ is not prime. One object of this kind is enough to show that a "for all" statement is false.

The reason is the swap rule of @sec:negating-quantifiers. The negation of $\forall x \, P(x)$ is $\exists x \, \neg P(x)$. To prove a statement with "there exists", you give one witness. So to disprove $\forall x \, P(x)$, you give one object $a$ with $P(a)$ false. Such an object is a counterexample.

For a statement of the form "for all $x$, if $P(x)$, then $Q(x)$", the negation is "there is an $x$ with $P(x)$ and not $Q(x)$". So a counterexample must satisfy the hypothesis and fail the conclusion. For "every odd number is prime", the number 9 is odd and not prime. The number 4 is not a counterexample: it is not prime, but it is not odd either.

::: example ex:pf-simple-counterexamples (Three false claims)
1. "For each real number $x$, $x^2 \ge x$." False: for $x = \frac12$ we get $x^2 = \frac14 < \frac12$.
2. "If $mn$ is even, then $m$ and $n$ are even." False: $m = 2$ and $n = 3$ give $mn = 6$, which is even, but 3 is odd.
3. "For all real numbers $a$ and $b$, $\sqrt{a^2 + b^2} = a + b$." False: $a = 3$ and $b = 4$ give $\sqrt{25} = 5 \ne 7$.
:::

## A formula that works forty times

Look at the numbers $n^2 + n + 41$ for $n = 0, 1, 2, \dots$:
$$ 41, \; 43, \; 47, \; 53, \; 61, \; 71, \; 83, \; 97, \; 113, \; 131, \dots $$
All of them are prime. The formula keeps giving primes for each $n$ up to 39. @fig:pf-euler plots the values. After forty successes in a row, it is tempting to say that $n^2 + n + 41$ is prime for every natural number $n$.

::: figure fig:pf-euler {fig=f1-euler-polynomial width=0.9}
The values of $n^2 + n + 41$ for $n$ from 0 to 40. The first forty values are primes. The last one, for $n = 40$, is $1681 = 41 \cdot 41$.
:::

::: example ex:pf-euler-fails (The formula fails at 40)
Claim: for each natural number $n$, the number $n^2 + n + 41$ is prime. This claim is false.

For $n = 40$ we get $40^2 + 40 + 41 = 40 \cdot 41 + 41 = 41 \cdot 41$. So $n = 40$ is a counterexample. You can also see a counterexample without a computation: for $n = 41$ each of the three terms is a multiple of 41, so the sum is $41 \cdot 43$.
:::

This example is a warning about the opening of the chapter. Forty checks did not prove the claim, and a million checks would not prove a claim about all numbers either. Checks can find a counterexample, and they can give a guess. Only a proof can confirm a guess about infinitely many objects.

## How to look for a counterexample

When you do not know whether a claim is true, look for a counterexample and for a proof at the same time. Each failed attempt at one teaches you about the other. Here are places to look first:

1. small numbers: 0, 1, 2 and $-1$;
2. numbers of a special kind: fractions between 0 and 1, negative numbers, squares and primes;
3. the edge of the hypothesis: if the claim says $x > 0$, try $x$ close to 0.

::: pitfall pit:pf-counterexample-check (Check both parts)
A counterexample to "for all $x$, if $P(x)$, then $Q(x)$" must make $P(x)$ true and $Q(x)$ false. An object that fails the hypothesis tells you nothing. Also, an example where the claim holds does not prove the claim: one example can disprove a "for all", but it cannot prove one.
:::

To disprove a statement with "there exists", one object is not enough. The negation of $\exists x \, P(x)$ is $\forall x \, \neg P(x)$, so you must prove that each object fails, with a proof of the usual kind.

::: check chk:pf-counterexamples
1. Give a counterexample to "for all real numbers $a$ and $b$, if $a^2 = b^2$, then $a = b$".
2. Is 4 a counterexample to "if $n$ is prime, then $n$ is odd"? Find a counterexample.
3. Is the statement "there is a natural number $n$ with $n^2 + n + 41$ not prime" true? How do you prove it?
:::
