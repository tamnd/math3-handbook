---
title: How to use this book
---

In a large town each infected person meets and infects two others on average, as long as everybody else can still catch the disease. A person who has recovered cannot catch it again. One infected person comes to the town. How many people will fall ill? A differential equation gives one answer. The part $z$ of the town that falls ill is the positive solution of $z = 1 - e^{-2z}$, about 79.7 percent. A count with chance gives another answer. The number of persons that the first one infects is random. Suppose that each illness lasts one week. Then the number has the law of Poisson with the mean 2, and the disease dies out after a few cases with the probability $q = e^{-2(1 - q)}$, about 20.3 percent. The two numbers have the sum 1. Is this a law of nature? Now let the length of an illness be random, with the exponential law and the same mean. The first number stays as it is, and the probability $q$ becomes $1/2$. Why does one answer change and not the other? And what do the numbers become if people meet along the edges of a network, or if the disease must travel from town to town? This book answers these questions. @fig:c23-chapter-graph shows its twelve chapters in four parts and how they depend on each other.

::: figure fig:c23-chapter-graph {fig=c23-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shortest path to the milestone is in the shaded Chapters 9 and 12. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it. The table of reading paths below names the sections, since a chapter often uses only a few sections of an earlier one. Chapters 7 and 8 use no other chapter, and no other chapter uses them.
:::

## Why read it

A model in this book starts from a rule for one individual. An animal has offspring at some rate, a person infects a neighbour, a gene is copied, a cell moves toward a chemical signal. From such a rule you write a Markov chain, a differential equation, or a partial differential equation. Then you ask what the model does after a long time. Does the population die out? Does it settle at an equilibrium or on a cycle? Does it form a pattern, and does it spread?

The answers are theorems, and the book proves them. The tools come from the books before this one: phase planes and Lyapunov functions, the theorem of Perron and Frobenius, branching processes and renewal theory, the heat kernel and the maximum principle. The milestone of the book is the theorem of Kolmogorov, Petrovsky and Piskunov on the equation $u_t = Du_{xx} + ru(1 - u)$. This equation describes a population that grows at the rate $r$ and spreads by diffusion. It has a wave with a fixed form and the speed $c$, from the state 1 to the state 0, exactly when $c \ge 2\sqrt{rD}$. The theorem of Aronson and Weinberger then says that a population that starts in a bounded region spreads at the speed $2\sqrt{rD}$.

After the book you can:

- find the equilibria of a model for one species, say which of them attract, and name the harvest at which a population collapses;
- decide a contest of two species, and prove global stability with a Lyapunov function or a Dulac function;
- compute the growth rate, the stable age distribution and the reproductive value of a structured population;
- compute the basic reproduction number $R_0$ with the next-generation matrix, and say what it does and does not decide;
- compute the final size of an epidemic, in the limit and with its exact law in a small town;
- derive a differential equation from a Markov chain, and prove the limit;
- say why one infected person often starts no epidemic, and why a network changes the threshold;
- follow a gene under selection, drift and mutation;
- explain a spike, a threshold and a rhythm with the phase plane of FitzHugh and Nagumo;
- compute the critical size of a habitat;
- decide whether diffusion makes a uniform state unstable, and compute the wavelength of the pattern;
- prove that cells which attract each other collapse in finite time if their mass is above a critical number;
- prove for which speeds a population has a travelling front, and with which speed it spreads.

## Who it is for

The book is for graduate students who have finished N9 Partial Differential Equations, N10 Dynamical Systems and P4 Stochastic Processes. It is also for adults who learn by themselves. It needs no biology, and each chapter explains the words of biology that it uses. C36 Mathematics of Evolution starts from this book.

N4 Differential Equations is behind N9 and N10, and you need it in all four parts. The most used places are Section 1.5 on phase lines, Sections 3.2 and 3.4 on existence and blow-up, and Section 4.1 on Grönwall's inequality. You also need Chapters 9 to 12 on linearization, Lyapunov functions, phase planes and the theorem of Poincaré and Bendixson. Part IV uses the eigenvalue problems of Chapter 8 of N4.

You need N10 for a few sections only. Section 1.6 of this book uses the flip bifurcation in Section 5.5 of N10. Section 8.4 uses the Hopf bifurcation in Section 5.4, and Section 8.7 uses the global bifurcations in Section 5.7 and the rotation number in Section 6.2.

You need P4 for Part II and for Chapter 7. From P4 you need continuous-time chains in Sections 6.2 to 6.4 and branching processes in Chapter 8. Section 1.8 uses these chains too. Sections 3.6 and 4.4 use the renewal theorem in Section 7.4 of P4. Section 5.5 uses the Brownian bridge as a limit in Section 13.5, and Section 12.4 needs Brownian motion.

You need N9 for Part IV. The heat equation is in Chapter 5 of N9: the solution formula in Section 5.2, Duhamel's principle in Section 5.3, and the maximum principles in Sections 5.5 and 5.6. Section 3.6 of this book starts from the population with ages in Section 2.6 of N9.

Some theorems come from the books behind these. From A2 you need the theorem of Perron and Frobenius in Section 13.6, for Chapters 3 and 4. From N3 you need contractions in Section 8.1, compact sets of functions in Section 10.3 and the implicit function theorem in Section 11.7. From N6 you need Young's inequality for convolutions in Section 8.6, and from N7 the separation of convex sets in Section 4.6. From N8 you need the Sobolev spaces in Section 8.7. From P1 and P3 you need the strong law of large numbers and the central limit theorem. The text recalls each of these theorems at the place where it uses it.

You do not need all of this at the start. Chapters 1 and 2 use mostly N4. Take the test @sec:c23-are-you-ready first. It takes about 60 minutes. Each answer names the section of an earlier book that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure, and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. The first section of a chapter is an observation with numbers: a census, a beetle, a town with an epidemic, an animal that spreads over a country. It says where the numbers come from, or that they are invented. The other sections build the model, state the theorems with full proofs, and give examples. A long proof starts with its plan.
5. Programs. Each chapter has a small program in the language Go, and the numbers in the examples come from it. The programs are in the folder `examples/C23` of the source of the book, with tests that check the numbers.
6. Lean. Lean is a computer program that checks every step of a proof, and Mathlib is its library. A box with the name "In Lean" gives the Lean name of the statement above it, and you can skip it. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary with a table of the symbols.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, and many of them come from papers. Every exercise has a solution or a hint at the end of its chapter.

A theorem that the book gives without a proof has the word "stated" with it, and its source. The text says at this place that it is not proved here, and no theorem with a full proof rests on it. When the text says that a question is open, it gives the date of this statement. It treats a claim in a preprint in the same way, with its date.

## Models and data

A model is not a law of nature. Each model leaves things out, and the text lists them. It says "the model predicts", and it does not say that a population must do this. A curve that passes close to some data does not prove the model behind it. Section 1.1 shows this with the census of the United States. A curve through three counts is close to a fourth one, and later it is far off.

The numbers on real people, animals and cells come from a source that the text names. When a number is invented for an example, the text says so. The chapters on disease describe mathematics, and they give no medical advice.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, look for the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Ask of each theorem for which starts it holds. A theorem on a population often needs a start that is positive in all its parts. Ask next what happens at the border between two cases, for example at $R_0 = 1$. Ask also whether the theorem speaks of one path of a random process, of its mean, or of a limit for large populations. These three can say different things.

Compute before you read a general theorem. These examples come back in many chapters.

- The logistic equation $x' = rx(1 - x)$. It is the first model of Chapter 1, and Chapter 12 lets it spread in space.
- A line of individuals that split at the rate $\lambda$ and die at the rate $\mu$. Its mean size grows when $\lambda > \mu$, and the line can still die out.
- Two competitors with $x' = x(1 - x - ay)$ and $y' = \rho y(1 - y - bx)$. Four cases for $a$ and $b$ give three kinds of result.
- The SIR model with $R_0 = 2$, the town at the start of this page.
- The matrix with the rows $(1, 2)$ and $(1, 0)$. Its largest eigenvalue is 2, and each positive start forgets its age distribution.
- A strip of land of the width $L$ with deadly surroundings. A population with growth rate $r$ and diffusion constant $D$ lives there only if $L > \pi\sqrt{D/r}$.
- A wave of the form $u(t, x) = U(x - ct)$. Put it into a partial differential equation, and an ordinary differential equation for $U$ is left.

Before you read a general theorem, check it on one of them. Run the program of the chapter after you have done a small case by hand.

## Notation

$N$ is a population size, $K$ the carrying capacity and $r$ a growth rate. $S$, $I$ and $R$ are the susceptible, infectious and removed persons, as numbers or as fractions, and the text says which. $R_0$ is the basic reproduction number. For a square matrix $A$ the number $\rho(A)$ is its spectral radius, and $s(A)$ is the largest real part of its eigenvalues. $\Phi_t$ is the heat kernel $\Phi_t(x) = (4\pi Dt)^{-n/2}e^{-\lvert x \rvert^2/(4Dt)}$. N9 writes $K_t$ for the case $D = 1$. A front with the speed $c$ is written $U(\xi)$ with $\xi = x - ct$.

Some letters have different meanings in different chapters. The letter $\lambda$ is the growth factor per step in Chapter 3, the rate of infection in Chapter 5, and an eigenvalue in Chapters 8 to 10. In Chapter 3, $w$ is the stable distribution and $v$ the reproductive value. In Chapter 8, $v$ is a voltage and $w$ is the recovery of the cell. In Chapter 7, $s$ is a coefficient of selection. In Chapter 11, $c$ is a concentration and $M$ is a mass. The table of symbols at the end of each chapter gives the meaning there.

The word "fitness" is a number in a model. It is not a judgement on an animal or a person.

## The four parts

Part I, Chapters 1 to 3, is about populations without space. Chapter 1 has one number for one species: growth, harvest, outbreaks, seasons, generations, delays and chance. Chapter 2 has several species that compete or eat each other. Chapter 3 divides a population by age or stage, and finds its growth rate, its stable distribution and the value of each class for the future.

Part II, Chapters 4 to 6, is about epidemics. Chapter 4 is the SIR model with its threshold and its final size. Chapter 5 replaces the equation with a random process and proves when the two agree. Chapter 6 puts the persons on the vertices of a network.

Part III, Chapters 7 and 8, has two subjects that stand by themselves. Chapter 7 follows the frequency of a gene under selection, mutation and chance. Chapter 8 explains how a nerve cell fires, with a system of four equations and then with a system of two.

Part IV, Chapters 9 to 12, adds space. Chapter 9 builds the theory of reaction-diffusion equations and finds the smallest habitat in which a population can live. Chapter 10 shows how diffusion can create a pattern. Chapter 11 is about cells that move toward a signal which they make themselves. Chapter 12 is about waves that travel, and it proves the milestone.

## Reading paths

You can read the book in order. The paths below are shorter. Each of them holds every section that its sections use. The first section of a chapter is a small case, and no other section uses it. The paths leave it out, but read it when you come to a new chapter.

| Path | Sections |
| --- | --- |
| The shortest path to the milestone | 9.3 to 9.5, 12.2 and 12.3 |
| A course of one semester | 1.2 to 1.4, 1.6, 1.8, 2.2, 2.3, 2.5 to 2.7, 3.2 to 3.5, 4.2, 4.5, 4.6, 4.8, 5.2, 5.4, 5.6, 7.2, 7.3, 7.5, 7.6, 9.3 to 9.5, 10.2, 10.3, 12.2 and 12.3 |
| Differential equations and matrices, with no probability and no partial differential equations | 1.2 to 1.7, 2.2 to 2.8, 3.2 to 3.5, 3.7, 4.2, 4.5 to 4.7, 7.2 to 7.4, 8.2 to 8.7, 10.2, 10.3, 12.2 and 12.6 to 12.8 |
| Epidemics | 3.2 to 3.4, 4.2 to 4.8, 5.2 to 5.7, 6.2 to 6.8 and 12.8 |
| Ecology | 1.2 to 1.8, 2.2 to 2.8, 3.2 to 3.8 and 9.2 to 9.7 |
| Genes | 7.2 to 7.8, 9.3 to 9.5 and 12.2 to 12.5 |
| Neurons | 8.2 to 8.8 |
| Patterns and movement in space | 9.2 to 9.7, 10.2 to 10.7, 11.2 to 11.8 and 12.2 to 12.7 |
