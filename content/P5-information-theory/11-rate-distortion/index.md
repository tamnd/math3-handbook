---
title: Rate distortion theory
---

A phone takes a picture of 12 million points, with three bytes for each point. That makes 36 million bytes. The file that it saves has only a few million, and the eye sees no difference. No code of Chapter 5 can do this for every picture, because such a code gives back each bit exactly. The phone gives up a part of the truth, and it hopes that nobody will miss it.

So we have a new trade. On one side stands the number of bits that we store. On the other side stands the damage that we accept. For each amount of damage $D$ there is a least number of bits for each letter, the rate distortion function $R(D)$. @fig:ratd-curve shows it for three coins.

::: figure fig:ratd-curve {fig=p5-ratd-curve width=1.0}
The least number of bits for each toss against the share $D$ of wrong tosses that we accept. The three coins show heads with the chances 0.5, 0.2 and 0.1. At $D = 0$ each curve starts at the entropy of the coin. It ends at the share of errors that a constant guess makes.
:::

The answer has the same form as the capacity of a channel. Capacity is a maximum of mutual information over the input laws. The function $R(D)$ is a minimum of mutual information over the channels. In both cases the converse adds up information letter by letter, and the other half draws a table at random. There is one change of roles. A channel code wants its clouds of words to stay apart. Here the clouds must cover everything.

The last two sections come back to practice. We round real numbers to a grid, and we see that this costs about a quarter of a bit for each number. Then we send a source through a noisy channel, and we accept some damage in the result.

## Goals

After this chapter you can:

- compute the rate distortion function of a coin, of a uniform letter and of a normal variable;
- prove that no code with a mean distortion $D$ has a rate below $R(D)$;
- prove with a random table that every rate above $R(D)$ is enough;
- compute $R(D)$ for any finite table of distortions with an iteration, and say how far the result is from the truth;
- compare a grid, Lloyd's method and a block code with the bound $R(D)$;
- decide whether a source can be sent through a channel with a given mean distortion.

## Prerequisites

Chapter 1: @thm:entr-bounds, @thm:entr-chain-rule, @thm:entr-conditioning. Chapter 2: @thm:mutu-nonnegative, @def:mutu-information, @prop:mutu-forms, @ex:mutu-noisy-bit, @thm:mutu-concave-convex, @prop:mutu-continuous, @def:mutu-markov-triple, @thm:mutu-data-processing. Chapter 4: @def:aepr-varentropy, @cor:aepr-ball. Chapter 7: @def:cpty-dmc, @def:cpty-capacity, @lem:cpty-compensation, @thm:cpty-kkt, @thm:cpty-blahut-arimoto, @thm:cpty-n-letters. Chapter 8: @def:cnvs-code, @thm:cnvs-fano. Chapter 9: @def:ccth-jointly-typical, @thm:ccth-joint-aep, @eq:ccth-pointwise, @thm:ccth-coding, @def:ccth-source-channel, @ex:ccth-hamming. Chapter 10: @def:gchn-differential-entropy, @eq:gchn-normal-entropy, @def:gchn-tame, @lem:gchn-tame, @prop:gchn-sum. P1: @thm:chebyshev-inequality, @def:conditional-expectation, @thm:tower-rule, @def:normal-law, @ex:jd-polar-normal, @ex:jd-normal-sum. N1: @def:convex-function, @prop:jensen-finite. N3: @thm:cpt-heine-borel, @prop:cpt-rm-sequential, @thm:mcont-extreme-value. The exercises also use @lem:aepr-type-class, @ex:ccth-uncoded and @thm:convolution-density.

In Sections 2 to 5, 7 and 9 all alphabets are finite and not empty. Sections 6 and 8 treat real numbers. The logarithm $\log$ has the base 2, and $\ln$ is the natural logarithm. The function $h$ of a number in $[0, 1]$ is the binary entropy, and $h(X)$ is the differential entropy of a variable $X$ with a density.

The programs are in `examples/P5/distortion/`.
