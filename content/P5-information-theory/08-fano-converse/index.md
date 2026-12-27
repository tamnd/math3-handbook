---
title: Fano's inequality and the converse
---

Somebody chooses one of 1000 numbers, each with the same chance. You may ask for a hint that carries 3 bits of information, and then you guess. The hint can be as clever as you like. How often are you right?

The number holds $\log 1000 = 9.97$ bits, so about 7 bits stay in the dark. Fano's inequality turns the missing bits into errors: at least 59 percent of your guesses are wrong. The bound does not ask how the hint was made or how you guess.

A code for a noisy channel plays the same game, as @fig:cnvs-block shows. The message is the secret number, the received word is the hint, and the decoder guesses. Chapter 7 tells how many bits the hint can carry. So we get a bound for the errors of every code, including the codes that nobody has found yet.

::: figure fig:cnvs-block {fig=p5-cnvs-block width=1.0}
A code for a channel. The encoder turns the message $m$ into a word of $n$ letters, the channel changes some letters, and the decoder guesses the message from the output word.
:::

A theorem that says "no code can do this" is called a converse. This chapter proves two of them for the capacity. The first one keeps the error away from 0 above capacity, and the second one pushes the error to 1. We also ask whether a sender who watches the receiver can do better.

Fano's inequality does not need a channel. The last section uses it in statistics, where nature is the sender and the data are the received word. There it says how precise an estimate from $n$ observations can be at best.

## Goals

After this chapter you can:

- bound the uncertainty that is left after a guess by the chance that the guess is wrong, and the other way round;
- bound the difference of two entropies by the total variation distance of the two laws;
- describe a code with its rate, its average error and its maximal error, and find the best decoder for a given encoder;
- prove that a code with a rate above capacity makes errors, in blocks and in bits;
- say why feedback does not raise the capacity of a channel without memory, and what it is good for;
- prove that above capacity long codes fail nearly always;
- derive a lower bound for the error of all estimators from a set of laws that are hard to tell apart.

## Prerequisites

Chapter 1: @thm:entr-bounds, @def:entr-conditional, @thm:entr-chain-rule, @thm:entr-conditioning, @cor:entr-subadditivity, @prop:entr-functions, @thm:entr-concave. Chapter 2: @def:mutu-divergence, @thm:mutu-nonnegative, @prop:mutu-forms, @thm:mutu-chain-rule, @thm:mutu-jointly-convex, @def:mutu-markov-triple, @thm:mutu-data-processing. The exercises also use @thm:mutu-pinsker. Chapter 7: @def:cpty-dmc, @def:cpty-capacity, @thm:cpty-kkt, @prop:cpty-examples, @thm:cpty-symmetric, @cor:cpty-minimax, @thm:cpty-n-letters. P1: @thm:union-bound, @thm:markov-inequality, @thm:chebyshev-inequality, @thm:hoeffding, @thm:jensen, @def:geometric, and the [[total-variation-distance|total variation distance]] $d_{TV}$ with @prop:markov-tv-formula and @lem:coupling-inequality. The last section uses a metric space from N3.

All alphabets are finite and not empty, $\log$ has the base 2, and $\ln$ is the natural logarithm. The function $h$ is the binary entropy, $W$ is a channel from $\mathcal{X}$ to $\mathcal{Y}$, and $C$ is its capacity. As before, $W_x$ is the row of the input $x$.

The programs are in `examples/P5/converse/`.
