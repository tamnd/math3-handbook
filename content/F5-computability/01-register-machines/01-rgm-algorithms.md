---
title: Algorithms before machines
---

People computed by fixed rules for thousands of years before anyone defined what a rule of computation is. This section looks at three such rules, at the question of 1928 that made a definition necessary, and at what the definition has to give.

## Three old algorithms

Book VII of Euclid's *Elements* finds the greatest common divisor of two numbers by a fixed list of instructions [@heath1908, Volume 2, Book VII, Proposition 2]. In the form with remainders it reads as follows.

::: example ex:rgm-euclid
To find $\gcd(a, b)$ for natural numbers $a$ and $b$:

1. if $b = 0$, the answer is $a$; stop;
2. replace $(a, b)$ by $(b, r)$, where $r$ is the remainder of $a$ divided by $b$, and go to step 1.

On $84$ and $36$ the pairs are $(84, 36)$, $(36, 12)$ and $(12, 0)$, so $\gcd(84, 36) = 12$. The run stops for every input, since the second number decreases at each pass through step 2 and a decreasing sequence of natural numbers is finite.
:::

Long multiplication of school is a second example. It multiplies two numbers written in base ten by a table of products of digits, a rule for carries and a rule for adding the rows. The sieve of Eratosthenes is a third. To list the primes up to $N$, write $2, 3, \dots, N$, and for each number that is not crossed out, cross out its multiples beyond itself. The numbers left are the primes.

The three rules share a shape. Each is a finite text. Each works on finite objects, numbers or lists of digits, in discrete steps. Each step is fixed by the text and by the objects at hand, with no choice and no chance in it. A person who follows the text needs no insight into the problem, only care. Each run either stops with an answer or goes on, and the text fixes in advance no bound on the number of steps or on the size of the objects.

An **algorithm** is a finite list of instructions of this kind. It acts on finite data in discrete steps, each step is fixed by the instructions and the current data, and a run that stops gives an answer. This is a description, not yet a definition. It names no particular instructions, and it does not say what "fixed by" means.

## The decision problem

In 1928 Hilbert and Ackermann asked for an algorithm of a new scope [@hilbert1928]. Their *Entscheidungsproblem*, the decision problem, asks for an algorithm that takes any formula of first-order logic and decides in finitely many steps whether it is valid. They called it the main problem of mathematical logic. For propositional logic such an algorithm exists: the truth table of F2 (@alg:plf-truth-table) runs through the $2^n$ assignments of the $n$ variables of a formula and evaluates it at each one.

Gödel's completeness theorem, from F2, gives half of what is asked: if a formula is valid, a search through all derivations finds one in finitely many steps. If the formula is not valid, the search never ends. An algorithm must answer in both cases.

Church and Turing proved in 1936 that the decision problem has no solution [@church1936; @turing1937]. F2 states the result as @cor:inc-church and proves it from the incompleteness theorem, with the word "decidable" taken in an informal sense. This volume makes the sense exact.

## Why a definition is needed

To show that a problem has an algorithm, it is enough to write one and to check that it works; nobody needs a general definition for that. To show that a problem has no algorithm, one has to prove a statement about all algorithms, and that needs a definition of the class of all algorithms. A definition has to meet two demands that pull in opposite directions:

1. It must be narrow enough to prove theorems about: its objects should be simple and few in kind, so that one can reason about all of them at once.
2. It must be broad enough to capture every algorithm, including those that nobody has written yet. Otherwise a proof that no object of the definition solves a problem says nothing about algorithms in general.

This chapter meets the first demand with a machine whose programs have three kinds of instructions. The second demand cannot be proved, since "every algorithm" is not a mathematical class. Chapters 2 to 5 give evidence for it: four models of computation, defined in four different ways, compute exactly the same functions. That is the content of the Church-Turing thesis of Chapter 4.

Two features of the description of an algorithm will matter at once. There is no bound fixed in advance on the time or on the memory, so a run may go on for ever, and a definition has to allow this. A run that goes on for ever gives no answer, so the functions that algorithms compute are partial functions, defined where the run stops.

::: check chk:rgm-algorithms
1. Run the algorithm of @ex:rgm-euclid on $105$ and $45$, and list the pairs.
2. Which feature of the description of an algorithm fails for the rule "to decide whether a formula is valid, look at all its interpretations"?
3. Why does a search through all derivations not decide validity in first-order logic?
:::
