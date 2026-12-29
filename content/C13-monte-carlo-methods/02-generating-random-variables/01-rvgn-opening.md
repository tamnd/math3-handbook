---
title: From bits to a normal value
---

Every method of this volume draws samples from a law $\pi$. A computer cannot draw from $\pi$ directly. It has a generator that returns words of 64 bits, and every sample must come from these words. This chapter builds the chain from words to samples, and it proves that each link of the chain gives the right law. We start with one normal value and follow it from its bits.

## Four steps

We use the generator SplitMix64 of @sec:rvgn-uniform with the seed $2026$. Its first three words, in base 16, are

$$ B_1 = \mathtt{db9c559891948d23} , \qquad B_2 = \mathtt{78bc927ded35455d} , \qquad B_3 = \mathtt{aad71e75cde2b88e} . $$

The chain has four steps.

1. From bits to a uniform number. Drop the 11 lowest bits of $B_1$ and multiply by $2^{-53}$. This gives $\lfloor B_1 / 2^{11} \rfloor = 7\,726\,863\,918\,183\,057$ and $U = 0.857854223011218$.
2. From a uniform number to an exponential number. Put $E = -\log(1 - U) = 1.950902149460213$. The distribution function $1 - e^{-x}$ of $\operatorname{Exp}(1)$ has the inverse $-\log(1 - u)$, so $E$ has the law $\operatorname{Exp}(1)$ when $U$ is uniform (P1, @thm:inverse-transform).
3. From an exponential number to a half-normal number, by rejection. The test below keeps $E$ or throws it away.
4. A random sign. The first bit of $B_3$ is $1$, so we take the minus sign and return $Z = -1.950902149460213$.

Step 3 needs the normal density. The standard normal law $\mathcal{N}(0, 1)$ has the density

$$ \varphi(x) = (2\pi)^{-1/2} e^{-x^2/2} , \qquad x \in \mathbb{R} . $$ {#eq:rvgn-normal-density}

Here, and in every normal density of this volume, $\pi$ is the number $3.14159\ldots$; everywhere else $\pi$ names the law that we sample. The half-normal density is $f(x) = 2 \varphi(x)$ for $x \ge 0$, the law of $\lvert Z \rvert$. Compare it with the exponential density $g(x) = e^{-x}$:

$$ \frac{f(x)}{g(x)} = 2 (2\pi)^{-1/2} e^{x - x^2/2} \le 2 (2\pi)^{-1/2} e^{1/2} = M = 1.3154892470 , $$

with equality at $x = 1$, since $x - x^2/2 = \frac12 - \frac12 (x - 1)^2$. So $f \le M g$, and the rejection sampler of P1 (@def:rejection-sampler) applies. It draws a uniform $V$ and accepts $E$ when $V M g(E) \le f(E)$, that is when

$$ V \le e^{-(E - 1)^2 / 2} . $$

The word $B_2$ gives $V = 0.471627383941457$ by step 1, and the bound is $e^{-(E-1)^2/2} = 0.636285797827559$. So the round accepts, and $\lvert Z \rvert = E$. The density $\varphi$ is even, so a fair sign that is independent of $\lvert Z \rvert$ turns the half-normal law into $\mathcal{N}(0, 1)$.

With the seed $2027$ the first round gives $E = 0.428036614650994$ and $V = 0.880$, above the bound $0.849$. So the sampler throws $E$ away and starts again with the next two words. By @thm:rejection-correct the number of rounds is geometric with the mean $M$. Each round uses two words and the sign uses one, so a normal value costs $2M + 1 = 3.63$ words on average.

Each step is exact: if the words are independent and uniform, then $Z$ has exactly the law $\mathcal{N}(0, 1)$. Two questions stay open. In what sense are the words of a deterministic program independent and uniform? And how far is the law of $U$, with only $2^{53}$ values, from the uniform law? @sec:rvgn-uniform answers both as far as mathematics can.

## Four methods and their cost

There are many routes from words to normal values. The table compares four of them, each run for $10^6$ values from SplitMix64 with the seed $2026$, with the Go package examples/C13/rng. The time is the best of five runs on our test machine, which had a heavy load, so the times are rough.

The last column tests the values. Cut the line into 50 intervals of normal probability $\frac{1}{50}$ each, count the values in each interval, and compute the chi-squared statistic $X^2$ of P1 (@def:sim-chi-squared). For independent normal values, $X^2$ has the mean $49$ (@prop:sim-chi-squared-mean), and a value above $124.86$ has the probability $1.5 \cdot 10^{-8}$.

| method | where | time per value | $X^2$ |
| --- | --- | --- | --- |
| Box and Muller | P1, @thm:box-muller | $26.7$ ns | $45.66$ |
| ratio of uniforms | @sec:rvgn-ratio-uniforms | $44.7$ ns | $38.83$ |
| ziggurat with 128 layers | @sec:rvgn-ziggurat | $25.3$ ns | $44.72$ |
| inversion by bisection | @sec:rvgn-inverse | $1700.3$ ns | $46.72$ |

All four methods pass the test. Bisection is about 67 times slower than the ziggurat, since it evaluates the normal distribution function 47 times per value. In about $97\%$ of the cases our ziggurat uses three words, a table look-up and one comparison (@sec:rvgn-ziggurat). @fig:rvgn-opening shows the chain of this section and the histograms of three of the methods.

## The plan of the chapter

The chapter follows the chain from the bits to the objects. @sec:rvgn-uniform makes uniform numbers and studies their generators. @sec:rvgn-inverse to @sec:rvgn-ziggurat sample laws on the line by inversion, rejection, the ratio of uniforms and the ziggurat. @sec:rvgn-gamma-vectors and @sec:rvgn-combinatorial sample gamma laws, vectors, spheres, permutations, subsets and Poisson processes. @sec:rvgn-next tests generators.

Every algorithm of the chapter is in examples/C13/rng, with tests that use fixed seeds.

::: check chk:rvgn-opening

1. Which values can $U$ of step 1 take? Can it be $0$? Can it be $1$?
2. Why does step 2 use $-\log(1 - U)$ and not $-\log U$, which has the same law for an exact uniform $U$?
3. What is the probability that a round of step 3 accepts?
4. Why must the sign of step 4 be independent of $\lvert Z \rvert$?
:::
