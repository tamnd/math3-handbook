---
title: Notes
---

## History

In 1926 McKendrick published a model of an epidemic in continuous time that takes into account the chance in each infection and each recovery [@bacaer2008, Chapter 18, page 111]. In a population of $N$ persons with $s$ susceptible and $i$ infected persons, a new infection occurs in a short time $dt$ with probability $a s i \, dt$, and a new recovery with probability $b i \, dt$ [@bacaer2008, Chapter 18, page 112]. This is the chain of @sec:epst-sellke with the exponential law. For the final size he did not need to solve the equations for the probabilities of the states. He used only the probabilities of the next jump, which depend on the current state [@bacaer2008, Chapter 18, pages 113 and 114]. For a family of $N = 5$ persons with $b/a = 2$ he found the probabilities 0.33, 0.11, 0.09, 0.13 and 0.34 that the epidemic reaches 1 to 5 persons. The largest values are those for the first case only and for the whole family [@bacaer2008, Chapter 18, page 115]. In our notation this is $n = 4$, $m = 1$ and $R_0 = 2$. The system @eq:epst-final-law gives the exact values $1/3$, $8/75$, $9/100$, $269/2025$ and $2731/8100$ for $P_0$ to $P_4$, which agree with his table.

The model in discrete time where each infected person infects each other person independently with probability $p$ carries the names of its inventors, Reed and Frost [@brittonpardoux2018, page 7]. @exr:epst-reed-frost finds it inside the standard epidemic with a constant infectious time.

Bartlett studied measles in English towns, and he asked for the size of a town in which the infection does not die out. @sec:epst-sis gives his words and his numbers [@bartlett1956, Section 7, pages 97 and 99].

Britton and Pardoux name Kurtz as one of the earliest references for the law of large numbers, the central limit theorem and the diffusion approximation of the Markov models [@brittonpardoux2018, page 21]. They credit the construction of @sec:epst-sellke to Sellke, and they note that many newer models use it [@brittonpardoux2018, page 47]. We did not open the papers of Kurtz and of Sellke, nor the works of Whittle, Ball, Martin-Löf and Nåsell on the threshold, the final size and the time to extinction. So this chapter says nothing about what they contain.

## What the model leaves out

Every person meets every other person with the same chance. Real towns have households, schools and places of work, and contacts inside a household are much more frequent than between households. The town of the chapter is closed: nobody is born, nobody dies from other causes and nobody travels, except in @sec:epst-sis, where a person who recovers becomes susceptible again. The rate of infection does not change with the season or with the behaviour of people. All persons have the same law of the infectious time, and the infectious time does not depend on the person who gave the infection. The town of @sec:epst-opening is invented, and its numbers test the size of the results; they are no estimates for a real disease.

## Where it goes

Chapter 6 puts the infection on a network, where the number of contacts varies from person to person. Section 6.6 proves a law of large numbers on the network with Kurtz's theorem of @sec:epst-kurtz, with rates that depend on $n$. In P4, @sec:brp-epidemics treats the epidemic of Reed and Frost with branching processes, and @sec:brp-progeny treats the total progeny, which @exr:epst-critical-mean uses.

## Further reading

The lecture notes of Britton and Pardoux [@brittonpardoux2018] are open on arXiv. They treat the Markov models with their law of large numbers and central limit theorem, the Sellke construction with the exact law and the limit laws of the final size, and the critical community size. Darling and Norris [@darlingnorris2008] give conditions under which a Markov chain stays close to the solution of a differential equation, with bounds on the probabilities of error. The classical stochastic epidemic is one of their three examples. Bacaër [@bacaer2008] tells the history of McKendrick and of the first models of epidemics in short chapters, in French.

## Lean

@exr:epst-lean-choose proves the identity of binomial coefficients that the exact law of @sec:epst-exact-law uses. In Mathlib it is `Nat.choose_mul`, with the two sides in the other order [@mathlib2026]. We know of no model of a stochastic epidemic in Mathlib.
