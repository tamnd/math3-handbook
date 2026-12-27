---
title: Notes
---

## History

The theorem on functions that are holomorphic in each variable is in the paper of Hartogs of 1906 [@hartogs1906]. The same paper has the extension of functions from Chapter 2. For the next steps we follow the chronicle of Noguchi [@noguchi2018]. E. E. Levi wrote in 1910 and 1911 about domains with a boundary that has two derivatives, and he found the condition that has his name [@levi1910]. The question whether this condition is sufficient became the Levi problem.

Oka announced a solution in 1941, and the full paper for $\mathbb{C}^2$ came in 1942. He put no condition on the boundary. In this work he introduced the functions of @def:plsh-psh under the name *fonctions pseudoconvexes*. Around the same time Lelong called them *fonctions plurisousharmoniques*, and this name has stayed. The chronicle also describes reports that Oka wrote in 1943 and did not publish. They solve the problem in all dimensions. The published solutions are by Oka in 1953, and by Bremermann and by Norguet in 1954.

The example @eq:plsh-kohn-nirenberg is from the year 1973 [@kohnnirenberg1973]. Kolář studies the model domains with this property [@kolar2007], and he gives @prop:plsh-narasimhan as a lemma of Narasimhan. The worm domain of @exr:plsh-worm is from a paper of Diederich and Fornaess [@diederichfornaess1977a]. It is pseudoconvex with a smooth boundary. But for large $\mu$ its closure is not the intersection of a shrinking sequence of larger pseudoconvex domains with smooth boundaries. The survey of Krantz and Peloso describes what else can go wrong on it [@krantzpeloso2007].

## Where it goes

Chapter 5 solves $\bar\partial u = f$ on a pseudoconvex domain in spaces with a weight. The weight is built from the function of @thm:plsh-exhaustion, and its Levi form gives the main estimate. Chapter 6 deduces the converse of @thm:plsh-holomorphy.

The Levi form of a boundary returns in Section 6.7 and in Chapter 11, where the restrictions of holomorphic functions to a real hypersurface are the subject. Hartogs' lemma and the function $-\log d_\Omega$ are the models for later proofs with $\log \lvert f \rvert$ and with weights that take the value $-\infty$.

## Link: subharmonic functions in real analysis

In $\mathbb{R}^n$ the mean over a sphere takes the place of the circle mean, and a function of class $C^2$ is subharmonic if its Laplacian is $\ge 0$. The volume N9 has this theory for equations with the Laplacian, with the same maximum principle. The volume G6 uses subharmonic functions on Riemann surfaces and finds harmonic functions as suprema, by the method of Perron. For $n \ge 2$ each plurisubharmonic function on $\mathbb{C}^n$ is subharmonic on $\mathbb{R}^{2n}$, since the Laplacian is 4 times the trace of the Levi matrix. The converse is false: take $2 \lvert z \rvert^2 - \lvert w \rvert^2$. The larger class is not invariant under biholomorphic maps.

## Other books

Hörmander [@hormander1990], Range [@range1986] and Krantz [@krantz2001] have chapters on this subject, and the open book of Demailly begins with it [@demailly2012]. For tubes there is a stronger theorem of Bochner: each holomorphic function on the tube over a connected open set $\omega$ extends to the tube over the convex hull of $\omega$ [@bochner1938]. It gives the step from (2) to (1) in @thm:plsh-tube at once.

## Lean

Mathlib has `UpperSemicontinuousOn`, the circle mean `Real.circleAverage`, harmonic functions as `InnerProductSpace.HarmonicOnNhd` with their mean value property, and `ConvexOn` for convex functions [@mathlib2026]. The formula @eq:plsh-log-mean is there in the form that @exr:plsh-lean uses. We did not find subharmonic functions, plurisubharmonic functions, the Levi form or pseudoconvex domains there. A first step would be the definition of a subharmonic function with these parts, and the first claim of part 1 of @prop:plsh-subharmonic.
