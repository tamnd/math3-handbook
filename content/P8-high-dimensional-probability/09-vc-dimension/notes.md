---
title: Notes
---

## History

Vladimir Vapnik and Alexey Chervonenkis introduced the growth function and proved the uniform law in 1971 [@vapnikchervonenkis1971]. Their proof has the second sample and a weaker form of @thm:vcu-sauer. Norbert Sauer found the sharp count for a question of combinatorics [@sauer1972], and Saharon Shelah for a question of logic [@shelah1972]. The lemma about the number of shattered sets is in a book of Alain Pajor [@pajor1985]. Richard Dudley gave the name to the classes and bounded their covering numbers [@dudley1978], and David Haussler found the sharp order [@haussler1995].

Haussler and Emo Welzl proved @prop:vcu-net for problems of search in geometry [@hausslerwelzl1987]. For half-lines the order $1/\sqrt N$ is older: Aryeh Dvoretzky, Jack Kiefer and Jacob Wolfowitz proved it in 1956 [@dvoretzky1956], and Pascal Massart found the best constant in 1990 [@massart1990]. The contraction principle is in the book of Michel Ledoux and Michel Talagrand [@ledouxtalagrand1991].

## Where it goes

Chapter 10 builds nets for all scales at once and removes the factor $\log N$ from @thm:vcu-uniform. C12 (Mathematics of Machine Learning) starts from @prop:vcu-learning.

## Other books

Chapter 8 of Vershynin's book treats the same subject [@vershynin2018]. Luc Devroye and Gábor Lugosi give a short and exact account [@devroyelugosi2001]. Aad van der Vaart and Jon Wellner treat limit laws of empirical processes, and classes whose suprema are not measurable [@vandervaartwellner1996].

## Lean

Mathlib has shattering for finite families as `Finset.Shatters`, the dimension as `Finset.vcDim`, and both counts of Section 9.4 [@mathlib2026]. It has the theorem of Radon, but no VC dimension of an infinite class. @exr:vcu-lean-line is the case $n = 1$ of @prop:vcu-half-spaces.
